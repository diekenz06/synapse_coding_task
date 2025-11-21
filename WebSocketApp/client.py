# task 3

import asyncio
import websockets
import json


async def call_calculate_power(url, base, exponent):
    """a function that calls the calculate_power function on the server via WebSocket.
    
    Args:
        url (string): the url of the WebSocket server
        base (int): the base number
        exponent (int): the exponent number
    
    Returns:
        int: the result of base^exponent from the server
    """
    async with websockets.connect(url) as ws:
        # first the request object is created
        request = {"action": "calculate_power", "base": base, "exponent": exponent}
        # then the request is sent as a json and the response is awaited
        await ws.send(json.dumps(request))
        response_string = await ws.recv()
        response = json.loads(response_string)
        if "result" in response:
            return response["result"]
        else:
            raise Exception("invalid response from server")


# task 4

async def main():
    uri = "ws://localhost:5000"
    # testing the call_calculate_power function
    try:
        print(f"2^4 = {await call_calculate_power(uri, 2, 4)}")
        print(f"2^5 = {await call_calculate_power(uri, 2, 5)}")
        print(f"2^6 = {await call_calculate_power(uri, 2, 6)}")
        print(f"2^7 = {await call_calculate_power(uri, 2, 7)}")

    except Exception as e:
        print(f"An client error occurred: {e}")


# running the client
if __name__ == "__main__":
    asyncio.run(main())
