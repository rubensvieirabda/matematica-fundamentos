#!/usr/bin/env python3
r"""Conferência numérica dos exemplos do repositório.

Escopo (deliberadamente estreito):
  1. extrai cadeias de igualdade dos blocos LaTeX dos arquivos de fundamentos,
     operações, números complexos e da série de notação, e as recalcula com
     aritmética exata;
  2. recalcula casos explícitos mantidos no script para contas com comentário
     ou com `i²`;
  3. amostra as quatro fórmulas consolidadas e algumas propriedades;
  4. confere aproximações declaradas com tolerância explícita;
  5. confere a presença de fórmulas simbólicas críticas, sem recalculá-las;
  6. recalcula as tábuas de logaritmos e exemplos de logaritmos reais e complexos
     com tolerância explícita (ponto flutuante, não aritmética exata).

Fora do escopo: provas gerais, afirmações textuais, localização de páginas e
o valor de cadeias simbólicas (letras, `\mathbb`, `\Rightarrow`, `\sqrt`, etc.).
Cadeias não numéricas são contabilizadas como "ignoradas", nunca como falha.

Uso: python scripts/verificar_exemplos.py
"""

from __future__ import annotations

import cmath
import math
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
ZERO = Fraction(0)
ONE = Fraction(1)

Complexo = tuple[Fraction, Fraction]

# Operações exatas em Q(i): a aritmética espelha a de R, com i² = -1.
def somar(z: Complexo, w: Complexo) -> Complexo:
    return (z[0] + w[0], z[1] + w[1])


def subtrair(z: Complexo, w: Complexo) -> Complexo:
    return (z[0] - w[0], z[1] - w[1])


def multiplicar(z: Complexo, w: Complexo) -> Complexo:
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def dividir(z: Complexo, w: Complexo) -> Complexo:
    den = w[0] * w[0] + w[1] * w[1]
    if den == 0:
        raise ZeroDivisionError("divisor complexo nulo")
    return (
        (z[0] * w[0] + z[1] * w[1]) / den,
        (z[1] * w[0] - z[0] * w[1]) / den,
    )


def conjugado(z: Complexo) -> Complexo:
    return (z[0], -z[1])


def norma2(z: Complexo) -> Fraction:
    return z[0] * z[0] + z[1] * z[1]


class ParserNumérico:
    """Analisador de uma gramática pequena: números, i, + - * / e parênteses."""

    def __init__(self, texto: str) -> None:
        self.texto = texto
        self.pos = 0

    def espiar(self) -> str:
        return self.texto[self.pos] if self.pos < len(self.texto) else ""

    def analisar(self) -> Complexo:
        valor = self.expressao()
        if self.pos != len(self.texto):
            raise ValueError(f"resto não analisado: {self.texto[self.pos:]!r}")
        return valor

    def expressao(self) -> Complexo:
        valor = self.termo()
        while self.espiar() in ("+", "-"):
            operador = self.texto[self.pos]
            self.pos += 1
            direito = self.termo()
            valor = somar(valor, direito) if operador == "+" else subtrair(valor, direito)
        return valor

    def termo(self) -> Complexo:
        valor = self.unario()
        while True:
            operador = self.espiar()
            if operador in ("*", "/"):
                self.pos += 1
                direito = self.unario()
                valor = multiplicar(valor, direito) if operador == "*" else dividir(valor, direito)
            elif operador == "(":
                # multiplicação implícita: 2(3+4i), (-6)(-7)
                valor = multiplicar(valor, self.unario())
            else:
                return valor

    def unario(self) -> Complexo:
        if self.espiar() in ("+", "-"):
            operador = self.texto[self.pos]
            self.pos += 1
            valor = self.unario()
            return valor if operador == "+" else (-valor[0], -valor[1])
        return self.primario()

    def primario(self) -> Complexo:
        caractere = self.espiar()
        if caractere == "(":
            self.pos += 1
            valor = self.expressao()
            if self.espiar() != ")":
                raise ValueError("parêntese não fechado")
            self.pos += 1
        elif caractere == "i":
            self.pos += 1
            valor = (ZERO, ONE)
        elif caractere.isdigit() or caractere == ".":
            inicio = self.pos
            while self.espiar().isdigit():
                self.pos += 1
            if self.espiar() == ".":
                self.pos += 1
                while self.espiar().isdigit():
                    self.pos += 1
            valor = (Fraction(self.texto[inicio : self.pos]), ZERO)
        else:
            raise ValueError(f"token inesperado: {caractere!r}")

        # coeficiente seguido de i: 2i, (2+5)i, ((14)/(17))i
        if self.espiar() == "i":
            self.pos += 1
            valor = multiplicar(valor, (ZERO, ONE))
        return valor


