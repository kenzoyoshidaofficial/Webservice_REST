from fastapi import FastAPI, status, Path, HTTPException, Body
from typing import Annotated
from banco import BD

app = FastAPI()
bd = BD()

@app.get("/empregados", status_code=status.HTTP_200_OK)
def buscarTudo():
    dados = bd.buscarTudo()
    if dados is None:
        return {'info':'Não há dados'}
    else:
        retorno = []
        for dado in dados:
            info = {
                'cpf':dado[0],
                'nome':dado[1],
                'salario':dado[2],
                'profissao':dado[3],
                'idade':dado[4]
            }
            retorno.append(info)
        return retorno


@app.get("/empregados/{cpf}", status_code=status.HTTP_200_OK)
def buscar(cpf : Annotated[str, Path(min_length=11, max_length=11)]):
    dados = bd.buscar(cpf)
    if dados is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Não encontrado")
    else:
        retorno = {
            'cpf':dados[0],
            'nome':dados[1],
            'salario':dados[2],
            'profissao':dados[3],
            'idade':dados[4]
        }
        return retorno
    
@app.post("/empregados",status_code=status.HTTP_201_CREATED)
def criar(cpf:Annotated[str, Body(min_length=11, max_length=11)], 
          nome:Annotated[str, Body(min_length=1,)], 
          salario:Annotated[float, Body(ge=0)], 
          profissao:Annotated[str, Body(min_length=1)],
          idade:Annotated[int, Body(ge=0)]):
    id = bd.inserir(cpf, nome, salario, profissao, idade)
    if id is None:
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Deu pau no banco")
    else:
        return {'cpf':id}
    
@app.delete("/empregados/{cpf}", status_code=status.HTTP_200_OK)
def deletar(cpf:Annotated[str, Path(min_length=11, max_length=11)]):
    if bd.buscar(cpf) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Empregado não encontrado")
    else:
        dados = bd.deletar(cpf)
        retorno = {
            'cpf':dados[0],
            'nome':dados[1],
            'salario':dados[2],
            'profissao':dados[3],
            'idade':dados[4]
        }
        return retorno

@app.put("/empregados/{cpf}", status_code=status.HTTP_200_OK)
def atualizar(cpf:Annotated[str, Path(min_length=11, max_length=11)],
              nome:Annotated[str, Body(min_length=1)],
              salario:Annotated[float, Body(ge=0)],
              profissao:Annotated[str, Body(min_length=1)],
              idade:Annotated[int, Body(ge=0)]):
    if bd.buscar(cpf) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Empregado não encontrado")
    else:
        id = bd.atualizar(cpf, nome, salario, profissao, idade)
        if id is None:
            raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erro ao atualizar empregado")
        else:
            return {'cpf':id}

@app.post("/empregados/{cpf}/atividades", status_code=status.HTTP_201_CREATED)
def inserirAtividade(cpf:Annotated[str, Path(min_length=11, max_length=11)],
                     titulo:Annotated[str, Body(min_length=1)],
                     descricao:Annotated[str, Body(min_length=1)],
                     situacao:Annotated[str, Body(min_length=1)]):
    if bd.buscar(cpf) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Empregado não encontrado")
    id_atividade = bd.inserirAtividade(cpf, titulo, descricao, situacao)
    if id_atividade is None:
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erro ao inserir atividade")
    else:
        return {'id_atividade':id_atividade}


@app.get("/empregados/{cpf}/atividades", status_code=status.HTTP_200_OK)
def buscarAtividades(cpf:Annotated[str, Path(min_length=11, max_length=11)]):
    if bd.buscar(cpf) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Empregado não encontrado")
    atividades = bd.buscarAtividades(cpf)
    if atividades is None:
        return {'info':'Não há atividades para esse empregado'}
    else:
        retorno = []
        for atividade in atividades:
            info = {
                'id':atividade[0],
                'cpf_empregado':atividade[1],
                'titulo':atividade[2],
                'descricao':atividade[3],
                'situacao':atividade[4]
            }
            retorno.append(info)
        return retorno
    
@app.get("/atividades/{id_atividade}", status_code=status.HTTP_200_OK)
def buscarAtividade(id_atividade:Annotated[int, Path(ge=0)]):
    atividade = bd.buscarAtividade(id_atividade)
    if atividade is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Atividade não encontrada")
    else:
        retorno = {
            'id':atividade[0],
            'cpf_empregado':atividade[1],
            'titulo':atividade[2],
            'descricao':atividade[3],
            'situacao':atividade[4]
        }
        return retorno
    
@app.put("/atividades/{id_atividade}", status_code=status.HTTP_200_OK)
def atualizarAtividade(id_atividade:Annotated[int, Path(ge=0)],
                       situacao:Annotated[str, Body(min_length=1)]):
    if bd.buscarAtividade(id_atividade) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Atividade não encontrada")
    else:
        id = bd.atualizarAtividade(id_atividade, situacao)
        if id is None:
            raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erro ao atualizar atividade")
        else:
            return {'id_atividade':id}
    
