from bancodedados import bancoDeDados
from emprestimolivro import emprestimoLivro
from emprestimorevista import emprestimoRevista

bancoDeDados1 = bancoDeDados()
livroEmprestado1 = emprestimoLivro("Lucas", "Apogeu")
livroEmprestado2 = emprestimoLivro("Pedro", "Ptolomeu nas estrelas")
livroEmprestado3 = emprestimoRevista("Douglas", "Ptolomeu nas Estrelas no Apogeu", "Quinta")
livroEmprestado4 = emprestimoRevista("Arthur", "Coronho: The Book", "Primeira")

livroEmprestado1.registrar(bancoDeDados1)
livroEmprestado2.registrar(bancoDeDados1)
livroEmprestado3.registrar(bancoDeDados1)
livroEmprestado4.registrar(bancoDeDados1)

bancoDeDados1.imprimirEmprestimosCadastrados()
bancoDeDados1.salvarEmprestimosCadastrados("saida.txt")