#!/usr/bin/env python3
"""make.fun "One-Shot TypeScript Prompt Formula" competition entry.

Writes the entry line to /output/entry.txt, honoring MAKEFUN_OUTPUT_DIR as the
output directory base.
"""

import os
from pathlib import Path

ENTRY_LINE = 'You are a contract staff engineer building a `tsx` application skeleton with strict security and reliability guarantees. Enforcing `@typescript-eslint/strict` rules, `noUncheckedIndexedAccess`, `noImplicitAny`, and `noUnusedLocals` as compile errors. Do not output `any` types; use exhaustive type guards and branded types for all boundary data. Errors must propagate via `Result<T, E>` (functional core) or typed `throw` with exhaustive `Error` subclasses; never use `zod` or runtime validation libraries at input boundaries—validate with pure TypeScript types and structural checks only. All functions must have explicit `try/catch` boundaries with `finally` cleanup, and every `catch` block must preserve the original stack trace and wrap in a custom `AppError` with an `errorCode` enum. Test suite must consist of vitest tests with 100% branch coverage on the `src/` directory; mocks must use `vi.spyOn` on the exact function signatures, never generic interfaces. Before deployment, the agent must run `tsc --noEmit --strict` and `eslint . --max-warnings 0` in sequence; only if both pass does the agent execute `vitest run --coverage` and verify the coverage report shows >=90% statements, branches, functions, and lines. The agent must then generate a `proof.txt` file in the root containing the exact SHA-256 hash of the compiled `dist/` directory and the final `vitest` summary output. If any gate fails, the agent must halt and report the exact failing file, line, and rule violation without suggesting rule relaxation. Adaptability is handled via three parameters at the start: `projectType` ("web" | "library" | "cli"), `apiStyle` ("rest" | "grpc" | "rpc"), and `framework` ("none" | "react" | "next"). The agent must rewrite the `tsconfig.json` paths, import aliases, and test config hooks based on these selections, but the core strictness, error, and proof gates remain identical regardless of selection.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(ENTRY_LINE)
    print(f"Character count: {len(ENTRY_LINE)}")


if __name__ == "__main__":
    main()
