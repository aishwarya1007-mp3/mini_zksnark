import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv(
    "benchmarks/benchmark_results.csv"
)


plt.figure(figsize=(8,5))
plt.plot(
    df["degree"],
    df["commit_ms"],
    marker="o"
)
plt.xscale("log")
plt.title("KZG Commitment Time")
plt.xlabel("Polynomial Degree")
plt.ylabel("Time (ms)")
plt.grid(True)
plt.savefig(
    "benchmarks/graphs/commitment_time.png"
)
plt.close()


plt.figure(figsize=(8,5))
plt.plot(
    df["degree"],
    df["open_ms"],
    marker="o"
)
plt.xscale("log")
plt.title("KZG Opening Time")
plt.xlabel("Polynomial Degree")
plt.ylabel("Time (ms)")
plt.grid(True)
plt.savefig(
    "benchmarks/graphs/opening_time.png"
)
plt.close()


plt.figure(figsize=(8,5))
plt.plot(
    df["degree"],
    df["verify_ms"],
    marker="o"
)
plt.xscale("log")
plt.title("KZG Verification Time")
plt.xlabel("Polynomial Degree")
plt.ylabel("Time (ms)")
plt.grid(True)
plt.savefig(
    "benchmarks/graphs/verification_time.png"
)
plt.close()


plt.figure(figsize=(8,5))
plt.plot(
    df["degree"],
    df["proof_size"],
    marker="o"
)
plt.xscale("log")
plt.title("Proof Size")
plt.xlabel("Polynomial Degree")
plt.ylabel("Bytes")
plt.grid(True)
plt.savefig(
    "benchmarks/graphs/proof_size.png"
)
plt.close()

print("Graphs generated")
