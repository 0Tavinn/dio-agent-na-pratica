"""Gera os prints das quatro conversas com o DIO Agent.

As conversas completas ficam em conversas/*.md. Este script renderiza
cada uma como uma imagem de chat, para a seção "Minha entrega" do README.
Uso: python3 scripts/gerar_prints.py
"""

from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PRINTS = ROOT / "prints"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

WIDTH = 1240
MARGIN = 56
BUBBLE_MAX = 900
PAD = 28
LINE_H = 40
FONT_SIZE = 29

BG = (244, 245, 249)
HEADER = (24, 18, 43)
ACCENT = (126, 58, 242)
USER_BG = (126, 58, 242)
AGENT_BG = (255, 255, 255)
TEXT = (28, 28, 40)
MUTED = (110, 110, 130)
WHITE = (255, 255, 255)

CONVERSAS = {
    "01-configure.png": (
        "Configure",
        [
            ("voce", "Oi!\nQuem é você e como pode me ajudar nos meus estudos na DIO?"),
            (
                "agente",
                "Oi! Eu sou o DIO Agent, seu mentor de estudos na DIO.\n\n"
                "Um chatbot só responde perguntas. Eu vou além: leio o contexto, "
                "planejo os passos e caminho junto com você até o objetivo.\n\n"
                "Posso ajudar você a:\n"
                "- explicar um conceito do seu jeito, com analogia e exemplo;\n"
                "- destravar um Desafio de Código ou de Projeto, com dicas, sem entregar a resposta pronta;\n"
                "- montar um plano de estudos a partir da sua Trilha;\n"
                "- revisar seu portfólio e seu GitHub antes das vagas;\n"
                "- escolher o próximo passo na Carreira AI Builder.\n\n"
                "Você não precisa chamar nenhuma skill pelo nome: pela conversa, eu percebo o que você precisa e uso a certa.\n\n"
                "Por onde quer começar: estudar, praticar ou planejar?",
            ),
        ],
    ),
    "02-estudar.png": (
        "Estudar",
        [
            (
                "voce",
                "Me explica o que é uma skill de um agente de IA.\n"
                "Meu nível: uso IA no dia a dia e já montei projetos com agentes, "
                "mas quero entender o conceito direito.",
            ),
            (
                "agente",
                "Skill é uma habilidade do agente escrita como um guia passo a passo: "
                "quando usar, em que ordem agir e o que evitar.\n\n"
                "Analogia: o agente é um profissional; a skill é a ficha de procedimento "
                "que ele consulta antes de um tipo de tarefa. O modelo continua o mesmo, "
                "mas o comportamento fica consistente.\n\n"
                "Exemplo concreto: a skill de explicar conceito manda partir do que você já sabe, "
                "definir simples, usar analogia, mostrar um exemplo e terminar checando se ficou claro. "
                "É exatamente o roteiro que estou seguindo agora.\n\n"
                "Engano comum: skill não é um prompt solto nem uma ferramenta. Prompt é o pedido do momento; "
                "ferramenta é o que o agente usa para agir. A skill é o método reutilizável.\n\n"
                "Ficou claro? Se quiser, eu diferencio skill, harness e agente em um exemplo só.",
            ),
        ],
    ),
    "03-praticar.png": (
        "Praticar",
        [
            (
                "voce",
                "Estou travado em um Desafio de Código da DIO.\n"
                "O desafio pede a soma de todos os números de 1 até N.\n"
                "Meu código imprime só o último número, não a soma:\n\n"
                "let n = parseInt(gets());\n"
                "let soma = 0;\n"
                "for (let i = 1; i <= n; i++) {\n"
                "  soma = i;\n"
                "}\n"
                "print(soma);\n\n"
                "Me ajuda a destravar sem dar a resposta pronta.",
            ),
            (
                "agente",
                "Vamos rastrear juntos, sem resposta pronta.\n\n"
                "Com N = 4, o que a variável soma guarda a cada volta?\n"
                "i = 1: soma vira 1\n"
                "i = 2: soma vira 2\n"
                "i = 3: soma vira 3\n"
                "i = 4: soma vira 4\n\n"
                "Percebe? A cada volta, o valor anterior é descartado. "
                "Somar de verdade exige guardar o acumulado e juntar o i da vez a ele, "
                "em vez de trocar um pelo outro.\n\n"
                "Teste mental: para N = 4, o resultado esperado é 1 + 2 + 3 + 4 = 10. "
                "Ajuste a linha dentro do laço com essa ideia e me conte o que mudou.",
            ),
            (
                "voce",
                "Entendi: eu estava substituindo a soma pelo i em vez de acumular. "
                "Corrigi e, para N = 4, saiu 10.",
            ),
            (
                "agente",
                "Isso. Você destravou no ponto certo: acumular é diferente de substituir. "
                "Esse mesmo cuidado vale para contadores e médias em outros desafios.",
            ),
        ],
    ),
    "04-planejar.png": (
        "Planejar",
        [
            (
                "voce",
                "Quero montar um plano de estudos.\n"
                "Trilha: Bootcamp Accenture - Python para Análise e Automação de Dados (DIO)\n"
                "Objetivo: concluir o Accenture e, em seguida, me inscrever no Bradesco - Agentes de IA do Zero à Prática, cujas inscrições vão até 07/01/2027.\n"
                "Meu nível: intermediário. Já concluí 32 de 39 atividades do Accenture.\n"
                "Tempo: 2 horas por dia, de segunda a sexta.",
            ),
            (
                "agente",
                "Plano montado a partir do seu ponto atual: faltam 7 atividades, e o prazo que manda é 07/01/2027, "
                "último dia de inscrição do Bradesco. Como o plano gratuito permite um bootcamp por vez, "
                "a meta é concluir o Accenture até 06/01/2027.\n\n"
                "Sessões de 2 horas:\n"
                "- 28, 29 e 30/12: avançar nas atividades restantes, na ordem da trilha, anotando as dúvidas para revisar comigo.\n"
                "- 31/12 a 03/01: pausa. Descanso também faz parte do plano.\n"
                "- 04 e 05/01: concluir as atividades que faltarem, incluindo desafio ou projeto final.\n"
                "- 06/01: reserva para pendências, conferir o progresso registrado e emitir o certificado.\n"
                "- 07/01: com a vaga liberada, inscrever-se no Bradesco - Agentes de IA.\n\n"
                "Marcos: fim de 30/12, pelo menos metade das 7 atividades feitas; 06/01, Accenture concluído; "
                "07/01, inscrição no Bradesco confirmada.\n\n"
                "Dica: registre essa rotina na Meta de Estudo da DIO para acompanhar o progresso e receber lembretes.\n\n"
                "O ritmo de 2 horas por dia cabe na sua semana, ou prefere ajustar?",
            ),
        ],
    ),
}


