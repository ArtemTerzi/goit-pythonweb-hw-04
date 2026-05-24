import asyncio
import logging
import argparse
from pathlib import Path

import aiofiles
import aiofiles.os

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Asynchronous sorting of files by extension. / Асинхронне сортування файлів за розширенням."
    )
    parser.add_argument(
        "-s",
        "--source",
        required=True,
        help="Source folder with files to sort. / Вихідна папка з файлами для сортування.",
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Destination folder where subfolders with the extension will be created. / Цільова папка, де будуть створені підпапки за розширенням.",
    )
    return parser.parse_args()


async def copy_file(file_path: Path, output_dir: Path) -> None:
    ext = file_path.suffix.lstrip(".").lower() or "no_extension"
    dest_dir = output_dir / ext

    try:
        await aiofiles.os.makedirs(dest_dir, exist_ok=True)

        dest_file = dest_dir / file_path.name

        counter = 1
        while dest_file.exists():
            dest_file = dest_dir / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

        async with aiofiles.open(file_path, "rb") as src:
            content = await src.read()
        async with aiofiles.open(dest_file, "wb") as dst:
            await dst.write(content)

        logger.info("Copied: %s  →  %s", file_path.name, dest_dir)

    except Exception as exc:
        logger.error("Copy error '%s': %s", file_path, exc)


async def read_folder(source_dir: Path, output_dir: Path) -> None:
    if not source_dir.is_dir():
        logger.error(
            "The output folder does not exist or is not a directory: %s", source_dir
        )
        return

    files = [path for path in source_dir.rglob("*") if path.is_file()]

    if not files:
        logger.warning("No files found in folder '%s'.", source_dir)
        return

    logger.info("Found files: %d. Sorting has begun…", len(files))

    tasks = [copy_file(file, output_dir) for file in files]
    await asyncio.gather(*tasks)

    logger.info("Done! All files sorted to: %s", output_dir)


async def main() -> None:
    args = parse_args()

    source_dir = Path(args.source).resolve()
    output_dir = Path(args.output).resolve()

    logger.info("Source : %s", source_dir)
    logger.info("Destination: %s", output_dir)

    await read_folder(source_dir, output_dir)


if __name__ == "__main__":
    asyncio.run(main())
