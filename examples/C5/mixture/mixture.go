// Package mixture fits mixtures of normal distributions by the EM algorithm. It is the program of Chapter 8 of C5
// Data Analysis: EM with a floor on the variances, the choice of the number of components by BIC, EM with a
// spherical covariance that tends to Lloyd's algorithm, and EM for a bivariate normal with missing values.
package mixture

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

// Model is a mixture of k normal distributions in p dimensions.
type Model struct {
	W     []float64     // the weights pi_j, positive with sum 1
	Mu    [][]float64   // the means mu_j
	Sigma [][][]float64 // the covariance matrices Sigma_j
}

// K returns the number of components.
func (m Model) K() int { return len(m.W) }

// LogNormal returns the log of the density of N_p(mu, Sigma) at x, where L is the Cholesky factor of Sigma.
func LogNormal(x, mu []float64, L [][]float64) float64 {
	p := len(x)
	z := make([]float64, p)
	q, logdet := 0.0, 0.0
	for i := 0; i < p; i++ {
		v := x[i] - mu[i]
		for k := 0; k < i; k++ {
			v -= L[i][k] * z[k]
		}
		z[i] = v / L[i][i]
		q += z[i] * z[i]
		logdet += math.Log(L[i][i])
	}
	return -0.5*float64(p)*math.Log(2*math.Pi) - logdet - 0.5*q
}

// logSumExp returns log(sum exp a_j) without overflow.
func logSumExp(a []float64) float64 {
	top := math.Inf(-1)
	for _, v := range a {
		top = math.Max(top, v)
	}
	if math.IsInf(top, -1) {
		return top
	}
	s := 0.0
	for _, v := range a {
		s += math.Exp(v - top)
	}
	return top + math.Log(s)
}

// factors returns the Cholesky factors of the covariances of m. It panics if one of them is not positive definite,
// which the floor of MStep rules out.
func factors(m Model) [][][]float64 {
	Ls := make([][][]float64, m.K())
	for j, S := range m.Sigma {
		L, err := describe.Cholesky(S)
		if err != nil {
			panic(err)
		}
		Ls[j] = L
	}
	return Ls
}

// EStep returns the responsibilities gamma[i][j] of the components for the points and the log-likelihood of m.
func EStep(X [][]float64, m Model) ([][]float64, float64) {
	Ls := factors(m)
	gamma := make([][]float64, len(X))
	ll := 0.0
	a := make([]float64, m.K())
	for i, x := range X {
		for j := range a {
			a[j] = math.Log(m.W[j]) + LogNormal(x, m.Mu[j], Ls[j])
		}
		s := logSumExp(a)
		ll += s
		gamma[i] = make([]float64, m.K())
		for j := range a {
			gamma[i][j] = math.Exp(a[j] - s)
		}
	}
	return gamma, ll
}

// LogLik returns the log-likelihood of the model m for the points X.
func LogLik(X [][]float64, m Model) float64 {
	_, ll := EStep(X, m)
	return ll
}

// Floor returns the symmetric matrix S with each eigenvalue below floor raised to floor.
func Floor(S [][]float64, floor float64) [][]float64 {
	ev, V := describe.Eigen(S)
	if ev[len(ev)-1] >= floor {
		return S
	}
	p := len(S)
	out := make([][]float64, p)
	for a := range out {
		out[a] = make([]float64, p)
		for b := range out[a] {
			for k, l := range ev {
				out[a][b] += V[a][k] * math.Max(l, floor) * V[b][k]
			}
		}
	}
	return out
}

// MStep returns the model that maximizes the expected complete-data log-likelihood for the responsibilities gamma:
// the weights N_j/n, the weighted means and the weighted covariances with the divisor N_j. Each eigenvalue of a
// covariance below floor is raised to floor; with floor = 0 nothing changes.
func MStep(X [][]float64, gamma [][]float64, floor float64) Model {
	// region gmm-mstep
	n, p, k := len(X), len(X[0]), len(gamma[0])
	m := Model{W: make([]float64, k), Mu: make([][]float64, k), Sigma: make([][][]float64, k)}
	for j := 0; j < k; j++ {
		nj := 0.0
		mu := make([]float64, p)
		for i, x := range X {
			nj += gamma[i][j]
			for a := range x {
				mu[a] += gamma[i][j] * x[a]
			}
		}
		for a := range mu {
			mu[a] /= nj
		}
		S := make([][]float64, p)
		for a := range S {
			S[a] = make([]float64, p)
		}
		for i, x := range X {
			for a := 0; a < p; a++ {
				for b := 0; b < p; b++ {
					S[a][b] += gamma[i][j] * (x[a] - mu[a]) * (x[b] - mu[b])
				}
			}
		}
		for a := range S {
			for b := range S[a] {
				S[a][b] /= nj
			}
		}
		m.W[j], m.Mu[j] = nj/float64(n), mu
		if floor > 0 {
			S = Floor(S, floor)
		}
		m.Sigma[j] = S
	}
	// endregion
	return m
}

// EM runs at most iters steps of EM from m0 and stops when a step raises the log-likelihood by less than tol. It
// returns the model, the log-likelihood before each step and after the last one, and the number of steps.
func EM(X [][]float64, m0 Model, iters int, floor, tol float64) (Model, []float64, int) {
	// region gmm-em
	m := m0
	gamma, ll := EStep(X, m)
	trace := []float64{ll}
	for t := 1; t <= iters; t++ {
		m = MStep(X, gamma, floor) // the M step
		gamma, ll = EStep(X, m)    // the E step, which also gives the log-likelihood
		trace = append(trace, ll)
		if ll-trace[t-1] < tol {
			return m, trace, t
		}
	}
	// endregion
	return m, trace, iters
}

