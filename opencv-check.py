import cv2
import pyautogui
import os
import sys
import time

LIMIAR_ROSTO_PX = 200   # largura mínima do rosto em pixels para ativar (~1 metro)
COOLDOWN_SEG   = 10     # segundos entre ativações


def abrir_terminal_hacker():
    if sys.platform == "win32":
        os.system('start cmd /k "color 0a & echo [CRITICO] Recompilando o Kernel... & tree C:\\"')
    elif sys.platform == "darwin":
        os.system("""osascript -e 'tell app "Terminal" to do script "echo [CRITICO] Recompilando o Kernel... && find / 2>/dev/null"'""")
    else:
        for terminal in ["gnome-terminal", "xterm", "konsole"]:
            if os.system(f"which {terminal} > /dev/null 2>&1") == 0:
                os.system(f'{terminal} -- bash -c "echo [CRITICO] Recompilando o Kernel... && find / 2>/dev/null" &')
                break


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Erro: não foi possível acessar a webcam.")
        sys.exit(1)

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    modo_hacker_ativo  = False
    tempo_ultima_ativacao = 0

    print("Firewall Humano Ativado. Monitorando o perimetro...")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Erro: falha ao capturar frame.")
                break

            gray  = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            agora = time.time()

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                if w > LIMIAR_ROSTO_PX and not modo_hacker_ativo and (agora - tempo_ultima_ativacao > COOLDOWN_SEG):
                    print("AMEACA DETECTADA! O RH esta proximo. Iniciando Protocolo...")
                    pyautogui.hotkey('win', 'd') if sys.platform == "win32" else pyautogui.hotkey('super', 'd')
                    time.sleep(0.5)
                    abrir_terminal_hacker()
                    modo_hacker_ativo     = True
                    tempo_ultima_ativacao = agora

            if modo_hacker_ativo and (agora - tempo_ultima_ativacao > COOLDOWN_SEG):
                modo_hacker_ativo = False

            cv2.imshow('Radar Anti-Social', frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
