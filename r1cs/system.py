from variable import Variable
from field.field_element import FieldElement

class R1CSSystem:
	def __init__(self, field_prime):
		self.p=field_prime
		self.variables=[Variable(0, "1")]
		self.constraints=[]
		self.witness=[FieldElement(1, self.p)]
		
	def new_variable(self, value=None, name=None):
		idx=len(self.variables)
		var=Variable(idx, name)
		self.variables.append(var)
		self.witness.append(
			FieldElement(value, self.p) if value is not None else FieldElement(0, self.p)
		)
		return var
	
	def add_constraint(self, constraint):
		self.constraints.append(constraint)

	def is_satisfied(self):
		return all (c.is_satisfied (self.witness) for c in self.constraints)

