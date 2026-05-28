import random

tamanho = 20

terreno = [random.randint(0, 100) for _ in range(tamanho)]
print(f"Terreno: {terreno}")

pos_atual = random.randint(0, tamanho - 1)
valor_atual = terreno[pos_atual]
print(f"\nPosição inicial: {pos_atual} (Valor: {valor_atual})\n")

while True:
    print(f"Posição atual: {pos_atual} (Valor: {valor_atual})")
    
    esquerda = pos_atual - 1 if pos_atual - 1 >= 0 else None
    direita = pos_atual + 1 if pos_atual + 1 < tamanho else None
    
    vizinho_esquerda = terreno[esquerda] if esquerda is not None else None
    vizinho_direita = terreno[direita] if direita is not None else None
    
    melhores_vizinhos = []
    if vizinho_esquerda is not None:
        melhores_vizinhos.append((vizinho_esquerda, esquerda, 'esquerda'))
    if vizinho_direita is not None:
        melhores_vizinhos.append((vizinho_direita, direita, 'direita'))

    melhor_vizinho = max(melhores_vizinhos, key=lambda x: x[0]) if melhores_vizinhos else (None, None, None)
    
    if melhor_vizinho[0] is not None and melhor_vizinho[0] > valor_atual:
        if melhor_vizinho[2] == 'esquerda':
            print("Subindo para a esquerda")
            pos_atual = esquerda
            valor_atual = terreno[pos_atual]
        else:
            print("Subindo para a direita")
            pos_atual = direita
            valor_atual = terreno[pos_atual]
    else:
        print("Parou - ótimo local atingido")
        break

valor_otimo_local = valor_atual
valor_global = max(terreno)
print(f"\nValor encontrado pelo agente: {valor_otimo_local}")
print(f"Valor máximo global: {valor_global}")

if valor_otimo_local == valor_global:
    print("O agente encontrou o ótimo global.")
else:
    print("O agente ficou preso em um ótimo local.")