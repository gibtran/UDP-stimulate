from socket import *
import time 
serverName = 'localhost'  
serverPort = 12000  
clientSocket = socket(AF_INET, SOCK_DGRAM) 
clientSocket.settimeout(1)
minimum = 999
maximum = 0
total = 0
for i in range (0,9):
    start = time.time() #time start
    message = 'Ping ' + {i + 1} + '_' + time.ctime(start)
    try:
        clientSocket.sendto(message, (serverName, serverPort))
        replyMessage, serverAddress = clientSocket.recvfrom(1024)
        end = time.time()
        rtt = end - start
        if rtt < minimum :
            minimum = rtt
        if rtt > maximum:
            maximum = rtt
        total += rtt
        print(replyMessage)
        print("RTT: " + {rtt * 1000} + "ms")
    except clientSocket.timeout:
        print(" Request timed out")
print ("--- Ping statistics ---")
print("rtt min/avg/max = " + minimum + "/" + {total/10} + "/" + maximum )
    
     
    