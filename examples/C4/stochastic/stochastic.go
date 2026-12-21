// Package stochastic has the programs of Chapter 11 of C4: stochastic gradient descent with decreasing and constant
// steps, mini-batches drawn with and without replacement, iterate averaging, SVRG, AdaGrad and Adam, on finite sums
// f(x) = (1/n) Σ f_i(x). The examples are the mean of n numbers, least squares by rows, and logistic regression with
// a ridge term. The data and the random indices come from a small generator, SplitMix64, that the figure programs in
// figs/C4 copy, so that the text, the figures and the tests use the same numbers.
package stochastic

import "math"

// Rand is the generator SplitMix64 of Steele, Lea and Flood. The figure programs use the same generator.
type Rand struct{ s uint64 }

// NewRand returns a generator with the given seed.
func NewRand(seed uint64) *Rand { return &Rand{s: seed} }

func (r *Rand) next() uint64 {
	r.s += 0x9e3779b97f4a7c15
	z := r.s
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Uniform returns a number in [−1, 1) from the top 53 bits of the next output.
func (r *Rand) Uniform() float64 { return 2*float64(r.next()>>11)/(1<<53) - 1 }

// Intn returns an index in {0, …, n − 1}, each with probability close to 1/n: ⌊n u⌋ for u in [0, 1) from the top
// 53 bits of the next output.
func (r *Rand) Intn(n int) int { return int(float64(r.next()>>11) / (1 << 53) * float64(n)) }

// Dot returns the inner product of x and y.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Dist2 returns ‖x − y‖².
func Dist2(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return s
}

// FiniteSum is a function f(x) = (1/n) Σ f_i(x) on ℝᵈ given by its terms.
type FiniteSum interface {
	N() int                      // the number n of terms
	Dim() int                    // the dimension d
	Value(x []float64) float64   // f(x)
	GradI(i int, x, g []float64) // g = ∇f_i(x)
	Grad(x, g []float64)         // g = ∇f(x), the mean of the ∇f_i(x)
}

// fullGrad sets g to the mean of the gradients of the terms, as the method Grad of the problems does.
func fullGrad(p FiniteSum, x, g []float64) {
	gi := make([]float64, len(g))
	for j := range g {
		g[j] = 0
	}
	for i := 0; i < p.N(); i++ {
		p.GradI(i, x, gi)
		for j := range g {
			g[j] += gi[j]
		}
	}
	for j := range g {
		g[j] /= float64(p.N())
	}
}

// Mean is the finite sum with f_i(x) = ½(x − a_i)² on ℝ, the example of Section 11.2. Its minimizer is the mean ā
// of the numbers a_i.
type Mean struct{ A []float64 }

func (p Mean) N() int   { return len(p.A) }
func (p Mean) Dim() int { return 1 }
func (p Mean) Value(x []float64) float64 {
	s := 0.0
	for _, a := range p.A {
		s += (x[0] - a) * (x[0] - a)
	}
	return s / (2 * float64(len(p.A)))
}
func (p Mean) GradI(i int, x, g []float64) { g[0] = x[0] - p.A[i] }
func (p Mean) Grad(x, g []float64)         { fullGrad(p, x, g) }

// MeanData returns n numbers a_i = Uniform() from the seed, their mean ā and their variance (1/n) Σ (a_i − ā)².
func MeanData(n int, seed uint64) (a []float64, mean, variance float64) {
	r := NewRand(seed)
	a = make([]float64, n)
	for i := range a {
		a[i] = r.Uniform()
		mean += a[i]
	}
	mean /= float64(n)
	for _, v := range a {
		variance += (v - mean) * (v - mean)
	}
	return a, mean, variance / float64(n)
}

// LeastSquares is f(x) = (1/n) Σ ½(⟨a_i, x⟩ − b_i)², least squares by rows.
type LeastSquares struct {
	A [][]float64
	B []float64
}

func (p *LeastSquares) N() int   { return len(p.A) }
func (p *LeastSquares) Dim() int { return len(p.A[0]) }
func (p *LeastSquares) Value(x []float64) float64 {
	s := 0.0
	for i, a := range p.A {
		r := Dot(a, x) - p.B[i]
		s += r * r
	}
	return s / (2 * float64(len(p.A)))
}
func (p *LeastSquares) GradI(i int, x, g []float64) {
	r := Dot(p.A[i], x) - p.B[i]
	for j, a := range p.A[i] {
		g[j] = r * a
	}
}
func (p *LeastSquares) Grad(x, g []float64) { fullGrad(p, x, g) }

// Hessian returns AᵀA/n, the Hessian of f.
func (p *LeastSquares) Hessian() [][]float64 {
	d := p.Dim()
	H := make([][]float64, d)
	for j := range H {
		H[j] = make([]float64, d)
	}
	for _, a := range p.A {
		for j := range a {
			for l := range a {
				H[j][l] += a[j] * a[l]
			}
		}
	}
	for j := range H {
		for l := range H[j] {
			H[j][l] /= float64(len(p.A))
		}
	}
	return H
}

// Solve returns the minimizer x* of f, from the normal equations AᵀA x = Aᵀb, and f* = f(x*).
func (p *LeastSquares) Solve() ([]float64, float64) {
	H := p.Hessian()
	c := make([]float64, p.Dim())
	for i, a := range p.A {
		for j := range a {
			c[j] += a[j] * p.B[i] / float64(len(p.A))
		}
	}
	x := SolveLinear(H, c)
	return x, p.Value(x)
}

// Scales returns the column scales 1/(1 + j/3), j = 0, …, d − 1, of the examples.
func Scales(d int) []float64 {
	s := make([]float64, d)
	for j := range s {
		s[j] = 1 / (1 + float64(j)/3)
	}
	return s
}

// RandomLeastSquares returns the rows a_ij = Uniform()·scales_j, one row after the other, and then
// b_i = ⟨a_i, xo⟩ + noise·Uniform().
func RandomLeastSquares(n int, scales, xo []float64, noise float64, seed uint64) *LeastSquares {
	r := NewRand(seed)
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, len(scales))
		for j, s := range scales {
			A[i][j] = r.Uniform() * s
		}
	}
	b := make([]float64, n)
	for i := range b {
		b[i] = Dot(A[i], xo) + noise*r.Uniform()
	}
	return &LeastSquares{A: A, B: b}
}

