from pathlib import Path
import sys


PACKAGE_DIR = Path("lambda-package")
REQUIRED_APP_FILES = [
    "lambda_handler.py",
    "server.py",
    "context.py",
]
PydanticCoreGlob = "pydantic_core/_pydantic_core*.so"


def main() -> int:
    errors: list[str] = []

    if not PACKAGE_DIR.exists():
        errors.append("lambda-package directory not found. Run deploy.py first.")
    else:
        for file_name in REQUIRED_APP_FILES:
            if not (PACKAGE_DIR / file_name).exists():
                errors.append(f"Missing app file: {file_name}")

        pydantic_core_bins = list(PACKAGE_DIR.glob(PydanticCoreGlob))
        if not pydantic_core_bins:
            errors.append(
                "Missing compiled pydantic-core binary "
                f"({PydanticCoreGlob})."
            )

    if errors:
        print("Package verification failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Package verification passed.")
    print(f"- Found required app files in {PACKAGE_DIR}")
    print(f"- Found compiled pydantic-core binary: {PydanticCoreGlob}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
