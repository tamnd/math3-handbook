package stochastic

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g within %g", name, got, want, tol)
	}
}

func rel(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol*math.Abs(want) {
		t.Errorf("%s = %.6g, want %.6g within %g%%", name, got, want, 100*tol)
	}
}

// quadGap returns ½ eᵀHe with e = x − x*, which is f(x) − f* for least squares.
func quadGap(H [][]float64, xs, x []float64) float64 {
	s := 0.0
	for j := range x {
		for l := range x {
			s += (x[j] - xs[j]) * H[j][l] * (x[l] - xs[l])
		}
	}
	return s / 2
}

func constant(a float64) Step { return func(int) float64 { return a } }

// TestRunningMean checks prop:sgd-mean-example on MeanData(1000, 1): with α_k = 1/(k + 1) the iterate x_k is the
// mean of the k numbers drawn so far, and x_100 = −0.0211038. The first index of Rand(1) is 566, a_566 = −0.964528,
// and the constant step 0.1 from x_0 = 3 gives x_1 = 2.60355 (fig:sgd-mean).
func TestRunningMean(t *testing.T) {
	a, mean, variance := MeanData(1000, 1)
	near(t, "mean", mean, -0.0362309, 1e-7)
	near(t, "variance", variance, 0.328754, 1e-6)
	if i := NewRand(1).Intn(1000); i != 566 {
		t.Fatalf("first index %d, want 566", i)
	}
	near(t, "a_566", a[566], -0.964528, 1e-6)
	p := Mean{A: a}
	r, idx := NewRand(1), NewRand(1)
	sum := 0.0
	x := SGD(p, []float64{3}, func(k int) float64 { return 1 / float64(k+1) }, 100, r,
		func(k int, x []float64) {
			if k > 0 && math.Abs(x[0]-sum/float64(k)) > 1e-12 {
				t.Errorf("x_%d = %.15g, running mean %.15g", k, x[0], sum/float64(k))
			}
			sum += a[idx.Intn(1000)]
		})
	near(t, "x_100", x[0], -0.0211038, 1e-7)
	x1 := SGD(p, []float64{3}, constant(0.1), 1, NewRand(1), nil)
	near(t, "x_1 for alpha 0.1", x1[0], 2.60355, 1e-5)
}

// TestNoiseFloor checks the noise floor ασ²/(2 − α) = 0.0173028 of the constant step α = 0.1 on MeanData(1000, 1):
// the mean of (x_k − ā)² at k = 1000 over the seeds 1 to 1000 is within 10% of the exact value (fig:sgd-two-phases).
func TestNoiseFloor(t *testing.T) {
	a, mean, variance := MeanData(1000, 1)
	alpha, K := 0.1, 1000
	floor := alpha * variance / (2 - alpha)
	near(t, "floor", floor, 0.0173028, 1e-7)
	exact := math.Pow(1-alpha, float64(2*K))*(3-mean)*(3-mean) + floor*(1-math.Pow(1-alpha, float64(2*K)))
	s := 0.0
	for seed := uint64(1); seed <= 1000; seed++ {
		x := SGD(Mean{A: a}, []float64{3}, constant(alpha), K, NewRand(seed), nil)
		s += (x[0] - mean) * (x[0] - mean)
	}
	rel(t, "mean square error at k = 1000", s/1000, exact, 0.10)
	t.Logf("Monte Carlo %.5g, formula %.5g", s/1000, exact)
}

