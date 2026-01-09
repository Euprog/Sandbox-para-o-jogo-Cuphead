import subprocess
import os
from pathlib import Path

def run_final_sandbox(script_name):
    # Caminhos base
    game_dir = Path(__file__).parent.absolute()
    save_data_path = game_dir / "persistent_data"
    
    # Garante a existencia da pasta de saves
    if not save_data_path.exists():
        save_data_path.mkdir()

    # Identificacao de usuario para o som
    uid = os.getuid()
    runtime_dir = os.environ.get("XDG_RUNTIME_DIR", f"/run/user/{uid}")
    pulse_socket = f"{runtime_dir}/pulse/native"

    bwrap_command = [
        "bwrap",
        # Sistema de arquivos basico (Apenas Leitura)
        "--ro-bind", "/usr", "/usr",
        "--ro-bind", "/lib", "/lib",
        "--ro-bind", "/lib64", "/lib64",
        "--ro-bind", "/bin", "/bin",
        "--ro-bind", "/etc", "/etc",
        "--ro-bind", "/sys", "/sys",
        "--proc", "/proc",
        "--dev", "/dev",
        
        # 1. Joystick e Dispositivos de Entrada
        "--dev-bind", "/dev/input", "/dev/input",
        "--ro-bind", "/run/udev", "/run/udev",
        
        # 2. Isolamento de Rede e Processos
        "--unshare-all",
        "--new-session",
        "--hostname", "sandbox-pc",
        
        # 3. Persistencia de Saves e Home Falsa
        "--dir", "/home/sandbox",
        "--bind", str(save_data_path), "/home/sandbox",
        "--setenv", "HOME", "/home/sandbox",
        
        # 4. Limpeza de RAM temporaria
        "--tmpfs", "/tmp",
        "--tmpfs", "/run/user",
        
        # 5. Audio (PulseAudio/PipeWire)
        "--ro-bind", pulse_socket, pulse_socket,
        "--setenv", "PULSE_SERVER", f"unix:{pulse_socket}",
        "--ro-bind-try", "/etc/machine-id", "/etc/machine-id",
        
        # 6. Graficos e Aceleracao de Hardware (GPU)
        "--setenv", "DISPLAY", os.environ.get("DISPLAY", ":0"),
        "--ro-bind", "/tmp/.X11-unix", "/tmp/.X11-unix",
        "--dev-bind", "/dev/dri", "/dev/dri",
        
        # 7. Pasta do Jogo e Execucao
        "--ro-bind", str(game_dir), "/app",
        "--chdir", "/app",
        "sh", f"./{script_name}"
    ]

    print("Iniciando ambiente seguro...")
    print("Controle: Ativo | GPU: Ativa | Audio: Ativo | Rede: Bloqueada")

    try:
        subprocess.run(bwrap_command, check=True)
    except Exception as e:
        print(f"Erro ao iniciar sandbox: {e}")

if __name__ == "__main__":
    # Verifique se o start.sh tem permissao de execucao (chmod +x start.sh)
    run_final_sandbox("start.sh")
