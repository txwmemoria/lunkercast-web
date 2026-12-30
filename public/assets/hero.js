// The opening: a lure under water and a big fish that follows it. Move the lure, stop it, and the fish takes it.
// Drawn live in WebGL. Fish and lure are the game's own models. Pauses off screen; one still frame for reduced motion.
(function () {
  "use strict";
  var hero = document.querySelector(".hero"), canvas = document.querySelector(".hero canvas");
  if (!hero || !canvas) return;
  var still = window.matchMedia("(prefers-reduced-motion: reduce)");
  var gl = canvas.getContext("webgl", { alpha: false, antialias: true, powerPreference: "low-power" });
  if (!gl) return; // the picture underneath stays

  var WATER = [
    "precision highp float;",
    "uniform vec2 R; uniform float T, S;",
    "float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}",
    "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
    "float fb(vec2 p){return n(p)*.55+n(p*2.1+7.)*.3+n(p*4.3+3.)*.15;}",
    "void main(){",
    " vec2 q=gl_FragCoord.xy/R.y; float a=R.x/R.y, y=q.y, d=1.-y;",
    // colour by depth, lit from the upper right
    " vec3 c=mix(vec3(.012,.115,.135),vec3(.03,.30,.32),smoothstep(0.,.55,y));",
    " c=mix(c,vec3(.17,.58,.56),smoothstep(.45,1.,y));",
    " vec2 sun=vec2(a*.70,1.22); float r=distance(q,sun);",
    " c+=vec3(.30,.42,.32)*exp(-r*2.6)*.9;",
    // the surface from below
    " float k=.055+d; float px=(q.x-a*.62)/k*.30, pz=.42/k;",
    " float w=fb(vec2(px*1.5+T*.10,pz*2.1-T*.22)); float w2=fb(vec2(px*2.7-T*.13,pz*3.7+T*.16)+9.);",
    " float net=1.-abs(w-w2)*3.4; net=pow(max(net,0.),5.);",
    " float top=smoothstep(.30,.0,d);",
    " c+=vec3(.62,.86,.78)*net*top*.62; c+=vec3(.55,.80,.72)*smoothstep(.10,.0,d)*.25;",
    // shafts of light
    " vec2 v=q-sun; float g=atan(v.x,-v.y);",
    " float s=n(vec2(g*9.+T*.05,T*.09))*n(vec2(g*21.-T*.07,4.+T*.06)); s=smoothstep(.16,.62,s);",
    " c+=vec3(.42,.66,.55)*s*exp(-r*1.35)*.62;",
    // the bed
    " float bed=.075+.05*fb(vec2(q.x*2.2,1.))+.02*n(vec2(q.x*9.,3.)); float b=smoothstep(bed+.03,bed-.03,y);",
    " float cn=pow(1.-abs(n(q*vec2(8.,20.)+T*.25)-n(q*vec2(9.,22.)-T*.2+5.)),9.);",
    " c=mix(c,vec3(.045,.17,.165)+vec3(.10,.20,.16)*cn*.16,b*.85);",
    " c*=1.-.62*smoothstep(.17,.0,d);", // the far surface goes dark, and the menu stays readable
    // drifting specks
    " for(int i=0;i<3;i++){float f=float(i);vec2 g2=q*(9.+f*7.)+vec2(T*(.10+.05*f),T*.05+f*3.1);vec2 id=floor(g2);vec2 o=vec2(h(id),h(id+7.3))*.7+.15;",
    "  float m=smoothstep(.034,.0,distance(fract(g2),o));c+=vec3(.55,.75,.66)*m*(.05+.20*h(id+2.))*step(.45,h(id+5.))*smoothstep(.05,.4,y);}",
    " c+=(h(gl_FragCoord.xy+fract(T))-.5)*.012;",
    " gl_FragColor=vec4(c,1.);}"
  ].join("\n");
  var FULL = "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";

  // A picture on a strip of slices, so a body can bend. x runs tail (0) to nose (1).
  var BODY = [
    "attribute vec2 p; uniform vec2 R,C,Z; uniform float T,B,A,F,W; varying vec2 u; varying float l; varying vec2 q;",
    "void main(){ float x=p.x, t=1.-x;",
    " float amp=B*(.05+.95*t*t); float ph=x*5.2+W; float z=sin(ph)*amp; float dz=cos(ph)*amp*5.2;",
    " float X=(x-.5)*(1.-.30*B*t) + dz*.028*t; float Y=(p.y-.5)*(1.+z*.22) + sin(ph+.6)*B*.018*t;",
    " vec2 o=vec2(X*F*Z.x,Y*Z.y); float c=cos(A),s=sin(A); o=vec2(o.x*c-o.y*s,o.x*s+o.y*c);",
    " q=(C+o); u=vec2(p.x,1.-p.y); l=dz; gl_Position=vec4(q/R*2.-1.,0.,1.); }"
  ].join("\n");
  var SKIN = [
    "precision highp float; uniform sampler2D I; uniform vec2 R; uniform float T,D,O,M; varying vec2 u; varying float l; varying vec2 q;",
    "float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}",
    "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
    "void main(){ vec2 uu=vec2(M>.5?1.-u.x:u.x,u.y); vec4 t=texture2D(I,uu); if(t.a<.01)discard; vec3 c=t.rgb/max(t.a,.001);",
    " float y=q.y/R.y; vec3 w=mix(vec3(.02,.17,.19),vec3(.07,.42,.42),smoothstep(.1,.9,y));",
    " float up=smoothstep(.75,.15,u.y); c*=mix(vec3(.30,.50,.50),vec3(.98,1.08,1.0),up*.75+.12); c*=clamp(1.-l*.16,.72,1.2);",
    " vec2 k=q/R.y; float ca=pow(1.-abs(n(k*7.+T*.35)-n(k*8.-T*.3+4.)),7.); c+=vec3(.35,.5,.42)*ca*up*.38;",
    " c=mix(c,w,D); gl_FragColor=vec4(c,1.)*t.a*O; }"
  ].join("\n");
  var LINEV = "attribute vec2 p;uniform vec2 R;void main(){gl_Position=vec4(p/R*2.-1.,0.,1.);}";
  var LINEF = "precision mediump float;uniform vec4 K;void main(){gl_FragColor=K;}";
  var DOTV = "attribute vec3 p;uniform vec2 R;varying float a;void main(){gl_Position=vec4(p.xy/R*2.-1.,0.,1.);gl_PointSize=p.z;a=1.;}";
  var DOTF = "precision mediump float;varying float a;void main(){vec2 c=gl_PointCoord-.5;float r=length(c)*2.;float e=smoothstep(1.,.86,r)*(.16+.84*smoothstep(.55,.95,r));e+=smoothstep(.35,.0,length(c-vec2(-.14,-.16))*2.)*.8;gl_FragColor=vec4(vec3(.80,.96,.90)*e*.7,e*.55);}";

  function program(vs, fs) {
    var p = gl.createProgram();
    [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(function (x) {
      var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
      gl.attachShader(p, s);
    });
    gl.bindAttribLocation(p, 0, "p"); gl.linkProgram(p);
    var u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (var i = 0; i < n; i++) { var name = gl.getActiveUniform(p, i).name; u[name] = gl.getUniformLocation(p, name); }
    return { p: p, u: u };
  }
  var water, body, line, dots;
  try { water = program(FULL, WATER); body = program(BODY, SKIN); line = program(LINEV, LINEF); dots = program(DOTV, DOTF); }
  catch (e) { return; }

  function buffer(data) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(data), gl.STATIC_DRAW); return b; }
  var quad = buffer([-1, -1, 3, -1, -1, 3]), strip = [], N = 56;
  for (var i = 0; i <= N; i++) strip.push(i / N, 0, i / N, 1);
  var mesh = buffer(strip), loose = gl.createBuffer();

  function texture(src, done) {
    var im = new Image();
    im.onload = function () {
      var t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
      [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]
        .forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });
      done({ t: t, ratio: im.naturalHeight / im.naturalWidth });
    };
    im.src = src;
  }

  var W = 0, H = 0, scale = 1, rect = null, narrow = false, under = 0;
  function size() {
    rect = hero.getBoundingClientRect();
    scale = Math.min(window.devicePixelRatio || 1, 1.75);
    W = Math.round(rect.width * scale); H = Math.round(rect.height * scale);
    narrow = rect.width < 760;
    var acts = hero.querySelector(".acts"); under = acts ? acts.getBoundingClientRect().bottom - rect.top : 0;
    if (canvas.width !== W || canvas.height !== H) { canvas.width = W; canvas.height = H; }
  }

  // All positions in device pixels from the lower left.
  var fishArt, lureArt, time = 0, last = 0, bubbles = [];
  var lure = { x: 0, y: 0, vx: 0, vy: 0, a: 0, kick: 0 }, fish = { x: 0, y: 0, vx: 0, vy: 0, a: 0, f: 1, w: 0, b: .5, d: .3 };
  var hand = null, handAt = -99, stage = "follow", since = 0, quiet = 0, moved = 0;
  function long() { return narrow ? Math.min(W * 1.12, H * .62) : Math.min(W * .47, H * .98); }
  // On phones the fish keeps below the words, however many lines they take.
  function rest() { return narrow ? { x: W * .80, y: Math.max(H * .22, Math.min(H * .43, H - under * scale - long() * .15)) } : { x: W * .765, y: H * .47 }; }
  function place() {
    var r = rest(), L = long();
    lure.x = r.x; lure.y = r.y; fish.x = r.x - L * .62; fish.y = r.y - L * .10; fish.a = .10;
  }

  var note = hero.querySelector(".hero-note"), noteTimer;
  function say(kind) {
    if (!note) return;
    note.textContent = note.dataset[kind]; note.dataset.now = kind;
  }

  function step(dt) {
    var L = long(), r = rest(), k = L / 700;
    since += dt; fish.w += dt * (3.2 + fish.b * 7);
    var gx, gy, byHand = hand && time - handAt < 4;
    if (byHand) { gx = hand.x; gy = Math.min(H * .93, Math.max(H * .12, hand.y)); }
    else { // on its own: two twitches and a pause, wandering a little
      var c = time % 3.4, tw = (c < .25 || (c > .55 && c < .8)) ? 1 : 0;
      gx = r.x + Math.sin(time * .31) * L * .05 + tw * L * .035; gy = r.y + Math.sin(time * .47) * H * .035 + tw * H * .02;
      if (tw && lure.kick < .2) lure.kick = 1;
    }
    if (stage === "hooked") { // the fish has it and runs
      var t = since, dive = Math.min(1, t / .5);
      fish.vx += (Math.cos(t * 2.2) * 620 * k * fish.f - fish.vx) * Math.min(1, dt * 3);
      fish.vy += ((-260 + 420 * Math.sin(t * 3.1)) * k * dive - fish.vy) * Math.min(1, dt * 3);
      fish.b += (1.25 - fish.b) * Math.min(1, dt * 6);
      if (t > 2.6) { stage = "leave"; since = 0; say("off"); lure.x = r.x; lure.y = H * 1.06; lure.vx = lure.vy = 0; hand = null; }
    } else {
      var px = lure.x, py = lure.y, ease = Math.min(1, dt * (byHand ? 9 : 3.2));
      if (stage === "leave") ease = Math.min(1, dt * 1.1);
      lure.x += (gx - lure.x) * ease; lure.y += (gy - lure.y) * ease;
      lure.vx = (lure.x - px) / Math.max(dt, .001); lure.vy = (lure.y - py) / Math.max(dt, .001);
      var sp = Math.hypot(lure.vx, lure.vy) / L;
      if (byHand && sp > .5) { moved += dt; lure.kick = Math.min(1, lure.kick + dt * 6); }
      quiet = sp < .12 ? quiet + dt : 0;
      lure.kick *= Math.exp(-dt * 4);

      var dx = lure.x - fish.x, face = dx > 0 ? 1 : -1;
      if (Math.abs(dx) < L * .30) face = fish.f > 0 ? 1 : -1;
      var nx = fish.x + fish.f * L * .5 * Math.cos(fish.a), ny = fish.y + Math.sin(fish.a) * fish.f * L * .5;
      var gap = stage === "strike" ? 0 : stage === "leave" ? L * .75 : L * (byHand ? .17 : .145);
      var tx = lure.x - face * (L * .5 + gap), ty = lure.y - L * (stage === "strike" ? .0 : .075);
      if (stage === "leave") { ty = Math.min(ty, H * .30); if (since > 3.2) { stage = "follow"; since = 0; moved = 0; say("hint"); } }
      var speed = stage === "strike" ? 9 : 1.5, limit = (stage === "strike" ? 3.4 : stage === "leave" ? .5 : .85) * L;
      var wx = (tx - fish.x) * speed, wy = (ty - fish.y) * speed, m = Math.hypot(wx, wy); if (m > limit) { wx *= limit / m; wy *= limit / m; }
      var g = Math.min(1, dt * (stage === "strike" ? 12 : 2.2)); fish.vx += (wx - fish.vx) * g; fish.vy += (wy - fish.vy) * g;
      fish.f += (face - fish.f) * Math.min(1, dt * 3.4); if (Math.abs(fish.f) < .06) fish.f = face * .06;
      var go = Math.hypot(fish.vx, fish.vy) / L; fish.b += ((stage === "strike" ? 1.3 : .34 + go * 1.1) - fish.b) * Math.min(1, dt * 4);
      var reach = Math.hypot(lure.x - nx, lure.y - ny) / L;
      if (stage === "follow" && since > 2 && reach < .34 && ((byHand && moved > .35 && quiet > .42) || (!hand && since > 11 && time % 3.4 > 1.4))) { stage = "strike"; since = 0; }
      if (stage === "strike" && (reach < .06 || since > .9)) {
        stage = "hooked"; since = 0; moved = 0; say("bite");
        for (var i = 0; i < 26; i++) bubbles.push({ x: lure.x + (Math.random() - .5) * L * .12, y: lure.y + (Math.random() - .5) * L * .08, r: (2 + Math.random() * 9) * scale, v: (90 + Math.random() * 170) * scale, s: Math.random() * 6 });
      }
    }
    fish.x += fish.vx * dt; fish.y += fish.vy * dt;
    fish.y = Math.max(H * .15, Math.min(narrow ? rest().y + H * .06 : H * .60, fish.y));
    var want = Math.max(-.5, Math.min(.5, Math.atan2(fish.vy, Math.abs(fish.vx) + L * .30))) * (fish.f > 0 ? 1 : -1) + (stage === "follow" ? .09 * (fish.f > 0 ? 1 : -1) : 0);
    fish.a += (want - fish.a) * Math.min(1, dt * 4);
    if (stage === "hooked") {
      fish.x = Math.max(L * .2, Math.min(W * .90 - L * .5, fish.x));
      lure.x = fish.x + fish.f * L * .525 * Math.cos(fish.a); lure.y = fish.y + fish.f * L * .525 * Math.sin(fish.a) + L * .028;
    }
    var target = stage === "leave" ? .62 : stage === "strike" || stage === "hooked" ? .10 : .22;
    fish.d += (target - fish.d) * Math.min(1, dt * 1.8);
    bubbles = bubbles.filter(function (b) { b.y += b.v * dt; b.x += Math.sin(time * 5 + b.s) * 18 * scale * dt; return b.y < H * .985; });
  }

  function piece(art, x, y, w, face, angle, bend, wave, fog, mirror, alpha) {
    var u = body.u; gl.useProgram(body.p); gl.bindBuffer(gl.ARRAY_BUFFER, mesh); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.bindTexture(gl.TEXTURE_2D, art.t);
    gl.uniform2f(u.R, W, H); gl.uniform2f(u.C, x, y); gl.uniform2f(u.Z, w, w * art.ratio);
    gl.uniform1f(u.T, time); gl.uniform1f(u.B, bend); gl.uniform1f(u.A, angle); gl.uniform1f(u.F, face); gl.uniform1f(u.W, wave);
    gl.uniform1f(u.D, fog); gl.uniform1f(u.O, alpha); gl.uniform1f(u.M, mirror);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, (N + 1) * 2);
  }
  function string(x0, y0, x1, y1, sag, width) {
    var v = [], n = 24;
    for (var i = 0; i <= n; i++) {
      var t = i / n, x = x0 + (x1 - x0) * t, y = y0 + (y1 - y0) * t, o = Math.sin(t * Math.PI) * sag;
      v.push(x + o - width / 2, y, x + o + width / 2, y);
    }
    gl.useProgram(line.p); gl.bindBuffer(gl.ARRAY_BUFFER, loose); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.DYNAMIC_DRAW);
    gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.uniform2f(line.u.R, W, H); gl.uniform4f(line.u.K, .62, .74, .70, .62);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, v.length / 2);
  }
  function draw() {
    gl.viewport(0, 0, W, H); gl.disable(gl.BLEND); gl.enableVertexAttribArray(0);
    gl.useProgram(water.p); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.uniform2f(water.u.R, W, H); gl.uniform1f(water.u.T, time); gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    var L = long(), w = L * (narrow ? .17 : .155), on = stage === "hooked";
    if (fishArt) piece(fishArt, fish.x, fish.y, L, fish.f, fish.a, fish.b, fish.w, fish.d, 0, 1);
    var lf = on ? (fish.f > 0 ? 1 : -1) : fish.f, side = lf > 0 ? 1 : -1; // it swims away from the fish
    var la = on ? fish.a - .45 * lf : side * (.12 + lure.kick * .35 + Math.sin(time * 2) * .04);
    var ex = lure.x + Math.cos(la) * w * .47 * lf, ey = lure.y + Math.sin(la) * w * .47 * lf;
    string(ex, ey, ex + side * (narrow ? W * .06 : W * .10), H * 1.01, on ? 0 : side * L * .02, Math.max(1.2, 1.1 * scale));
    if (lureArt) piece(lureArt, lure.x, lure.y, w, lf, la, .15 * lure.kick, time * 16, .04, 1, 1);
    if (bubbles.length) {
      var v = []; bubbles.forEach(function (b) { v.push(b.x, b.y, b.r * 2); });
      gl.useProgram(dots.p); gl.bindBuffer(gl.ARRAY_BUFFER, loose); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.DYNAMIC_DRAW);
      gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0); gl.uniform2f(dots.u.R, W, H); gl.drawArrays(gl.POINTS, 0, bubbles.length);
    }
  }

  var visible = true, running = 0;
  function frame(now) {
    running = 0;
    var dt = Math.min(.05, (now - last) / 1000 || .016); last = now; time += dt;
    step(dt); draw(); loop();
  }
  function loop() { if (!running && visible && !document.hidden && !still.matches) running = requestAnimationFrame(frame); }
  function wake() { last = performance.now(); if (still.matches) { place(); fish.b = .5; draw(); } else loop(); }

  size(); place(); time = 4; fish.d = .22;
  var left = 2;
  function ready() { if (--left) return; draw(); hero.classList.add("live"); wake(); }
  texture(canvas.dataset.fish, function (a) { fishArt = a; ready(); });
  texture(canvas.dataset.lure, function (a) { lureArt = a; ready(); });

  hero.addEventListener("pointermove", function (e) {
    if (still.matches || stage === "hooked" || stage === "leave") return;
    var b = hero.getBoundingClientRect(); hand = { x: (e.clientX - b.left) * scale, y: (b.bottom - e.clientY) * scale }; handAt = time;
  });
  window.addEventListener("resize", function () { var w = W, h = H; size(); if (w !== W || Math.abs(h - H) > 200 * scale) place(); draw(); });
  document.addEventListener("visibilitychange", function () { if (!document.hidden) wake(); });
  if (still.addEventListener) still.addEventListener("change", wake);
  new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) wake(); }).observe(hero);
})();