# Comandos que o normalizador sabe converter; todo o resto marca a cadeia como simbólica.
COMANDOS_PERMITIDOS = {"frac", "dfrac", "cdot", "times", "div", "left", "right"}
MARCADORES_SIMBÓLICOS = (
    "\\text", "\\Rightarrow", "\\iff", "\\sqrt", "\\mathbb", "\\operatorname",
    "\\overline", "\\sum", "\\in", "\\notin", "\\ne", "\\le", "\\ge",
    "\\approx", "\\arg", "\\cdots", "\\ldots", "\\implies", "<", ">",
)


def normalizar(trecho: str) -> str:
    """Converte o subconjunto de LaTeX usado nos exemplos em expressão Python-like."""
    texto = trecho.strip().rstrip(",;")
    # número inteiro seguido de fração é fração mista: 1\dfrac{1}{4} = 1 + 1/4
    texto = re.sub(r"(?<=\d)(\\d?frac)", r"+\1", texto)
    # \frac{a}{b}, \frac7{12}, \frac{7}12 e \frac34
    texto = re.sub(r"\\(?:d?frac)\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"((\1)/(\2))", texto)
    texto = re.sub(r"\\(?:d?frac)\s*(\d+)\s*\{([^{}]*)\}", r"((\1)/(\2))", texto)
    texto = re.sub(r"\\(?:d?frac)\s*\{([^{}]*)\}\s*(\d+)", r"((\1)/(\2))", texto)
    texto = re.sub(r"\\(?:d?frac)\s*(\d+)\s*(\d+)", r"((\1)/(\2))", texto)
    texto = texto.replace("{,}", ".")
    # potências pequenas e porcentagem aparecem em fundamentos
    texto = re.sub(r"i\^2", "(i*i)", texto)
    texto = re.sub(r"(\d+(?:\.\d+)?)\^2", r"((\1)*(\1))", texto)
    texto = re.sub(r"(\d+(?:\.\d+)?)\^3", r"((\1)*(\1)*(\1))", texto)
    texto = texto.replace(r"\%", "/100")
    for comando in (r"\,", r"\;", r"\!", r"\ "):
        texto = texto.replace(comando, "")
    texto = re.sub(r"\\(left|right)\b", "", texto)
    texto = texto.replace(r"\cdot", "*").replace(r"\times", "*").replace(r"\div", "/")
    texto = texto.replace(":", "/")
    texto = re.sub(r"\s+", "", texto)
    return texto.rstrip("*/+-")


def avaliar(trecho: str) -> Complexo:
    return ParserNumérico(normalizar(trecho)).analisar()


def fmt(valor: Complexo) -> str:
    real, imag = valor
    if imag == 0:
        return str(real)
    sinal = "+" if imag > 0 else "-"
    return f"{real} {sinal} {abs(imag)}i"


def arquivos_fonte() -> list[Path]:
    pastas = [
        ROOT / "fundamentos",
        ROOT / "operacoes",
        ROOT / "numeros-complexos",
        ROOT / "notacao",
    ]
    return [arquivo for pasta in pastas for arquivo in sorted(pasta.glob("**/*.md"))]


def verificar_cadeias() -> tuple[list[str], list[str], list[str]]:
    verificadas: list[str] = []
    ignoradas: list[str] = []
    falhas: list[str] = []
    padrao = re.compile(r"\$\$(.*?)\$\$|\$([^\$\n]+)\$", re.S)

    for arquivo in arquivos_fonte():
        texto = arquivo.read_text(encoding="utf-8")
        relativo = arquivo.relative_to(ROOT).as_posix()
        for correspondencia in padrao.finditer(texto):
            bloco = correspondencia.group(1) or correspondencia.group(2) or ""
            linha = texto.count("\n", 0, correspondencia.start()) + 1
            # \quad e \qquad separam exemplos independentes dentro de um mesmo bloco.
            for subcadeia in re.sub(r"\\qquad|\\quad", ";", bloco).split(";"):
                subcadeia = subcadeia.strip()
                if "=" not in subcadeia:
                    continue
                origem = f"{relativo}:{linha}"
                if any(marcador in subcadeia for marcador in MARCADORES_SIMBÓLICOS):
                    ignoradas.append(f"{origem} — simbólico/comentário: {subcadeia[:70]}")
                    continue
                comandos = set(re.findall(r"\\([A-Za-z]+)", subcadeia))
                if not comandos <= COMANDOS_PERMITIDOS:
                    ignoradas.append(f"{origem} — comando não suportado: {subcadeia[:70]}")
                    continue
                partes = subcadeia.split("=")
                try:
                    valores = [avaliar(parte) for parte in partes]
                except ZeroDivisionError as erro:
                    falhas.append(f"{origem} — divisão por zero ({erro}): {subcadeia}")
                    continue
                except ValueError as erro:
                    ignoradas.append(f"{origem} — não numérico ({erro}): {subcadeia[:70]}")
                    continue
                if any(valor != valores[0] for valor in valores[1:]):
                    falhas.append(
                        f"{origem} — {subcadeia} -> " + ", ".join(fmt(v) for v in valores)
                    )
                else:
                    verificadas.append(f"{origem} — {subcadeia} = {fmt(valores[0])}")
    return verificadas, ignoradas, falhas


# Contas que o escaneador ignora por conterem comentário ou i² escrito como potência.
CHECAGENS_EXPLÍCITAS = [
    ("convencoes.md:29", "i*i", "-1", "definição i² = -1"),
    ("operacoes/multiplicacao/multiplicacao.md:57", "2-8*i+3*i-12*(i*i)", "14-5*i", "expansão direta"),
    ("operacoes/multiplicacao/multiplicacao.md:80", "(14-5*i)/(1-4*i)", "2+3*i", "recuperação do fator"),
    ("operacoes/divisao/divisao.md:76", "(3+6*i+4*i+8*(i*i))/5", "-1+2*i", "expansão do quociente"),
    ("operacoes/divisao/divisao.md:78", "(-1+2*i)*(1-2*i)", "3+4*i", "conferência do quociente"),
    ("operacoes/divisao/divisao.md:106", "-1-2*(-2)", "3", "Re((-1+2i)(1-2i))"),
    ("operacoes/divisao/divisao.md:106", "(-1)*(-2)+2*1", "4", "Im((-1+2i)(1-2i))"),
    ("operacoes/subtracao/subtracao.md:78", "(3-7*i)+(-1+4*i)", "2-3*i", "conferência da subtração"),
    ("numeros-complexos/operacoes.md:34", "3-12*i+2*i-8*(i*i)", "11-10*i", "expansão do produto"),
    ("numeros-complexos/operacoes.md:42", "(-5/17+14/17*i)*(1-4*i)", "3+2*i", "conferência da divisão"),
    ("operacoes/multiplicacao/multiplicacao.md:39", "1.2*0.03", "0.036", "total de casas decimais"),
    ("operacoes/adicao/adicao.md:58", "(3+2*i)+(3-2*i)", "6", "z + z̄ é real"),
    ("operacoes/adicao/adicao.md:58", "(3+2*i)-(3-2*i)", "4*i", "z - z̄ é puramente imaginário"),
    ("notacao/grego.md:76", "(2-4)*(2-4)+(4-4)*(4-4)+(6-4)*(6-4)", "8", "soma dos desvios ao quadrado"),
    ("notacao/latino.md:29", "2*4+3", "11", "solução de 2x+3=11"),
    ("notacao/hebraico.md:30", "10+8", "18", "numeração hebraica י״ח"),
]

# Aproximações declaradas com `\approx`: a tolerância reproduz o arredondamento do texto.
CHECAGENS_APROXIMADAS = [
    ("notacao/grego.md:78", "8/3", 1.63, 0.005, "desvio-padrão √(8/3) ≈ 1,63"),
]

# Fórmulas simbólicas que o avaliador aritmético não consegue recalcular.
# A conferência garante que o bloco LaTeX não perdeu sinais de igual ou comandos.
CHECAGENS_TEXTUAIS = [
    (
        "notacao/grego.md",
        "$$\n\\sigma\n= \\sqrt{\\frac{\\sum_{i=1}^{3}(x_i-\\mu)^2}{3}}\n= \\sqrt{\\frac{(2-4)^2+(4-4)^2+(6-4)^2}{3}}\n= \\sqrt{\\frac{8}{3}}\n\\approx 1{,}63.\n$$",
        "fórmula completa do desvio-padrão",
    ),
    (
        "notacao/grego.md",
        "5\\,\\mathrm{μm}=5\\times10^{-6}\\,\\mathrm{m}",
        "conversão de micrômetro para metro",
    ),
    (
        "notacao/hebraico.md",
        "|\\mathbb N|=|P|=\\aleph_0",
        "cardinalidade dos naturais e dos pares",
    ),
    (
        "notacao/hebraico.md",
        "10+8=18",
        "numeração hebraica de י״ח",
    ),
    (
        "notacao/cirilico.md",
        "\\text{Ш}_T(t)=\\sum_{n\\in\\mathbb Z}\\delta(t-nT)",
        "pente de Dirac de período T",
    ),
    (
        "notacao/latino.md",
        "2x+3=11",
        "equação linear da leitura guiada",
    ),
    (
        "fundamentos/logaritmos.md",
        "b^{\\log_b a}=a",
        "identidade fundamental do logaritmo",
    ),
    (
        "fundamentos/logaritmos.md",
        "\\log_b(ac)=\\log_b a+\\log_b c",
        "propriedade do produto",
    ),
    (
        "fundamentos/logaritmos.md",
        "\\log_b\\left(\\frac{a}{c}\\right)=\\log_b a-\\log_b c",
        "propriedade do quociente",
    ),
    (
        "fundamentos/logaritmos.md",
        "\\log_b(a^r)=r\\log_b a",
        "propriedade da potência",
    ),
    (
        "fundamentos/logaritmos.md",
        "\\log_b a=\\frac{\\log_c a}{\\log_c b}",
        "mudança de base",
    ),
    (
        "fundamentos/logaritmos.md",
        "\\log z=\\ln r+i(\\theta+2\\pi k)",
        "logaritmo complexo multivaluado",
    ),
    (
        "fundamentos/logaritmos.md",
        "\\operatorname{Log}z=\\ln|z|+i\\operatorname{Arg}z",
        "valor principal do logaritmo complexo",
    ),
]


def verificar_explícitos() -> tuple[list[str], list[str]]:
    ok: list[str] = []
    falhas: list[str] = []
    for origem, expressao, esperado, motivo in CHECAGENS_EXPLÍCITAS:
        try:
            obtido = avaliar(expressao)
            alvo = avaliar(esperado)
        except (ValueError, ZeroDivisionError) as erro:
            falhas.append(f"{origem} — erro ao avaliar {expressao}: {erro}")
            continue
        if obtido == alvo:
            ok.append(f"{origem} — {expressao} = {fmt(obtido)} ({motivo})")
        else:
            falhas.append(f"{origem} — {expressao} = {fmt(obtido)}, esperado {fmt(alvo)}")
    return ok, falhas


def verificar_aproximacoes() -> tuple[list[str], list[str]]:
    ok: list[str] = []
    falhas: list[str] = []
    for origem, expressao, esperado, tolerancia, motivo in CHECAGENS_APROXIMADAS:
        try:
            valor = avaliar(expressao)
        except (ValueError, ZeroDivisionError) as erro:
            falhas.append(f"{origem} — erro ao avaliar {expressao}: {erro}")
            continue
        if valor[1] != 0 or valor[0] < 0:
            falhas.append(f"{origem} — {expressao} não é um real não negativo")
            continue
        obtido = math.sqrt(float(valor[0]))
        if abs(obtido - esperado) <= tolerancia:
            ok.append(f"{origem} — {motivo}: {obtido:.4f} (tolerância {tolerancia})")
        else:
            falhas.append(
                f"{origem} — {motivo}: {obtido:.4f}, esperado {esperado} ± {tolerancia}"
            )
    return ok, falhas


def verificar_formulas_textuais() -> tuple[list[str], list[str]]:
    ok: list[str] = []
    falhas: list[str] = []
    for origem, trecho, motivo in CHECAGENS_TEXTUAIS:
        texto = (ROOT / origem).read_text(encoding="utf-8")
        if trecho in texto:
            ok.append(f"{origem} — {motivo}")
        else:
            falhas.append(f"{origem} — trecho ausente ou alterado: {motivo}")
    return ok, falhas


def verificar_normas() -> tuple[list[str], list[str]]:
    checagens = [
        ("operacoes/multiplicacao/multiplicacao.md:86", (14, -5), Fraction(221)),
        ("operacoes/multiplicacao/multiplicacao.md:86", (2, 3), Fraction(13)),
        ("operacoes/multiplicacao/multiplicacao.md:86", (1, -4), Fraction(17)),
        ("operacoes/subtracao/subtracao.md:93", (3, -7), Fraction(58)),
    ]
    ok: list[str] = []
    falhas: list[str] = []
    for origem, (real, imag), esperado in checagens:
        obtido = norma2((Fraction(real), Fraction(imag)))
        if obtido == esperado:
            ok.append(f"{origem} — |{real}{imag:+}i|² = {obtido}")
        else:
            falhas.append(f"{origem} — |{real}{imag:+}i|² = {obtido}, esperado {esperado}")
    produto = norma2((Fraction(2), Fraction(3))) * norma2((Fraction(1), Fraction(-4)))
    if produto == Fraction(221):
        ok.append("operacoes/multiplicacao/multiplicacao.md:86 — |2+3i|²|1-4i|² = 221")
    else:
        falhas.append(f"produto de módulos ao quadrado = {produto}, esperado 221")
    return ok, falhas


def verificar_tabelas() -> tuple[list[str], list[str], int]:
    """Recalcula as tábuas de logaritmos de fundamentos/logaritmos.md."""
    arquivo = ROOT / "fundamentos" / "logaritmos.md"
    linhas = arquivo.read_text(encoding="utf-8").splitlines()
    ok: list[str] = []
    falhas: list[str] = []
    vistos: dict[int, list[int]] = {}
    bases: list[int] = []
    total = 0

    for numero, linha in enumerate(linhas, 1):
        if not linha.startswith("|"):
            bases = []
            continue
        celulas = [celula.strip() for celula in linha.strip().strip("|").split("|")]
        if not celulas:
            continue
        cabecalhos = [
            re.fullmatch(r"\$\\log_\{?(\d+)\}?\(n\)\$", celula)
            for celula in celulas[1:]
        ]
        if cabecalhos and all(cabecalhos):
            bases = [int(cabecalho.group(1)) for cabecalho in cabecalhos]
            continue
        if not bases or not celulas[0].isdigit():
            continue
        n = int(celulas[0])
        valores = celulas[1:]
        if len(valores) != len(bases):
            falhas.append(
                f"{arquivo.name}:{numero} — esperadas {len(bases)} colunas, "
                f"encontradas {len(valores)}"
            )
            continue
        for base, celula in zip(bases, valores):
            if not re.fullmatch(r"\d+,\d+", celula):
                falhas.append(
                    f"{arquivo.name}:{numero} — valor não numérico com vírgula: {celula!r}"
                )
                continue
            casas = len(celula.split(",")[1])
            valor = float(celula.replace(",", "."))
            exato = math.log(n, base)
            tolerancia = 0.5 * 10 ** (-casas) + 1e-12
            total += 1
            vistos.setdefault(base, []).append(n)
            if abs(valor - exato) > tolerancia:
                falhas.append(
                    f"{arquivo.name}:{numero} — log_{base}({n}) = {celula}, "
                    f"esperado {exato:.{casas}f} (±{tolerancia:.1e})"
                )

    for base in (10, 2, 3, 4, 5, 6, 7, 8, 9):
        esperado = list(range(1, 100)) if base == 10 else list(range(2, 100))
        if vistos.get(base) != esperado:
            falhas.append(
                f"{arquivo.name} — tabela da base {base} incompleta ou fora de ordem"
            )

    if not falhas:
        ok.append(f"{total} valores de tábua recalculados em 9 bases")
    return ok, falhas, total


def verificar_logaritmos() -> tuple[list[str], list[str]]:
    """Confere exemplos de logaritmos reais e complexos com tolerância explícita."""
    ok: list[str] = []
    falhas: list[str] = []

    def conferir(obtido: float, esperado: float, tolerancia: float, motivo: str) -> None:
        if abs(obtido - esperado) <= tolerancia:
            ok.append(f"{motivo}: {obtido:.6f}")
        else:
            falhas.append(
                f"{motivo}: {obtido:.6f}, esperado {esperado:.6f} ± {tolerancia:.1e}"
            )

    conferir(math.log(8, 2), 3.0, 1e-12, "log_2 8")
    conferir(math.log(1000, 10), 3.0, 1e-12, "log_10 1000")
    conferir(math.log(1 / 9, 3), -2.0, 1e-12, "log_3 (1/9)")
    conferir(math.log(0.01, 10), -2.0, 1e-12, "log_10 0,01")
    conferir(math.log(math.sqrt(2), 2), 0.5, 1e-12, "log_2 √2")
    conferir(math.log(1, 5), 0.0, 1e-12, "log_5 1")
    conferir(math.log(7, 7), 1.0, 1e-12, "log_7 7")
    conferir(3 * math.log(math.e), 3.0, 1e-12, "ln e³")

    conferir(math.log(2, 10), 0.301030, 5e-7, "log_10 2")
    conferir(math.log(3, 10), 0.477121, 5e-7, "log_10 3")
    conferir(math.log(6, 10), 0.778151, 5e-7, "log_10 6")
    conferir(math.log(0.5, 10), -0.301030, 5e-7, "log_10 0,5")
    conferir(math.log(10, 2), 3.321928, 5e-7, "log_2 10")
    conferir(math.log(20, 3), 2.726833, 5e-7, "log_3 20")
    conferir(math.log(1.5, 10), 0.176091, 5e-7, "log_10 1,5")
    conferir(math.log(4, 8), 2 / 3, 5e-5, "log_8 4")
    conferir(math.log(3, 9), 0.5, 1e-12, "log_9 3")

    conferir(
        math.log(2, 10) + math.log(3, 10),
        math.log(6, 10),
        1e-12,
        "log_10 2 + log_10 3 = log_10 6",
    )
    conferir(
        math.log(10, 2) * math.log(2, 10),
        1.0,
        1e-12,
        "log_2 10 · log_10 2 = 1",
    )
    if math.log(2, 10) < math.log(3, 10) < math.log(4, 10):
        ok.append("monotonicidade: log_10 2 < log_10 3 < log_10 4")
    else:
        falhas.append("monotonicidade: log_10 2 < log_10 3 < log_10 4 falhou")

    esperado = complex(0.5 * math.log(2), math.pi / 4)
    if abs(cmath.log(1 + 1j) - esperado) <= 1e-12:
        ok.append("Log(1+i) = (1/2)ln 2 + iπ/4")
    else:
        falhas.append(f"Log(1+i) = {cmath.log(1 + 1j)}, esperado {esperado}")
    if abs(cmath.log(-1 + 0j) - 1j * math.pi) <= 1e-12:
        ok.append("Log(-1) = iπ")
    else:
        falhas.append(f"Log(-1) = {cmath.log(-1 + 0j)}, esperado {1j * math.pi}")
    if abs(cmath.log(1j) - 0.5j * math.pi) <= 1e-12:
        ok.append("Log(i) = iπ/2")
    else:
        falhas.append(f"Log(i) = {cmath.log(1j)}, esperado {0.5j * math.pi}")
    if abs(cmath.log(-1j) + 0.5j * math.pi) <= 1e-12:
        ok.append("Log(-i) = -iπ/2")
    else:
        falhas.append(f"Log(-i) = {cmath.log(-1j)}, esperado {-0.5j * math.pi}")

    for z in (1 + 1j, -1 + 0j, 2 - 3j):
        if abs(cmath.exp(cmath.log(z)) - z) <= 1e-12:
            ok.append(f"exp(Log({z})) = {z}")
        else:
            falhas.append(f"exp(Log({z})) = {cmath.exp(cmath.log(z))}, esperado {z}")

    soma = cmath.log(-1 + 0j) + cmath.log(-1 + 0j)
    produto = cmath.log((-1 + 0j) * (-1 + 0j))
    if abs((soma - produto) - 2j * math.pi) <= 1e-12:
        ok.append("Log(-1) + Log(-1) difere de Log(1) por 2πi")
    else:
        falhas.append(
            f"Log(-1) + Log(-1) - Log(1) = {soma - produto}, esperado 2πi"
        )

    return ok, falhas


def verificar_fórmulas() -> tuple[list[str], list[str], int]:
    amostras: Iterable[tuple[Fraction, Fraction, Fraction, Fraction]] = [
        (ZERO, ZERO, ONE, ZERO),
        (Fraction(1), Fraction(2), Fraction(3), Fraction(4)),
        (Fraction(-2), Fraction(3), Fraction(1), Fraction(-4)),
        (Fraction(1, 2), Fraction(-3, 4), Fraction(2, 3), Fraction(5, 6)),
        (Fraction(3), Fraction(2), Fraction(1), Fraction(-4)),
    ]
    ok: list[str] = []
    falhas: list[str] = []
    total = 0

    for a, b, c, d in amostras:
        z, w = (a, b), (c, d)
        esperados = {
            "adição": ((a + c, b + d), somar(z, w)),
            "subtração": ((a - c, b - d), subtrair(z, w)),
            "multiplicação": ((a * c - b * d, a * d + b * c), multiplicar(z, w)),
        }
        den = c * c + d * d
        if den != 0:
            esperados["divisão"] = (
                ((a * c + b * d) / den, (b * c - a * d) / den),
                dividir(z, w),
            )
        for operação, (esperado, calculado) in esperados.items():
            total += 1
            if esperado != calculado:
                falhas.append(f"fórmula de {operação} falhou para a={a}, b={b}, c={c}, d={d}")
        if a * a + b * b != 0:
            total += 1
            inverso = (a / (a * a + b * b), -b / (a * a + b * b))
            if inverso != dividir((ONE, ZERO), z):
                falhas.append(f"fórmula do inverso falhou para z={fmt(z)}")

    z, w, u = (Fraction(1), Fraction(2)), (Fraction(3), Fraction(-4)), (Fraction(-2), Fraction(5))
    propriedades = {
        "comutatividade da soma": (somar(z, w), somar(w, z)),
        "associatividade da soma": (somar(somar(z, w), u), somar(z, somar(w, u))),
        "comutatividade do produto": (multiplicar(z, w), multiplicar(w, z)),
        "associatividade do produto": (
            multiplicar(multiplicar(z, w), u),
            multiplicar(z, multiplicar(w, u)),
        ),
        "distributividade": (
            multiplicar(z, somar(w, u)),
            somar(multiplicar(z, w), multiplicar(z, u)),
        ),
        "subtração anticomutativa": (subtrair(z, w), (-subtrair(w, z)[0], -subtrair(w, z)[1])),
        "conjugado do conjugado": (conjugado(conjugado(z)), z),
        "z + z̄ = 2a": (somar(z, conjugado(z)), (2 * z[0], ZERO)),
        "z - z̄ = 2bi": (subtrair(z, conjugado(z)), (ZERO, 2 * z[1])),
        "|zw|² = |z|²|w|²": (
            norma2(multiplicar(z, w)),
            norma2(z) * norma2(w),
        ),
    }
    for nome, (esquerda, direita) in propriedades.items():
        total += 1
        if esquerda != direita:
            falhas.append(f"propriedade '{nome}' falhou: {fmt(esquerda)} != {fmt(direita)}")

    if not falhas:
        ok.append(f"{total} verificações exatas de fórmulas e propriedades em {len(amostras)} amostras")
    return ok, falhas, total


def main() -> int:
    verificadas, ignoradas, falhas = verificar_cadeias()
    explícitos_ok, falhas_explícitas = verificar_explícitos()
    aproximações_ok, falhas_aproximações = verificar_aproximacoes()
    textuais_ok, falhas_textuais = verificar_formulas_textuais()
    normas_ok, falhas_normas = verificar_normas()
    tabelas_ok, falhas_tabelas, total_tabelas = verificar_tabelas()
    logaritmos_ok, falhas_logaritmos = verificar_logaritmos()
    fórmulas_ok, falhas_fórmulas, total_fórmulas = verificar_fórmulas()
    falhas += (
        falhas_explícitas
        + falhas_aproximações
        + falhas_textuais
        + falhas_normas
        + falhas_tabelas
        + falhas_logaritmos
        + falhas_fórmulas
    )

    print(f"Arquivos examinados: {len(arquivos_fonte())}")
    print(f"Cadeias automáticas verificadas: {len(verificadas)}")
    print(f"Cadeias ignoradas (simbólicas ou com comentário): {len(ignoradas)}")
    print(f"Checagens explícitas: {len(explícitos_ok)}")
    print(f"Aproximações conferidas: {len(aproximações_ok)}")
    print(f"Fórmulas textuais conferidas: {len(textuais_ok)}")
    print(f"Normas ao quadrado: {len(normas_ok)}")
    print(f"Valores de tabela conferidos: {total_tabelas}")
    print(f"Checagens de logaritmos: {len(logaritmos_ok)}")
    print(f"Fórmulas/propriedades: {total_fórmulas}")
    print(f"Falhas: {len(falhas)}")

    if "--detalhes" in sys.argv:
        print("\nCADEIAS VERIFICADAS:")
        for item in verificadas:
            print(f"- {item}")
        print("\nCADEIAS IGNORADAS:")
        for item in ignoradas:
            print(f"- {item}")
        print("\nFÓRMULAS TEXTUAIS CONFERIDAS:")
        for item in textuais_ok:
            print(f"- {item}")
        print("\nTÁBUAS E LOGARITMOS:")
        for item in tabelas_ok + logaritmos_ok:
            print(f"- {item}")

    if falhas:
        print("\nFALHAS:")
        for falha in falhas:
            print(f"- {falha}")
        return 1

    print("\nOK: todos os exemplos numéricos conferidos (aritmética exata e tolerâncias declaradas).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
