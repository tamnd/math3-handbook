package classify

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

// chol returns the lower triangular L with A = L L^T, or an error when A is not positive definite.
func chol(A [][]float64) ([][]float64, error) {
	n := len(A)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
		for j := 0; j <= i; j++ {
			s := A[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			if i == j {
				if s <= 0 {
					return nil, errors.New("classify: matrix not positive definite")
				}
				L[i][i] = math.Sqrt(s)
			} else {
				L[i][j] = s / L[j][j]
			}
		}
	}
	return L, nil
}

// lower solves L z = b for a lower triangular L.
func lower(L [][]float64, b []float64) []float64 {
	z := make([]float64, len(b))
	for i := range b {
		s := b[i]
		for k := 0; k < i; k++ {
			s -= L[i][k] * z[k]
		}
		z[i] = s / L[i][i]
	}
	return z
}

// upper solves L^T x = z for a lower triangular L.
func upper(L [][]float64, z []float64) []float64 {
	n := len(z)
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := z[i]
		for k := i + 1; k < n; k++ {
			s -= L[k][i] * x[k]
		}
		x[i] = s / L[i][i]
	}
	return x
}

// solve returns the x with A x = b for a positive definite A.
func solve(A [][]float64, b []float64) ([]float64, error) {
	L, err := chol(A)
	if err != nil {
		return nil, err
	}
	return upper(L, lower(L, b)), nil
}

// Gaussian is a fitted Gaussian classifier: the priors, the means and the Cholesky factors of the covariances of
// the K classes. For LDA all K factors are the factor of the pooled covariance.
type Gaussian struct {
	Prior []float64
	Mean  [][]float64
	Cov   [][][]float64
	l     [][][]float64
}

// classStats returns the counts, the means and the scatter matrices sum (x - m_k)(x - m_k)^T of the K classes.
func classStats(X [][]float64, y []int, K int) ([]int, [][]float64, [][][]float64) {
	p := len(X[0])
	n := make([]int, K)
	M := make([][]float64, K)
	S := make([][][]float64, K)
	for k := range M {
		M[k] = make([]float64, p)
		S[k] = make([][]float64, p)
		for a := range S[k] {
			S[k][a] = make([]float64, p)
		}
	}
	for i, x := range X {
		n[y[i]]++
		for j, v := range x {
			M[y[i]][j] += v
		}
	}
	for k := range M {
		for j := range M[k] {
			M[k][j] /= float64(n[k])
		}
	}
	for i, x := range X {
		m := M[y[i]]
		for a := 0; a < p; a++ {
			for b := 0; b < p; b++ {
				S[y[i]][a][b] += (x[a] - m[a]) * (x[b] - m[b])
			}
		}
	}
	return n, M, S
}

// FitGaussian fits LDA (pooled false gives QDA) by alg:clf-lda: the priors n_k / n, the class means, and either the
// pooled covariance, the sum of the scatter matrices over n - K, or the class covariances, scatter over n_k - 1.
func FitGaussian(X [][]float64, y []int, K int, pooled bool) (*Gaussian, error) {
	n, M, S := classStats(X, y, K)
	p := len(X[0])
	g := &Gaussian{Prior: make([]float64, K), Mean: M, Cov: make([][][]float64, K), l: make([][][]float64, K)}
	W := make([][]float64, p)
	for a := range W {
		W[a] = make([]float64, p)
		for k := 0; k < K; k++ {
			for b := 0; b < p; b++ {
				W[a][b] += S[k][a][b] / float64(len(X)-K)
			}
		}
	}
	for k := 0; k < K; k++ {
		g.Prior[k] = float64(n[k]) / float64(len(X))
		if pooled {
			g.Cov[k] = W
		} else {
			C := make([][]float64, p)
			for a := range C {
				C[a] = make([]float64, p)
				for b := range C[a] {
					C[a][b] = S[k][a][b] / float64(n[k]-1)
				}
			}
			g.Cov[k] = C
		}
		L, err := chol(g.Cov[k])
		if err != nil {
			return nil, err
		}
		g.l[k] = L
	}
	return g, nil
}