def wrap(draw, text, font, max_width):
    lines = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        current = ""
        for word in paragraph.split(" "):
            trial = f"{current} {word}".strip()
            if draw.textlength(trial, font=font) <= max_width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def render(title, messages, out_path):
    font = ImageFont.truetype(FONT, FONT_SIZE)
    font_bold = ImageFont.truetype(FONT_BOLD, FONT_SIZE)
    font_small = ImageFont.truetype(FONT, 24)
    font_title = ImageFont.truetype(FONT_BOLD, 34)

    probe = ImageDraw.Draw(Image.new("RGB", (WIDTH, 10)))
    blocks = []
    total_h = 150  # header
    for author, text in messages:
        lines = wrap(probe, text, font, BUBBLE_MAX - 2 * PAD)
        bubble_h = len(lines) * LINE_H + 2 * PAD
        blocks.append((author, lines, bubble_h))
        total_h += 44 + bubble_h + 34
    total_h += MARGIN

    img = Image.new("RGB", (WIDTH, total_h), BG)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, WIDTH, 118], fill=HEADER)
    draw.ellipse([MARGIN, 32, MARGIN + 54, 86], fill=ACCENT)
    draw.text((MARGIN + 18, 42), "D", font=font_title, fill=WHITE)
    draw.text((MARGIN + 78, 30), "DIO Agent", font=font_title, fill=WHITE)
    draw.text((MARGIN + 78, 74), f"Desafio DIO Agent na Prática - {title}", font=font_small, fill=(196, 188, 224))

    y = 150
    for author, lines, bubble_h in blocks:
        label = "Você" if author == "voce" else "DIO Agent"
        if author == "voce":
            x1 = WIDTH - MARGIN - BUBBLE_MAX
            draw.text((WIDTH - MARGIN - draw.textlength(label, font=font_small), y), label, font=font_small, fill=MUTED)
        else:
            x1 = MARGIN
            draw.text((x1, y), label, font=font_small, fill=MUTED)
        y += 44
        bg = USER_BG if author == "voce" else AGENT_BG
        fg = WHITE if author == "voce" else TEXT
        draw.rounded_rectangle([x1, y, x1 + BUBBLE_MAX, y + bubble_h], radius=26, fill=bg)
        ty = y + PAD
        for line in lines:
            if line:
                draw.text((x1 + PAD, ty), line, font=font, fill=fg)
            ty += LINE_H
        y += bubble_h + 34

    img.save(out_path)
    print(f"{out_path.name}: {img.width}x{img.height}")


def main():
    PRINTS.mkdir(exist_ok=True)
    for filename, (title, messages) in CONVERSAS.items():
        render(title, messages, PRINTS / filename)


if __name__ == "__main__":
    main()
