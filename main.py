from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import streamlit as st

st.title("Quantum Coin Toss")
st.write("This is a quantum coin toss simulator")
if st.button("Toss Coin"):
        
    qc = QuantumCircuit(1,1)
    qc.h(0)
    qc.measure(0,0)


    aer_sim = AerSimulator()
    result = aer_sim.run(qc, shots=1).result()
    #qc.draw(output="mpl", filename="circuit-mpl.jpeg")
    count = result.get_counts()
    ans = list(count.keys())[0]
    #st.write(count)
    #st.write(ans)
    if ans == "0":
        st.success("Heads")
        st.balloons()
    else:
        st.error("Tails")
        st.snow()
    
    st.info("Press the button again to toss the coin")
    st.code(qc.draw())
