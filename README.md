# Bwrap Game Launcher

Um wrapper em Python desenvolvido para executar jogos ou binários Linux dentro de um ambiente isolado (sandbox) utilizando o **Bubblewrap** (bwrap). 

Este projeto tem como objetivo principal mitigar riscos de segurança ao executar softwares de fontes externas, garantindo o isolamento total de rede, proteção contra modificações no sistema operacional e invisibilidade de arquivos pessoais do usuário.

## Funcionalidades de Segurança

| Recurso | Mecanismo | Objetivo |
| :--- | :--- | :--- |
| **Isolamento de Rede** | unshare-all | Impede qualquer comunicação externa (Network Unreachable). |
| **Integridade do Host** | ro-bind | Monta diretórios do sistema (/usr, /lib, /bin) como Somente Leitura. |
| **Proteção de Dados** | tmpfs no /home | Cria uma pasta pessoal volátil em RAM; sua /home real fica invisível. |
| **Sessão Protegida** | new-session | Isola a sessão do terminal para evitar injeção de comandos (TIOCSTI). |
| **Ocultação de Identidade** | hostname | Define um nome de host genérico para evitar fingerprinting do hardware. |



## Suporte a Hardware e Persistência

* **Aceleração de Hardware (GPU):** Utiliza mapeamento do /dev/dri e /run/udev para permitir renderização via GPU, evitando alto consumo de CPU por renderização via software.
* **Áudio:** Integração com servidores de som PulseAudio ou PipeWire via mapeamento de socket.
* **Persistência de Saves:** Mapeia um diretório local específico (persistent_data) como a HOME do processo, permitindo salvar o progresso sem expor arquivos do host.
* **Suporte a Joystick:** Mapeamento de dispositivos em /dev/input para detecção automática de gamepads.

## Pré-requisitos

É necessário ter o Bubblewrap e o interpretador Python instalados no sistema host:

```bash
sudo apt update
sudo apt install bubblewrap python3
