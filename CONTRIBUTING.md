# Contributing to oreille

Welcome, and thank you for looking at oreille. If this is your first contribution to any project, you are in the right place. Small changes are welcome here. A clearer sentence in the docs, one new test, or a short example can all help the next person.

If you are not sure where to start, open an issue and ask. No question is too small, and a short question is fine.

## Before you start

1. Look through the [open issues](../../issues). Issues marked `good first issue` are a gentle place to begin. Issues marked `help wanted` are open to anyone who wants to pick them up.
2. Leave a comment on the issue you want to work on, so two people do not do the same work by accident.
3. For a larger change, open an issue first and describe your idea before you write code. That saves you time if the idea needs a different shape.

## Set up your copy

You need Python 3.10 or newer and [ffmpeg](https://ffmpeg.org/download.html). Fork the repository, clone your fork, and open a terminal inside the project folder. A virtual environment is a good idea, so the project packages stay apart from the rest of your system.

Then install the project together with the test tools:

```bash
pip install ".[test]"
```

## Run the tests

```bash
pytest
```

The tests live in `tests/test_offline.py`. They use small generated audio, so they need no API key. Please run them before you open a pull request, and say in the pull request if a test failed on your machine. A failing test with a clear note is still useful information.

Continuous integration runs the same tests on Ubuntu and Windows with Python 3.10 and Python 3.12. If your change touches paths, files, or audio handling, those runs matter, so please read any failure there with care.

## Make a small pull request

1. Create a branch with a short name that says what the change does.
2. Keep the change focused on one thing. Small pull requests are easier to review and easier to merge.
3. Add or update a test when you change behaviour. A change to the docs alone needs no test.
4. Run `pytest` before you push.
5. Open the pull request and explain what changed and why. Link the issue it closes, if there is one. Mention your operating system and Python version when they could matter.
6. Review comments are normal. They are about the change, not about you. Ask if a comment is unclear.

## What helps most

The [README](README.md) already names a few areas where help is welcome: benchmarks on modest machines such as a Raspberry Pi, an old laptop, or ARM hardware; new voice measures with a clear explanation of what they capture; and support for more MCP clients in the docs.

oreille aims to run on modest hardware with the CPU alone. Please keep that goal in mind. If your idea needs a heavy new dependency, open an issue first so we can talk about the cost before you spend time on it.

## Report a problem

Open an issue and include what you tried, the command or tool you used, your operating system, your Python version, and the full error message. Please remove private file paths, tokens, and personal details before you post. Never share an API key or private audio in an issue.

## Be kind

Be patient with each other. People here have different levels of experience, different first languages, and different amounts of free time. Clear and kind words help everyone do better work.

Thank you for helping oreille grow.
