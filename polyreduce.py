from graph import Graph
from VfyFive6thsIndependentSet import VfyFive6thsIndependentSet
from math import ceil, floor ## *** F25 FINAL EXAM — IF NEEDED

## *** F25 FINAL EXAM — YOU WILL DEFINITELY NEED make_new_node, AND
## *** F25 FINAL EXAM — MUST DECIDE IF YOU NEED graph_complement
from WCBC_utils import make_new_node, graph_complement
 
'''
  make_new_node(node_names)
      Argument: node_names -- list of node names already taken.

      Returns a node name in the form Z<idx> (e.g., Z3, where idx is a
      positive int, and Z<idx> is not in node names


  graph_complement(graph_str, directed_=False)

      Returns a list of edges in the complement of the
      graph defined by the white-space delimited edges in
      a graph. 

      If there are no edges connecting a node in the graph
      complement, then a loopback edge for that node is
      included in the return list
'''

name = 'PolyReduceThirdNodeCoverToFive6thsIndependentSet()'
VERBOSE = True
def printV(text):
    if VERBOSE: print(f'VERBOSE: {name} - {text}')

DEV = False
def printD(text):
    if DEV: print(f'DEV: {name} - {text}')
    
def PolyReduceThirdNodeCoverToFive6thsIndependentSet(TNC_instance):
    g = Graph(TNC_instance, weighted=False, directed=False)
    nodes = list(g.nodes.keys())
    num_nodes = len(nodes)

    # final IS size = (5/6) final total nodes
    # (2/3)nodes + A = (5/6)(nodes + A)
    # (2/3)nodes + A = (5/6)nodes + (5/6)A
    # (1/6)nodes = (1/6)A
    # A = nodes
    num_new_nodes = num_nodes ## *** F25 FINAL EXAM — CHANGE ME TO CORRECT VALUE
    new_nodes = []
    
    for node in range(num_new_nodes):
        new_node = make_new_node(nodes + new_nodes)
        nodes.append(new_node)
        new_nodes.append(new_node)

    ## *** F25 FINAL EXAM — create edges for the new nodes
    new_edges = []
    for new in new_nodes:
                new_edges.append(f'{new},{new}')    # config to be island nodes so they add to IS

    # no need for graph complement because the complement of a cover in the original graph is already an independent set
    
    ## *** F25 FINAL EXAM — IF NEEDED CHANGE WITH GRAPH TRANSFORMATION
    edges = TNC_instance ## *** F25 FINAL EXAM — CHANGE?? 
                
    Five6ths_IS_instance = edges + f" {' '.join(new_edges)}"
                                     
    printV(f'5/6 Independent set instance  = "{Five6ths_IS_instance}"')
    return Five6ths_IS_instance

C =  PolyReduceThirdNodeCoverToFive6thsIndependentSet
                                                   

def vfyThirdNodeCovervViaVfyFive6thsIndependentSet(TNC_instance,S,H):
    Five6ths_IS_instance = C(TNC_instance)
    
    g = Graph(Five6ths_IS_instance, weighted=False, directed=False)
    nodes = list(g.nodes.keys()) #Convert to list
    
    H_Five6ths_IS = ' '.join([node for node in nodes if node not in H.split()])

    printV('Hint for 5/6 Independent Set  verifier to use on converted' + \
           f' instance: "{H_Five6ths_IS}":\n ' + \
           f'        (nodes in 5/6 ISinstance, but not in H = "{H}")')
    result = \
        VfyFive6thsIndependentSet(Five6ths_IS_instance,S,H_Five6ths_IS)
                                                   
    return result


if __name__ == '__main__':

    def test_case(F,I,S,H,expected,num,comment=''):
        err = '** '
        result = F(I,S,H)
        func_name = str(F).split()[1]
        func_call = f'''{func_name}("{I}","{S}","{H}")'''
        if result == expected: err = ''
        e = expected
        print (f'{err}test #{num} {func_call}: expected "{e}", received "{result}"')
        print (f'test #{num} Explanation: {comment}\n')
        return num + 1

    F = vfyThirdNodeCovervViaVfyFive6thsIndependentSet
    num = 1

    I = 'a,b b,c c,d'                    
    exp = 'a does not cover 4 node graph'
    num = test_case(F,I,'yes','a','unsure',num,exp)    

    I = 'a,b'                    
    exp = 'Too few nodes for 1/3 node cover'
    num = test_case(F,I,'yes','a','unsure',num,exp)    
    
    I = 'a,b a,c'                    
    exp = 'a covers 3 node graph'
    num = test_case(F,I,'yes','a','correct',num,exp)    