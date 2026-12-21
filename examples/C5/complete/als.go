package complete

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// ALSObjective returns F(U, V) = 1/2 ||P_Omega(Y - U V^T)||_F^2 + lam/2 (||U||_F^2 + ||V||_F^2).
func ALSObjective(Y [][]float64, M [][]bool, U, V [][]float64, lam float64) float64 {
	f := 0.0
	for i, row := range Y {
		for j, y := range row {
			if M[i][j] {
				d := y - dot(U[i], V[j])
				f += d * d
			}
		}
	}
	return 0.5*f + 0.5*lam*(sq(U)+sq(V))
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i, x := range a {
		s += x * b[i]
	}
	return s
}

func sq(A [][]float64) float64 {
	s := 0.0
	for _, row := range A {
		s += dot(row, row)
	}
	return s
}

// RidgeRows returns the matrix whose row i minimizes 1/2 sum over the observed j of (Y_ij - u^T v_j)^2 +
// lam/2 ||u||^2, the ridge regression of the observed entries of row i of Y on the rows v_j of V.
func RidgeRows(Y [][]float64, M [][]bool, V [][]float64, lam float64) [][]float64 {
	k := len(V[0])
	U := Zeros(len(Y), k)
	G := Zeros(k, k)
	b := make([]float64, k)
	for i, row := range Y {
		for a := range k {
			clear(G[a])
			G[a][a] = lam
		}
		clear(b)
		for j, y := range row {
			if !M[i][j] {
				continue
			}
			v := V[j]
			for a := range k {
				b[a] += y * v[a]
				for c := a; c < k; c++ {
					G[a][c] += v[a] * v[c]
				}
			}
		}
		U[i] = cholSolve(G, b)
	}
	return U
}

// cholSolve solves G x = b for G positive definite, of which it reads the upper triangle and overwrites the lower.
func cholSolve(G [][]float64, b []float64) []float64 {
	k := len(b)
	for j := range k {
		s := G[j][j]
		for c := range j {
			s -= G[j][c] * G[j][c]
		}
		d := math.Sqrt(s)
		G[j][j] = d
		for i := j + 1; i < k; i++ {
			t := G[j][i]
			for c := range j {
				t -= G[i][c] * G[j][c]
			}
			G[i][j] = t / d
		}
	}
	x := append([]float64(nil), b...)
	for i := range k {
		for c := range i {
			x[i] -= G[i][c] * x[c]
		}
		x[i] /= G[i][i]
	}
	for i := k - 1; i >= 0; i-- {
		for c := i + 1; c < k; c++ {
			x[i] -= G[c][i] * x[c]
		}
		x[i] /= G[i][i]
	}
	return x
}

// ALS runs alternating least squares for F from V0: each step solves a ridge regression for each row of U, then
// one for each row of V. It returns U, V and F after each step.
func ALS(Y [][]float64, M [][]bool, lam float64, V0 [][]float64, steps int) ([][]float64, [][]float64, []float64) {
	V := V0
	var U [][]float64
	Yt, Mt := Transpose(Y), transposeMask(M)
	var objs []float64
	for range steps {
		U = RidgeRows(Y, M, V, lam)
		V = RidgeRows(Yt, Mt, U, lam)
		objs = append(objs, ALSObjective(Y, M, U, V, lam))
	}
	return U, V, objs
}

func transposeMask(M [][]bool) [][]bool {
	T := make([][]bool, len(M[0]))
	for j := range T {
		T[j] = make([]bool, len(M))
		for i := range M {
			T[j][i] = M[i][j]
		}
	}
	return T
}

// Start returns the random start of ALS: a p by k matrix of standard normal numbers with the seed, row by row.
func Start(seed uint64, p, k int) [][]float64 {
	return Normals(cluster.NewRng(seed), p, k)
}

// Product returns U V^T.
func Product(U, V [][]float64) [][]float64 {
	return mul(U, Transpose(V))
}