// Logistic is f(x) = (1/n) Σ log(1 + exp(−y_i⟨a_i, x⟩)) + (λ/2)‖x‖², logistic regression with a ridge term. Each
// term f_i carries the ridge term, so f_i is λ-strongly convex and (‖a_i‖²/4 + λ)-smooth.
type Logistic struct {
	A   [][]float64
	Y   []float64
	Lam float64
}

// Sigmoid returns the logistic function σ(u) = 1/(1 + e^{−u}).
func Sigmoid(u float64) float64 { return 1 / (1 + math.Exp(-u)) }

func softplus(u float64) float64 { // log(1 + e^u) without overflow
	if u > 0 {
		return u + math.Log1p(math.Exp(-u))
	}
	return math.Log1p(math.Exp(u))
}

func (p *Logistic) N() int   { return len(p.A) }
func (p *Logistic) Dim() int { return len(p.A[0]) }
func (p *Logistic) Value(x []float64) float64 {
	s := 0.0
	for i, a := range p.A {
		s += softplus(-p.Y[i] * Dot(a, x))
	}
	return s/float64(len(p.A)) + p.Lam/2*Dot(x, x)
}

// GradI sets g = −σ(−y_i⟨a_i, x⟩) y_i a_i + λx, the gradient of the term f_i.
func (p *Logistic) GradI(i int, x, g []float64) {
	c := -p.Y[i] * Sigmoid(-p.Y[i]*Dot(p.A[i], x))
	for j, a := range p.A[i] {
		g[j] = c*a + p.Lam*x[j]
	}
}
func (p *Logistic) Grad(x, g []float64) { fullGrad(p, x, g) }

