import asyncio
from aiopath import AsyncPath
from aioshutil import copyfile
from pathlib import Path


async def sortFiles(source, output):
    apath = AsyncPath(source)
    if not await apath.exists():
        print("Директорія не існує.")
        return

    if not await apath.is_dir():
        print("Це не директорія.")
        return
    output_path = AsyncPath(output)
    await output_path.mkdir(exist_ok=True, parents=True)
    async for file in apath.iterdir():
        if await file.is_file():
            suffix_folder = output_path / file.suffix.lstrip(".")
            if not await suffix_folder.exists():
                await suffix_folder.mkdir()
            await copyfile(file, suffix_folder / file.name)


if __name__ == "__main__":
    source_folder = Path(input("Введіть директорію з файлами:"))
    output_folder = Path(
        input("Введіть вихідну директорію(не обов'язково):") or "./output"
    )
    if not output_folder:
        output_folder.mkdir()
    asyncio.run(sortFiles(source_folder, output_folder))
