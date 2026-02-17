import sys
import os
import ctypes
import ctypes.util

# Cores para o terminal (ANSI escape codes)
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def system_crypt(word, salt):
    try:
        # Encontra a biblioteca C de criptografia no sistema (libcrypt.so)
        lib_path = ctypes.util.find_library("crypt")
        if not lib_path:
            # Fallback comum em sistemas Linux. Pega emprestado a ferramenta de criptografia do Linux
            lib_path = "libcrypt.so.1"
        
        lib = ctypes.CDLL(lib_path)
        
        # Define os tipos de entrada (char*) e saída (char*)
        lib.crypt.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
        lib.crypt.restype = ctypes.c_char_p
        
        # Chama a função C, convertendo strings Python para bytes (encode) e voltando (decode)
        # Pois C trabalha com bytes brutos na memória
        result = lib.crypt(word.encode('utf-8'), salt.encode('utf-8'))
        
        if result:
            return result.decode('utf-8')
        return None
    except Exception as e:
        print(f"Erro ao acessar libcrypt: {e}")
        return None

def banner():
    print(f"{YELLOW}")
    print("=" * 40)
    print("        | THE HASH CRACKER |     ")
    print("=" * 40)
    print(f"{RESET}")

def main():
    banner()

    # Verificação dos argumentos
    if len(sys.argv) < 2:
        print(f"{RED}[!] Uso: python3 {sys.argv[0]} <WORDLIST>{RESET}")
        sys.exit(1)

    wordlist_arq = sys.argv[1]

    # Verificando se o arquivo existe antes de tentar abrir
    if not os.path.exists(wordlist_arq):
        print(f"{RED}[!] Erro: Arquivo '{wordlist_arq}' não encontrado.{RESET}")
        sys.exit(1)

    # Dicas de uso
    print(f"{GREEN}Dica: O hash é tudo entre o primeiro ':' e o segundo ':'")
    print(f"{YELLOW}Exemplo 1 - YESCRYPT: $y$j9T$SvCcg.7ZyN.yMuXO7um/L1$dzmvKkxLJIa60GRbpkNgs.53jRqk/bhiQw7WLb/j9v8")
    print(f"{YELLOW}Exemplo 2 - MD5: $1$salt$q01iXnSJllpjaYzxjRP7r0{RESET}\n")
    
    # Entradas do usuário
    alvo_hash = input(f"[*] Digite o Hash completo: ").strip()
    alvo_salt = input(f"[*] Digite o Salt OU o hash completo: ").strip()
    
    print(f"\n{YELLOW}[*] Iniciando ataque de dicionário...{RESET}")
    print(f"{YELLOW}[*] Alvo: {alvo_hash}{RESET}\n")

    found = False
    
    try:
        with open(wordlist_arq, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                # Remove espaços em branco e quebras de linha
                password = line.strip()
                
                # Pula linhas vazias
                if not password:
                    continue

                # Calcula o hash usando a senha atual e o salt fornecido
                try:
                    hash_gerado = system_crypt(password, alvo_salt)
                except Exception as e:
                    print(f"{RED}[!] Erro ao gerar hash: {e}{RESET}")
                    break

                # Feedback visual (opcional: pode ser removido para mais velocidade em listas grandes)
                # O '\r' faz o cursor voltar ao início da linha, criando um efeito de atualização e não poluindo o terminal
                sys.stdout.write(f"\rTestando: {password:<20}")
                sys.stdout.flush()

                if hash_gerado == alvo_hash:
                    sys.stdout.write("\n") # Pula linha para não sobrescrever
                    print(f"\n{GREEN}[+] SENHA ENCONTRADA: {password}{RESET}")
                    print(f"{GREEN}[+] Hash gerado: {hash_gerado}{RESET}")
                    found = True
                    break
        
        if not found:
            sys.stdout.write("\n")
            print(f"\n{RED}[-] Senha não encontrada na wordlist fornecida.{RESET}")

    except KeyboardInterrupt:
        print(f"\n\n{RED}[!] Operação interrompida pelo usuário.{RESET}")
        sys.exit(0)

if __name__ == "__main__":
    main()