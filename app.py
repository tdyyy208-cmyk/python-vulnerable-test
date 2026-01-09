import os
import subprocess

def divide(a, b):
    return a / b  # Posible división por cero

def run_command(cmd):
    subprocess.call(cmd, shell=True)  # Riesgo de seguridad

def get_user_age():
    age = input("Enter your age: ")
    return int(age)  # Posible ValueError

def unused_function():
    password = "123456"  # Credencial hardcodeada
    pass

print(divide(10, 0))
run_command("dir")
print(get_user_age())
