def dpll(B, I):
    """
    Implementación del algoritmo DPLL
    Entrada: B (lista de cláusulas), I (diccionario de asignación parcial)
    Salida: (True, I) si es satisfacible, (False, {}) si no
    """
    # Paso 1: Si B está vacía (todas las cláusulas satisfechas)
    if len(B) == 0:
        return True, I
    
    # Paso 2: Si hay alguna cláusula vacía (contradicción)
    for clausula in B:
        if len(clausula) == 0:
            return False, {}
    
    # Paso 3: Seleccionar una literal no asignada
    L = seleccionar_literal(B, I)
    if L is None:
        # No hay literales sin asignar pero aún hay cláusulas
        return False, {}
    
    # Paso 4: Probar L = True
    B_prime = simplificar(B, L, True)
    Gamma = I.copy()
    Gamma[abs(L)] = (L > 0)
    
    resultado, I1 = dpll(B_prime, Gamma)
    if resultado:
        return True, I1
    
    # Paso 5: Probar L = False (¬L = True)
    B_prime = simplificar(B, -L, True)  # Usar la literal complementaria
    Gamma = I.copy()
    Gamma[abs(L)] = (L < 0)  # Si L es positiva, asignar False
    
    resultado, I2 = dpll(B_prime, Gamma)
    if resultado:
        return True, I2
    
    # Paso 6: Ambas ramas fallaron
    return False, {}

def seleccionar_literal(B, I):
    """
    Selecciona una literal no asignada de las cláusulas
    """
    for clausula in B:
        for literal in clausula:
            var = abs(literal)
            if var not in I:
                return literal
    return None

def simplificar(B, L, valor):
    """
    Simplifica el conjunto de cláusulas dado que L tiene el valor especificado
    Elimina cláusulas que contienen L y elimina ¬L de las cláusulas
    """
    B_prime = []
    L_abs = abs(L)
    
    for clausula in B:
        # Si la cláusula contiene L, se satisface (eliminarla)
        if L in clausula:
            continue
        
        nueva_clausula = []
        eliminar_clausula = False
        
        for literal in clausula:
            # Si contiene la complementaria, eliminarla de la cláusula
            if literal == -L:
                continue
            nueva_clausula.append(literal)
        
        B_prime.append(nueva_clausula)
    
    return B_prime

def parsear_formula(formula_str):
    """
    Convierte una fórmula en formato string a lista de cláusulas
    """
    formula_str = formula_str.strip()
    if formula_str.startswith('{{') and formula_str.endswith('}}'):
        formula_str = formula_str[2:-2]
    
    clausulas = []
    for clausula_str in formula_str.split('},{'):
        clausula = []
        for literal_str in clausula_str.split(','):
            literal_str = literal_str.strip()
            if literal_str:
                if literal_str.startswith('¬') or literal_str.startswith('~') or literal_str.startswith('-'):
                    var_str = literal_str[1:]
                    if var_str.isdigit():
                        clausula.append(-int(var_str))
                    else:
                        clausula.append(-(ord(var_str.lower()) - ord('a') + 1))
                else:
                    if literal_str.isdigit():
                        clausula.append(int(literal_str))
                    else:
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
    print("Algoritmo DPLL para SAT")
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
        resultado, asignacion = dpll(clausulas, {})
        
        if resultado:
            asignacion_letras = convertir_asignacion_numerica_a_letras(asignacion)
            print(f"SATISFACIBLE con asignación: {asignacion_letras}")
        else:
            print("INSATISFACIBLE")

if __name__ == "__main__":
    main()