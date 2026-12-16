
# ARA 150 — Corpo em Movimento: núcleo (postura, mobilidade, exercícios).
# Conteúdo educacional para iniciantes; não substitui orientação profissional.
from collections import OrderedDict

OBJETIVOS = ("mobilidade", "postura", "alongamento", "energia")
NIVEIS = {"iniciante": 0.8, "intermediario": 1.0, "avancado": 1.25}
TRANSICAO_S = 10
RESSALVA = ("Conteúdo educacional para iniciantes. Pare se doer, respeite "
            "seus limites e procure um profissional de saúde ou educação "
            "física se tiver dor, lesão ou condição clínica.")

# nome, regiao, tipo, segundos-base, intensidade(1-3), objetivos, instrucao, cuidado
_CATALOGO = [
    ("Respiração diafragmática", "tronco", "respiração", 60, 1, ("postura", "alongamento"),
     "Inspire pelo nariz expandindo a barriga; expire devagar pela boca.", "Sem forçar o ar."),
    ("Gato-vaca", "coluna", "mobilidade", 45, 1, ("mobilidade", "postura", "alongamento"),
     "De quatro apoios, alterne arredondar e arquear as costas devagar.", "Movimento pequeno e sem dor."),
    ("Rotação torácica", "coluna", "mobilidade", 40, 1, ("mobilidade", "postura"),
     "Sentado, gire o tronco para cada lado com os braços cruzados.", "Quadril parado, giro suave."),
    ("Círculos de ombro", "ombros", "mobilidade", 30, 1, ("mobilidade", "postura", "energia"),
     "Círculos amplos para trás, depois para frente.", "Longe das orelhas, sem tensão."),
    ("Alongamento de pescoço", "pescoço", "alongamento", 40, 1, ("alongamento", "postura"),
     "Incline a cabeça para cada lado, mão só apoia, sem puxar.", "Nunca force o pescoço."),
    ("Abertura de peito na parede", "ombros", "alongamento", 40, 1, ("alongamento", "postura"),
     "Antebraço na parede, gire o corpo até sentir o peito abrir.", "Alongamento leve, sem formigar."),
    ("Ponte de glúteos", "quadril", "força leve", 45, 2, ("postura", "energia"),
     "Deitado, pés no chão, eleve o quadril e desça devagar.", "Não arqueie demais a lombar."),
    ("Flexor de quadril ajoelhado", "quadril", "alongamento", 50, 1, ("alongamento", "mobilidade"),
     "Um joelho no chão, avance o quadril até alongar a frente da coxa.", "Use almofada sob o joelho."),
    ("90/90 de quadril", "quadril", "mobilidade", 50, 2, ("mobilidade",),
     "Sentado, joelhos a 90 graus, troque de lado girando as pernas.", "Mãos no chão ajudam no equilíbrio."),
    ("Agachamento na cadeira", "pernas", "força leve", 45, 2, ("energia", "postura"),
     "Sente e levante da cadeira sem usar as mãos, devagar.", "Joelhos alinhados com os pés."),
    ("Elevação de panturrilha", "pernas", "força leve", 40, 1, ("energia", "mobilidade"),
     "Suba na ponta dos pés apoiado na parede e desça devagar.", "Amplitude confortável."),
    ("Alongamento de panturrilha", "pernas", "alongamento", 40, 1, ("alongamento", "mobilidade"),
     "Pé atrás, calcanhar no chão, incline até alongar.", "Sem quicar."),
    ("Marcha no lugar", "corpo todo", "energia", 60, 2, ("energia",),
     "Marche elevando os joelhos em ritmo confortável.", "Respire pelo nariz se der."),
    ("Polichinelo sem salto", "corpo todo", "energia", 45, 2, ("energia",),
     "Afaste uma perna de cada vez abrindo os braços.", "Versão sem impacto."),
    ("Prancha inclinada", "tronco", "força leve", 40, 2, ("postura", "energia"),
     "Mãos na parede ou mesa firme, corpo reto, segure.", "Pare se a lombar reclamar."),
    ("Dead bug (inseto morto)", "tronco", "força leve", 50, 2, ("postura",),
     "Deitado, estenda braço e perna opostos alternando.", "Lombar colada no chão."),
    ("Mobilidade de tornozelo", "pernas", "mobilidade", 35, 1, ("mobilidade",),
     "Joelho avança sobre o pé sem levantar o calcanhar.", "Dos dois lados."),
    ("Punhos e dedos", "braços", "mobilidade", 30, 1, ("mobilidade", "alongamento"),
     "Círculos de punho e abertura/fechamento dos dedos.", "Ideal para quem digita muito."),
]
EXERCICIOS = [dict(id=i + 1, nome=n, regiao=r, tipo=t, segundos=s, intensidade=k,
                   objetivos=list(o), instrucao=ins, cuidado=c)
              for i, (n, r, t, s, k, o, ins, c) in enumerate(_CATALOGO)]

POSTURA_ITENS = OrderedDict([
    ("pes_no_chao", ("Pés apoiados no chão (ou apoio)", 15, "Ajuste a cadeira ou use um apoio para os pés.")),
    ("joelhos_90", ("Joelhos perto de 90 graus", 10, "Suba ou desça o assento até o joelho ficar confortável.")),
    ("lombar_apoiada", ("Lombar encostada no apoio", 20, "Encoste a lombar; uma almofada pequena ajuda.")),
    ("tela_na_altura", ("Topo da tela na altura dos olhos", 20, "Eleve o monitor/notebook com livros ou suporte.")),
    ("cotovelos_90", ("Cotovelos perto de 90 graus", 15, "Aproxime o teclado e relaxe os ombros.")),
    ("pausas", ("Pausas para levantar a cada hora", 20, "Levante e caminhe 2 minutos a cada hora sentado.")),
])


