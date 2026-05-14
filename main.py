from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(3, 3)
qc.h([0,1,2])
qc.measure([0,1,2], [0,1,2])

aer_sim = AerSimulator()
result = aer_sim.run(qc, shots=1000).result()
qc.draw(output="mpl", filename="circuit-mpl.jpeg")
print(result.get_counts())
