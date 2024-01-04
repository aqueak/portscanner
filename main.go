package main

import (
	"fmt"
	"net"
	"sync"
)

func scanPort(ip string, port int, wg *sync.WaitGroup) {
	defer wg.Done()

	address := fmt.Sprintf("%s:%d", ip, port)
	conn, err := net.Dial("tcp", address)
	if err != nil {
		return
	}

	fmt.Printf("Port %d açık\n", port)
	conn.Close()
}
func main() {
	ip := "localhost"
	var wg sync.WaitGroup

	startPort := 1
	endPort := 1024

	for port := startPort; port <= endPort; port++ {
		wg.Add(1)
		go scanPort(ip, port, &wg)
	}
}
