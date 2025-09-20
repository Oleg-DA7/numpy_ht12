import pygad
import numpy as np

# Дані
class Product():
  def __init__(self, name, space, price):
    self.name = name
    self.space = space
    self.price = price

products_list = []
products_list.append(Product('Refrigerator A', 0.751, 999.90))
products_list.append(Product('Cell phone', 0.00000899, 2199.12))
products_list.append(Product('TV 55', 0.400, 4346.99))
products_list.append(Product("TV 50' ", 0.290, 3999.90))
products_list.append(Product("TV 42' ", 0.200, 2999.00))
products_list.append(Product("Notebook A", 0.00350, 2499.90))
products_list.append(Product("Ventilator", 0.496, 199.90))
products_list.append(Product("Microwave A", 0.0424, 308.66))
products_list.append(Product("Microwave B", 0.0544, 429.90))
products_list.append(Product("Microwave C", 0.0319, 299.29))
products_list.append(Product("Refrigerator B", 0.635, 849.00))
products_list.append(Product("Refrigerator C", 0.870, 1199.89))
products_list.append(Product("Notebook B", 0.498, 1999.90))
products_list.append(Product("Notebook C", 0.527, 3999.00))

# Витягуємо ваги (об'єми) та цінності
weights = np.array([p.space for p in products_list])
values = np.array([p.price for p in products_list])
capacity = 3.0  # Обмеження вантажівки


def fitness_func(ga_instance, solution, solution_idx):
    total_value = np.sum([p.price for i, p in enumerate(products_list) if solution[i] == 1])
    total_weight = np.sum([p.space for i, p in enumerate(products_list) if solution[i] == 1])
    if total_weight > capacity:
        return 0
    return total_value

# Початкова популяція: 50 хромосом, кожна — бінарний вектор довжиною 14
initial_population = np.random.randint(2, size=(50, 14))  # 0 або 1

num_generations = 100  # Кількість поколінь
num_parents_mating = 10  # Кількість батьків для кросовера
sol_per_pop = 50  # Розмір популяції
num_genes = len(products_list)  # Кількість генів (14 товарів)
crossover_type = "single_point"  # Початковий тип кросовера
mutation_type = "random"  # Початковий тип мутації
mutation_probability = 0.01  # Ймовірність мутації
parent_selection_type = "sss"  # Steady-state selection
keep_parents = 2  # Зберігати 2 найкращих батьків

ga_instance = pygad.GA(
    num_generations=num_generations,
    num_parents_mating=num_parents_mating,
    fitness_func=fitness_func,
    sol_per_pop=sol_per_pop,
    num_genes=num_genes,
    initial_population=initial_population,
    gene_type=int,  # Гени - бінарні числа (0/1)
    parent_selection_type=parent_selection_type,
    keep_parents=keep_parents,
    crossover_type=crossover_type,
    mutation_type=mutation_type,
    mutation_probability=mutation_probability
)

ga_instance = pygad.GA(
    num_generations=num_generations,
    num_parents_mating=num_parents_mating,
    fitness_func=fitness_func,
    sol_per_pop=sol_per_pop,
    num_genes=num_genes,
    initial_population=initial_population,
    gene_type=int,  # Гени — цілі числа (0/1)
    parent_selection_type=parent_selection_type,
    keep_parents=keep_parents,
    crossover_type=crossover_type,
    mutation_type=mutation_type,
    mutation_probability=mutation_probability
)

# Запуск алгоритму
ga_instance.run()

# Виведення результату
solution, solution_fitness, solution_idx = ga_instance.best_solution()
print("Найкраще рішення:", solution)
print("Фітнес (цінність):", solution_fitness)
print("Об'єм:", np.sum(solution * weights))
print("Обрані товари:")
for i, val in enumerate(solution):
    if val == 1:
        print(f"- {products_list[i].name} (Об'єм: {products_list[i].space}, Цінність: {products_list[i].price})")

crossover_types = ["single_point", "two_points", "uniform", "scattered"]
mutation_types = ["random", "swap", "inversion", "scramble"]

crossover_types = ["single_point", "two_points", "uniform", "scattered"]
mutation_types = ["random", "swap", "inversion", "scramble"]
results = []

for cross in crossover_types:
    for mut in mutation_types:
        ga_instance = pygad.GA(
            num_generations=num_generations,
            num_parents_mating=num_parents_mating,
            fitness_func=fitness_func,
            sol_per_pop=sol_per_pop,
            num_genes=num_genes,
            initial_population=initial_population,
            gene_type=int,
            parent_selection_type=parent_selection_type,
            keep_parents=keep_parents,
            crossover_type=cross,
            mutation_type=mut,
            mutation_probability=mutation_probability
        )
        ga_instance.run()
        solution, solution_fitness, _ = ga_instance.best_solution()
        total_weight = np.sum(solution * weights)
        results.append({
            "crossover": cross,
            "mutation": mut,
            "fitness": solution_fitness,
            "weight": total_weight,
            "solution": solution
        })
        print(f"Кросовери: {cross}, Мутація: {mut}, Фітнес: {solution_fitness}, Об'єм: {total_weight}")

# Виведення найкращого результату
best_result = max(results, key=lambda x: x["fitness"])
print("\nНайкращий результат:")
print(f"Кросовери: {best_result['crossover']}, Мутація: {best_result['mutation']}")
print(f"Фітнес: {best_result['fitness']}, Об'єм: {best_result['weight']}")
print("Обрані товари:")
for i, val in enumerate(best_result["solution"]):
    if val == 1:
        print(f"- {products_list[i].name} (Об'єм: {products_list[i].space}, Цінність: {products_list[i].price})")

ga_instance = pygad.GA(
    num_generations=num_generations,
    num_parents_mating=num_parents_mating,
    fitness_func=fitness_func,
    sol_per_pop=sol_per_pop,
    num_genes=num_genes,
    initial_population=initial_population,
    gene_type=int,
    parent_selection_type=parent_selection_type,
    keep_parents=keep_parents,
    crossover_type="single_point",
    mutation_type="inversion",
    mutation_probability=mutation_probability
)
ga_instance.run()
ga_instance.plot_fitness()

