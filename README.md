# 🐍 The Hash Cracker
![Kali Linux](https://img.shields.io/badge/Kali_Linux-557C94?style=flat-square&logo=kalilinux&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-000000?style=flat-square&logo=protonvpn&logoColor=white)
![Hash](https://img.shields.io/badge/Hash-Cryptography-005571?style=flat-square&logo=keepassxc&logoColor=white)
![OffSec](https://img.shields.io/badge/OffSec-EF1A2D?style=flat-square&logo=hackthebox&logoColor=white)

- Ferramenta de força bruta de hashes (Dictionary Attack) escrita em Python, interagindo diretamente com a biblioteca C nativa do Linux (`libcrypt`).<br>
- Para usos em CTFs ou laboratórios. <br>


## 📝 Sobre o Projeto

- Este projeto foi desenvolvido como parte dos meus estudos em **Cibersegurança e Segurança Ofensiva**. O objetivo principal foi portar um código legado de **C** para **Python**, mantendo a interação de baixo nível com o sistema operacional.

- Diferente de scripts comuns que usam bibliotecas como `hashlib`, este projeto utiliza o módulo `ctypes` para carregar a **`libcrypt.so`** do sistema Linux. Isso permite que o script suporte nativamente qualquer algoritmo de hash suportado pelo sistema operacional (MD5, SHA-256, SHA-512 e o moderno **Yescrypt**), mesmo em versões recentes do Python (3.13+) onde o módulo `crypt` foi removido.

## 🚀 Funcionalidades

* **Interoperabilidade Python-C:** Utiliza `ctypes` para chamar funções da API do Linux.
* **Suporte Universal:** Suporta qualquer hash que o sistema Linux suporte (MD5, SHA-512, Yescrypt/Blowfish).
* **Compatibilidade:** Funciona em Python 3.x, incluindo versões mais recentes (3.13+) que removeram a lib `crypt` padrão.
* **Interface Visual:** Feedback colorido e limpo para facilitar a leitura durante os testes.

## 🛠️ Pré-requisitos

* Sistema Operacional **Linux** (Kali, Ubuntu, Debian, etc.) - *Necessário pois utiliza a `libcrypt.so` nativa.*
* Python 3.x instalado.
* Uma wordlist (ex: `rockyou.txt` ou uma customizada).

## ⚙️ Como Usar

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/LucasBragaCyber/TheHashCracker.git
    cd TheHashCracker
    ```

2.  **Execute o script fornecendo a wordlist:**
    ```bash
    python3 TheHashCracker wordlist.txt
    ```

3.  **Insira os dados solicitados:**
- **Hash Alvo:** O hash completo que você deseja quebrar.
- **Salt:** O prefixo do hash (ex: `$1$salt$` para MD5 ou `$y$salt$` para Yescrypt).
<br>

> **Dica:** Em sistemas Linux modernos, você pode colar o **hash completo** no campo "Salt", pois a função `crypt` extrai automaticamente o salt e o algoritmo da string.

### Exemplo de Execução (MD5)

```bash
[*] Digite o Hash completo: $1$salt$q01iXnSJllpjaYzxjRP7r0
[*] Digite o Salt: $1$salt$

[*] Iniciando ataque de dicionário...
[*] Alvo: $1$salt$q01iXnSJllpjaYzxjRP7r0

Testando: segredo...
[+] SENHA ENCONTRADA: segredo
[+] Hash gerado: $1$salt$q01iXnSJllpjaYzxjRP7r0
```
---

## 🧠 Como Funciona

- O script opera através de um Ataque de Dicionário:

1. Lê uma palavra da wordlist.
2. Carrega a biblioteca dinâmica libcrypt.so usando ctypes.CDLL.
3. Invoca a função crypt(palavra, salt) diretamente em C.
4. Compara o hash resultante com o hash alvo.
5. Se coincidir o hash e salt da Wordlist com o valor fornecido, então encontramos a senha.

### 💻 Demonstração
1.  Demonstração com hash MD5:
![Demonstração - MD5](assets/demo-md5.jpg)

2. Demonstração com YesCrypt
![Demonstração - YesCrypt](assets/demo-yescrypt.jpg)

---

## ⚠️ Disclaimer

- Este software foi desenvolvido para fins puramente educacionais e de pesquisa. O uso desta ferramenta contra sistemas que você não possui permissão explícita para testar além de antiético, é ilegal.
- Utilize com responsabilidade.

---

## 👤 Autor
- Feito por **Lucas Bragagnolo** 🛡️

---