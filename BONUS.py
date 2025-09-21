"""
This library (pyautogui) only works on Windows OS
we are going to use it to automate the browser
and fill out a form on a website using a CSV file as a data source.
"""

import pyautogui
import time

# pyautogui.write -> Write text
# pyautogui.press -> Press one key
# pyautogui.click -> Click somewhere on the screen
# pyautogui.hotkey -> Keys combination
pyautogui.PAUSE = 0.3

# Open the browser (chrome)
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Step 1: Enter the link 
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)

# Step 2: Make login
# Select the email field
pyautogui.click(x=685, y=451)
# Write your email
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab") # Go to the next field
pyautogui.write("sua senha")
pyautogui.click(x=955, y=638) # Click on the login button
time.sleep(3)

# Step 3: Import the product database to register
import pandas as pd

tabela = pd.read_csv("produtos.csv")

print(tabela)

# Step 4: Register a product
for linha in tabela.index:
    # click on the field code
    pyautogui.click(x=653, y=294)
    # take from the table the value of the field we want to fill out
    codigo = tabela.loc[linha, "codigo"]
    # fill the field
    pyautogui.write(str(codigo))
    # go to the next field
    pyautogui.press("tab")
    # fill the field
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # fill the product (register button)
    # make scroll all the way up
    pyautogui.scroll(5000)
    # Step 5: Repeat the registration process until the end