// Smooth returns L = λ_max(AᵀA)/(4n) + λ, the constant of f, by the Jacobi method of Eigen, and
// Lmax = max ‖a_i‖²/4 + λ, the constant of the terms.
func (p *Logistic) Smooth() (L, Lmax float64) {
	ls := &LeastSquares{A: p.A, B: make([]float64, len(p.A))}
	L = MaxEigen(ls.Hessian())/4 + p.Lam
	for _, a := range p.A {
		Lmax = math.Max(Lmax, Dot(a, a)/4+p.Lam)
	}
	return L, Lmax
}

// Solve returns x* and f* by 30 steps of Newton's method from 0.
func (p *Logistic) Solve() ([]float64, float64) {
	d := p.Dim()
	x := make([]float64, d)
	g := make([]float64, d)
	for it := 0; it < 30; it++ {
		H := make([][]float64, d)
		for j := range H {
			H[j] = make([]float64, d)
			H[j][j] = p.Lam
		}
		for i, a := range p.A {
			u := p.Y[i] * Dot(a, x)
			w := Sigmoid(u) * Sigmoid(-u) / float64(len(p.A))
			for j := range a {
				for l := range a {
					H[j][l] += w * a[j] * a[l]
				}
			}
		}
		p.Grad(x, g)
		s := SolveLinear(H, g)
		for j := range x {
			x[j] -= s[j]
		}
	}
	return x, p.Value(x)
}

// RandomLogistic returns the rows a_ij = Uniform()·scales_j as RandomLeastSquares does, and then the labels
// y_i = sign(⟨a_i, wo⟩ + noise·Uniform()), with sign 0 = 1.
func RandomLogistic(n int, scales, wo []float64, noise, lam float64, seed uint64) *Logistic {
	ls := RandomLeastSquares(n, scales, wo, noise, seed)
	y := make([]float64, n)
	for i, b := range ls.B {
		y[i] = 1
		if b < 0 {
			y[i] = -1
		}
	}
	return &Logistic{A: ls.A, Y: y, Lam: lam}
}

// SolveLinear solves Hx = c by Gaussian elimination with partial pivoting.
func SolveLinear(H [][]float64, c []float64) []float64 {
	d := len(c)
	M := make([][]float64, d)
	for j := range M {
		M[j] = append(append([]float64(nil), H[j]...), c[j])
	}
	for k := 0; k < d; k++ {
		p := k
		for j := k + 1; j < d; j++ {
			if math.Abs(M[j][k]) > math.Abs(M[p][k]) {
				p = j
			}
		}
		M[k], M[p] = M[p], M[k]
		for j := k + 1; j < d; j++ {
			f := M[j][k] / M[k][k]
			for l := k; l <= d; l++ {
				M[j][l] -= f * M[k][l]
			}
		}
	}
	x := make([]float64, d)
	for k := d - 1; k >= 0; k-- {
		s := M[k][d]
		for l := k + 1; l < d; l++ {
			s -= M[k][l] * x[l]
		}
		x[k] = s / M[k][k]
	}
	return x
}

