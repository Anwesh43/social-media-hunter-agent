from agents.sherlock_agent import streamSocilaMediaHunter
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) == 2:
    asyncio.run(streamSocilaMediaHunter(sys.argv[1]))
    
