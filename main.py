import numpy as np 

Population = []
ChromosomeSize = 10
PopulationSize = 20
MutationRate = 0.4

np.random.seed(42)

def InitPopulation(populationSize):
    for i in range(populationSize):
        chromosome = ""
        for j in range(ChromosomeSize):
            val = np.random.rand()
            if (val < 0.5):
                chromosome += "0"
            else:
                chromosome += "1"
        
        Population.append(chromosome)

Fitness = []
def CalculataFitness():
    
    for i in range(PopulationSize):
        s = Population[i]
        
        fit = 0 
        for j in s:
            if j == "1":
                fit+=1
        
        Fitness.append(fit)
    
def GetBestParents():

    sorted_indices = np.argsort(Fitness)

    best1_index = sorted_indices[-1]
    best2_index = sorted_indices[-2]

    return [
        Population[best1_index],
        Population[best2_index]
    ]

def CrossOver(cut_index, parents):
    best_parent1 = parents[0]
    best_parent2 = parents[1]
    
    new_child = best_parent1[:cut_index] + best_parent2[cut_index:]
    return new_child

def MutateChild(child, rate):
    new_child = ["0"] * 10
    child = list(child)
    
    for i in range(ChromosomeSize):
        random_val = np.random.rand()    
        if random_val < MutationRate:
            new_child[i] = "1" if child[i] == "0" else "0"
        else:
            new_child[i] = child[i]
    
    return ''.join(new_child)

maxFitness = 0
maxFitnessString = ""
def CalculateSingleFitenss(chromosome):
    fit = 0
    for i in chromosome:
        if i == "1":
            fit+=1
    
    return fit

InitPopulation(PopulationSize)

for i in range(100):
    Fitness.clear()
    CalculataFitness()
    
    best_parents = GetBestParents()
    
    new_corssover_child = CrossOver(ChromosomeSize // 2, best_parents)
    new_mutate_child = MutateChild(new_corssover_child, MutationRate)
    
    Population.append(new_mutate_child)
    
    new_best_fitness = CalculateSingleFitenss(new_mutate_child)
    Fitness.append(new_best_fitness)
    
    print(new_best_fitness)
    
    if new_best_fitness > maxFitness:
        maxFitness = new_best_fitness
        maxFitnessString = new_mutate_child

print("Max Fit",maxFitness)
print("Max Fit String",maxFitnessString)

# print(Population)
# print(Fitness)
# print(best_parents)
# print(new_corssover_child)
# print(new_mutate_child)