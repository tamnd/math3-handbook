// Package proximal has the programs of Chapter 10 of C4: the subgradient method, soft thresholding and the
// proximal operators of the chapter, the proximal gradient method (ISTA) with a fixed step and with backtracking,
// FISTA with adaptive restart, ADMM in scaled form for the lasso and for the consensus problem, and the lasso path
// by warm starts. The data of the examples come from a small generator, SplitMix64, that the figure programs in
// figs/C4 copy, so that the text, the figures and the tests use the same numbers.
package proximal

import "math"

// Rand is the generator SplitMix64 of Steele, Lea and Flood. The figure programs use the same generator.
type Rand struct{ s uint64 }

// NewRand returns a generator with the given seed.
func NewRand(seed uint64) *Rand { return &Rand{s: seed} }

// Uniform returns a number in [−1, 1) from the top 53 bits of the next output.
func (r *Rand) Uniform() float64 {
	r.s += 0x9e3779b97f4a7c15
	z := r.s
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	z ^= z >> 31
	return 2*float64(z>>11)/(1<<53) - 1
}

// Dot returns the inner product of x and y.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Norm2 returns the Euclidean norm of x.
func Norm2(x []float64) float64 { return math.Sqrt(Dot(x, x)) }

// Norm1 returns the sum of the absolute values of the entries of x.
func Norm1(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += math.Abs(v)
	}
	return s
}

// NormInf returns the largest absolute value of an entry of x.
func NormInf(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s = math.Max(s, math.Abs(v))
	}
	return s
}

// Dist returns ‖x − y‖.
func Dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// MulVec returns Ax for a matrix A given by its rows.
func MulVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i, row := range A {
		y[i] = Dot(row, x)
	}
	return y
}

// MulTVec returns Aᵀy.
func MulTVec(A [][]float64, y []float64) []float64 {
	x := make([]float64, len(A[0]))
	for i, row := range A {
		for j, a := range row {
			x[j] += a * y[i]
		}
	}
	return x
}

// SquaredNorm returns ‖A‖², the square of the largest singular value of A, by 500 steps of the power method on AᵀA
// from the vector of ones.
func SquaredNorm(A [][]float64) float64 {
	v := make([]float64, len(A[0]))
	for i := range v {
		v[i] = 1
	}
	s := 0.0
	for k := 0; k < 500; k++ {
		w := MulTVec(A, MulVec(A, v))
		s = Norm2(w) / Norm2(v)
		for i := range v {
			v[i] = w[i] / Norm2(w)
		}
	}
	return s
}

// Soft returns the soft thresholding S_λ(v) = sign(v) max(|v| − λ, 0), the proximal operator of λ|x| at v.
func Soft(v, lam float64) float64 {
	// region soft
	switch {
	case v > lam:
		return v - lam
	case v < -lam:
		return v + lam
	}
	return 0
	// endregion
}

// SoftVec applies Soft to each entry of v: the proximal operator of λ‖x‖₁.
func SoftVec(v []float64, lam float64) []float64 {
	p := make([]float64, len(v))
	for i := range v {
		p[i] = Soft(v[i], lam)
	}
	return p
}

// Hard returns the hard thresholding of v at λ: v when |v| > λ, and 0 otherwise.
func Hard(v, lam float64) float64 {
	if math.Abs(v) > lam {
		return v
	}
	return 0
}

// ProjInterval returns the projection of x onto [a, b], the proximal operator of the indicator of [a, b].
func ProjInterval(a, b, x float64) float64 { return math.Max(a, math.Min(b, x)) }

// Huber returns the Moreau envelope of |x| with the parameter λ: x²/(2λ) for |x| ≤ λ and |x| − λ/2 otherwise.
func Huber(x, lam float64) float64 {
	if math.Abs(x) <= lam {
		return x * x / (2 * lam)
	}
	return math.Abs(x) - lam/2
}

// Lasso is the problem of minimizing ½‖Ax − b‖² + λ‖x‖₁.
type Lasso struct {
	A   [][]float64
	B   []float64
	Lam float64
}

// Smooth returns ½‖Ax − b‖².
func (p Lasso) Smooth(x []float64) float64 {
	r := MulVec(p.A, x)
	for i := range r {
		r[i] -= p.B[i]
	}
	return Dot(r, r) / 2
}

// Grad returns the gradient Aᵀ(Ax − b) of the smooth part.
func (p Lasso) Grad(x []float64) []float64 {
	r := MulVec(p.A, x)
	for i := range r {
		r[i] -= p.B[i]
	}
	return MulTVec(p.A, r)
}

// F returns the value ½‖Ax − b‖² + λ‖x‖₁.
func (p Lasso) F(x []float64) float64 { return p.Smooth(x) + p.Lam*Norm1(x) }

