import string

#Descrição:

#Miguel Mochizuki, um gerente de uma empresa, recebeu recentemente um alerta de seus desenvolvedores de que os servidores da empresa estavam perto de atingir o armazenamento máximo, e decidiu observar a situação, após analisar os arquivos mais de perto, ele percebeu que a pasta com arquivos de texto criptogafados, estava ocupando uma grande parte do espaço.

#Como os arquivos criptografados guardavam informações importantes, Miguel pensou em uma ideia para comprimir os arquivos sem perder informações.

#Miguel sabe que os arquivos estão criptografados utilizando apenas as letras a, b, c e que, a criptografia possui as seguintes regras:

  #  Sequência Obrigatória: O texto deve ser composto exclusivamente pelos caracteres 'a', 'b' e 'c', nesta ordem exata. Porém, não é garantida a existência dos 3 caracteres em um texto.

  #  Início Fixo: O texto deve obrigatoriamente começar com o caractere 'a'.

  #  Transições Únicas: Uma vez que a sequência mudou de 'a' para 'b', nenhum 'a' pode aparecer novamente. O mesmo vale para a transição de 'b' para 'c'.

 #   Dependência: O texto só pode ter caracteres 'b' se existirem caracteres 'a', e só pode ter caracteres 'c' se existirem caracteres 'b'.

 #   Tamanho: É garantido que os arquivos nunca estejam vazios

 #   Conclusão: Após o caractere 'c' aparecer, nenhum 'a' ou 'b' é permitido.

#Porém, sabe-se que alguns arquivos foram danificados durante a criptografia, e tiveram alguns caracteres trocaram de posições, ou até mesmo novos caracteres, ou então, até mesmo novos caracteres diferentes de 'a','b','c' foram inseridos! Os arquivos danificados NÃO PODERÃO ser comprimidos. Mas devem ser identificados.

#Sabendo disso, Miguel decidiu comprimir o conteúdo do arquivo para o formato "aXbYcZ", onde X, Y, Z são as quantidades dos caracteres 'a', 'b', 'c', respectivamente.

#Entrada:


input_text = "aaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbbccccccccccccccccc" # texto de entrada, que pode ser danificado ou não, e deve ser comprimido caso seja válido

def comprimir_texto(texto: str) -> str:

    # verifica se começa com 'a'
    if not texto.startswith('a'): # se o texto não começar com 'a', ele é considerado danificado e não pode ser comprimido
        return "não é possivel comprimir"

    # verifica se existem apenas caracteres válidos
    for char in texto:
        if char not in ['a', 'b', 'c']:
            return "não é possivel comprimir"

    # estado inicial
    estado = 'a'

    # percorre a string validando a ordem
    for char in texto:


#/------------------------------------------------------
# para verificar se a ordem do texto esta correta
#\-----------------------------------------------------
        # estado a
        if estado == 'a':
            if char == 'b':
                estado = 'b'
            elif char == 'c':
                return "não é possivel comprimir"

        # estado B
        elif estado == 'b':
            if char == 'a':
                return "não é possivel comprimir"
            elif char == 'c':
                estado = 'c'

        # estado C
        elif estado == 'c':
            if char in ['a', 'b']:
                return "não é possivel comprimir"
#/------------------------------------------------------
#final das verifcações de ordem do texto 
#\-----------------------------------------------------

    # conta os caracteres
    count_a = texto.count('a')
    count_b = texto.count('b')
    count_c = texto.count('c')

    # retorna comprimido
    return f"a{count_a}b{count_b}c{count_c}"

resultado = comprimir_texto(input_text)
print(resultado)