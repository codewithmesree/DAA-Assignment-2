# Hack a OTP authentication system using brute force methodology, 
# where OTP is of 4 digits long. 

import random
import time

def generate_otp()-> str:
    return f"{random.randint(0,9999):04d}" #To generate an otp consisting of 4 digits, if a digit is lacking, it is filled with 0

def brute_force_target(otp:str):
    start=time.time() #Starting the time to record how long it takes
    for attempts in range(1_0000): #from 1-9999
        guess=f"{attempts:04d}"  #Going through each possibility and checking if it matches
        if guess==otp:
            return attempts+1, time.time()-start, guess #if yes, the number of attempts, time taken and the OTP is returned for output
        
    return None, time.time(),None

def main():
    otp=generate_otp()
    print("Generated OTP: ",otp)
    attempts,elapsed,found=brute_force_target(otp)
    if found is not None:
        print(f"Found OTP {found} in {attempts} attempts and in time: {elapsed:.4f} seconds")
    else:
        print("OTP not found.")

if __name__=="__main__":
    main()
