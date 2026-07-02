import pandas as pd
import pyautogui
import time 

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

#Abrindo o navegador
pyautogui.PAUSE = 2
pyautogui.hotkey('Win','a')
pyautogui.write('firefox')
pyautogui.press('enter')

#Fazendo login no site
pyautogui.write(link)   
pyautogui.press('enter')

#Fazer uma pausa maior, para esperar a página carregar
time.sleep(3)
#Preencher o login
pyautogui.click(x=523, y=407)
pyautogui.write('qualquercoisa@gmal.com')
pyautogui.press('tab')
pyautogui.write('batatadoce123')
pyautogui.press('tab')
pyautogui.press('enter')

#Mais uma pausa para carregar o site
time.sleep(3)

#importando a base de dados
tabela = pd.read_csv('produtos.csv')

#Cadastro dos produtos

for linha in tabela.index:
    pyautogui.click(x=487, y=281)

    #código do produto
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press('tab')
    
        #marca do produto
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press('tab')

        #tipo do produto
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press('tab')

        #categoria do produto
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press('tab')

        #preço unitário do produto
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press('tab')

        #custo do produto
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press('tab')

        #obs do produto
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    
    pyautogui.press('tab')
    pyautogui.press('enter')
    
    #volta para o topo
    pyautogui.scroll(5000)
    