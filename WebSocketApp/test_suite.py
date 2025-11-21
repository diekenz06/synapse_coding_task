import pytest
import json
import websockets
import asyncio
import pytest_asyncio

from server import calculate_power, handle_connection
from client import call_calculate_power

# individual function tests for calculate_power

def test_power_positive():
    assert calculate_power(2, 4) == 16
    assert calculate_power(10, 0) == 1

def test_power_negative_base():
    assert calculate_power(-2, 5) == -32 
    assert calculate_power(-2, 4) == 16

# end-to-end tests for client-server interaction

TEST_URI = "ws://127.0.0.1:5001"

@pytest_asyncio.fixture
async def server():
    # start a WebSocket server for testing
    async with websockets.serve(handle_connection, "127.0.0.1", 5001) as srv:
        yield srv
 
@pytest.mark.asyncio
async def test_e2e_communication(server):
    # verify that the client can successfully request a calculation from the server. 
    base = 3
    exponent = 5
    
    # the client calls the server. 
    result = await call_calculate_power(TEST_URI, base, exponent)
    
    assert result == 243

@pytest.mark.asyncio
async def test_e2e_server_response_format(server):
    # ensure the server sends back a properly formatted JSON response. 
    async with websockets.connect(TEST_URI) as ws:
        request = {"action": "calculate_power", "base": 2, "exponent": 4}
        await ws.send(json.dumps(request))
        
        response_string = await ws.recv()
        response_data = json.loads(response_string)

        # check that the necessary keys are correct
        assert "result" in response_data
        assert response_data["result"] == 16

 