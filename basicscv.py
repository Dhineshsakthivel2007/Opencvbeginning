import time
from pymavlink import mavutil

# Connect to the flight controller
master = mavutil.mavlink_connection("/dev/ttyACM0", baud=115200)

# Wait for the heartbeat
master.wait_heartbeat()
print("HEARTBEAT_DONE")

# Ask for all parameters
master.param_fetch_all()

# Dictionary to store received parameters
params = {}

# Timeout if nothing is received for a while
timeout_counter = 0
max_timeouts = 5

while True:
    msg = master.recv_match(type="PARAM_VALUE", blocking=True, timeout=1)

    if msg is None:
        timeout_counter += 1
        if timeout_counter > max_timeouts:
            break
        continue
    else:
        timeout_counter = 0  # reset on valid message

    param_id = msg.param_id
    param_value = msg.param_value
    params[param_id] = param_value
    print(f"{param_id}: {param_value}")

print(f"Received {len(params)} parameters.")
