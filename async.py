import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(5)
    print("Task 1 Finish")
    
async def task2():
    print("task 2 started")
    await asyncio.sleep(1)
    print("Task 2 Finish")
    
async def main():
    await asyncio.gather(task1(), task2())
    
asyncio.run(main())