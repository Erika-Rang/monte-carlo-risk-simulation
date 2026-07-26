## Project Structure

The repository provides two approaches for Monte Carlo risk estimation:

1. **Sequential Implementation**
   - Runs all iterations in a single process.
   - Serves as a baseline for performance comparison.

2. **Multiprocessing Implementation**
   - Parallelizes the simulation using multiple CPU cores.
   - Reduces computation time for large numbers of iterations.
   - Demonstrates the benefits of parallel computing in stochastic simulations.