// TestOpening checks fig:sgd-opening on RandomLeastSquares with n = 1000, d = 10, x° = 1, noise 0.5 and seed 1:
// L = 0.340942, μ = 0.0208277, f* = 0.0407933. Gradient descent with the step 1/L first has a gap below 10^-3 after
// 25 passes. SGD with the step 0.1 first has a gap below 10^-2 at the step 345, and 4.20·10^-3 after one pass.
func TestOpening(t *testing.T) {
	ones := []float64{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
	p := RandomLeastSquares(1000, Scales(10), ones, 0.5, 1)
	xs, fs := p.Solve()
	ev := Eigen(p.Hessian())
	L, mu := ev[9], ev[0]
	near(t, "L", L, 0.340942, 1e-6)
	near(t, "mu", mu, 0.0208277, 1e-7)
	near(t, "fstar", fs, 0.0407933, 1e-7)
	F := GD(p, make([]float64, 10), 1/L, 50)
	near(t, "gap after one pass", F[1]-fs, 0.155739, 1e-6)
	first := -1
	for k, v := range F {
		if v-fs <= 1e-3 {
			first = k
			break
		}
	}
	if first != 25 {
		t.Errorf("gradient descent below 1e-3 after %d passes, want 25", first)
	}
	near(t, "gap after 50 passes", F[50]-fs, 2.828e-5, 1e-8)
	H := p.Hessian()
	firstSGD := -1
	var ends []float64
	SGD(p, make([]float64, 10), constant(0.1), 50000, NewRand(1), func(k int, x []float64) {
		g := quadGap(H, xs, x)
		if firstSGD < 0 && g <= 1e-2 {
			firstSGD = k
		}
		if k%1000 == 0 {
			ends = append(ends, g)
		}
	})
	if firstSGD != 345 {
		t.Errorf("SGD below 1e-2 at step %d, want 345", firstSGD)
	}
	near(t, "SGD gap after one pass", ends[1], 4.20e-3, 1e-5)
	for q := 5; q <= 50; q++ {
		if ends[q] < 2.6e-4 || ends[q] > 6.5e-3 {
			t.Errorf("SGD gap after %d passes = %.3g, outside [2.6e-4, 6.5e-3]", q, ends[q])
		}
	}
}

// firstBelow returns the first index k with F[k] − fs <= eps, or −1.
func firstBelow(F []float64, fs, eps float64) int {
	for k, v := range F {
		if v-fs <= eps {
			return k
		}
	}
	return -1
}

// TestSVRGLogistic checks fig:sgd-svrg on RandomLogistic with n = 1000, d = 10, w° = 1, noise 0.5, λ = 10^-3 and
// seed 2: L = 0.0839408, Lmax = 0.551775, f* = 0.2943174, ‖x*‖ = 9.91311. Gradient descent with the step 1/L needs
// 87 passes for 10^-4 and 222 for 10^-8. SVRG with η = 1/(10 Lmax) and m = 2n needs 15 and 40 passes, five passes for
// each epoch, and is at 6.94·10^-13 after 60. SGD with the step 0.1 stays in [2.0·10^-4, 8.1·10^-3] after pass 5.
func TestSVRGLogistic(t *testing.T) {
	ones := []float64{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
	p := RandomLogistic(1000, Scales(10), ones, 0.5, 1e-3, 2)
	pos := 0
	for _, y := range p.Y {
		if y > 0 {
			pos++
		}
	}
	if pos != 489 {
		t.Errorf("%d positive labels, want 489", pos)
	}
	L, Lmax := p.Smooth()
	near(t, "L", L, 0.0839408, 1e-7)
	near(t, "Lmax", Lmax, 0.551775, 1e-6)
	xs, fs := p.Solve()
	near(t, "fstar", fs, 0.2943174, 1e-7)
	near(t, "norm of x*", math.Sqrt(Dot(xs, xs)), 9.91311, 1e-5)
	F := GD(p, make([]float64, 10), 1/L, 300)
	if a, b := firstBelow(F, fs, 1e-4), firstBelow(F, fs, 1e-8); a != 87 || b != 222 {
		t.Errorf("gradient descent: %d and %d passes, want 87 and 222", a, b)
	}
	S := SVRG(p, make([]float64, 10), 1/(10*Lmax), 2000, 12, NewRand(3))
	if a, b := 5*firstBelow(S, fs, 1e-4), 5*firstBelow(S, fs, 1e-8); a != 15 || b != 40 {
		t.Errorf("SVRG: %d and %d passes, want 15 and 40", a, b)
	}
	rel(t, "SVRG gap after 60 passes", S[12]-fs, 6.94e-13, 0.01)
	SGD(p, make([]float64, 10), constant(0.1), 100*1000, NewRand(3), func(k int, x []float64) {
		if k%1000 == 0 && k >= 5000 {
			if g := p.Value(x) - fs; g < 2.0e-4 || g > 8.1e-3 {
				t.Errorf("SGD gap after %d passes = %.3g", k/1000, g)
			}
		}
	})
}

// small is a least squares problem with n = 6 rows in ℝ² for the exact checks by enumeration.
func small() *LeastSquares {
	return RandomLeastSquares(6, []float64{1, 0.5}, []float64{1, -2}, 0.3, 7)
}

// TestOneStep checks the identity behind prop:sgd-one-step by enumeration of the index i: the mean over i of
// ‖x − α∇f_i(x) − x*‖² is ‖x − x*‖² − 2α⟨∇f(x), x − x*⟩ + α² (1/n) Σ‖∇f_i(x)‖², and the bound with f(x) − f*.
func TestOneStep(t *testing.T) {
	p := small()
	xs, fs := p.Solve()
	x, alpha := []float64{0.7, 0.4}, 0.3
	g, gi := make([]float64, 2), make([]float64, 2)
	p.Grad(x, g)
	lhs, sq := 0.0, 0.0
	for i := 0; i < p.N(); i++ {
		p.GradI(i, x, gi)
		y := []float64{x[0] - alpha*gi[0], x[1] - alpha*gi[1]}
		lhs += Dist2(y, xs) / float64(p.N())
		sq += Dot(gi, gi) / float64(p.N())
	}
	inner := g[0]*(x[0]-xs[0]) + g[1]*(x[1]-xs[1])
	near(t, "one step identity", lhs, Dist2(x, xs)-2*alpha*inner+alpha*alpha*sq, 1e-12)
	if bound := Dist2(x, xs) - 2*alpha*(p.Value(x)-fs) + alpha*alpha*sq; lhs > bound+1e-12 {
		t.Errorf("one step %.6g above the bound %.6g", lhs, bound)
	}
}

// TestMinibatchVariance checks prop:sgd-minibatch-variance by enumeration of all batches of size b = 3 from n = 6:
// the mean square distance of the batch gradient to ∇f(x) is σ²/b with replacement and σ²(n − b)/(b(n − 1)) without.
func TestMinibatchVariance(t *testing.T) {
	p := small()
	n, b := p.N(), 3
	x := []float64{0.7, 0.4}
	G := make([][]float64, n)
	g := make([]float64, 2)
	p.Grad(x, g)
	sigma2 := 0.0
	for i := range G {
		G[i] = make([]float64, 2)
		p.GradI(i, x, G[i])
		sigma2 += Dist2(G[i], g) / float64(n)
	}
	var with, without float64
	var cw, cwo int
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for l := 0; l < n; l++ {
				m := []float64{(G[i][0] + G[j][0] + G[l][0]) / 3, (G[i][1] + G[j][1] + G[l][1]) / 3}
				with += Dist2(m, g)
				cw++
				if i != j && j != l && i != l {
					without += Dist2(m, g)
					cwo++
				}
			}
		}
	}
	near(t, "with replacement", with/float64(cw), sigma2/float64(b), 1e-12)
	near(t, "without replacement", without/float64(cwo), sigma2/float64(b)*float64(n-b)/float64(n-1), 1e-12)
}