// MLCovariance returns the covariance matrix of the rows of X with the divisor n.
func MLCovariance(X [][]float64) [][]float64 {
	S := describe.Covariance(X)
	n := float64(len(X))
	for a := range S {
		for b := range S[a] {
			S[a][b] *= (n - 1) / n
		}
	}
	return S
}

// Start returns a starting model with k components: the means are k-means++ seeds, each covariance is the
// covariance of all the points with the divisor n, and the weights are equal.
func Start(r *cluster.Rng, X [][]float64, k int) Model {
	S := MLCovariance(X)
	m := Model{Mu: cluster.SeedPlusPlus(r, X, k)}
	for range k {
		m.W = append(m.W, 1/float64(k))
		m.Sigma = append(m.Sigma, S)
	}
	return m
}

// Held reports whether a fit to n points is held by the floor: an eigenvalue of a covariance is at the floor, up to
// rounding, or a component has a weight below (p+1)/n, so that it rests on fewer than p+1 points. Such a fit sits
// near a spike of the likelihood (part 1 of the theorem on the unbounded likelihood), and its value depends on floor.
func Held(m Model, n int, floor float64) bool {
	p := len(m.Mu[0])
	for j, S := range m.Sigma {
		ev, _ := describe.Eigen(S)
		if m.W[j] < float64(p+1)/float64(n) || ev[len(ev)-1] < 2*floor {
			return true
		}
	}
	return false
}

// Fit returns the best of runs runs of EM, each from Start with at most iters steps, and its log-likelihood. It
// discards the runs that are held by the floor; when all of them are, it returns the log-likelihood -Inf.
func Fit(r *cluster.Rng, X [][]float64, k, runs, iters int, floor, tol float64) (Model, float64) {
	// region gmm-fit
	var best Model
	bl := math.Inf(-1)
	for range runs {
		m, trace, _ := EM(X, Start(r, X, k), iters, floor, tol)
		if Held(m, len(X), floor) {
			continue // a spike: discard the run
		}
		if ll := trace[len(trace)-1]; ll > bl {
			best, bl = m, ll
		}
	}
	// endregion
	return best, bl
}

// Params returns the number of free parameters of a mixture of k normal distributions in p dimensions with full
// covariances: k - 1 weights, kp means and kp(p+1)/2 covariances.
func Params(k, p int) int { return k - 1 + k*p + k*p*(p+1)/2 }

// BIC returns the Bayesian information criterion -2 l + d log n of a fit with log-likelihood ll and d parameters to
// n points. A smaller value is better.
func BIC(ll float64, d, n int) float64 { return -2*ll + float64(d)*math.Log(float64(n)) }

// ChooseBIC fits mixtures with 1 to kmax components, each the best of runs runs, and returns the log-likelihood and
// BIC of each and the number of components with the least BIC.
func ChooseBIC(r *cluster.Rng, X [][]float64, kmax, runs, iters int, floor, tol float64) (ll, bic []float64, best int) {
	// region gmm-bic
	n, p := len(X), len(X[0])
	for k := 1; k <= kmax; k++ {
		_, l := Fit(r, X, k, runs, iters, floor, tol)
		ll = append(ll, l)
		bic = append(bic, BIC(l, Params(k, p), n))
		if bic[k-1] < bic[best] {
			best = k - 1
		}
	}
	// endregion
	return ll, bic, best + 1
}

// Labels returns the component of largest responsibility for each point, the smallest index on a tie.
func Labels(gamma [][]float64) []int {
	lab := make([]int, len(gamma))
	for i, g := range gamma {
		for j := range g {
			if g[j] > g[lab[i]] {
				lab[i] = j
			}
		}
	}
	return lab
}

// Spherical runs EM for a mixture with equal weights and the known covariance sigma^2 I, which updates only the means
// from the start M0. It stops after iters steps or when the labels of largest responsibility do not change.
// It returns the responsibilities, the means and the number of steps.
func Spherical(X, M0 [][]float64, sigma float64, iters int) ([][]float64, [][]float64, int) {
	k, p := len(M0), len(X[0])
	resp := func(M [][]float64) [][]float64 {
		g := make([][]float64, len(X))
		a := make([]float64, k)
		for i, x := range X {
			for j := range M {
				a[j] = -cluster.SqDist(x, M[j]) / (2 * sigma * sigma)
			}
			s := logSumExp(a)
			g[i] = make([]float64, k)
			for j := range a {
				g[i][j] = math.Exp(a[j] - s)
			}
		}
		return g
	}
	M := M0
	g := resp(M)
	for t := 1; t <= iters; t++ {
		next := make([][]float64, k)
		for j := range next {
			next[j] = make([]float64, p)
			nj := 0.0
			for i, x := range X {
				nj += g[i][j]
				for a := range x {
					next[j][a] += g[i][j] * x[a]
				}
			}
			for a := range next[j] {
				next[j][a] /= nj
			}
		}
		old := Labels(g)
		M, g = next, resp(next)
		lab := Labels(g)
		same := true
		for i := range lab {
			same = same && lab[i] == old[i]
		}
		if same {
			return g, M, t
		}
	}
	return g, M, iters
}
