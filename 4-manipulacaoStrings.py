"""
Módulo: Manipulação de Strings e Arquivos Texto
Descrição:
    1 - Ler um arquivo texto em UTF-8 usando gerenciador de contexto.
    2 - Comparar o comportamento de read(), readline(), readlines() e iteração direta.
    3 - Demonstrar limpeza de espaços/quebras com str.strip() e inspeção com !r / repr().
    4 - Contar e exibir linhas com conteúdo (sem separar caracteres).
    5 - Contar frequência de um termo isolado por espaço com split() + count().
    6 - Junção de palavras com join()
"""

from pathlib import Path


def ler_arquivo_texto(caminho: Path) -> str:
    """Lê o conteúdo completo de um arquivo texto como uma única string."""
    with caminho.open("r", encoding="utf-8") as arquivo:
        return arquivo.read()


def ler_primeira_linha(caminho: Path) -> str:
    """Lê apenas a primeira linha do arquivo (inclui quebra de linha, se houver)."""
    with caminho.open("r", encoding="utf-8") as arquivo:
        return arquivo.readline()


def ler_linhas_arquivo_texto(caminho: Path) -> list[str]:
    """Lê todas as linhas do arquivo em uma lista de strings."""
    with caminho.open("r", encoding="utf-8") as arquivo:
        return arquivo.readlines()


def contar_linhas_com_conteudo(linhas: list[str]) -> int:
    """Conta quantas linhas possuem algum conteúdo após remover espaços/quebras."""
    # Em arquivos grandes, remover linhas em branco manualmente é inviável;
    # strip() + teste de verdade (truthiness) ignora '', '   ' e '\n'.
    return sum(1 for linha in linhas if linha.strip())


def contar_ocorrencias_token(texto: str, palavra_chave: str) -> tuple[list[str], int]:
    """Divide por espaços e conta ocorrências exatas do token na lista resultante."""
    # Nota de consulta:
    # - Evita substring acidental em relação a str.count(palavra_chave).
    # - Limitações: não normaliza maiúsculas/minúsculas nem remove pontuação colada.
    termos = texto.split()
    return termos, termos.count(palavra_chave)


def exibir_secao(titulo: str) -> None:
    """Imprime um separador simples para facilitar a leitura no terminal."""
    print(f"\n=== {titulo} ===")


def main() -> None:
    caminho_arquivo = Path("mitologia.txt")

    # 1. Arquivo completo com read()
    exibir_secao("read() — arquivo inteiro em uma str")
    conteudo = ler_arquivo_texto(caminho_arquivo)
    print(f"Tipo: {type(conteudo).__name__}")
    print(repr(conteudo))

    # 2. Apenas a primeira linha com readline()
    exibir_secao("readline() — apenas a 1ª linha")
    primeira_linha = ler_primeira_linha(caminho_arquivo)
    # Dica de debug com !r:
    # - Sem !r: o print() aplica \n e esconde espaços extras ou \t.
    # - Com !r: mostra aspas e caracteres de controle literalmente.
    print(f"Com strip() e !r: {primeira_linha.strip()!r}")

    # 3. Lista de linhas com readlines()
    exibir_secao("readlines() — lista de linhas")
    linhas = ler_linhas_arquivo_texto(caminho_arquivo)
    print(f"Tipo: {type(linhas).__name__} | Quantidade bruta: {len(linhas)}")
    for linha in linhas:
        print(repr(linha.strip()))

    # 4. Iteração direta pelo arquivo (padrão para arquivos grandes)
    exibir_secao("Iteração direta — linhas com conteúdo")
    with caminho_arquivo.open("r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            limpa = linha.strip()
            # str vazia ('') é falsy; espaços/quebras sozinhos viram '' após strip().
            if limpa:
                print(limpa)

    # 5. Contagem a partir da lista já carregada
    exibir_secao("Contagem de linhas com conteúdo")
    total_com_conteudo = contar_linhas_com_conteudo(linhas)
    print(f"Total de linhas com conteúdo: {total_com_conteudo}")

    # 6. Contagem de frequência de palavras (isolamento por espaço)
    exibir_secao("count — Contador de frequência de palavras")
    palavra_chave = "Reia"
    lista_de_termos, contador_frequencia_palavras = contar_ocorrencias_token(
        conteudo, palavra_chave
    )
    print(lista_de_termos)
    print(f"Palavra-chave: {palavra_chave} | Repetições: {contador_frequencia_palavras}")

    # 7. Concatenando palavras (reconstrução linear)
    exibir_secao("Concatenando palavras")
    # Nota: split() descartou \n e múltiplos espaços; join() recria tudo com ' ' ou o que definirmos ', '...
    string_final = " ".join(lista_de_termos)
    print(string_final)



if __name__ == "__main__":
    main()