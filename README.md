# Quanti tools

The landing page for the ten tools. One file: `index.html`. No build step, no
dependencies, no JavaScript.

## Run it

```sh
python3 -m http.server 8000
```

Then open http://127.0.0.1:8000

## Publish it

The page is served by GitHub Pages from this repo:

https://quantico-code.github.io/quanti-tools/

To publish a change, edit `index.html`, commit, and push to `main`. Pages
rebuilds in about a minute.
