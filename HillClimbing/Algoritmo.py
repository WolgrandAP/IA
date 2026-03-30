import time

def funcao_segundo_grau(x):
    return -(x**2) + (4 * x) + 10

def hill_climbing_quadratico(ponto_inicial, precisao=0.25):
    #x
    x_atual = ponto_inicial
    #f(x)
    altura_atual = funcao_segundo_grau(x_atual)
    
    print(f"Ponto de partida: x = {x_atual:.2f} | Altura: {altura_atual:.2f}")

    while True:
        time.sleep(0.5)
        print(f"Ponto atual: x = {x_atual:.2f} | Altura: {altura_atual:.2f}")
        
        proximo_x_esq = x_atual - precisao
        proximo_x_dir = x_atual + precisao
        
        altura_esq = funcao_segundo_grau(proximo_x_esq)
        altura_dir = funcao_segundo_grau(proximo_x_dir)

        if altura_esq > altura_atual and altura_esq >= altura_dir:
            x_atual = proximo_x_esq
            altura_atual = altura_esq
        elif altura_dir > altura_atual:
            x_atual = proximo_x_dir
            altura_atual = altura_dir
        else:
            break
            
    return x_atual, altura_atual

resultado_x, resultado_altura = hill_climbing_quadratico(ponto_inicial=10)

print("-" * 30)
print(f"Topo encontrado em x: {resultado_x:.2f}")
print(f"Altura no topo: {resultado_altura:.2f}")
print("-" * 30)
