from random import randint

nomeBot = 'EDITH'
nomeCliente = ''

palavrasProibidas = []
with open('palavrasProibidas.txt') as pp:
	for linha in pp:
		palavrasProibidas.append(linha)

def saudacoes():
	frases = [f'Ola meu nome e {nomeBot} e eu estou aqui para te ajudar!',f'Oi estou aqui para te ajudar!',f'Voce precisa da minha ajuda?']
	return frases[randint(0,len(frases)-1)]

def recebeTexto():
	texto = input(f'{nomeCliente}: ')
	for palavra in texto:
		if palavra in palavrasProibidas:
			print(f'{nomeBot}: Vamos envitar esses tipos de palavreados por favor mais respeito {nomeCliente}.')
			return recebeTexto()
	return recebe

def buscaResposta(texto = None):
	if texto == None or texto in ' ':
		frases = ['Acho que vc esqueceu de digitar','Digitou sem querer ne?','Tenta de novo','Tente escrever algo','Para eu responder vc  precisa digitar']
		return frases[randint(0,len(frases)-1)]

	else:
		texto = texto.strip().lower()
		with open('conhecimento.txt','a+') as c:
			c.seek(0)
			while True:
				#faz leitura
				linha = c.readline().replace('#C: ', '').strip().lower()
				proximaLinha = c.readline()
				if proximaLinha:
					if texto == linha:
						proximaLinha = proximaLinha.replace('#B: ','')
						return proximaLinha
						break
				else:
					raise ValueError('PalavraNaoEncontrada')
					

def limpaTexto(txt):
	global palavrasProibidas
	for palavra in txt:
		if palavra in palavrasProibidas:
			return 'Não uso esses tipos de palavreados.'
	return txt