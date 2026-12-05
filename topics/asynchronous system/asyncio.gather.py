import asyncio 
async def task_a():
    print("Task A : Started")
    await asyncio.sleep(2)
    print("Task A: Finished")
async def task_b():
    print("Task B: Started")
    await asyncio.sleep(1)
    print("Task B: Finished")
async def main():
    await asyncio.gather(
        task_a(),
        task_b()
    )
asyncio.run(main())
