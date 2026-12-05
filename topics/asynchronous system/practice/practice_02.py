import asyncio

async def task_a():
    print("Task A: started")
    await asyncio.sleep(3)
    print("Task A: Finished")

async def task_b():
    print("Task B: Started")
    await asyncio.sleep(2)
    print("Task B: Finished")

async def task_c():
    print("Task C: started")
    await asyncio.sleep(1)
    print("Task c: Finished")

async def main():
   await asyncio.gather(
         task_a(),
        task_b(),
       task_c()
   )                
asyncio.run(main())