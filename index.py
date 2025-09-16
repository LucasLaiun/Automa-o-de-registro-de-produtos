import pyautogui #importa a biblioteca pyautogui
import time # importa a biblioteca time

# passo 1: Entrar no sistema da empresa https://dlp.hashtagtreinamentos.com/python/intensivao/login
# abrir o navegador
# abrir o site

pyautogui.PAUSE = 0.5 # da um tempo de 0.5 segundos para cada comando
pyautogui.press("win") # vai apertar a tecla win (abre o menu iniciar)
pyautogui.write("chrome") # escreve chrome
pyautogui.press("enter") # aperta enter (abre o chrome)
pyautogui.press("Lucas Laiun")
#digitar o site

pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login") # escreve o site
pyautogui.press("enter") # aperta enter (abre o site)

# espera de qualquer segundo
time.sleep(5) # espera 5 segundos para o site carregar

# passo 2: processo de fazer login
pyautogui.click(x=740, y=376) # clica no campo de email (as coordenadas x e y podem variar de acordo com a resolução do seu monitor)
pyautogui.write("lucaslaiun@gmail.com")
pyautogui.press("tab")
pyautogui.write("123456") # escreve a senha
pyautogui.click(x=953, y=535)
pyautogui.press("enter") # clica no botão entrar


time.sleep(2) # espera 2 segundos para o site carregar

# passo 3: importar a base de dadoslucaslaiun@gmail.com 123456
import pandas

tabela = pandas.read_csv("produtos.csv")

# passo 4: cadastrar um novo produto
# passo 5: repetir para todos os produtos
for linha in tabela.index: # para cada linha da minha tabela
    pyautogui.click(x=868, y=257)
    codigo = tabela.loc[linha, 'codigo']
    pyautogui.write(codigo)
    pyautogui.press("tab")
    marca = tabela.loc[linha, 'marca']
    pyautogui.write(marca)      
    pyautogui.press("tab")
    tipo = tabela.loc[linha, 'tipo']
    pyautogui.write(tipo)
    pyautogui.press("tab")
    categoria = '1'
    pyautogui.write(categoria)
    pyautogui.press("tab")
    preco_unitario = '25.95'
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    custo = '6.50'
    pyautogui.write(custo)
    pyautogui.press("tab")
    obs = ""
    pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")
    if linha > 4:
        pyautogui.alert("5 cadastros feitos!")
    pyautogui.scroll(100000)   

#pyautogui -> fazer automações com python (usando mouse 1 e teclado)

# pyautogui.click -> clicar em algum lugar da tela
# pyautogui.press -> aperta alguma tecla do teclado
# pyautogui.write -> escrever um texto

