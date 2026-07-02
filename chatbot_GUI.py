from tkinter import *
from chatbot import *




janelaPrincipal = Tk()

#Estilo da janela
janelaPrincipal.title(f'Chatbot-{nomeBot}')
janelaPrincipal.geometry('450x600')

#label -> legenda

l_caixaTexto = Label(janelaPrincipal, text='Digite uma mensagem:')
l_caixaTexto.grid(row=0,column=0)

#entry -> Caixa de texto

e_input = Entry(janelaPrincipal,text = ':')
e_input.grid(row=0,column=1,padx=10,pady=10)

stringV = StringVar()
# Logica GUI

historico = ''
stringV = StringVar()

def registraResposta():
	global historico
	global stringV
	texto = e_input.get()

	if texto != None and texto != '':
		with open('conhecimento.txt','a') as c:
			c.write('#B: '+ texto)
		historico += nomeBot + ':Resposta registrada'
		stringV.set(historico)
		b_confirma.config(text='Confirmar',command=enviarMensagem)
		e_input.delete(0,'end')


	else:
		historico += nomeBot + 'Por favor registre uma resposta valida'
		stringV.set(historico)



def enviarMensagem():
	global historico
	global stringV
	texto = e_input.get()

	textoLimpo = limpaTexto(texto)
	if texto != textoLimpo:
		resposta = textoLimpo
		historico += nomeCliente + ': ' + texto + '\n\n'
		historico += nomeBot + ': ' + resposta + '\n\n'
		stringV.set(historico)
		return ''


	try:
		resposta = buscaResposta(texto)

		historico += nomeCliente + ': ' + texto + '\n\n'
		historico += nomeBot + ': ' + resposta + '\n\n'
	except ValueError:
		historico += nomeBot + ':Ops! Não sei responder digite na caixa de texto'
		with open('conhecimento.txt','a') as c:
			c.write('\n#C: '+ texto +'\n')

		b_confirma.config(text='Registrar',command=registraResposta)


	e_input.delete(0,'end')

	

	stringV.set(historico)

#button

b_confirma = Button(janelaPrincipal, text='Confirmar',command=enviarMensagem)
b_confirma.grid(row=0,column=2)


l_mensagens = Label(janelaPrincipal,textvariable=stringV,justify='left',wraplength=300 )
l_mensagens.grid(row=4,column=0,padx=0,pady=10)












#Sempre em ultimo Abre a janela
janelaPrincipal.mainloop()