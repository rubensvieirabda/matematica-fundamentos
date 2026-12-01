#!/usr/bin/env python3
r"""Conferência numérica dos exemplos do repositório.

Escopo (deliberadamente estreito):
  1. extrai cadeias de igualdade dos blocos LaTeX dos arquivos de fundamentos,
     operações e números complexos e as recalcula com aritmética exata;
  2. recalcula casos explícitos mantidos no script para contas com comentário
     ou com `i²`;
  3. amostra as quatro fórmulas consolidadas e algumas propriedades.

Fora do escopo: provas gerais, afirmações textuais, localização de páginas e
qualquer cadeia simbólica (letras, `\mathbb`, `\Rightarrow`, `\sqrt`, etc.).
Cadeias não numéricas são contabilizadas como "ignoradas", nunca como falha.

Uso: python scripts/verificar_exemplos.py
"""

from __future__ import annotations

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
    normas_ok, falhas_normas = verificar_normas()
    fórmulas_ok, falhas_fórmulas, total_fórmulas = verificar_fórmulas()
    falhas += falhas_explícitas + falhas_normas + falhas_fórmulas

    print(f"Arquivos examinados: {len(arquivos_fonte())}")
    print(f"Cadeias automáticas verificadas: {len(verificadas)}")
    print(f"Cadeias ignoradas (simbólicas ou com comentário): {len(ignoradas)}")
    print(f"Checagens explícitas: {len(explícitos_ok)}")
    print(f"Normas ao quadrado: {len(normas_ok)}")
    print(f"Fórmulas/propriedades: {total_fórmulas}")
    print(f"Falhas: {len(falhas)}")

    if "--detalhes" in sys.argv:
        print("\nCADEIAS VERIFICADAS:")
        for item in verificadas:
            print(f"- {item}")
        print("\nCADEIAS IGNORADAS:")
        for item in ignoradas:
            print(f"- {item}")

    if falhas:
        print("\nFALHAS:")
        for falha in falhas:
            print(f"- {falha}")
        return 1

    print("\nOK: todos os exemplos numéricos conferidos com aritmética exata.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