// Eigen returns the eigenvalues of a symmetric matrix in increasing order, by the cyclic Jacobi method.
func Eigen(S [][]float64) []float64 {
	d := len(S)
	A := make([][]float64, d)
	for j := range A {
		A[j] = append([]float64(nil), S[j]...)
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := 0; p < d; p++ {
			for q := p + 1; q < d; q++ {
				off += A[p][q] * A[p][q]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < d; p++ {
			for q := p + 1; q < d; q++ {
				if A[p][q] == 0 {
					continue
				}
				th := (A[q][q] - A[p][p]) / (2 * A[p][q])
				t := math.Copysign(1, th) / (math.Abs(th) + math.Sqrt(th*th+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < d; k++ {
					akp, akq := A[k][p], A[k][q]
					A[k][p], A[k][q] = c*akp-s*akq, s*akp+c*akq
				}
				for k := 0; k < d; k++ {
					apk, aqk := A[p][k], A[q][k]
					A[p][k], A[q][k] = c*apk-s*aqk, s*apk+c*aqk
				}
			}
		}
	}
	ev := make([]float64, d)
	for j := range ev {
		ev[j] = A[j][j]
	}
	for i := 1; i < d; i++ { // insertion sort
		for j := i; j > 0 && ev[j] < ev[j-1]; j-- {
			ev[j], ev[j-1] = ev[j-1], ev[j]
		}
	}
	return ev
}

// MaxEigen returns the largest eigenvalue of a symmetric matrix.
func MaxEigen(S [][]float64) float64 { ev := Eigen(S); return ev[len(ev)-1] }

// Step is a rule for the step α_k at the step k = 0, 1, 2, ….
type Step func(k int) float64

// SGD runs K steps of x_{k+1} = x_k − α_k ∇f_{i_k}(x_k) from x0, with the indices i_k = r.Intn(n), and returns the
// last iterate. If visit is not nil, it is called with k and x_k for k = 0, …, K.
func SGD(p FiniteSum, x0 []float64, step Step, K int, r *Rand, visit func(k int, x []float64)) []float64 {
	x := append([]float64(nil), x0...)
	g := make([]float64, len(x))
	for k := 0; k < K; k++ {
		if visit != nil {
			visit(k, x)
		}
		// region sgd
		i := r.Intn(p.N()) // one term, chosen uniformly and independently of the past
		p.GradI(i, x, g)   // the stochastic gradient g = ∇f_i(x_k)
		a := step(k)
		for j := range x {
			x[j] -= a * g[j]
		}
		// endregion
	}
	if visit != nil {
		visit(K, x)
	}
	return x
}

// Minibatch runs K steps of SGD with the mean of b gradients ∇f_i(x_k) in each step. With replace the b indices are
// independent; without it they are b distinct indices, drawn by a partial Fisher-Yates shuffle.
func Minibatch(p FiniteSum, x0 []float64, step Step, b, K int, replace bool, r *Rand,
	visit func(k int, x []float64)) []float64 {
	x := append([]float64(nil), x0...)
	g := make([]float64, len(x))
	gi := make([]float64, len(x))
	perm := make([]int, p.N())
	for i := range perm {
		perm[i] = i
	}
	for k := 0; k < K; k++ {
		if visit != nil {
			visit(k, x)
		}
		for j := range g {
			g[j] = 0
		}
		// region minibatch
		for l := 0; l < b; l++ {
			var i int
			if replace {
				i = r.Intn(p.N())
			} else { // swap a random index of perm[l:] to the place l
				m := l + r.Intn(p.N()-l)
				perm[l], perm[m] = perm[m], perm[l]
				i = perm[l]
			}
			p.GradI(i, x, gi)
			for j := range g {
				g[j] += gi[j] / float64(b)
			}
		}
		// endregion
		a := step(k)
		for j := range x {
			x[j] -= a * g[j]
		}
	}
	if visit != nil {
		visit(K, x)
	}
	return x
}

// Average runs SGD as SGD does and returns the last iterate x_K and the average (x_1 + … + x_K)/K.
func Average(p FiniteSum, x0 []float64, step Step, K int, r *Rand) (last, avg []float64) {
	avg = make([]float64, len(x0))
	last = SGD(p, x0, step, K, r, func(k int, x []float64) {
		if k == 0 {
			return
		}
		// region average
		for j := range avg { // avg = x̄_k = x̄_{k−1} + (x_k − x̄_{k−1})/k
			avg[j] += (x[j] - avg[j]) / float64(k)
		}
		// endregion
	})
	return last, avg
}

// GD runs K steps of gradient descent x_{k+1} = x_k − t ∇f(x_k) from x0 and returns the values f(x_k), k = 0, …, K.
func GD(p FiniteSum, x0 []float64, t float64, K int) []float64 {
	x := append([]float64(nil), x0...)
	g := make([]float64, len(x))
	F := []float64{p.Value(x)}
	for k := 0; k < K; k++ {
		p.Grad(x, g)
		for j := range x {
			x[j] -= t * g[j]
		}
		F = append(F, p.Value(x))
	}
	return F
}

// SVRG runs the given number of epochs of SVRG from x0 with the step eta and m inner steps in each epoch, and takes
// the last inner iterate as the next snapshot. It returns the values f(x̃_s) of the snapshots, s = 0, …, epochs.
// Each epoch costs n + 2m gradients of the terms.
func SVRG(p FiniteSum, x0 []float64, eta float64, m, epochs int, r *Rand) []float64 {
	d := len(x0)
	xt := append([]float64(nil), x0...)
	x := make([]float64, d)
	mu := make([]float64, d)
	g1 := make([]float64, d)
	g2 := make([]float64, d)
	F := []float64{p.Value(xt)}
	for s := 0; s < epochs; s++ {
		p.Grad(xt, mu) // the full gradient ∇f(x̃) at the snapshot
		copy(x, xt)
		for t := 0; t < m; t++ {
			// region svrg
			i := r.Intn(p.N())
			p.GradI(i, x, g1)
			p.GradI(i, xt, g2)
			for j := range x { // v = ∇f_i(x) − ∇f_i(x̃) + ∇f(x̃)
				x[j] -= eta * (g1[j] - g2[j] + mu[j])
			}
			// endregion
		}
		copy(xt, x)
		F = append(F, p.Value(xt))
	}
	return F
}

// AdaGrad runs K steps of diagonal AdaGrad from x0 with the step eta and the guard eps against division by zero.
func AdaGrad(p FiniteSum, x0 []float64, eta, eps float64, K int, r *Rand, visit func(k int, x []float64)) []float64 {
	x := append([]float64(nil), x0...)
	g := make([]float64, len(x))
	G := make([]float64, len(x))
	for k := 0; k < K; k++ {
		if visit != nil {
			visit(k, x)
		}
		p.GradI(r.Intn(p.N()), x, g)
		// region adagrad
		for j := range x {
			G[j] += g[j] * g[j] // the sum of the squares of the j-th entries so far
			x[j] -= eta * g[j] / (math.Sqrt(G[j]) + eps)
		}
		// endregion
	}
	if visit != nil {
		visit(K, x)
	}
	return x
}

// Adam runs K steps of Adam from x0 with the step alpha, the rates beta1 and beta2 and the guard eps.
func Adam(p FiniteSum, x0 []float64, alpha, beta1, beta2, eps float64, K int, r *Rand,
	visit func(k int, x []float64)) []float64 {
	x := append([]float64(nil), x0...)
	g := make([]float64, len(x))
	m := make([]float64, len(x))
	v := make([]float64, len(x))
	for k := 0; k < K; k++ {
		if visit != nil {
			visit(k, x)
		}
		p.GradI(r.Intn(p.N()), x, g)
		// region adam
		c1 := 1 - math.Pow(beta1, float64(k+1)) // the corrections for the start at m = v = 0
		c2 := 1 - math.Pow(beta2, float64(k+1))
		for j := range x {
			m[j] = beta1*m[j] + (1-beta1)*g[j]
			v[j] = beta2*v[j] + (1-beta2)*g[j]*g[j]
			x[j] -= alpha * (m[j] / c1) / (math.Sqrt(v[j]/c2) + eps)
		}
		// endregion
	}
	if visit != nil {
		visit(K, x)
	}
	return x
}
