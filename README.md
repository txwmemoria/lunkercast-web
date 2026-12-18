# lunkercast.com

Website for Lunkercast (一竿巨物), a lure fishing game for iPhone. Static HTML in `public/`, served by a Cloudflare Worker (`src/worker.js`, `wrangler.jsonc`).

- `/` English, `/zh/` Simplified Chinese: home, how to play, support
- `/privacy/`, `/zh/privacy/`: privacy policy
- `/c/`: friend challenge landing page. Links look like `https://lunkercast.com/c/LKC-XXXX-XXXX-XXXX`; the Worker
  serves the challenge page for them and the page reads the code from the address.

Deploy: pushing to `main` deploys automatically (Cloudflare Workers Builds). By hand: `npx wrangler deploy`.

Pages carry `noindex` until the game is on the App Store.
