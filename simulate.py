import os

from graph import Graph

from graph_generator import KColorable_Graph_Generator

from first_fit import FirstFit
from optimized_CBIP import CBIP

def deleteFolderAndContents(path):
    # List all files in the directory
    if os.path.isfile(path):
        os.remove(path)  # Remove the file
    else:
        for filename in os.listdir(path):
            deleteFolderAndContents(os.path.join(path, filename))
        os.rmdir(path)

def printTable(table):
    if len(table) == 0:
        return
    
    # count the number of characters in each column.
    col_length = []
    for i in range(len(table[0])):
        col_length.append(0)
    
    for row in table:
        for i in range(len(row)):
            if len(row[i]) > col_length[i]:
                col_length[i] = len(row[i])
    
    out = ''
    for i in range(len(table)):
        if i != 0:
            out += '\n'
        if len(table[i]) == 0:
            out += ' - - - '
            continue
        for j in range(len(table[i])):
            out += table[i][j]
            spaces = 5 + (col_length[j] - len(table[i][j]))
            for k in range(spaces):
                out += ' '
        if i == 0:
            out += '\n'
            for j in range(len(out)):
                out += '-'
    
    print(out)

data_folder = os.getcwd() + "\\data"
if os.path.exists(data_folder):
    deleteFolderAndContents(data_folder)

# The values of k increment from 2 to 4 inclusive, but only for First Fit.

# N = number of graphs tested for each unique 'n' and 'k'
# n = number of vertices per graph
# - This value starts at 'first_n', then increments by 'n_increment' after testing 'N' graphs.
# - Graphs stop being tested when 'N' graphs with 'max_nodes' vetices have been tested.
# k = fewest colors needed to color these graphs (used in graph generation)
# p = probability of having an edge between two vertices

N = 100
p = 0.5
max_nodes = 200
first_n = 50
n_increment = 50

table_FF = []
table_CBIP = []
table_FF.append(['Algorithm', 'k', 'n', 'N', 'avg. comp. ratio', 'comp. ratio std. dev.'])
for k in range(2, 5):
    print('Running tests for k = ' + str(k) + '...')
    n = first_n
    # g_gen = Generator(n, k, p)
    g_gen = KColorable_Graph_Generator()
    while n <= max_nodes:
        print('Running tests for n = ' + str(n) + '...')
        comp_ratios_ff = []
        comp_ratios_cbip = []
        for i in range(N):
            graph = g_gen.generate_online_kcolourable_graph(n, k, p)
            colors_ff = FirstFit(graph)
            comp_ratios_ff.append(max(colors_ff.values()) / k)
            if k == 2:
                colors_cbip = CBIP(graph)
                comp_ratios_cbip.append(max(colors_cbip.values()) / k)
        
        avg_cr_ff = round(sum(comp_ratios_ff) / N, 7)
        total_squared_diff_ff = 0
        for i in range(len(comp_ratios_ff)):
            total_squared_diff_ff += pow(comp_ratios_ff[i] - avg_cr_ff, 2)
        std_dev_cr_ff = round(pow(total_squared_diff_ff / N, 1/2), 7)
        
        table_FF.append(['FirstFit', str(k), str(n), str(N), str(avg_cr_ff), str(std_dev_cr_ff)])
        
        if k == 2:
            avg_cr_cbip = round(sum(comp_ratios_cbip) / N, 7)
            total_squared_diff_cbip = 0
            for i in range(len(comp_ratios_cbip)):
                total_squared_diff_cbip += pow(comp_ratios_cbip[i] - avg_cr_cbip, 2)
            std_dev_cr_cbip = round(pow(total_squared_diff_ff / N, 1/2), 7)
        
            table_CBIP.append(['CBIP', str(k), str(n), str(N), str(avg_cr_cbip), str(std_dev_cr_cbip)])
        
        n += n_increment
    table_FF.append([])

for row in table_CBIP:
    table_FF.append(row)

printTable(table_FF)