// TestSVRGVariance checks prop:sgd-svrg-variance on the small problem: the mean over i of
// v_i = ∇f_i(x) − ∇f_i(x̃) + ∇f(x̃) is ∇f(x), and the mean of ‖v_i‖² is at most 4L[(f(x) − f*) + (f(x̃) − f*)] with
// L = max ‖a_i‖², the largest smoothness constant of the terms.
func TestSVRGVariance(t *testing.T) {
	p := small()
	_, fs := p.Solve()
	x, xt := []float64{0.7, 0.4}, []float64{-0.2, 1.1}
	g, mu := make([]float64, 2), make([]float64, 2)
	p.Grad(x, g)
	p.Grad(xt, mu)
	L := 0.0
	for _, a := range p.A {
		L = math.Max(L, Dot(a, a))
	}
	g1, g2 := make([]float64, 2), make([]float64, 2)
	mean, sq := make([]float64, 2), 0.0
	for i := 0; i < p.N(); i++ {
		p.GradI(i, x, g1)
		p.GradI(i, xt, g2)
		v := []float64{g1[0] - g2[0] + mu[0], g1[1] - g2[1] + mu[1]}
		mean[0] += v[0] / float64(p.N())
		mean[1] += v[1] / float64(p.N())
		sq += Dot(v, v) / float64(p.N())
	}
	near(t, "mean of v, entry 0", mean[0], g[0], 1e-12)
	near(t, "mean of v, entry 1", mean[1], g[1], 1e-12)
	if bound := 4 * L * (p.Value(x) - fs + p.Value(xt) - fs); sq > bound {
		t.Errorf("E‖v‖² = %.6g above the bound %.6g", sq, bound)
	}
}

