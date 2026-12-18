// Live dawn lake for the hero: drawn in the browser every frame, so it is smooth and sharp at any size.
// WebGL draws the sky, the distant shore, the water (waves, sky and treeline reflections, sun glitter, rings where
// fish land). A 2D canvas on top draws the jumping fish and the reeds in front. Pauses off screen and in hidden tabs.
(function () {
  "use strict";
  var host = document.querySelector(".hero-media");
  if (!host) return;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var gl3 = document.createElement("canvas");
  var fx = document.createElement("canvas");
  gl3.className = "hero-gl"; fx.className = "hero-gl hero-fx";
  gl3.setAttribute("aria-hidden", "true"); fx.setAttribute("aria-hidden", "true");
  var gl = gl3.getContext("webgl", { antialias: false, alpha: false, premultipliedAlpha: false, powerPreference: "low-power" });
  if (!gl) return; // the poster image stays
  var ctx = fx.getContext("2d");

  var VS = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
  var FS = [
    "precision highp float;",
    "uniform vec2 R;uniform float T;uniform float H0;uniform vec4 RP[4];uniform vec3 SUN;",
    "const float CAMH=1.6;const float F=1.35;",
    "",
    "float h1(float x){return fract(sin(x*127.1)*43758.5453);}",
    "float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}",
    "float crown(float a,float N,float seed){float x=a*N+seed;float c=floor(x);float best=0.;for(int j=-1;j<=1;j++){float cc=c+float(j);float r=.55+.6*h1(cc*1.37+seed);float cx=cc+.5+(h1(cc*7.1+seed)-.5)*.6;float d=(x-cx)/r;if(abs(d)<1.){float hgt=(.55+.45*h1(cc*3.3+seed))*sqrt(1.-d*d);best=max(best,hgt);}}return best;}",
    "float shore(float a){float base=.016+.012*n1(a*4.+1.)+.006*n1(a*11.);return base+crown(a,120.,0.)*.011+crown(a,230.,5.)*.006;}",
    "float hills(float a){return .03+.022*n1(a*2.3+3.)+.008*n1(a*6.1);}",
    "vec3 sky(vec3 d){",
    "  float e=d.y/length(d.xz);",
    "  vec3 zen=vec3(.26,.42,.74),hor=vec3(1.15,.76,.47),warm=vec3(1.4,.68,.30);",
    "  vec3 c=mix(hor,zen,smoothstep(0.,.38,e));",
    "  float s=max(dot(normalize(d),SUN),0.);",
    "  c+=warm*(pow(s,6.)*.4+pow(s,90.)*.8)+vec3(2.2,1.7,1.1)*smoothstep(.99975,.9999,s);",
    "  return c;}",
    "vec3 land(vec3 d,vec3 skyc,out float m){",
    "  float a=atan(d.x,d.z);float e=d.y/length(d.xz);",
    "  float hh=hills(a);float sh=shore(a);",
    "  vec3 hazeC=mix(skyc,vec3(.40,.44,.56),.38);",
    "  vec3 treeC=vec3(.07,.11,.09)+skyc*.06;",
    "  m=0.;vec3 c=skyc;",
    "  if(e<hh){c=hazeC;m=.5;}",
    "  if(e<sh){c=mix(treeC,hazeC,.18);m=1.;}",
    "  return c;}",
    "float waves(vec2 p,float z,out vec2 g){",
    "  float h=0.;g=vec2(0.);float fp=z*z/(CAMH*F*R.y)+.002;",
    "  vec2 D[8];D[0]=vec2(.9,.43);D[1]=vec2(-.6,.8);D[2]=vec2(.2,.98);D[3]=vec2(.97,-.25);D[4]=vec2(-.35,.94);D[5]=vec2(.7,.71);D[6]=vec2(-.92,.39);D[7]=vec2(.45,-.89);",
    "  float K[8];K[0]=1.1;K[1]=1.9;K[2]=3.1;K[3]=5.3;K[4]=8.7;K[5]=14.;K[6]=21.;K[7]=33.;",
    "  for(int i=0;i<8;i++){float k=K[i];float A=.016/k*clamp(1.-(k*fp-.5)/1.1,0.,1.);float w=sqrt(9.8*k);float ph=dot(D[i],p)*k-w*T*.55+float(i)*1.7;",
    "    h+=A*sin(ph);g+=A*k*cos(ph)*D[i];}",
    "  for(int i=0;i<4;i++){vec4 r=RP[i];float age=T-r.z;if(age<0.||age>6.)continue;",
    "    vec2 q=p-r.xy;float dist=length(q)+1e-4;float front=age*1.1;float x=dist-front;",
    "    float env=exp(-x*x*3.)*exp(-age*.55)*r.w;float k=9.;",
    "    h+=env*.05*sin(x*k);g+=(q/dist)*env*.05*k*cos(x*k);}",
    "  return h;}",
    "void main(){",
    "  vec2 p=(gl_FragCoord.xy-.5*R)/R.y;",
    "  vec3 d=vec3(p.x,p.y-H0,F);",
    "  vec3 col;",
    "  if(d.y>=0.){vec3 s=sky(d);float m;col=land(d,s,m);",
    "    float e=d.y/length(d.xz);col=mix(col,sky(vec3(d.x,0.001,d.z)),exp(-e*60.)*.55);",
    "  }else{",
    "    float t=CAMH/-d.y;vec2 w=vec2(d.x,d.z)*t;float z=w.y;",
    "    vec2 g;waves(w,z,g);float fade=1./(1.+z*.025);g*=fade;",
    "    vec3 n=normalize(vec3(-g.x,1.,-g.y));",
    "    vec3 v=normalize(d);vec3 r=reflect(v,n);r.y=abs(r.y)+.002;",
    "    vec3 rs=sky(r);float m;vec3 rl=land(r,rs,m);",
    "    float fr=.02+.98*pow(1.-max(dot(n,-v),0.),5.);",
    "    vec3 deep=vec3(.03,.10,.14);",
    "    col=mix(deep,rl,clamp(fr*1.25+.12,0.,1.));",
    "    float sp=max(dot(r,SUN),0.);",
    "    col+=vec3(1.5,1.1,.7)*(pow(sp,900.)*5.+pow(sp,90.)*.35)*(1.-m*.9);",
    "    float e=-d.y/length(d.xz);col=mix(col,sky(vec3(d.x,0.001,d.z)),exp(-e*45.)*.65);",
    "  }",
    "  col=1.-exp(-col*1.3);float lum=dot(col,vec3(.299,.587,.114));col=mix(vec3(lum),col,1.18);col=pow(max(col,0.),vec3(.95));",
    "  float vg=1.-.22*dot(p*vec2(.55,.9),p*vec2(.55,.9));col*=vg;",
    "  gl_FragColor=vec4(col,1.);}"
  ].join("\n");

  function sh(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(s)); return null; } return s; }
  var vs = sh(gl.VERTEX_SHADER, VS), fs = sh(gl.FRAGMENT_SHADER, FS);
  if (!vs || !fs) return;
  var pr = gl.createProgram(); gl.attachShader(pr, vs); gl.attachShader(pr, fs); gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
  gl.useProgram(pr);
  var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(pr, "a"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  var uR = gl.getUniformLocation(pr, "R"), uT = gl.getUniformLocation(pr, "T"), uH = gl.getUniformLocation(pr, "H0"), uRP = gl.getUniformLocation(pr, "RP"), uSun = gl.getUniformLocation(pr, "SUN");

  host.appendChild(gl3); host.appendChild(fx);

  var CAMH = 1.6, FOC = 1.35;
  var W = 0, Hh = 0, scale = 1, dpr = 1, H0 = 0.12, halfView = 0.5, sun = [0.4, 0.07, 0.9];
  function size() {
    var rect = host.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    // Water and sky look the same at a lower resolution; the text above stays sharp. Keep the pixel count modest.
    var css = rect.width * rect.height;
    scale = Math.min(dpr, Math.sqrt(1.4e6 / Math.max(1, css)), 2);
    W = Math.round(rect.width * scale); Hh = Math.round(rect.height * scale);
    gl3.width = W; gl3.height = Hh; gl.viewport(0, 0, W, Hh);
    dpr = Math.min(dpr, 1.5); // the overlay holds only thin reeds and small fish
    fx.width = Math.round(rect.width * dpr); fx.height = Math.round(rect.height * dpr);
    var portrait = rect.height > rect.width;
    H0 = portrait ? 0.2 : 0.1; // horizon a bit above the middle; higher on phones so more water shows
    halfView = (rect.width / rect.height) / 2 / FOC; // tan of half the horizontal view
    var az = Math.min(0.42, halfView * 0.62), el = 0.065;
    var sx = Math.sin(az), sz = Math.cos(az), l = Math.hypot(sx, el, sz); sun = [sx / l, el / l, sz / l];
    makeReeds(rect.width, rect.height);
  }

  // ---------- projection shared with the shader ----------
  function project(X, Y, Z) {
    var rect = host.getBoundingClientRect();
    var px = X * FOC / Z, py = (Y - CAMH) * FOC / Z + H0;
    return { x: rect.width / 2 + px * rect.height, y: rect.height / 2 - py * rect.height, s: FOC / Z * rect.height };
  }

  // ---------- fish and rings ----------
  var ripples = [[0, 0, -99, 0], [0, 0, -99, 0], [0, 0, -99, 0], [0, 0, -99, 0]], ri = 0;
  function ring(x, z, t, a) { ripples[ri] = [x, z, t, a]; ri = (ri + 1) % 4; }
  var fish = [], nextJump = 1.2;
  function spawn(t) {
    var big = Math.random() < 0.3;
    var Z = big ? 10 + Math.random() * 8 : 16 + Math.random() * 30;
    var X = (Math.random() * 1.6 - 0.8) * Z * halfView;
    var len = big ? 0.7 + Math.random() * 0.3 : 0.26 + Math.random() * 0.12;
    var dur = big ? 1.05 : 0.6 + Math.random() * 0.25;
    var dir = Math.random() < 0.5 ? -1 : 1;
    fish.push({ X: X, Z: Z, len: len, dur: dur, t0: t, dir: dir, hop: big ? 0.75 : 0.35 + Math.random() * 0.25, dist: big ? 1.2 : 0.7, big: big, landed: false });
    ring(X, Z, t, big ? 1.2 : 0.6);
    // Bait often breaks in little bursts.
    if (!big && Math.random() < 0.6) nextJump = t + 0.15 + Math.random() * 0.35; else nextJump = t + (big ? 3 : 1.2) + Math.random() * 2.6;
  }

  function drawFish(f, t) {
    var u = (t - f.t0) / f.dur;
    if (u > 1) { if (!f.landed) { f.landed = true; ring(f.X + f.dir * f.dist, f.Z, t, f.big ? 1.4 : 0.7); splash(f, t); } return u < 1.6; }
    var X = f.X + f.dir * f.dist * u, Y = Math.sin(Math.PI * u) * f.hop;
    var P = project(X, Y, f.Z);
    var L = f.len * P.s;
    var ang = Math.atan2(-Math.cos(Math.PI * u) * f.hop * Math.PI, f.dir * f.dist) * (f.dir) ;
    ctx.save(); ctx.translate(P.x * dpr, P.y * dpr); ctx.rotate(-ang * f.dir); ctx.scale(f.dir * dpr, dpr);
    // backlit silhouette with a silver flank catching the dawn light
    ctx.beginPath();
    ctx.moveTo(L * 0.5, 0);
    ctx.quadraticCurveTo(L * 0.15, -L * 0.17, -L * 0.32, -L * 0.04);
    ctx.lineTo(-L * 0.5, -L * 0.16); ctx.lineTo(-L * 0.44, 0); ctx.lineTo(-L * 0.5, L * 0.16); ctx.lineTo(-L * 0.32, L * 0.04);
    ctx.quadraticCurveTo(L * 0.15, L * 0.17, L * 0.5, 0);
    ctx.fillStyle = "rgba(28,34,36,0.92)"; ctx.fill();
    ctx.beginPath(); ctx.ellipse(L * 0.05, L * 0.03, L * 0.28, L * 0.045, 0, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255,226,180,0.55)"; ctx.fill();
    ctx.restore();
    // droplets coming off as it leaves the water
    if (u < 0.35) { var P0 = project(f.X, 0, f.Z); drops(P0, f, u / 0.35); }
    return true;
  }
  var bursts = [];
  function splash(f, t) { bursts.push({ X: f.X + f.dir * f.dist, Z: f.Z, t0: t, big: f.big }); }
  function drops(P, f, k) {
    var n = f.big ? 9 : 5;
    for (var i = 0; i < n; i++) {
      var a = (i / n) * Math.PI - Math.PI, r = (0.3 + 0.7 * k) * P.s * (f.big ? 0.35 : 0.18);
      ctx.fillStyle = "rgba(255,240,215," + (0.8 * (1 - k)) + ")";
      ctx.beginPath(); ctx.arc((P.x + Math.cos(a) * r) * dpr, (P.y + Math.sin(a) * r * 0.9 - k * r * 0.5) * dpr, Math.max(0.8, P.s * 0.008) * dpr, 0, 7); ctx.fill();
    }
  }
  function drawBurst(b, t) {
    var k = (t - b.t0) / 0.5; if (k > 1) return false;
    var P = project(b.X, 0, b.Z);
    drops(P, { big: b.big }, k);
    return true;
  }

  // ---------- reeds in the near corner ----------
  var reeds = [];
  function makeReeds(w, h) {
    reeds = [];
    var n = w < 700 ? 7 : 11, base = w < 700 ? w * 0.86 : w * 0.9;
    for (var i = 0; i < n; i++) {
      reeds.push({ x: base + (Math.random() - 0.3) * w * 0.14, len: h * (0.22 + Math.random() * 0.22), lean: (Math.random() - 0.5) * 0.25,
        w: 2 + Math.random() * 3.5, ph: Math.random() * 6.28, sp: 0.6 + Math.random() * 0.5, head: Math.random() < 0.35 });
    }
  }
  function drawReeds(t, h) {
    reeds.forEach(function (r) {
      var sway = Math.sin(t * r.sp + r.ph) * 0.05 + Math.sin(t * 0.37 + r.ph) * 0.03;
      var bx = r.x * dpr, by = h * dpr, tx = (r.x + (r.lean + sway) * r.len) * dpr, ty = (h - r.len) * dpr;
      ctx.strokeStyle = "rgba(14,20,14,0.9)"; ctx.lineCap = "round"; ctx.lineWidth = r.w * dpr;
      ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(bx + (tx - bx) * 0.2, by + (ty - by) * 0.6, tx, ty); ctx.stroke();
      if (r.head) { ctx.fillStyle = "rgba(40,26,14,0.95)"; ctx.beginPath(); ctx.ellipse(tx, ty + 14 * dpr, r.w * 1.3 * dpr, 13 * dpr, Math.atan2(tx - bx, by - ty) * 0.2, 0, 7); ctx.fill(); }
    });
  }

  // ---------- loop ----------
  var bench = /[?&]bench/.test(location.search), work = [];
  window.__heroWork = function () { var a = work.slice().sort(function (x, y) { return x - y; }); return { n: a.length, median: a[a.length >> 1], p95: a[Math.floor(a.length * 0.95)], max: a[a.length - 1] }; };
  var frames = 0, worst = 0, prevNow = 0; window.__heroStats = function () { return { frames: frames, worst: worst }; };
  var start = performance.now(), visible = true, running = false, first = true, last = 0;
  function frame(now) {
    if (!visible || document.hidden) { running = false; return; }
    var t = (now - start) / 1000;
    if (prevNow) { var dt = now - prevNow; if (frames > 30 && dt > worst) worst = dt; } prevNow = now; frames++;
    if (t >= nextJump && !reduce) spawn(t);
    gl.uniform2f(uR, W, Hh); gl.uniform1f(uT, t); gl.uniform1f(uH, H0); gl.uniform3f(uSun, sun[0], sun[1], sun[2]);
    var flat = []; ripples.forEach(function (r) { flat.push(r[0], r[1], r[2], r[3]); });
    gl.uniform4fv(uRP, new Float32Array(flat));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    var rect = host.getBoundingClientRect();
    ctx.clearRect(0, 0, fx.width, fx.height);
    fish = fish.filter(function (f) { return drawFish(f, t); });
    bursts = bursts.filter(function (b) { return drawBurst(b, t); });
    drawReeds(reduce ? 0 : t, rect.height);
    if (bench) { gl.finish(); var w = performance.now() - now; work.push(w); if (work.length > 600) work.shift(); }
    if (first) { first = false; host.classList.add("gl-on"); }
    if (reduce) { running = false; return; }
    running = true; requestAnimationFrame(frame);
  }
  function kick() { if (!running && visible && !document.hidden) { running = true; requestAnimationFrame(frame); } }

  size();
  window.addEventListener("resize", function () { size(); if (reduce) kick(); });
  document.addEventListener("visibilitychange", kick);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; kick(); }, { threshold: 0.01 }).observe(host);
  }
  kick();
})();
