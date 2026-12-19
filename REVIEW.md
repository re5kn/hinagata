# Review instructions

Failure in this repo means [ここで起こりうる最悪のバグを書く。例: "a wrong result is shown without an error"]. That's always Important.

- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- When `src/app/cli.py` changes, check that error cases still exit with code 2 and print to stderr.
- Skip lockfiles (`uv.lock`), generated code, and anything CI already checks (ruff lint and format).
- Style and naming are a Nit. Report five of those at most.