// LambdaMax returns ‖Aᵀb‖_∞, the smallest λ for which x = 0 solves the lasso.
func (p Lasso) LambdaMax() float64 { return NormInf(MulTVec(p.A, p.B)) }

// RandomLasso returns the lasso of Section 10.5 with m equations and n variables: the entries of A are Uniform()/√m,
// row by row, the vector x° has the entries 1, −1, 1, … at the k positions 0, n/k, 2n/k, …, and b = Ax° + 0.01 e with
// the m entries of e drawn after A. The weight is λ = frac ‖Aᵀb‖_∞.
func RandomLasso(m, n, k int, frac float64, seed uint64) (Lasso, []float64) {
	r := NewRand(seed)
	A := make([][]float64, m)
	for i := range A {
		A[i] = make([]float64, n)
		for j := range A[i] {
			A[i][j] = r.Uniform() / math.Sqrt(float64(m))
		}
	}
	xo := make([]float64, n)
	for j := 0; j < k; j++ {
		xo[j*(n/k)] = float64(1 - 2*(j%2))
	}
	b := MulVec(A, xo)
	for i := range b {
		b[i] += 0.01 * r.Uniform()
	}
	p := Lasso{A: A, B: b}
	p.Lam = frac * p.LambdaMax()
	return p, xo
}

// Trace records a run: the last iterate X, the values F[k] = F(x_k) for k = 0, 1, …, and the restart steps.
type Trace struct {
	X        []float64
	F        []float64
	Restarts []int
	Evals    int
}

// FirstBelow returns the first k with F[k] − fstar ≤ eps, or −1.
func FirstBelow(F []float64, fstar, eps float64) int {
	for k, v := range F {
		if v-fstar <= eps {
			return k
		}
	}
	return -1
}

// proxStep returns prox_{g/L}(y − ∇f(y)/L) for the lasso: soft thresholding at λ/L of a gradient step.
func (p Lasso) proxStep(y []float64, L float64) []float64 {
	g := p.Grad(y)
	v := make([]float64, len(y))
	for i := range y {
		v[i] = y[i] - g[i]/L
	}
	return SoftVec(v, p.Lam/L)
}

// ISTA runs n steps of the proximal gradient method x_{k+1} = S_{λ/L}(x_k − Aᵀ(Ax_k − b)/L) from x0.
func ISTA(p Lasso, x0 []float64, L float64, n int) Trace {
	x := append([]float64(nil), x0...)
	tr := Trace{F: []float64{p.F(x)}}
	for k := 0; k < n; k++ {
		// region ista
		x = p.proxStep(x, L) // a gradient step on ½‖Ax − b‖², then soft thresholding at λ/L
		// endregion
		tr.F = append(tr.F, p.F(x))
	}
	tr.X = x
	return tr
}

// ISTABacktrack runs n steps of the proximal gradient method that finds L by backtracking: it starts from L0 and
// multiplies L by eta until the smooth part at the new point lies below its quadratic model at the old point.
func ISTABacktrack(p Lasso, x0 []float64, L0, eta float64, n int) (Trace, float64) {
	x := append([]float64(nil), x0...)
	tr := Trace{F: []float64{p.F(x)}}
	L := L0
	for k := 0; k < n; k++ {
		for {
			// region backtrack
			z := p.proxStep(x, L)
			d := make([]float64, len(x))
			for i := range d {
				d[i] = z[i] - x[i]
			}
			tr.Evals++
			// f(z) ≤ f(x) + ⟨∇f(x), d⟩ + (L/2)‖d‖² is ‖Ad‖² ≤ L‖d‖² for f = ½‖Ax − b‖², with no cancellation
			if Ad := MulVec(p.A, d); Dot(Ad, Ad) <= L*Dot(d, d) {
				x = z
				break
			}
			L *= eta
			// endregion
		}
		tr.F = append(tr.F, p.F(x))
	}
	tr.X = x
	return tr, L
}

// FISTA runs n steps of FISTA from x0 = y0 with t_0 = 1. With restart, the momentum is dropped (t = 1, y = x_{k+1})
// at each step where the value F goes up, as in Algorithm alg:nest-restart of Chapter 7.
func FISTA(p Lasso, x0 []float64, L float64, n int, restart bool) Trace {
	x := append([]float64(nil), x0...)
	y := append([]float64(nil), x0...)
	tr := Trace{F: []float64{p.F(x)}}
	t := 1.0
	for k := 0; k < n; k++ {
		next := p.proxStep(y, L)
		fn := p.F(next)
		// region fista
		if restart && fn > tr.F[len(tr.F)-1] { // F went up: forget the momentum
			tr.Restarts = append(tr.Restarts, k)
			t = 1
			copy(y, next)
		} else {
			tn := (1 + math.Sqrt(1+4*t*t)) / 2
			m := (t - 1) / tn // the momentum of Nesterov's method
			for i := range y {
				y[i] = next[i] + m*(next[i]-x[i])
			}
			t = tn
		}
		// endregion
		x = next
		tr.F = append(tr.F, fn)
	}
	tr.X = x
	return tr
}

