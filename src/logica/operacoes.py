
import ast
import operator
import math


# ============================================================
# 1. CONFIGURAÇÕES DE SEGURANÇA
# ============================================================

TAMANHO_MAXIMO = 200
NOS_MAXIMOS = 100
VALOR_MAXIMO = 1e100


# ============================================================
# 2. OPERAÇÕES MATEMÁTICAS PERMITIDAS
# ============================================================

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}


# ============================================================
# 3. OPERAÇÕES UNÁRIAS
# ============================================================

OPERADORES_UNARIOS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


# ============================================================
# 4. VALIDAÇÃO DOS RESULTADOS
# ============================================================

def validar_numero(valor):
    """Verifica se o resultado é um número válido."""

    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError("Valor numérico inválido.")

    if abs(valor) > VALOR_MAXIMO:
        raise ValueError("Resultado excede o limite permitido.")

    if isinstance(valor, float) and not math.isfinite(valor):
        raise ValueError("Resultado numérico inválido.")

    return valor


# ============================================================
# 5. AVALIAÇÃO DA EXPRESSÃO
# ============================================================

def avaliar_no(no):
    """Avalia somente expressões matemáticas permitidas."""

    # Valores numéricos
    if isinstance(no, ast.Constant):

        if isinstance(no.value, (int, float)) and not isinstance(no.value, bool):
            return validar_numero(no.value)

        raise ValueError("Valor inválido.")

    # Operações binárias
    if isinstance(no, ast.BinOp):

        tipo_operador = type(no.op)

        if tipo_operador not in OPERADORES:
            raise ValueError("Operação não permitida.")

        esquerda = avaliar_no(no.left)
        direita = avaliar_no(no.right)

        resultado = OPERADORES[tipo_operador](esquerda, direita)

        return validar_numero(resultado)

    # Operações unárias
    if isinstance(no, ast.UnaryOp):

        tipo_operador = type(no.op)

        if tipo_operador not in OPERADORES_UNARIOS:
            raise ValueError("Operação não permitida.")

        valor = avaliar_no(no.operand)

        resultado = OPERADORES_UNARIOS[tipo_operador](valor)

        return validar_numero(resultado)

    raise ValueError("Expressão inválida.")


# ============================================================
# 6. FUNÇÃO PRINCIPAL DE CÁLCULO
# ============================================================

def calcular_expressao(expressao):
    """Recebe uma expressão matemática e retorna o resultado."""

    if not isinstance(expressao, str):
        raise ValueError("A expressão deve ser um texto.")

    expressao = expressao.strip()

    if not expressao:
        raise ValueError("Digite uma expressão.")

    if len(expressao) > TAMANHO_MAXIMO:
        raise ValueError("Expressão muito longa.")

    try:
        arvore = ast.parse(expressao, mode="eval")

    except (SyntaxError, ValueError, RecursionError) as erro:
        raise ValueError("Expressão matemática inválida.") from erro

    # Limita a quantidade de elementos da expressão
    if sum(1 for _ in ast.walk(arvore)) > NOS_MAXIMOS:
        raise ValueError("Expressão muito complexa.")

    return avaliar_no(arvore.body)