def _validar(objetivo, minutos, nivel, semana):
    if objetivo not in OBJETIVOS:
        raise ValueError("objetivo deve ser um de: " + ", ".join(OBJETIVOS))
    if nivel not in NIVEIS:
        raise ValueError("nivel deve ser um de: " + ", ".join(NIVEIS))
    if not (3 <= int(minutos) <= 60):
        raise ValueError("minutos deve estar entre 3 e 60")
    if not (1 <= int(semana) <= 12):
        raise ValueError("semana deve estar entre 1 e 12")


def segundos_ajustados(base, nivel, semana):
    """Escala por nível e progressão suave de 5%/semana (teto +40%)."""
    prog = min(1.0 + 0.05 * (int(semana) - 1), 1.40)
    return max(15, round(base * NIVEIS[nivel] * prog / 5) * 5)


def montar_rotina(objetivo="mobilidade", minutos=12, nivel="iniciante", semana=1):
    _validar(objetivo, minutos, nivel, semana)
    alvo = int(minutos) * 60
    candidatos = [e for e in EXERCICIOS if objetivo in e["objetivos"]]
    # Round-robin por região: variedade sem repetir região em sequência.
    por_regiao = OrderedDict()
    for e in candidatos:
        por_regiao.setdefault(e["regiao"], []).append(e)
    ordem = []
    while any(por_regiao.values()):
        for regiao in list(por_regiao):
            if por_regiao[regiao]:
                ordem.append(por_regiao[regiao].pop(0))
    passos, total, i = [], 0, 0
    while ordem and total < alvo:
        e = ordem[i % len(ordem)]
        seg = segundos_ajustados(e["segundos"], nivel, semana)
        extra = seg + (TRANSICAO_S if passos else 0)
        if passos and total + extra > alvo + 30:
            break
        passos.append(dict(volta=i // len(ordem) + 1, nome=e["nome"], regiao=e["regiao"], tipo=e["tipo"],
                           segundos=seg, intensidade=e["intensidade"],
                           instrucao=e["instrucao"], cuidado=e["cuidado"]))
        total += extra
        i += 1
        if i > 200:
            break
    regioes = OrderedDict()
    for p in passos:
        regioes[p["regiao"]] = regioes.get(p["regiao"], 0) + p["segundos"]
    return dict(objetivo=objetivo, minutos_pedidos=int(minutos), nivel=nivel,
                semana=int(semana), total_segundos=total,
                total_minutos=round(total / 60, 1), transicao_segundos=TRANSICAO_S,
                passos=passos, segundos_por_regiao=dict(regioes),
                intensidade_media=round(sum(p["intensidade"] for p in passos) / max(1, len(passos)), 2),
                ressalva=RESSALVA)


def avaliar_postura(respostas):
    if not isinstance(respostas, dict):
        raise ValueError("respostas deve ser um objeto {item: true/false}")
    desconhecidos = set(respostas) - set(POSTURA_ITENS)
    if desconhecidos:
        raise ValueError("itens desconhecidos: " + ", ".join(sorted(desconhecidos)))
    pontos, dicas, itens = 0, [], []
    for chave, (rotulo, peso, dica) in POSTURA_ITENS.items():
        ok = bool(respostas.get(chave, False))
        pontos += peso if ok else 0
        itens.append(dict(item=chave, rotulo=rotulo, peso=peso, ok=ok))
        if not ok:
            dicas.append(dica)
    faixa = "ótima base" if pontos >= 85 else "boa, com ajustes" if pontos >= 60 else "vale ajustar já"
    return dict(pontos=pontos, faixa=faixa, itens=itens, dicas=dicas, ressalva=RESSALVA)


def progressao(semanas=8, objetivo="mobilidade", minutos=12, nivel="iniciante"):
    if not (1 <= int(semanas) <= 12):
        raise ValueError("semanas deve estar entre 1 e 12")
    return [dict(semana=s, total_segundos=montar_rotina(objetivo, minutos, nivel, s)["total_segundos"],
                 exercicios=len(montar_rotina(objetivo, minutos, nivel, s)["passos"]))
            for s in range(1, int(semanas) + 1)]


def demo():
    rotina = montar_rotina("mobilidade", 12, "iniciante", 1)
    postura = avaliar_postura({"pes_no_chao": True, "joelhos_90": True,
                               "lombar_apoiada": False, "tela_na_altura": False,
                               "cotovelos_90": True, "pausas": False})
    return dict(agente="ara150", nome="Corpo em Movimento", data_referencia="2026-12-16",
                rotina=rotina, postura=postura, progressao=progressao(4))


def grafico_svg():
    d = demo()["rotina"]["segundos_por_regiao"]
    itens = sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))
    maior = max(v for _, v in itens)
    linhas = []
    for i, (regiao, seg) in enumerate(itens):
        y = 92 + i * 52
        w = round(560 * seg / maior)
        linhas.append(
            f'<text x="40" y="{y + 20}" fill="#f5e9e2" font-size="17">{regiao}</text>'
            f'<rect x="220" y="{y}" width="{w}" height="28" rx="14" fill="#ff7a1a"/>'
            f'<text x="{232 + w}" y="{y + 20}" fill="#ffb37a" font-size="16">{seg}s</text>')
    alt = 120 + len(itens) * 52
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="920" height="%d" viewBox="0 0 920 %d">'
            '<rect width="920" height="%d" fill="#140b06"/>'
            '<text x="40" y="48" fill="#ffffff" font-size="26" font-weight="bold">'
            'ARA 150 · rotina demo de mobilidade (12 min)</text>'
            '<text x="40" y="74" fill="#c9a68f" font-size="15">segundos por região do corpo</text>'
            '%s</svg>\n') % (alt, alt, alt, "".join(linhas))
