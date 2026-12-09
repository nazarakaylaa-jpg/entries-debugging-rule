# The One-Sentence Debugging Rule

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/r/n57c1zpm)

Entry for the make.fun competition **"The One-Sentence Debugging Rule"**
(`u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`).

## The rule

> When the bug only appears in production, diff the running config against the repo first: nine times out of ten the code is fine and the environment lied.

153 characters, one sentence. It targets environment drift — the bug that
only shows up in production — and hands over a concrete move you can use
the same day: diff the running config against the repo before touching
the code.

## How it works

`main.py` writes the rule to `/output/entry.txt` and validates it first:
UTF-8 text, 1–200 characters, not whitespace-only, exactly one sentence.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
