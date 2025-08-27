def es_satisfacible_fuerza_bruta(clausulas):
    """
    Determina si una fórmula booleana en forma clausal es satisfacible usando fuerza bruta.
    
    Args:
        clausulas: Lista de cláusulas, donde cada cláusula es una lista de literales.
                  Ejemplo: [['p', '¬q'], ['q', 'r']]
    
    Returns:
        tuple: (True, asignacion) si es satisfacible, (False, None) si no lo es
    """
    # Extraer todas las variables únicas
    variables = set()
    for clausula in clausulas:
        for literal in clausula:
            var = literal.replace('¬', '')
            variables.add(var)
    
    variables = sorted(list(variables))
    n = len(variables)
    
    # Probar todas las combinaciones posibles (2^n)
    for i in range(2**n):
        # Crear asignación binaria
        asignacion = {}
        for j, var in enumerate(variables):
            # El j-ésimo bit de i determina el valor de la j-ésima variable
            valor = bool(i & (1 << j))
            asignacion[var] = valor
        
        # Verificar si esta asignación satisface todas las cláusulas
        satisface_todo = True
        for clausula in clausulas:
            satisface_clausula = False
            for literal in clausula:
                if literal.startswith('¬'):
                    var = literal[1:]
                    valor = not asignacion.get(var, False)
                else:
                    var = literal
                    valor = asignacion.get(var, False)
                
                if valor:
                    satisface_clausula = True
                    break
            
            if not satisface_clausula:
                satisface_todo = False
                break
        
        if satisface_todo:
            return True, asignacion
    
    return False, None

def parsear_formula_clausal(formula_str):
    """
    Convierte una cadena de fórmula clausal en la estructura interna.
    Ejemplo: "{{p}, {¬p}}" -> [['p'], ['¬p']]
    """
    # Limpiar y parsear la fórmula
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
        resultado, asignacion = es_satisfacible_fuerza_bruta(clausulas)
        
        if resultado:
            print(f"  Satisfacible con asignación: {asignacion}")
        else:
            print(f"  Insatisfacible")
        print()