import asyncio

async def find_driver():
    return "Driver Found"

async def main():
    driver = await asyncio.wait_for(
        find_driver(),
        timeout=5
    )
    print(driver)

asyncio.run(main())