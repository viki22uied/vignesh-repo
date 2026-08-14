# Explain It Like You Built It — How My Site Goes From a Folder to a Live URL

The piece I picked: how GitHub Pages actually turns the files sitting in my `vignesh-portfolio`
repo into a real website anyone can visit at `viki22uied.github.io/vignesh-repo/`, and how the
nav bar links (Work, About, Contact) actually connect to each other.

## The part I didn't fully get at first

I knew "push to GitHub, turn on Pages, get a URL" but I didn't actually understand *why* that
works, or what GitHub is doing with my files after I push them.

## Plain-words explanation

My repo is just a folder of files sitting on GitHub's servers — `index.html`, `about.html`,
`work.html`, `contact.html`, `style.css`, and an `assets` folder with my images. On its own,
GitHub is a place to store and version files, not a web host. What makes it *also* a web host is
a separate feature called GitHub Pages, which I turned on in the repo's settings and pointed at
the `main` branch.

Once that's on, GitHub runs a process that watches for every push to `main`. When it sees new
commits, it takes a snapshot of the repo's files exactly as they are and serves them as a static
website — meaning it doesn't run any code, doesn't have a database, doesn't do anything dynamic.
It just hands out the raw HTML/CSS/image files to whoever asks for them, the same way any file
server would. That's why my site works with zero backend: there isn't one. Every "page" the
visitor sees is just a `.html` file being read off GitHub's servers and sent to their browser.

The URL structure follows directly from that: `viki22uied.github.io` is my GitHub username
turned into a Pages domain, and `/vignesh-repo/` after it is literally the repo name, because
Pages serves the whole repo as if it were the root of a website living in that subfolder.
`index.html` is special — every static host treats it as the default file to serve when someone
visits a folder URL without naming a specific file, which is why `viki22uied.github.io/vignesh-repo/`
by itself loads my home page.

The nav links work the same simple way: `<a href="work.html">Work</a>` in the HTML isn't magic —
it's just a relative link telling the browser "go fetch the file called `work.html` that sits in
this same folder." Because all four of my pages live in that same repo folder, and each page's
nav bar contains the exact same set of relative links to the other three pages, clicking "Work"
from any page always resolves to the same real file next to the one you were just on. There's no
routing logic, no JavaScript deciding what to show — the browser is just making a plain HTTP
request for a specific file, exactly like typing a URL directly.

## What actually made it click

The moment it clicked was realizing GitHub Pages isn't "building" anything or interpreting my
code — it's dumb on purpose. It just serves whatever files are literally sitting in the repo,
which is also exactly why editing `work.html` and pushing a commit is the entire deploy process:
there's no separate build step, because a static site doesn't need one. What I write in the file
is exactly what a visitor gets.
