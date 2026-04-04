import random
import sys
import os
import time

CAUSAS = [
    "Deadlock",
    "Race Condition",
    "Memory Leak",
    "Cache Stampede",
    "N+1 Query",
    "Thundering Herd",
    "Split Brain",
    "Hot Partition",
    "Clock Skew",
    "Buffer Overflow",
    "Latência Quântica",
    "Cascata de Falhas",
    "Fragmentação de Heap",
    "Dirty Read Transacional",
    "Starvation de Threads",
    "Backpressure não tratado",
    "Índice desatualizado",
    "Poison Pill no consumer",
    "Connection Pool Exhaustion",
    "Flip-flop de Liderança",
]

SISTEMAS = [
    "cluster do Kubernetes",
    "pipeline do Kafka",
    "replica set do MongoDB",
    "shard do Elasticsearch",
    "nó primário do Redis",
    "VPC da AWS",
    "Service Mesh do Istio",
    "Load Balancer da camada 7",
    "CDN de edge computing",
    "orquestrador de containers",
    "broker de mensageria",
    "API Gateway do Kong",
    "namespace de produção",
    "camada de persistência distribuída",
    "circuit breaker do Hystrix",
    "proxy reverso do Nginx",
    "scheduler do cron distribuído",
    "data lake da camada bronze",
]

EFEITOS = [
    "gargalo de I/O",
    "degradação de throughput",
    "spike de latência",
    "OOM Kill em cascata",
    "timeout generalizado",
    "saturação de CPU",
    "inconsistência eventual",
    "perda de idempotência",
    "fragmentação de rede",
    "indisponibilidade parcial",
    "reprocessamento duplicado",
    "anomalia de consistência",
    "storm de retentativas",
    "colisão de checksum",
    "desbalanceamento de partições",
]

CONTEXTOS = [
    "camada de autenticação",
    "pipeline de dados",
    "módulo de pagamentos",
    "serviço de notificações",
    "integração com legado",
    "camada de cache distribuído",
    "fluxo de onboarding",
    "worker assíncrono",
    "camada de orquestração",
    "serviço de relatórios",
    "domínio de pedidos",
    "infraestrutura multi-region",
    "camada de observabilidade",
    "bounded context financeiro",
]

SOLUCOES = [
    "incrementar o número de réplicas",
    "realizar um tuning do garbage collector",
    "aplicar backoff exponencial com jitter",
    "reindexar os shards afetados",
    "implementar circuit breaker no client",
    "executar um rolling restart controlado",
    "ajustar o connection pool para o novo SLA",
    "realizar cache warming preventivo",
    "ativar o modo de degradação graciosa",
    "rever a estratégia de particionamento",
    "escalar horizontalmente o tier afetado",
    "aplicar uma hotfix via feature flag",
    "reconfigurar os limites de timeout",
    "realizar purge seletivo do cache L2",
    "propor uma spike de investigação no próximo sprint",
]

RESPONSAVEIS = [
    "um comportamento não-determinístico do ambiente",
    "uma interação inesperada entre microsserviços",
    "uma mudança silenciosa na infraestrutura",
    "um edge case não coberto pelos testes de integração",
    "uma dependência transitiva desatualizada",
    "um pico atípico de carga fora da janela de previsão",
    "um bug upstream no provider de cloud",
    "uma configuração aplicada no deploy anterior",
]

TEMPLATES_ATRASO = [
    "Atrasamos porque houve um(a) {causa} no {sistema}, causando {efeito} na {contexto}. A solução adotada foi {solucao}.",
    "A entrega foi impactada por um(a) {causa} identificado(a) no {sistema}. Isso gerou {efeito} no(a) {contexto}, exigindo que a equipe priorizasse {solucao}.",
    "O atraso foi ocasionado por {responsavel}, especificamente um(a) {causa} que propagou {efeito} pelo {sistema}.",
    "Durante o ciclo de entrega, detectamos um(a) {causa} na {contexto}, amplificado(a) pelo {sistema}. Procedemos com {solucao} para mitigação.",
    "A complexidade inerente ao {sistema} expôs um(a) {causa} latente, resultando em {efeito}. A task foi re-estimada após análise de {responsavel}.",
]

TEMPLATES_LENTIDAO = [
    "A lentidão observada é resultado de {efeito} causado por um(a) {causa} no {sistema}. Recomendamos {solucao} como medida imediata.",
    "O sistema está operando com performance degradada devido a {responsavel}. A causa raiz foi um(a) {causa} no {sistema} gerando {efeito}.",
    "Identificamos {efeito} no(a) {contexto} causado(a) por um(a) {causa}. O {sistema} está sob investigação e a ação corretiva envolve {solucao}.",
    "A degradação de performance é explicada por um(a) {causa} que gerou {efeito} na {contexto}. Estamos aplicando {solucao}.",
]

TEMPLATES_BUG = [
    "O comportamento inesperado foi causado por {responsavel}. Tecnicamente, um(a) {causa} no {sistema} produziu {efeito} na {contexto}.",
    "O bug reportado é resultado de {efeito} provocado por um(a) {causa} durante a comunicação entre o {sistema} e a {contexto}.",
    "Após análise forense do(a) {contexto}, identificamos {responsavel} como vetor principal. A manifestação foi um(a) {causa} com sintoma de {efeito}.",
    "O incidente foi causado por {responsavel}. A {causa} no {sistema} criou uma janela de falha na {contexto}. Aplicamos {solucao} como contenção.",
]

