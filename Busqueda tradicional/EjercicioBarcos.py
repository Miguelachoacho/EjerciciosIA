from simpleai.search import SearchProblem, astar

estadoInicial= ((9,20,35,50))

class problemaBarcos(SearchProblem):
    def actions(self, state):
        return super().actions(state)

