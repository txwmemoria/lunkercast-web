// lunkercast.com: serves the static site in public/, plus two small rules.
// 1. http and www.lunkercast.com go to https://lunkercast.com.
// 2. Challenge links /c/<code> show the challenge page with a normal 200, so chat apps can preview them.
//    The page reads the code from the address in the browser; nothing is stored or logged here.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.protocol === "http:" || url.hostname === "www.lunkercast.com") {
      url.protocol = "https:";
      url.hostname = "lunkercast.com";
      return Response.redirect(url.toString(), 301);
    }
    if (/^\/c\/[^/]+\/?$/i.test(url.pathname)) {
      const page = await env.ASSETS.fetch(new Request(new URL("/c/", url), request));
      return new Response(page.body, { status: 200, headers: page.headers });
    }
    return env.ASSETS.fetch(request);
  },
};
