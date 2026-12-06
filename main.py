import asyncio
import asyncpg
import aiohttp
import os

from dotenv import load_dotenv
load_dotenv()


WEATHER_API = os.getenv("WEATHER_API_KEY")

class GetInfo():
    def __init__(self):
        pass
    
    async def get_api(self, call_web):
        try:
            async with call_web.get(f"https://api.openweathermap.org/data/2.5/weather?q={'Уфа'}&appid={WEATHER_API}&units=metric&lang=ru") as open_web:
                if open_web.status == 200:
                        data = await open_web.json()
                        return data
                else:
                    print(f"Ошибка: {open_web.status}")
                    return
                    
        except asyncio.TimeoutError:
            print(f"Ошибка времени")
        except aiohttp.ClientError:
            print(f"Ошибка клиента")
        except Exception as ex:
            print(f"Ошибка {ex}")
                
    async def main(self):
        async with aiohttp.ClientSession() as call_web:
            result = await asyncio.gather(self.get_api(call_web))
        
        
        print(result)

class MainData():
    def __init__(self):
        self.info = GetInfo()
    
    
    def main(self):
        asyncio.run(self.info.main())

main = MainData()

if __name__ == "__main__":
    main.main()
    