CATEGORIAS = {
    "atraso":   ("PARECER DE ATRASO",   TEMPLATES_ATRASO),
    "lentidão": ("PARECER DE LENTIDÃO", TEMPLATES_LENTIDAO),
    "bug":      ("PARECER DE BUG",       TEMPLATES_BUG),
}

CATEGORIA_ORDEM = list(CATEGORIAS.keys())

BOLD  = '\033[1m'
RED   = '\033[0;31m'
GREEN = '\033[0;32m'
CYAN  = '\033[0;36m'
YELLOW= '\033[1;33m'
DIM   = '\033[2m'
NC    = '\033[0m'


def gerar_parecer(categoria):
    _, templates = CATEGORIAS[categoria]
    template = random.choice(templates)
    return template.format(
        causa       = random.choice(CAUSAS),
        sistema     = random.choice(SISTEMAS),
        efeito      = random.choice(EFEITOS),
        contexto    = random.choice(CONTEXTOS),
        solucao     = random.choice(SOLUCOES),
        responsavel = random.choice(RESPONSAVEIS),
    )


def copiar_clipboard(texto):
    try:
        if sys.platform == "win32":
            import subprocess
            subprocess.run(["clip"], input=texto.encode(), check=True)
            return True
        elif sys.platform == "darwin":
            import subprocess
            subprocess.run(["pbcopy"], input=texto.encode(), check=True)
            return True
        else:
            import subprocess
            for cmd in [["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]]:
                try:
                    subprocess.run(cmd, input=texto.encode(), check=True, capture_output=True)
                    return True
                except FileNotFoundError:
                    continue
    except Exception:
        pass
    return False


def exibir_cabecalho():
    print(f"\n{BOLD}{CYAN}{'═'*62}{NC}")
    print(f"{BOLD}{CYAN}     MATUTO-AI — GERADOR DE MIGUÉ ARQUITETURAL v1.0{NC}")
    print(f"{BOLD}{CYAN}{'═'*62}{NC}")
    print(f"  {DIM}Emitindo Pareceres Técnicos de Alta Complexidade™{NC}")
    print(f"  {DIM}[ENTER] Novo parecer  [C] Copiar  [N] Mudar contexto  [Q] Sair{NC}")
    print(f"{BOLD}{CYAN}{'─'*62}{NC}\n")


def exibir_parecer(parecer, titulo, indice):
    print(f"\n{YELLOW}{BOLD}  #{indice:03d} — {titulo}{NC}")
    print(f"{BOLD}  {'─'*58}{NC}")

    palavras = parecer.split()
    linha    = "  "
    for palavra in palavras:
        if len(linha) + len(palavra) + 1 > 60:
            print(f"{GREEN}{linha}{NC}")
            linha = "  " + palavra + " "
        else:
            linha += palavra + " "
    if linha.strip():
        print(f"{GREEN}{linha}{NC}")

    print(f"{BOLD}  {'─'*58}{NC}")
    print(f"  {DIM}Confiança técnica: {'█' * random.randint(7,10)}{'░' * (10 - random.randint(7,10))} | "
          f"Nível de bullshit: {'▓' * random.randint(7,10)}{NC}")


def input_char():
    if sys.platform == "win32":
        import msvcrt
        ch = msvcrt.getwch()
        return ch.lower()
    else:
        import tty, termios
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        return ch.lower()


def main():
    cat_idx  = 0
    indice   = 1
    ultimo   = ""

    exibir_cabecalho()

    cat_nome              = CATEGORIA_ORDEM[cat_idx]
    titulo, _             = CATEGORIAS[cat_nome]
    print(f"  Contexto atual: {BOLD}{titulo}{NC}  {DIM}(pressione N para mudar){NC}\n")

    try:
        while True:
            print(f"  {DIM}» {NC}", end="", flush=True)
            ch = input_char()
            print()

            if ch in ("q", "\x03"):
                print(f"\n  {CYAN}Pareceres encerrados. Boa sorte na reunião.{NC}\n")
                break

            elif ch == "n":
                cat_idx  = (cat_idx + 1) % len(CATEGORIA_ORDEM)
                cat_nome = CATEGORIA_ORDEM[cat_idx]
                titulo, _ = CATEGORIAS[cat_nome]
                print(f"\n  {YELLOW}Contexto alterado para: {BOLD}{titulo}{NC}\n")

            elif ch == "c":
                if ultimo:
                    ok = copiar_clipboard(ultimo)
                    if ok:
                        print(f"  {GREEN} Parecer copiado para o clipboard. Cole no Teams com confiança.{NC}\n")
                    else:
                        print(f"  {YELLOW} Clipboard indisponível. Copie manualmente:{NC}")
                        print(f"  {DIM}{ultimo}{NC}\n")
                else:
                    print(f"  {DIM}Gere um parecer primeiro.{NC}\n")

            elif ch in ("\r", "\n", " "):
                parecer = gerar_parecer(cat_nome)
                ultimo  = parecer
                exibir_parecer(parecer, titulo, indice)
                indice += 1
                print()

    except KeyboardInterrupt:
        print(f"\n\n  {CYAN}Saindo. Que os deuses de negócios tenham piedade.{NC}\n")


if __name__ == "__main__":
    main()