// TestMinibatchEpoch checks fig:sgd-minibatch: one epoch of n = 1000 gradients on MeanData(1000, 1) with α = 0.1
// from x_0 = 3 and batches of size 20 has the exact mean square error 0.00110998 with replacement and 0.00109353
// without. The means over the seeds 1 to 1000 are within 10% of these values.
func TestMinibatchEpoch(t *testing.T) {
	a, mean, _ := MeanData(1000, 1)
	for _, c := range []struct {
		replace bool
		want    float64
	}{{true, 0.00110998}, {false, 0.00109353}} {
		s := 0.0
		for seed := uint64(1); seed <= 1000; seed++ {
			x := Minibatch(Mean{A: a}, []float64{3}, constant(0.1), 20, 50, c.replace, NewRand(seed), nil)
			s += (x[0] - mean) * (x[0] - mean)
		}
		rel(t, "mean square error after one epoch", s/1000, c.want, 0.10)
		t.Logf("replace %v: Monte Carlo %.5g, formula %.5g", c.replace, s/1000, c.want)
	}
}

// TestAverage checks fig:sgd-averaging at k = 10^4: over the seeds 1 to 100 the mean gap of the average of the
// iterates of SGD with the step 0.1 is 1.487·10^-4, below the gap of the last iterate, near its floor 2·10^-3.
func TestAverage(t *testing.T) {
	ones := []float64{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
	p := RandomLeastSquares(1000, Scales(10), ones, 0.5, 1)
	xs, _ := p.Solve()
	H := p.Hessian()
	var sl, sa float64
	for seed := uint64(1); seed <= 100; seed++ {
		last, avg := Average(p, make([]float64, 10), constant(0.1), 10000, NewRand(seed))
		sl += quadGap(H, xs, last) / 100
		sa += quadGap(H, xs, avg) / 100
	}
	rel(t, "mean gap of the average", sa, 1.487e-4, 0.005)
	if sl < 1e-3 || sl > 4e-3 {
		t.Errorf("mean gap of the last iterate %.3g, want near 2e-3", sl)
	}
}

// TestAdaptive checks fig:sgd-adaptive on RandomLeastSquares with n = 1000, the scales (1, 0.05), x° = (1, 10), the
// noise 0.05 and the seed 4, over the seeds 1 to 50 from x_0 = 0: SGD with the step 0.5 is at 2.02·10^-2 after 1000
// steps, AdaGrad with the step 0.5 at 3.24·10^-5, and Adam with the step 0.05 at 6.69·10^-5, then 3.30·10^-4 at 20000.
func TestAdaptive(t *testing.T) {
	p := RandomLeastSquares(1000, []float64{1, 0.05}, []float64{1, 10}, 0.05, 4)
	xs, _ := p.Solve()
	H := p.Hessian()
	ev := Eigen(H)
	near(t, "smallest eigenvalue", ev[0], 0.000818832, 1e-9)
	near(t, "largest eigenvalue", ev[1], 0.343549, 1e-6)
	var sgd, ada, adam1, adam2 float64
	x0 := []float64{0, 0}
	for seed := uint64(1); seed <= 50; seed++ {
		x := SGD(p, x0, constant(0.5), 1000, NewRand(seed), nil)
		sgd += quadGap(H, xs, x) / 50
		x = AdaGrad(p, x0, 0.5, 1e-8, 1000, NewRand(seed), nil)
		ada += quadGap(H, xs, x) / 50
		Adam(p, x0, 0.05, 0.9, 0.999, 1e-8, 20000, NewRand(seed), func(k int, x []float64) {
			if k == 1000 {
				adam1 += quadGap(H, xs, x) / 50
			}
			if k == 20000 {
				adam2 += quadGap(H, xs, x) / 50
			}
		})
	}
	rel(t, "SGD at 1000", sgd, 2.02e-2, 0.005)
	rel(t, "AdaGrad at 1000", ada, 3.24e-5, 0.005)
	rel(t, "Adam at 1000", adam1, 6.69e-5, 0.005)
	rel(t, "Adam at 20000", adam2, 3.30e-4, 0.005)
}

// TestPassesExercise gives the numbers of exr:sgd-compute-passes: logistic regression with n = 10 000 samples, d = 10,
// w° = 1, noise 0.5, λ = 10^-3 and the seed 5, from x_0 = 0, with L = 0.0844376, Lmax = 0.584083, f* = 0.2883285.
// Gradient descent with the step 1/L needs 86 passes for f − f* <= 10^-4 and 221 for 10^-8. SVRG with η = 1/(10 Lmax),
// m = 2n and the indices of Rand(3) needs 15 and 25. SGD with the step 0.1 never reaches 10^-4 in 50 passes: after
// pass 10 its gap lies in [2.79·10^-4, 3.61·10^-3]. With the step 0.01 it first reaches 10^-4 after 25 passes, and
// after pass 10 its gap lies in [3.13·10^-5, 4.09·10^-4].
func TestPassesExercise(t *testing.T) {
	ones := []float64{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
	p := RandomLogistic(10000, Scales(10), ones, 0.5, 1e-3, 5)
	L, Lmax := p.Smooth()
	_, fs := p.Solve()
	near(t, "L", L, 0.0844376, 1e-7)
	near(t, "Lmax", Lmax, 0.584083, 1e-6)
	near(t, "fstar", fs, 0.2883285, 1e-7)
	F := GD(p, make([]float64, 10), 1/L, 300)
	if a, b := firstBelow(F, fs, 1e-4), firstBelow(F, fs, 1e-8); a != 86 || b != 221 {
		t.Errorf("gradient descent: %d and %d passes, want 86 and 221", a, b)
	}
	S := SVRG(p, make([]float64, 10), 1/(10*Lmax), 20000, 12, NewRand(3))
	if a, b := 5*firstBelow(S, fs, 1e-4), 5*firstBelow(S, fs, 1e-8); a != 15 || b != 25 {
		t.Errorf("SVRG: %d and %d passes, want 15 and 25", a, b)
	}
	for _, c := range []struct{ alpha, first, lo, hi float64 }{{0.1, -1, 2.79e-4, 3.61e-3}, {0.01, 25, 3.13e-5, 4.09e-4}} {
		var sg []float64
		SGD(p, make([]float64, 10), constant(c.alpha), 50*10000, NewRand(3), func(k int, x []float64) {
			if k%10000 == 0 {
				sg = append(sg, p.Value(x)-fs)
			}
		})
		lo, hi := math.Inf(1), 0.0
		for _, v := range sg[10:] {
			lo, hi = math.Min(lo, v), math.Max(hi, v)
		}
		if f := firstBelow(sg, 0, 1e-4); float64(f) != c.first {
			t.Errorf("SGD %.2f: first below 1e-4 after %d passes, want %v", c.alpha, f, c.first)
		}
		rel(t, "SGD least gap after pass 10", lo, c.lo, 0.005)
		rel(t, "SGD largest gap after pass 10", hi, c.hi, 0.005)
	}
}

// TestFloorExercise gives the numbers of exr:sgd-compute-floor: on MeanData(1000, 1) from x_0 = 3 with the indices of
// Rand(1), the mean of (x_k − ā)² over 20 000 <= k <= 200 000 of one run is within 5% of ασ²/(2 − α) for
// α = 0.2, 0.1, 0.05, 0.02 and 0.01: 0.036295, 0.017152, 0.0083213, 0.0032519 and 0.0016048 against 0.036528,
// 0.017303, 0.0084296, 0.0033207 and 0.0016520.
func TestFloorExercise(t *testing.T) {
	a, mean, variance := MeanData(1000, 1)
	want := map[float64]float64{0.2: 0.036295, 0.1: 0.017152, 0.05: 0.0083213, 0.02: 0.0032519, 0.01: 0.0016048}
	for _, alpha := range []float64{0.2, 0.1, 0.05, 0.02, 0.01} {
		s, c := 0.0, 0
		SGD(Mean{A: a}, []float64{3}, constant(alpha), 200000, NewRand(1), func(k int, x []float64) {
			if k >= 20000 {
				s += (x[0] - mean) * (x[0] - mean)
				c++
			}
		})
		rel(t, "time mean", s/float64(c), want[alpha], 1e-4)
		rel(t, "time mean against the floor", s/float64(c), alpha*variance/(2-alpha), 0.05)
	}
}
