'''
    Program Name: Ross's Simple Inventory Tool
    Author Name: Ross Baker
    Purpose: Simple CLI Inventory Tool
    Project Timeline: August 2nd, 2025 -> Present
'''

import subprocess
import socket
import platform
import csv
from datetime import datetime

def get_computer_name():
    # Get the name of this computer
    return platform.node()

def ping_test(destination):
    # Test if our ping can reach it's destination
    try:
        # Run the ping command
        result = subprocess.run(['ping', '-n', '2', destination], 
        capture_output=True, text=True)
        
        # Check if ping was successful
        return "TTL=" in result.stdout or "bytes from" in result.stdout
    except: # Else...
        return False

def dns_lookup_test(website):
    # Test if we can convert a website name to an IP address
    try:
        # This converts "google.com" to something like "142.250.191.14"
        ip_address = socket.gethostbyname(website)
        return True, ip_address
    except:
        return False, "Failed"

def check_internet_connection():
    # Run several tests to check internet connectivity
    print("--- Ross's Simple Network Tool! ---")
    print(f"Computer name: {get_computer_name()}")
    print(f"Date/Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\nRunning network tests...\n")
    
    # List to store our test results
    test_results = []
    
    # Test 1: Can we reach Google?
    print("Test 1). Pinging Google...")
    google_ping = ping_test("google.com")
    print(f"Result: {'SUCCESS' if google_ping else 'FAILED'}")
    test_results.append(("Google Ping", google_ping))

    # Test 2: Can we look up website names?
    print("\nTest 2). Testing DNS (name lookup)...")
    websites_to_test = ["google.com", "microsoft.com", "github.com"]
    dns_working = True
    
    for website in websites_to_test:
        success, ip = dns_lookup_test(website)
        if success:
            print(f"  {website} -> {ip} (SUCCESS)")
        else:
            print(f"  {website} -> FAILED")
            dns_working = False
    
    test_results.append(("DNS Lookup", dns_working))
    
    # Overall result
    all_tests_passed = all(result[1] for result in test_results)
    
    print(f"\n=== OVERALL RESULT: {'PASS' if all_tests_passed else 'FAIL'} ===")
    
    # Save results to a file
    save_results_to_file(test_results, all_tests_passed)
    
    return test_results, all_tests_passed

def save_results_to_file(test_results, overall_pass):
    # Save the test results to a CSV file
    filename = "network_test_results.csv"
    
    # Check if file already exists
    try:
        with open(filename, 'r'):
            file_exists = True
    except FileNotFoundError:
        file_exists = False
    
    # Open file for writing (append mode)
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        
        # If file is new, write headers
        if not file_exists:
            writer.writerow(['Date', 'Computer', 'Overall Result', 
                           'Google Ping', 'DNS Lookup'])
        
        # Write the current test results
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        computer_name = get_computer_name()
        overall_result = 'PASS' if overall_pass else 'FAIL'
        
        # Extract individual test results
        google_result = 'PASS' if test_results[0][1] else 'FAIL'
        dns_result = 'PASS' if test_results[1][1] else 'FAIL'
        
        writer.writerow([current_time, computer_name, overall_result,
                        google_result, dns_result])
    
    print(f"\nResults saved to: {filename}")

# This is the main part that runs when you start the program
if __name__ == "__main__":
    try:
        check_internet_connection()
        input("\nPress Enter to exit...")
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        input("Press Enter to exit...")