// Scores returns log pi_k - (1/2) log det Sigma_k - (1/2) |x - mu_k|^2 in the metric of Sigma_k, the logarithm of
// pi_k f_k(x) up to a constant that is the same for all k.
func (g *Gaussian) Scores(x []float64) []float64 {
	s := make([]float64, len(g.Prior))
	for k := range s {
		d := make([]float64, len(x))
		for j := range x {
			d[j] = x[j] - g.Mean[k][j]
		}
		z := lower(g.l[k], d)
		q, ld := 0.0, 0.0
		for j := range z {
			q += z[j] * z[j]
			ld += 2 * math.Log(g.l[k][j][j])
		}
		s[k] = math.Log(g.Prior[k]) - ld/2 - q/2
	}
	return s
}

// Posterior returns the fitted probabilities of the K classes at x.
func (g *Gaussian) Posterior(x []float64) []float64 {
	return softmax(g.Scores(x))
}

// Predict returns the class of largest score for each row of X.
func (g *Gaussian) Predict(X [][]float64) []int {
	out := make([]int, len(X))
	for i, x := range X {
		out[i] = argmax(g.Scores(x))
	}
	return out
}

func argmax(s []float64) int {
	b := 0
	for k := range s {
		if s[k] > s[b] {
			b = k
		}
	}
	return b
}

// softmax returns exp(s_k) / sum_l exp(s_l), computed after subtracting the largest s_l.
func softmax(s []float64) []float64 {
	m := s[argmax(s)]
	out := make([]float64, len(s))
	t := 0.0
	for k, v := range s {
		out[k] = math.Exp(v - m)
		t += out[k]
	}
	for k := range out {
		out[k] /= t
	}
	return out
}

// LDANormal returns w = Sigma^{-1}(mu_1 - mu_0) and c, so that LDA with two classes assigns x to class 1 when
// w^T x + c > 0.
func (g *Gaussian) LDANormal() ([]float64, float64) {
	p := len(g.Mean[0])
	d := make([]float64, p)
	for j := range d {
		d[j] = g.Mean[1][j] - g.Mean[0][j]
	}
	w := upper(g.l[0], lower(g.l[0], d))
	c := math.Log(g.Prior[1] / g.Prior[0])
	for j := range w {
		c -= w[j] * (g.Mean[1][j] + g.Mean[0][j]) / 2
	}
	return w, c
}

// Fisher returns the eigenvalues, in decreasing order, and the directions of the generalized eigenproblem
// B w = lambda W w, where B = sum_k n_k (m_k - m)(m_k - m)^T and W is the sum of the scatter matrices of the classes.
// Each direction w is scaled so that w^T W w = n - K, so the pooled variance within the classes along w is 1.
func Fisher(X [][]float64, y []int, K int) ([]float64, [][]float64, error) {
	n, M, S := classStats(X, y, K)
	p := len(X[0])
	m := make([]float64, p)
	for k := range M {
		for j := range m {
			m[j] += float64(n[k]) * M[k][j] / float64(len(X))
		}
	}
	W := make([][]float64, p)
	B := make([][]float64, p)
	for a := 0; a < p; a++ {
		W[a] = make([]float64, p)
		B[a] = make([]float64, p)
		for b := 0; b < p; b++ {
			for k := 0; k < K; k++ {
				W[a][b] += S[k][a][b]
				B[a][b] += float64(n[k]) * (M[k][a] - m[a]) * (M[k][b] - m[b])
			}
		}
	}
	L, err := chol(W)
	if err != nil {
		return nil, nil, err
	}
	// C = L^{-1} B L^{-T}, symmetric, with the same eigenvalues as W^{-1} B.
	T := make([][]float64, p) // T = L^{-1} B, by columns of B
	for b := 0; b < p; b++ {
		col := make([]float64, p)
		for a := range col {
			col[a] = B[a][b]
		}
		z := lower(L, col)
		for a := range z {
			if T[a] == nil {
				T[a] = make([]float64, p)
			}
			T[a][b] = z[a]
		}
	}
	C := make([][]float64, p)
	for a := range C {
		C[a] = lower(L, T[a]) // row a of T L^{-T} is L^{-1} applied to row a of T
	}
	vals, vecs := describe.Eigen(C)
	dirs := make([][]float64, len(vals))
	for k := range vals {
		v := make([]float64, p)
		for a := range v {
			v[a] = vecs[a][k]
		}
		w := upper(L, v)
		s := math.Sqrt(float64(len(X) - K))
		big := 0
		for a := range w {
			if math.Abs(w[a]) > math.Abs(w[big]) {
				big = a
			}
		}
		if w[big] < 0 {
			s = -s
		}
		for a := range w {
			w[a] *= s
		}
		dirs[k] = w
	}
	return vals, dirs, nil
}
