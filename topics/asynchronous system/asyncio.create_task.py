import asyncio

async def fetch_user():
    print("fetching user")
    await asyncio.sleep(2)
    print("User fetched")
    return{"name":"Parth"}

async def fetch_order():
    print("fetching order..")
    await asyncio.sleep(1)
    print("Order Fetched")
    return ("Order #101","Order #102")

async def main():
    task1=asyncio.create_task(fetch_user())
    task2=asyncio.create_task(fetch_order())

    print("Both tasks started! Doing other work...")

    user = await task1
    orders = await task2

    print("Final Result:", user, orders)

asyncio.run(main())