import time

def time_server():
    return time.time()

def client_clock(offset):
    return time.time() + offset

def synchronize(initial_offset,rd1,rd2):
    clock_offset = initial_offset
    start_time = client_clock(clock_offset)
    time.sleep(rd1)
    server_time= time_server()
    time.sleep(rd2)
    end_time = client_clock(clock_offset)

    print("start time:",time.ctime(start_time))
    print("server time:",time.ctime(server_time))
    print("end time:",time.ctime(end_time))

    rtt = end_time - start_time
    delay = rtt/2
    corrected_time = server_time + delay
    adjustment = corrected_time - end_time
    clock_offset += adjustment
    if(abs(clock_offset)<0.01):
        print("client successfully synced")
    else:
        print("failed to sync")


    print("rtt time:",rtt)
    print("delay time:",delay)
    print("corrected time:",time.ctime(corrected_time))
    print("adjustment time:",adjustment)
    print(f"Updated clock offset: {clock_offset:.6f} seconds")
    print("client clock after synchornization:", time.ctime(client_clock(clock_offset)))
    print("server clock after synchornization:", time.ctime(time_server()))


req=2
res=2
print("0 difference")
synchronize(0,req,res)
print("\n")
print("-10 second difference")
synchronize(-10,req,res)
print("\n")
print("-20 second difference")
synchronize(-20,req,res)
print("\n")
print("10 second difference")
synchronize(10,req,res)
print("\n")
print("20 second difference")
synchronize(20,req,res)




# import time
# send_time = 0
# recieve_time = 12
# server_time = 20
# delay = 0
# corrected_time=0

# rtt = recieve_time - send_time

# print("round trip time:", rtt)

# delay = rtt/2;

# print("Delay time:", delay)

# corrected_time = server_time + delay

# print("corrected time:", corrected_time)

# def greet():
#     # print("hello, disributed systems!")
#     return 100

# print(greet())

# current_time = time.time()

# print("current_time", current_time)

# print("sending request...")
# time.sleep(2)
# print("request received!")