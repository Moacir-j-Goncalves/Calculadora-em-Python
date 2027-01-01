
import ast
import operator


# ============================================================
# 1. OPERAÇÕES MATEMÁTICAS PERMITIDAS
# ============================================================

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}


# ============================================================
# 2. OPERAÇÕES UNÁRIAS
# ============================================================

OPERADORES_UNARIOS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


# ============================================================
# 3. AVALIAÇÃO DA EXPRESSÃO
# ============================================================

def avaliar_no(no):
    """Avalia somente expressões matemáticas permitidas."""

    # Verifica se o valor é numérico
    if isinstance(no, ast.Constant):

        if isinstance(no.value, (int, float)) and not isinstance(no.value, bool):
            return no.value

        raise ValueError("Valor inválido.")

    # Operações binárias: +, -, *, / e %
    if isinstance(no, ast.BinOp):

        tipo_operador = type(no.op)

        if tipo_operador not in OPERADORES:
            raise ValueError("Operação não permitida.")

        esquerda = avaliar_no(no.left)
        direita = avaliar_no(no.right)

        return OPERADORES[tipo_operador](esquerda, direita)

    # Operações unárias: + e -
    if isinstance(no, ast.UnaryOp):

        tipo_operador = type(no.op)

        if tipo_operador not in OPERADORES_UNARIOS:
            raise ValueError("Operação não permitida.")

        valor = avaliar_no(no.operand)

        return OPERADORES_UNARIOS[tipo_operador](valor)

    raise ValueError("Expressão inválida.")


# ============================================================
# 4. FUNÇÃO PRINCIPAL DE CÁLCULO
# ============================================================

def calcular_expressao(expressao):
    """Recebe uma expressão e retorna o resultado."""

    arvore = ast.parse(expressao, mode="eval")

    return avaliar_no(arvore.body)
