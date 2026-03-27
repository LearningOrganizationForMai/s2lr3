import numpy as np

def input_crit():
    n = int(input("Введите количество критериев: "))
    crits = []
    print(f"Введите {n} критериев (по одному в строке):\n")
    for i in range(n):
        crit = input(f"Критерий {i+1}: ").strip()
        crits.append(crit)
    print(f"\nКритерии: {crits}")
    return crits

def input_alts():
    print("Какие варианты у вас есть?")
    n = int(input("Количество альтернатив: "))
    alters = []
    for i in range(n):
        alters.append(input(f"Альтернатива {i+1}: "))
    return alters

def saaty_value(item1, item2):
    print(f"{item1} vs {item2}")
    print(f"Введите значение 1-9 или дроби: 1/3, 1/5, 1/7, 1/9 (1-9 насколько {item1} важнее {item2}, 1/9-1/3 насколько он менее важен):")
    s = input().strip()
    if '/' in s:
        parts = s.split('/')
        return float(parts[0]) / float(parts[1])
    return float(s.replace(',', '.'))

def create_matr_of_crit(crit):
    n = len(crit)
    matr = np.eye(n)
    for i in range(n):
        for j in range(i+1, n):
            val = saaty_value(crit[i], crit[j])
            matr[i, j] = val
            matr[j, i] = 1.0 / val
    return matr

def create_matr_of_alt(crit, alts):
    n_alt = len(alts)
    alt_matrices = {}
    for c in crit:
        print(f"\nКритерий: {c}")
        matrix = np.eye(n_alt)
        for i in range(n_alt):
            for j in range(i+1, n_alt):
                val = saaty_value(alts[i], alts[j])
                matrix[i, j] = val
                matrix[j, i] = 1.0 / val
        alt_matrices[c] = matrix
    return alt_matrices

def calculate_weights(matr):
    col_sums = matr.sum(axis=0)
    normalized = matr / col_sums
    weights = normalized.mean(axis=1)
    return weights / weights.sum()

def result(criteria, alts, crit_matrix, alt_matrices):
    crit_weights = calculate_weights(crit_matrix)
    print("\nВеса критериев:")
    for i in range(len(criteria)):
        w = round(crit_weights[i], 3)
        p = round(crit_weights[i] * 100, 1)
        print(f"  {criteria[i]}: {w} ({p}%)")
    
    print("\nВеса альтернатив по каждому критерию:")
    alt_weights_matrix = []
    for crit in criteria:
        alt_weights = calculate_weights(alt_matrices[crit])
        alt_weights_matrix.append(alt_weights)
        print(f"\n{crit}:")
        for j in range(len(alts)):
            w = round(alt_weights[j], 3)
            print(f"  {alts[j]}: {w}")
    
    final = []
    for i in range(len(alts)):
        score = 0
        for j in range(len(criteria)):
            score += alt_weights_matrix[j][i] * crit_weights[j]
        final.append(score)
    
    results = []
    for i in range(len(alts)):
        results.append([alts[i], final[i]])
    
    for i in range(len(results)):
        for j in range(i+1, len(results)):
            if results[i][1] < results[j][1]:
                results[i], results[j] = results[j], results[i]
    
    return results

def print_results(results):
    for rank in range(len(results)):
        alt = results[rank][0]
        score = results[rank][1]
        s = round(score, 3)
        p = round(score * 100, 1)
        print(f"{rank+1}. {alt}: {s} ({p}%)")
    print(f"Лучший выбор: {results[0][0]}")

crit = input_crit()
alts = input_alts()
crit_matrix = create_matr_of_crit(crit)
alt_matrices = create_matr_of_alt(crit, alts)
results = result(crit, alts, crit_matrix, alt_matrices)
print_results(results)