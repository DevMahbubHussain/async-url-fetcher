import asyncio,time,httpx
from timeit import main

async def fetch_url(name:str,delay:float)->str:
    await asyncio.sleep(delay)
    return name


# Concurrent execution
# Total elapsed time: 1.0s

# async def main():
#     start = time.perf_counter()
#     results = await asyncio.gather(fetch_url("A", 1), fetch_url("B", 1), fetch_url("C", 1))
#     print(results, f"{time.perf_counter() - start:.1f}s") 


# Sequential execution 
# Total elapsed time: 3.0s

# async def main():
#     start = time.perf_counter()
#     result_a =  await fetch_url("A", 1)
#     result_b =  await fetch_url("B", 1)
#     result_c =  await fetch_url("C", 1)
#     print([result_a, result_b, result_c], f"{time.perf_counter() - start:.1f}s")
    

 # One async HTTP request with httpx
# async def main():
#  async with httpx.AsyncClient(follow_redirects=True) as client:
#      response = await client.get("https://jsonplaceholder.typicode.com/posts/1")
#      print(response.status_code, len(response.text[:100]))  # Print status code and first 100 characters of the response


# Many requests with gather
async def main():
    async with httpx.AsyncClient(follow_redirects=True) as client:
        urls = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 11)]
        tasks = [client.get(url) for url in urls]
        responses = await asyncio.gather(*tasks)
        for response in responses:
            print(response.status_code, len(response.text[:100]))  # Print status code and first 100 characters of the response
   
#  Many requests with semaphore
async def fetch_with_semaphore(client:httpx.AsyncClient, url:str, semaphore:asyncio.Semaphore)->httpx.Response:
    async with semaphore:
        response = await client.get(url)
        return response


asyncio.run(main())

    