# task 2

import asyncio
import websockets
import json


async def handle_connection(websocket):
    """a function that handles incoming WebSocket connections and processes requests parameters 
    
    Args:    
        websocket: the WebSocket connection
    """ 
    async for message in websocket:
        request = json.loads(message)
        action = request.get("action")
        if action == "calculate_power":
            base = request.get("base")
            exponent = request.get("exponent")
            result = calculate_power(base, exponent)
            response = {"result": result}
            await websocket.send(json.dumps(response))


def calculate_power(base, exponent):
    """a function that calculates the power of a number.

    Args:
        base (int): the base number
        exponent (int): the exponent number

    Returns:
        int: the result of base^exponent
    """
    return base**exponent


# server main function
async def main():
    print("WebSocket server is running")

    # listen on localhost on port 5000
    async with websockets.serve(handle_connection, "127.0.0.1", 5000):
        await asyncio.Future()


# running the server
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"An server error occurred: {e}")
