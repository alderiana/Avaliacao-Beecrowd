import sys

def main():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return

    primeira_linha = input_data[0].split()
    n = int(primeira_linha[0])
    t = int(primeira_linha[1])
    
    alunos = []
    
    for i in range(n):
            linha = input_data[i + 1].split()
            nome = linha[0]
            habilidade = int(linha[1])
            alunos.append((nome, habilidade))
    
    alunos.sort(key=lambda x: x[1], reverse=True)
    
    times = [[] for _ in range(t)]
    
    for i in range(n):
        times[i % t].append(alunos[i][0])
        
    for i in range(t):
        print(f"Time {i + 1}")
        
        times[i].sort()
        
        for jogador in times[i]:
            print(jogador)
            
        print()

if __name__ == "__main__":
    main()
