from emprestimo import Emprestimo
from emprestimorevista import emprestimoRevista
from pathlib import Path

class bancoDeDados:
    def __init__(self):
        self.listaDeEmprestimos: list[Emprestimo] = []
    
    def registrarLivro(self, emprestimoRecebido: Emprestimo):
            if self.checarExistenciadeUsuario(emprestimoRecebido) or self.checarExistenciadeLivro(emprestimoRecebido):
                print("Livro já registrado! ou você já tem um empréstimo")
            else:
                self.adicionarEmprestimonaLista(emprestimoRecebido)
    
    def registrarRevista(self, emprestimoRecebido: Emprestimo):
            if not self.checarExistenciadeUsuario(emprestimoRecebido) and not self.checarExistenciadeEdicao(emprestimoRecebido):
                self.adicionarEmprestimonaLista(emprestimoRecebido)
            else:
                print("Revista já registrada!")

    def checarExistenciadeUsuario(self, emprestimoRecebido: Emprestimo) -> bool:
        for u in self.listaDeEmprestimos:
            if u.nomeUsuario == emprestimoRecebido.nomeUsuario:
                return True
            
    def checarExistenciadeLivro(self, emprestimoRecebido: Emprestimo):
        for u in self.listaDeEmprestimos:
            if u.titulo == emprestimoRecebido.titulo:
                return True
            
    def checarExistenciadeEdicao(self, emprestimoRecebido: emprestimoRevista):
        for u in self.listaDeEmprestimos:
            if u.titulo == emprestimoRecebido.edicao:
                return True
    
    def adicionarEmprestimonaLista(self,emprestimoRecebido: Emprestimo):
        self.listaDeEmprestimos.append(emprestimoRecebido)

    def prazoDevolucao(self, qtdDiasParaDevolucao: int):
        self.prazoparaDevolucao = qtdDiasParaDevolucao

    def listarEmprestimosCadastrados(self):
        listaDeDicionarios: list[dict] = []
        for emprestimo in self.listaDeEmprestimos:
            listaDeDicionarios.append(emprestimo.toDict())
        return listaDeDicionarios
    
    def imprimirEmprestimosCadastrados(self):
        listaDeImpressao: list[dict] = self.listarEmprestimosCadastrados()
        for aImprimir in listaDeImpressao:
            for k, v in aImprimir.items():
                print(f"{k}: {v}")
    
    def salvarEmprestimosCadastrados(self, saida: str):
        caminho = Path(saida)
        listaDeConteudo: list[dict] = self.listarEmprestimosCadastrados()
        conteudo: list [str] = []
        for aSalvar in listaDeConteudo:
            for k, v in aSalvar.items():
                conteudo.append(f"{k}:{v}")
                conteudo.append("|")
            conteudo.append("\n")
        caminho.write_text("".join(conteudo), encoding="utf-8")
        print(f"Arquivo salvo em {caminho.resolve()}")                
    
