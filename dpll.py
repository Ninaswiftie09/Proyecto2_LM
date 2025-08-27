def dpll(clausulas, asignacion=None):
    """
    Implementación del algoritmo DPLL para SAT.
    
    Args:
        clausulas: Lista de cláusulas, donde cada cláusula es una lista de literales
        asignacion: Diccionario con la asignación parcial actual
    
    Returns:
        tuple: (True, asignacion_completa) o (False, None)
    """
    if asignacion is None:
        asignacion = {}
    
    # Simplificar cláusulas con la asignación actual
    clausulas_simplificadas = simplificar_clausulas(clausulas, asignacion)
    
    # Caso base: fórmula vacía (todas las cláusulas satisfechas)
    if len(clausulas_simplificadas) == 0:
        return True, asignacion
    
    # Si hay cláusula vacía (contradicción)
    if any(len(clausula) == 0 for clausula in clausulas_simplificadas):
        return False, None
    
    # Regla de cláusula unitaria
    literal_unitario = encontrar_literal_unitario(clausulas_simplificadas)
    if literal_unitario:
        var, valor = parsear_literal(literal_unitario)
        nueva_asignacion = asignacion.copy()
        nueva_asignacion[var] = valor
        return dpll(clausulas_simplificadas, nueva_asignacion)
    
    # Seleccionar una literal no asignada
    literal = seleccionar_literal(clausulas_simplificadas, asignacion)
    if not literal:
        return False, None  # No debería ocurrir
    
    var, _ = parsear_literal(literal)
    
    # Probar con valor True
    nueva_asignacion_true = asignacion.copy()
    nueva_asignacion_true[var] = True
    resultado_true, asignacion_true = dpll(clausulas_simplificadas, nueva_asignacion_true)
    
    if resultado_true:
        return True, asignacion_true
    
    # Probar con valor False
    nueva_asignacion_false = asignacion.copy()
    nueva_asignacion_false[var] = False
    resultado_false, asignacion_false = dpll(clausulas_simplificadas, nueva_asignacion_false)
    
    if resultado_false:
        return True, asignacion_false
    
    return False, None

def simplificar_clausulas(clausulas, asignacion):
    """
    Simplifica las cláusulas basándose en la asignación actual.
    """
    nuevas_clausulas = []
    
    for clausula in clausulas:
        nueva_clausula = []
        clausula_satisfecha = False
        
        for literal in clausula:
            var, valor_literal = parsear_literal(literal)
            
            if var in asignacion:
                # Si la asignación hace verdadera la literal, la cláusula se satisface
                if asignacion[var] == valor_literal:
                    clausula_satisfecha = True
                    break
                # Si es falsa, no se incluye en la cláusula simplificada
                else:
                    continue
            
            nueva_clausula.append(literal)
        
        if not clausula_satisfecha:
            nuevas_clausulas.append(nueva_clausula)
    
    return nuevas_clausulas

def encontrar_literal_unitario(clausulas):
    """
    Encuentra literales unitarias (cláusulas con una sola literal).
    """
    for clausula in clausulas:
        if len(clausula) == 1:
            return clausula[0]
    return None

def seleccionar_literal(clausulas, asignacion):
    """
    Selecciona una literal no asignada para branching.
    Estrategia simple: primera literal no asignada que encuentre.
    """
    for clausula in clausulas:
        for literal in clausula:
            var, _ = parsear_literal(literal)
            if var not in asignacion:
                return literal
    return None

def parsear_literal(literal):
    """
    Parsea una literal y devuelve (variable, valor_booleano)
    """
    if literal.startswith('¬'):
        return literal[1:], False
    else:
        return literal, True

def parsear_formula_clausal(formula_str):
    """
    Convierte una cadena de fórmula clausal en la estructura interna.
    """
    formula_str = formula_str.replace('{', '').replace('}', '').replace(' ', '')
    clausulas_str = formula_str.split('},')
    
    clausulas = []
    for clausula_str in clausulas_str:
        literales = clausula_str.split(',')
        clausulas.append([lit.strip() for lit in literales if lit.strip()])
    
    return clausulas

# Ejemplos de uso
if __name__ == "__main__":
    # Ejemplos del PDF
    ejemplos = [
        "{{p}, {¬p}}",  # Insatisfacible
        "{{q, p, ¬p}}",  # Satisfacible
        "{{¬p, ¬r, ¬s}, {¬q, ¬p, ¬s}}",  # Satisfacible
        "{{¬p, ¬q}, {q, ¬s}, {¬p, s}, {¬q, s}}",  # Satisfacible
        "{{¬p, ¬q, ¬r}, {q, ¬r, p}, {¬p, q, r}}",  # Satisfacible
        "{{r}, {¬q, ¬r}, {¬p, q, ¬r}, {q}}"  # Satisfacible
    ]
    
    for i, formula_str in enumerate(ejemplos, 1):
        print(f"Ejemplo {i}: {formula_str}")
        clausulas = parsear_formula_clausal(formula_str)
        resultado, asignacion = dpll(clausulas)
        
        if resultado:
            print(f"  Satisfacible con asignación: {asignacion}")
        else:
            print(f"  Insatisfacible")
        print()