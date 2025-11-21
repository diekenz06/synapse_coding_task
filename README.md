How to use this WebSocket client-server app

Before starting:

    Make sure you have the following packages installed in your virtual environment:
        - websockets
        - pytest
        - pytest-asyncio
    
    Also use the correct python.exe and pytest.exe files based on your virtual environment. 
    To keep it simple, in this README.md "py" and "pytest" will be used for running the script and current directory will be "./WebSocketApp".

Step 1:

    Run server.py first in the terminal with "py server.py".

Step 2:

    Then, in another terminal, run client.py with "py client.py".

Step 3:

    When done correctly, the calculations of 2^4, 2^5, 2^6 and 2^7 with their result should be visible in the client console.

Test suite:

    If you want, you can also run some individual function and e2e tests by running test_suite.py in the terminal with "pytest test_suite.py".
    You should see all tests passing correctly.

