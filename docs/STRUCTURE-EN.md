# GitHub structure in plain language

> **Before the GitHub Mistake** · Tina GitHub Compass

## Repository

The home of one project: code, documentation, examples, tests, and the
history of changes live inside it.

Example from this experience:

```text
tourajtorabtarki/Tina-morphatlas-
```

## Owner

The account or organization the repository belongs to. Check the owner before
creating, so the project is not created in the wrong account.

## Visibility — private or public

- **Private:** only the owner and authorized people can see it.
- **Public:** everyone can see the repository.

Suggested start: Private. Go public later, after checking secrets and the
license. Exception: a deliberate gift or educational project can start Public
on purpose — like this guide.

## Branch

A parallel version of the project for building a feature or a fix, without
breaking the main version.

- `main` is usually the primary branch.
- A new branch is created for an experiment or a new feature.
- After testing, the changes return to main.

## Commit — a recorded change

A snapshot of one specific change, with an explanatory message.

A good commit says what changed and why. Many meaningless commits do not
create quality.

## README — the signboard

The first page a visitor sees. It should clearly say:

- What is the app?
- What problem does it solve?
- How does it run?
- How is it tested?
- What are its honest limitations?
- What is its publication status and license?

## Issue

A place to report a bug, suggest a feature, or ask about the project.

A good issue includes reproduction steps, the expected result, the actual
result, and a screenshot or error.

## Pull Request — a merge request

A formal proposal to bring a branch's changes into the main branch.

Before merging, code should be read, tests run, and changes reviewed. A pull
request means: "Please review this change and accept it if it is right."

## Actions — automation and tests

GitHub Actions can automatically run tests, builds, and quality checks on
every commit.

In the MorphAtlas experience, the Actions file was in the local package but
Muse's connection did not have permission to publish it; so it was honestly
reported as not published.

## Star

A sign of interest and bookmarking by users. A star does not prove quality,
but it shows people saw the project and liked it.

## Fork — your own copy for contributing

A copy of the repository in someone else's account, so they can make changes
and then send a pull request.

A fork means: "I make my own version, and if I want, I propose my change."

## License — permission to use

It defines what others may do with the code: use, change, publish, or sell.

Without a clear license, public code does not mean free permission to use it.
Choose the license deliberately before going Public. This guide uses MIT,
because it is a gift.

## Release — a published version

A specific, downloadable point of the project, like v0.3.0. A good release
explains the changes, limitations, and ready files.

## .gitignore — files that must not enter the repository

It tells Git which files to ignore: `node_modules`, build output, temporary
files, and local settings.

Secrets and keys must never enter a repository — not even a Private one.

## The healthy order of project growth

1. Create a Private repository.
2. Write a complete README.
3. Publish real code and tests.
4. Record meaningful commits.
5. Write clear, reproducible issues.
6. Use branches and pull requests for important changes.
7. Enable Actions for automatic tests.
8. Before going Public, check secrets and the license.
9. Publish a specific release.
10. Treat stars and forks as the result of real value, not a fake goal.
