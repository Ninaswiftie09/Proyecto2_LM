def fuerza_bruta(clausulas):
    """
    Implementación del algoritmo de fuerza bruta para SAT
    Entrada: fórmula booleana en forma de cláusulas (lista de listas)
    Salida: (True, asignación) si es satisfacible, (False, None) si no
    """
    # Obtener todas las variables únicas
    variables = set()
    for clausula in clausulas:
        for literal in clausula:
            variables.add(abs(literal))
    
    variables = sorted(list(variables))
    n = len(variables)
    
    # Probar todas las 2^n asignaciones posibles
    for i in range(2**n):
        # Crear asignación binaria
        asignacion = {}
        for j, var in enumerate(variables):
            # j-ésimo bit de i determina el valor de la variable
            valor = bool((i >> j) & 1)
            asignacion[var] = valor
        
        # Verificar si esta asignación satisface todas las cláusulas
        satisface_todo = True
        for clausula in clausulas:
            clausula_satisfecha = False
            for literal in clausula:
                var = abs(literal)
                valor_real = asignacion[var]
                if literal < 0:
                    valor_real = not valor_real
                
                if valor_real:
                    clausula_satisfecha = True
                    break
            
            if not clausula_satisfecha:
                satisface_todo = False
                break
        
        if satisface_todo:
            return True, asignacion
    
    return False, None

def parsear_formula(formula_str):
    """
    Convierte una fórmula en formato string a lista de cláusulas
    Ejemplo: "{{1,-2,3},{-1,2},{2,-3}}" -> [[1,-2,3], [-1,2], [2,-3]]
    """
    # Limpiar y dividir
    formula_str = formula_str.strip()
    if formula_str.startswith('{{') and formula_str.endswith('}}'):
        formula_str = formula_str[2:-2]
    
    clausulas = []
    for clausula_str in formula_str.split('},{'):
        clausula = []
        for literal_str in clausula_str.split(','):
            literal_str = literal_str.strip()
            if literal_str:
                # Manejar literales negadas (con barra superior)
                if literal_str.startswith('¬') or literal_str.startswith('~') or literal_str.startswith('-'):
                    var_str = literal_str[1:]
                    if var_str.isdigit():
                        clausula.append(-int(var_str))
                    else:
                        # Convertir letras a números (p=1, q=2, r=3, etc.)
                        clausula.append(-(ord(var_str.lower()) - ord('a') + 1))
                else:
                    if literal_str.isdigit():
                        clausula.append(int(literal_str))
                    else:
                        # Convertir letras a números
                        clausula.append(ord(literal_str.lower()) - ord('a') + 1)
        clausulas.append(clausula)
    
    return clausulas

def convertir_asignacion_numerica_a_letras(asignacion):
    """
    Convierte asignación numérica a formato de letras para mejor lectura
    """
    resultado = {}
    for var, valor in asignacion.items():
        if 1 <= var <= 26:
            letra = chr(ord('a') + var - 1)
            resultado[letra] = valor
        else:
            resultado[str(var)] = valor
    return resultado

def main():
    print("Algoritmo de Fuerza Bruta para SAT")
    print("Ejecutando ejemplos predefinidos del PDF:")
    
    # Ejemplos del PDF convertidos al formato correcto
    ejemplos = [
        "{{p},{¬p}}",                    # p ∧ ¬p (insatisfacible)
        "{{q,p,¬p}}",                    # q ∨ p ∨ ¬p (satisfacible)
        "{{¬p,¬r,¬s},{¬q,¬p,¬s}}",       # (¬p∨¬r∨¬s) ∧ (¬q∨¬p∨¬s)
        "{{¬p,¬q},{q,¬s},{¬p,s},{¬q,s}}", # (¬p∨¬q) ∧ (q∨¬s) ∧ (¬p∨s) ∧ (¬q∨s)
        "{{¬p,¬q,¬r},{q,¬r,p},{¬p,q,r}}", # (¬p∨¬q∨¬r) ∧ (q∨¬r∨p) ∧ (¬p∨q∨r)
        "{{r},{q,¬r},{¬p,q,¬r},{q}}"      # r ∧ (¬q∨¬r) ∧ (¬p∨q∨¬r) ∧ q
    ]
    
    nombres = [
        "p ∧ ¬p",
        "q ∨ p ∨ ¬p",
        "(¬p∨¬r∨¬s) ∧ (¬q∨¬p∨¬s)",
        "(¬p∨¬q) ∧ (q∨¬s) ∧ (¬p∨s) ∧ (¬q∨s)",
        "(¬p∨¬q∨¬r) ∧ (q∨¬r∨p) ∧ (¬p∨q∨r)",
        "r ∧ (¬q∨¬r) ∧ (¬p∨q∨¬r) ∧ q"
    ]
    
    for i, (ejemplo, nombre) in enumerate(zip(ejemplos, nombres)):
        print(f"\n{'='*50}")
        print(f"Ejemplo {i+1}: {nombre}")
        print(f"Forma clausal: {ejemplo}")
        
        clausulas = parsear_formula(ejemplo)
        resultado, asignacion = fuerza_bruta(clausulas)
        
        if resultado:
            asignacion_letras = convertir_asignacion_numerica_a_letras(asignacion)
            print(f"SATISFACIBLE con asignación: {asignacion_letras}")
        else:
            print("INSATISFACIBLE")

if __name__ == "__main__":
    main()