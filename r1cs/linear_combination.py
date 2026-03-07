from field.field_element import FieldElement

class LinearCombination: 
    def __init__(self):
        self.terms={}
        
    def add_terms(self, var, coeff):
        if not isinstance (coeff, FieldElement):
            raise ValueError ("Coefficient must be a Field Element")
        self.terms[var.index]=self.terms.get(var.index, FieldElement(0, coeff.p)) + coeff 
        return self

    #once again revaluate this method before moving to part 3

    def evaluate(self, witness):
        total= FieldElement(0, witness[0].p)
        for idx, coeff in self.terms.items():
            total+= coeff*witness[idx]
        return total

    def __repr__(self):
        return "+".join(f"{c}.z[{i}]" for i, c in self.terms.items())