// cholesky returns the lower triangular C with M = CCᵀ for a symmetric positive definite M.
func cholesky(M [][]float64) [][]float64 {
	n := len(M)
	C := make([][]float64, n)
	for i := range C {
		C[i] = make([]float64, n)
		for j := 0; j <= i; j++ {
			s := M[i][j]
			for k := 0; k < j; k++ {
				s -= C[i][k] * C[j][k]
			}
			if i == j {
				C[i][i] = math.Sqrt(s)
			} else {
				C[i][j] = s / C[j][j]
			}
		}
	}
	return C
}

// cholSolve solves CCᵀx = r.
func cholSolve(C [][]float64, r []float64) []float64 {
	n := len(r)
	y := make([]float64, n)
	for i := 0; i < n; i++ {
		s := r[i]
		for k := 0; k < i; k++ {
			s -= C[i][k] * y[k]
		}
		y[i] = s / C[i][i]
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for k := i + 1; k < n; k++ {
			s -= C[k][i] * x[k]
		}
		x[i] = s / C[i][i]
	}
	return x
}

// gram returns AᵀA + ρI.
func gram(A [][]float64, rho float64) [][]float64 {
	n := len(A[0])
	M := make([][]float64, n)
	for i := range M {
		M[i] = make([]float64, n)
		M[i][i] = rho
	}
	for _, row := range A {
		for i, a := range row {
			if a == 0 {
				continue
			}
			for j, c := range row {
				M[i][j] += a * c
			}
		}
	}
	return M
}

// Residuals records a run of ADMM: the primal residual R[k] = ‖Ax_k + Bz_k − c‖ and the dual residual
// S[k] = ρ‖Aᵀ B (z_k − z_{k−1})‖ of each step.
type Residuals struct {
	R, S []float64
}

// ADMMLasso runs n steps of ADMM in scaled form on the lasso, split as f(x) + g(z) with f(x) = ½‖Ax − b‖²,
// g(z) = λ‖z‖₁ and the constraint x − z = 0, from x = z = u = 0.
func ADMMLasso(p Lasso, rho float64, n int) ([]float64, Residuals) {
	nv := len(p.A[0])
	C := cholesky(gram(p.A, rho))
	atb := MulTVec(p.A, p.B)
	z, u := make([]float64, nv), make([]float64, nv)
	var x []float64
	var res Residuals
	for k := 0; k < n; k++ {
		// region admm
		r := make([]float64, nv)
		for i := range r {
			r[i] = atb[i] + rho*(z[i]-u[i])
		}
		x = cholSolve(C, r) // minimize f(x) + (ρ/2)‖x − z + u‖²
		zold := z
		v := make([]float64, nv)
		for i := range v {
			v[i] = x[i] + u[i]
		}
		z = SoftVec(v, p.Lam/rho) // minimize g(z) + (ρ/2)‖x − z + u‖²
		for i := range u {
			u[i] += x[i] - z[i] // the scaled multiplier collects the residual
		}
		// endregion
		res.R = append(res.R, Dist(x, z))
		res.S = append(res.S, rho*Dist(z, zold))
	}
	return z, res
}

// Consensus is the problem of minimizing Σ_i ½‖A_i x − b_i‖² over x, one block (A_i, b_i) for each agent.
type Consensus struct {
	A [][][]float64
	B [][]float64
}

// RandomConsensus returns N blocks, each with m rows and n columns of entries Uniform(), and b_i of entries Uniform(),
// drawn block by block, A_i before b_i.
func RandomConsensus(N, m, n int, seed uint64) Consensus {
	r := NewRand(seed)
	var c Consensus
	for i := 0; i < N; i++ {
		A := make([][]float64, m)
		for j := range A {
			A[j] = make([]float64, n)
			for l := range A[j] {
				A[j][l] = r.Uniform()
			}
		}
		b := make([]float64, m)
		for j := range b {
			b[j] = r.Uniform()
		}
		c.A, c.B = append(c.A, A), append(c.B, b)
	}
	return c
}

// Solve returns the minimizer of Σ_i ½‖A_i x − b_i‖², from the normal equations Σ A_iᵀA_i x = Σ A_iᵀb_i.
func (c Consensus) Solve() []float64 {
	var rows [][]float64
	var rhs []float64
	for i := range c.A {
		rows = append(rows, c.A[i]...)
		rhs = append(rhs, c.B[i]...)
	}
	return cholSolve(cholesky(gram(rows, 0)), MulTVec(rows, rhs))
}

