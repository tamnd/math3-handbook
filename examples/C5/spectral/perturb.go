package spectral

import "math"

// Split returns the graphs of the edges inside the groups and of the edges between them.
func Split(g *Graph, group []int) (inside, between *Graph) {
	W := g.Dense()
	A := make([][]float64, g.N)
	B := make([][]float64, g.N)
	for i := range W {
		A[i] = make([]float64, g.N)
		B[i] = make([]float64, g.N)
		for j, w := range W[i] {
			if group[i] == group[j] {
				A[i][j] = w
			} else {
				B[i][j] = w
			}
		}
	}
	return FromWeights(A), FromWeights(B)
}

// Perturbation is one point of the experiment of Section 9.6: the ideal Laplacian of the edges inside the k
// groups, plus t times the Laplacian E of the edges between them.
type Perturbation struct {
	T     float64 // the scale of the edges between the groups
	Sin   float64 // the sine of the largest angle between the computed and the ideal eigenvector spaces
	NormE float64 // the spectral norm of E
	Delta float64 // lambda_{k+1} of the ideal Laplacian minus lambda_k of the actual one
	Bound float64 // NormE / Delta, or +Inf when Delta <= 0
}

// Perturb runs the experiment for each scale in ts. The ideal space is spanned by the indicator vectors of the k
// groups, scaled to unit length, which span the null space of the ideal Laplacian when each group is connected.
func Perturb(g *Graph, group []int, k int, ts []float64) []Perturbation {
	inside, between := Split(g, group)
	L0 := Laplacian(inside)
	ev0, _ := Smallest(L0)
	LB := Laplacian(between)
	evB, _ := Smallest(LB)
	sizes := make([]float64, k)
	for _, c := range group {
		sizes[c]++
	}
	var out []Perturbation
	for _, t := range ts {
		L := make([][]float64, g.N)
		for i := range L {
			L[i] = make([]float64, g.N)
			for j := range L[i] {
				L[i][j] = L0[i][j] + t*LB[i][j]
			}
		}
		ev, U := Smallest(L)
		M := make([][]float64, k) // M = Z^T U_k
		for a := range M {
			M[a] = make([]float64, k)
		}
		for i, c := range group {
			for b := 0; b < k; b++ {
				M[c][b] += U[i][b] / math.Sqrt(sizes[c])
			}
		}
		G := make([][]float64, k) // G = M^T M, whose smallest eigenvalue is cos^2 of the largest angle
		for a := range G {
			G[a] = make([]float64, k)
			for b := range G[a] {
				for c := 0; c < k; c++ {
					G[a][b] += M[c][a] * M[c][b]
				}
			}
		}
		cos2, _ := Smallest(G)
		p := Perturbation{T: t, Sin: math.Sqrt(math.Max(0, 1-cos2[0])), NormE: t * evB[g.N-1], Delta: ev0[k] - ev[k-1]}
		p.Bound = math.Inf(1)
		if p.Delta > 0 {
			p.Bound = p.NormE / p.Delta
		}
		out = append(out, p)
	}
	return out
}
