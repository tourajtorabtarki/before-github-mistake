# The true story: creating Tina-morphatlas-

> **Before the GitHub Mistake** · Tina GitHub Compass

## How it started

Touraj wanted to put the Tina MorphAtlas app on GitHub — an app where anyone
describes the design in their mind, in Persian or English, and it builds a
mosaic 3D sculpture.

Muse had built and tested the app, but there was one real obstacle: Muse's
GitHub connection cannot create a new repository. So Touraj had to create the
empty repository himself on his iPhone, and Muse would publish the files
afterwards.

We agreed to go step by step, with screenshots — not a pile of instructions
all at once.

## Mistake one: the hidden space and the extra hyphen

Touraj typed the name:

```text
Tina-morphatlas
```

But GitHub's green preview showed the repository would be created as:

```text
Tina-morphatlas-
```

The cause was a hidden trailing space. GitHub converts the space to a hyphen.

Touraj said the blue line was probably part of the app itself. He was right:
the vertical blue line was the text cursor, not a hyphen. But GitHub's green
preview text showed the final truth of the name.

Lessons:

1. Before pressing Next or Create, read the name preview text.
2. Delete any trailing space in the name.
3. Upper/lowercase usually does not block you on GitHub, but decide the exact
   name from the start.
4. If the trailing hyphen stays, it is not a disaster; just use the exact
   name everywhere.

The final repository name became:

```text
Tina-morphatlas-
```

## Mistake two: why public? Not now!

On the configuration screen, the Private switch was on. Muse first suggested
turning it off for public release. Touraj asked:

> Why public? Not now.

Touraj was right. The app was still new and there was no reason to make it
public that moment. The repository stayed Private, to go public later by the
director's decision.

But this guide is different: it is a gift, so its repository
(`before-github-mistake`) was deliberately made Public so everyone can enjoy
and learn from it. Same switch, opposite answer — because the purpose is
different. That is the real lesson: choose visibility by purpose, not habit.

Lessons:

- Private means only the owner and authorized people can see it.
- Public means everyone can see the code.
- Going public can be done later; there is no rush.
- Before going Public, check secrets, keys, private data, and the license.

## The key question: what does README do?

Touraj asked:

> What does README do?

README is the app's signboard: the repository's first page, saying what the
app is, how it runs, what it can do, and what its tests are.

On the create screen, the Add README switch was on. We turned it off, because
the app's complete README was already in the package and GitHub's empty one
was not needed.

Lessons:

- If you have a complete README, do not create an empty starter one.
- If you have no README at all, creating one from the start is good.
- A good README is worth more than a hundred fake commits.

## Mistake three: "It's empty 😭😂"

After creating the repository and publishing the app, Touraj sent a screenshot
and said:

> It's empty 😭😂

In the screenshot, the repository name and Private were visible at the top,
but no files. At the bottom were two important signs:

- the `main` branch
- the text `Commits: 2`

So the repository was not empty; the files were further down the page and he
needed to scroll.

Lessons:

1. On GitHub mobile, files may be below the fold.
2. A branch and commits mean history and files exist.
3. If you see nothing, refresh and scroll first; conclude "empty" second.

## The key question: what do more commits mean?

Touraj asked what happens with more commits and what people say. Then he
concluded, laughing:

> Oh, so the more there are, the lower the app's class — people say it was
> broken and they kept repairing it 😂😂😂

That is half the truth.

A commit is one recorded change in the app's history. The commit count alone
is not a sign of quality.

Bad commits:

```text
fix
fix again
really fix
final fix
final final fix 2
```

Good commits:

```text
Add imagination prompt engine with Persian examples
Add integrity tests for immutable dataset
Publish MorphAtlas v0.3.0 documentation
```

People and specialists look at the quality of changes, tests, README, a usable
release, and real growth — not just the commit number.

The Tina principle:

> We do not inflate commits; each time we build one real improvement, test
> it, and record it.

## The end of the experience

- The private repository was created.
- The complete app was published.
- The README was read back from GitHub and verified.
- The GitHub Actions file was not published, due to a connection limit, and
  that was reported honestly.
- Touraj learned the repository was not empty; the files were down the page.
- The experience became this guide, so others can prevent the mistakes from
  the start and enjoy it.

## Last line for beginners

GitHub is not scary; every button just has a meaning. Go slowly, take
screenshots, read the preview, start private, write a good README, and record
real commits.

## Scene five: We are honest — what if they aren't? 😂

After the guide went public, Touraj asked whether people steal apps from GitHub: "Me with honesty, them without honesty."

The honest answer: in a Public repository everyone can see and fork the code. This guide is an MIT gift, so forking and improving it while keeping the name and license notice is contribution, not theft. Secrets and unpublished inventions stay private; commit history witnesses the first publication.

Full lesson, license choices, before-Public checklist, and quiz: [`HONESTY-EN.md`](HONESTY-EN.md)
