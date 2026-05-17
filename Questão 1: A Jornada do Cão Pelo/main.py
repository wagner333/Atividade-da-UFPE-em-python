
#Descrição:

#Pessoa João acabou de adotar um cachorrinho e decidiu batizá-lo de "Pelo". Que nome fofinho...

#Contudo, os desafios da vida sofrida do Cão Pelo ainda não acabaram e existe um último obstáculo a ser enfrentado. O destemido cãozinho precisa atravessar uma ponte feita com tábuas de madeira, o problema é que algumas delas caíram, deixando buracos pelo caminho.

#Pelo começa na tábua de número 0 e precisa chegar na N-ésima tábua. É garantido que a tábua inicial e a final existam (não são buracos). Em cada movimento, Pelo pode pular uma ou duas tábuas à frente, mas nunca pode pousar em uma tábua quebrada.

#Calcule de quantas formas distintas Pelo consegue chegar à N-ésima tábua. Como a resposta pode ser muito grande, retorne-a módulo 10^9 + 7. Note que a resposta pode ser 0 caso não exista nenhum caminho válido.
#Entrada:

#Dois inteiros N e M, representando o tamanho da ponte e o número de tábuas que caíram, respectivamente. Um vetor de M posições indicando o índice de cada buraco.
#Saída:

#Um inteiro indicando a quantidade de formas de chegar na N-ésima tábua, módulo 10^9 + 7.



N = 5 #tamanho da ponte 
M = 1 # numero de tabuas q cairam

buracos = [2] # vetor de buracos, onde cada elemento representa o índice de uma tábua que caiu. No exemplo, a tábua de número 2 é um buraco, ou seja, Pelo não pode pousar nela.

#função para calcular o número de maneiras de chegar na N-ésima tábua, levando em consideração os buracos
def caopelo(n, m, buracos):
    # a ideia é parecida com a sequencia de fibonacci, pq dp[i] = dp[i-1] + dp[i-2]
    modulo = 10**9 + 7 # isso serve pra evitar overflow(encher a memoria) e pra deixar o numero mais pequeno
    dp = [0] * (n + 1) # dp inicial do array, onde dp[i] representa o número de maneiras de chegar na tabua i
    dp[0] = 1  # Há uma maneira de estar na tábua inicial

    for i in range(1, n + 1): #foreach para preencher o dp, começando da tábua 1 até a tábua n
        if i in buracos:
            
            dp[i] = 0  # Tábua quebrada, não há maneiras de estar aqui
            
            else:

            dp[i] = (dp[i - 1] + (dp[i - 2] if i > 1 else 0)) % modulo # se a tábua não for um buraco, o número de maneiras de chegar nela é a soma das maneiras de chegar na tábua anterior e na tábua dois passos atrás, e depois pegamos o resultado módulo para evitar overflow

    return dp[n] #retornando o resultando da função mostrando em um print 

resultado = caopelo(N, M, buracos)
print(resultado)