import asyncio

async def repeat (name,delay):
    await asyncio.sleep (delay)
    print (f"{name}, Done")
async def main ():
    await asyncio.gather (repeat ("One",1), repeat ("Two",2),repeat("Three",3))
asyncio.run (main())

async def sum (number1,number2,number3):
    await asyncio.sleep(2)
    print (f"{number1+number2+number3} Done")
async def main ():
    number1=1
    number2=2
    number3=3
    await asyncio.gather (sum(number1,number2,number3))
asyncio.run (main())


async def counter (number):
    await asyncio.sleep (1)
    print (number)
async def main ():
    for number in range (1,6):
        await (counter (number))
asyncio.run (main())