// ADMM runs n steps of consensus ADMM in scaled form: each agent i minimizes ½‖A_i x − b_i‖² + (ρ/2)‖x − z + u_i‖²,
// z becomes the mean of the x_i + u_i, and u_i grows by x_i − z. The primal residual is ‖(x_i − z)_i‖ over all blocks
// and the dual residual is ρ√N ‖z_k − z_{k−1}‖. It starts from z = u_i = 0.
func (c Consensus) ADMM(rho float64, n int) ([]float64, Residuals) {
	N, nv := len(c.A), len(c.A[0][0])
	Cs := make([][][]float64, N)
	atb := make([][]float64, N)
	for i := range c.A {
		Cs[i] = cholesky(gram(c.A[i], rho))
		atb[i] = MulTVec(c.A[i], c.B[i])
	}
	z := make([]float64, nv)
	u := make([][]float64, N)
	x := make([][]float64, N)
	for i := range u {
		u[i] = make([]float64, nv)
	}
	var res Residuals
	for k := 0; k < n; k++ {
		zold := z
		z = make([]float64, nv)
		for i := 0; i < N; i++ {
			r := make([]float64, nv)
			for j := range r {
				r[j] = atb[i][j] + rho*(zold[j]-u[i][j])
			}
			x[i] = cholSolve(Cs[i], r)
			for j := range z {
				z[j] += (x[i][j] + u[i][j]) / float64(N)
			}
		}
		rp := 0.0
		for i := 0; i < N; i++ {
			for j := range z {
				d := x[i][j] - z[j]
				u[i][j] += d
				rp += d * d
			}
		}
		res.R = append(res.R, math.Sqrt(rp))
		res.S = append(res.S, rho*math.Sqrt(float64(N))*Dist(z, zold))
	}
	return z, res
}

// FirstBoth returns the first step k at which both residuals are at most eps, or −1.
func (r Residuals) FirstBoth(eps float64) int {
	for k := range r.R {
		if r.R[k] <= eps && r.S[k] <= eps {
			return k + 1
		}
	}
	return -1
}

// LassoPath solves the lasso for each weight in lams, in the given order, by FISTA with restart from the solution
// for the previous weight (a warm start), with tol on the change of x as the stopping test. It returns the solutions
// and the steps that each solve took.
func LassoPath(A [][]float64, b []float64, lams []float64, tol float64) ([][]float64, []int) {
	L := SquaredNorm(A)
	x := make([]float64, len(A[0]))
	var xs [][]float64
	var steps []int
	for _, lam := range lams {
		p := Lasso{A: A, B: b, Lam: lam}
		k := 0
		for ; k < 100000; k += 50 {
			// region path
			tr := FISTA(p, x, L, 50, true) // 50 steps from the warm start
			done := Dist(tr.X, x) <= tol
			x = tr.X
			// endregion
			if done {
				break
			}
		}
		xs = append(xs, append([]float64(nil), x...))
		steps = append(steps, k+50)
	}
	return xs, steps
}

// Subgradient runs n steps of the subgradient method x_{k+1} = x_k − α_k g_k with α_k = R/(G√(k+1)) from x0, and
// returns the iterates and the best values min_{j ≤ k} f(x_j).
func Subgradient(f func([]float64) float64, sub func([]float64) []float64, x0 []float64, R, G float64,
	n int) ([][]float64, []float64) {
	x := append([]float64(nil), x0...)
	xs := [][]float64{append([]float64(nil), x...)}
	best := []float64{f(x)}
	for k := 0; k < n; k++ {
		// region subgradient
		g := sub(x)
		a := R / (G * math.Sqrt(float64(k+1))) // the step does not depend on f(x_k)
		for i := range x {
			x[i] -= a * g[i]
		}
		// endregion
		xs = append(xs, append([]float64(nil), x...))
		best = append(best, math.Min(best[len(best)-1], f(x)))
	}
	return xs, best
}

// Diamond is the function |x| + 2|y| of Section 10.1.
func Diamond(x []float64) float64 { return math.Abs(x[0]) + 2*math.Abs(x[1]) }

// DiamondSub returns the subgradient (sign x, 2 sign y) of |x| + 2|y|, with sign 0 = 0.
func DiamondSub(x []float64) []float64 {
	sign := func(v float64) float64 {
		switch {
		case v > 0:
			return 1
		case v < 0:
			return -1
		}
		return 0
	}
	return []float64{sign(x[0]), 2 * sign(x[1])}
}
