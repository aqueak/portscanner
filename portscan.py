# -*- coding: utf-8 -*-
"""
Created on Tue Jan  2 00:57:47 2024

@author: Aqueak
"""

import threading
import socket

def scan_port(ip,port):
    try:
        sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        sock.settimeout(1)
        sock.connect((ip,port))
        print(f"Port {port} açık")
        
    except:
        pass
    finally:
        sock.close()
        
def port_scanner(ip,start_port,end_port):
    threads=[]
    
    for port in range(start_port,end_port + 1):
        thread = threading.Thread(target=scan_port,args=(ip,port))
        threads.append(thread)
        thread.start()
        
    for thread in threads:
        thread.join()
        
if __name__ == "__main__":
    target_ip ="localhost"
    start_port=1
    end_port=1024
    
    port_scanner(target_ip, start_port, end_port)
