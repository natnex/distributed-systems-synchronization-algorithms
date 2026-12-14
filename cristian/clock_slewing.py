server_start=100
client_start=110
server_rate=1
client_rate=0.5
sync_duration = (client_start - server_start) / (server_rate - client_rate)
for elapsed in [0,5,10,15,20,25,30,35,40,45]:
    server_reading = server_start + (elapsed*server_rate) 
    if(elapsed<=sync_duration):
        client_reading = client_start + (elapsed* client_rate)
    else:
        sync=client_start+(sync_duration*client_rate);
        client_reading = sync  + (elapsed - sync_duration)
    print(f"client: {client_reading} server: {server_reading} difference: {client_reading-server_reading}")



