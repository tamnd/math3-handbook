package clt

import (
	"math"
	"math/rand/v2"
	"sort"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Fatalf("%s: got %.6f, want %.6f within %g", what, got, want, tol)
	}
}

// The exact law of the number of cycles agrees with c(n, k) / n!, and it has
// the mean H_n and the variance H_n - H2_n.
func TestCycleLaw(t *testing.T) {
	n := 10
	p, c := CycleLaw(n), Stirling1(n)
	fact := 1.0
	for i := 2; i <= n; i++ {
		fact *= float64(i)
	}
	for k := 0; k <= n; k++ {
		near(t, "c(n,k)/n!", p[k], c[k]/fact, 1e-12)
	}
	t.Logf("c(10, k) = %v", c)
	for _, n := range []int{10, 100, 1000, 10000} {
		p := CycleLaw(n)
		m, v, tot := 0.0, 0.0, 0.0
		for k, pk := range p {
			tot += pk
			m += float64(k) * pk
		}
		for k, pk := range p {
			v += (float64(k) - m) * (float64(k) - m) * pk
		}
		h, h2 := Harmonic(n)
		near(t, "total", tot, 1, 1e-9)
		near(t, "mean", m, h, 1e-9)
		near(t, "variance", v, h-h2, 1e-9)
		t.Logf("n=%5d: mean %.4f  variance %.4f  sd %.4f", n, m, v, math.Sqrt(v))
	}
}

// Seeded permutations: the means of the numbers of cycles and of records
// are close to H_n.
func TestSimulation(t *testing.T) {
	rng := newRNG(1)
	n, reps := 1000, 20000
	mc, mr := 0.0, 0.0
	for i := 0; i < reps; i++ {
		mc += float64(CycleCount(rng, n))
		mr += float64(RecordCount(rng, n))
	}
	mc /= float64(reps)
	mr /= float64(reps)
	h, h2 := Harmonic(n)
	t.Logf("n=%d, %d permutations: mean cycles %.4f  mean records %.4f  H_n %.4f  sd %.4f", n, reps, mc, mr, h, math.Sqrt(h-h2))
	se := math.Sqrt((h - h2) / float64(reps))
	near(t, "cycles", mc, h, 4*se)
	near(t, "records", mr, h, 4*se)
}

// The Kolmogorov distance of the standardized number of cycles from the
// normal law, against the Berry-Esseen quantity sum E|X_k - 1/k|^3 / s_n^3.
func TestCycleDistance(t *testing.T) {
	prev := 1.0
	for _, n := range []int{10, 100, 1000, 10000, 100000} {
		h, h2 := Harmonic(n)
		s := math.Sqrt(h - h2)
		d := KolmogorovLattice(CycleLaw(n), h, s)
		r := 0.0
		for k := 1; k <= n; k++ {
			q := 1 / float64(k)
			r += q * (1 - q) * (q*q + (1-q)*(1-q))
		}
		r /= s * s * s
		t.Logf("n=%6d: s_n %.4f  distance %.5f  rho %.5f  distance/rho %.4f  distance*s_n %.4f", n, s, d, r, d/r, d*s)
		if d >= prev || d > 0.5*r {
			t.Fatal("distance not decreasing or above 0.5 rho")
		}
		prev = d
	}
}

// Lindeberg's sum for four arrays.
func TestLindeberg(t *testing.T) {
	for _, n := range []int{10, 100, 1000, 10000} {
		t.Logf("n=%5d: cycles L(0.5) %.4f  L(0.2) %.4f | k e_k L(0.1) %.4f | e_k/k L(0.1) %.4f | rare L(0.1) %.4f",
			n, Lindeberg(CycleArray(n), 0.5), Lindeberg(CycleArray(n), 0.2),
			Lindeberg(SignArray(n, 1), 0.1), Lindeberg(SignArray(n, -1), 0.1), Lindeberg(RareArray(n), 0.1))
	}
	near(t, "cycles n=10^4", Lindeberg(CycleArray(10000), 0.5), 0, 0)
	near(t, "k e_k n=10^4", Lindeberg(SignArray(10000, 1), 0.1), 0, 0)
	if Lindeberg(RareArray(10000), 0.1) < 0.98 {
		t.Fatal("the rare array should have L close to 1")
	}
}

// The exact distance of the standardized binomial from the normal law.
func TestBerryEsseen(t *testing.T) {
	for _, p := range []float64{0.5, 0.1} {
		rho := (p*p + (1-p)*(1-p)) / math.Sqrt(p*(1-p))
		for _, n := range []int{10, 100, 1000, 10000} {
			d := BerryEsseenBinomial(n, p)
			c := d * math.Sqrt(float64(n)) / rho
			t.Logf("p=%.1f n=%5d: distance %.5f  sqrt(n) distance %.4f  ratio to rho/sqrt(n) %.4f", p, n, d, d*math.Sqrt(float64(n)), c)
			if c > 0.4748 {
				t.Fatal("above Shevtsova's constant")
			}
		}
	}
}

// Pearson's statistic for 600 rolls of a fair die, 20000 times.
func TestPearson(t *testing.T) {
	rng := newRNG(2)
	reps := 20000
	xs := make([]float64, reps)
	m, over := 0.0, 0
	for i := range xs {
		xs[i] = Pearson(rng, 600)
		m += xs[i]
		if xs[i] > 11.0705 {
			over++
		}
	}
	m /= float64(reps)
	f := float64(over) / float64(reps)
	t.Logf("mean %.4f (chi2(5): 5)  P(X > 11.0705) %.4f (chi2(5): 0.05)", m, f)
	near(t, "mean", m, 5, 0.1)
	near(t, "tail", f, 0.05, 0.006)
}

// The symmetric stable samples have the characteristic function exp(-|t|^a).
func TestStable(t *testing.T) {
	for i, a := range []float64{0.5, 1, 1.5, 2} {
		rng := newRNG(uint64(10 + i))
		n := 100000
		xs := make([]float64, n)
		for j := range xs {
			xs[j] = Stable(rng, a)
		}
		for _, s := range []float64{0.5, 1, 2} {
			e := 0.0
			for _, x := range xs {
				e += math.Cos(s * x)
			}
			e /= float64(n)
			want := math.Exp(-math.Pow(s, a))
			t.Logf("alpha=%.1f t=%.1f: empirical %.4f  exact %.4f", a, s, e, want)
			near(t, "stable cf", e, want, 0.01)
		}
		sort.Float64s(xs)
		t.Logf("alpha=%.1f: quartiles %.4f %.4f %.4f", a, xs[n/4], xs[n/2], xs[3*n/4])
	}
}

// Pareto sums with alpha = 1.5, normed by n^(2/3): the quartiles settle as n
// grows, while the sample variance of single values does not.
func TestPareto(t *testing.T) {
	alpha := 1.5
	for i, n := range []int{10, 100, 1000} {
		rng := newRNG(uint64(20 + i))
		reps := 20000
		xs := make([]float64, reps)
		for j := range xs {
			xs[j] = ParetoSum(rng, n, alpha)
		}
		sort.Float64s(xs)
		t.Logf("n=%4d: quartiles %.4f %.4f %.4f  1%% %.4f  99%% %.4f", n, xs[reps/4], xs[reps/2], xs[3*reps/4], xs[reps/100], xs[99*reps/100])
	}
	rng := newRNG(30)
	for _, n := range []int{1000, 100000, 10000000} {
		s, s2 := 0.0, 0.0
		for j := 0; j < n; j++ {
			x := Pareto(rng, alpha)
			s += x
			s2 += x * x
		}
		m := s / float64(n)
		t.Logf("n=%8d: sample mean %.4f (mean 3)  sample variance %.2f", n, m, s2/float64(n)-m*m)
	}
}

// The constant c_alpha against Gamma(1 - alpha) cos(pi alpha / 2), and the
// empirical cf of symmetric Pareto sums against exp(-c_alpha |t|^alpha).
func TestSymPareto(t *testing.T) {
	for i, a := range []float64{0.5, 1, 1.5} {
		c := StableConstant(a)
		want := math.Pi / 2
		if a != 1 {
			want = math.Gamma(1-a) * math.Cos(math.Pi*a/2)
		}
		t.Logf("alpha=%.1f: c_alpha %.5f  closed form %.5f", a, c, want)
		near(t, "c_alpha", c, want, 1e-4)
		rng := newRNG(uint64(40 + i))
		reps, n := 20000, 1000
		xs := make([]float64, reps)
		for j := range xs {
			xs[j] = SymParetoSum(rng, n, a)
		}
		for _, s := range []float64{0.5, 1} {
			e := 0.0
			for _, x := range xs {
				e += math.Cos(s * x)
			}
			e /= float64(reps)
			t.Logf("   t=%.1f: empirical %.4f  limit %.4f", s, e, math.Exp(-c*math.Pow(s, a)))
			near(t, "pareto cf", e, math.Exp(-c*math.Pow(s, a)), 0.02)
		}
	}
}

// The heavy array: the distance from the normal law stays away from 0, the
// distance from the mixture tends to 0.
func TestHeavy(t *testing.T) {
	for _, n := range []int{10, 100, 1000} {
		dn, dm := 0.0, 0.0
		for i := -400; i <= 400; i++ {
			x := float64(i) / 100
			for _, y := range []float64{x, x - 1e-9} {
				f := HeavyCDF(n, y)
				dn = math.Max(dn, math.Abs(f-Phi(y)))
				dm = math.Max(dm, math.Abs(f-HeavyLimit(y)))
			}
		}
		t.Logf("n=%4d: distance from Phi %.4f  from the mixture %.4f", n, dn, dm)
	}
	d := 0.0
	for i := -4000; i <= 4000; i++ {
		x := float64(i) / 1000
		d = math.Max(d, math.Abs(HeavyLimit(x)-Phi(x)))
	}
	a := math.Sqrt(3) / 2
	t.Logf("sup |mixture - Phi| %.4f  mixture density at 0 %.4f  normal %.4f", d,
		2*math.Exp(-2*a*a)/math.Sqrt(2*math.Pi), 1/math.Sqrt(2*math.Pi))
	if d < 0.05 {
		t.Fatal("the mixture should differ from Phi")
	}
}

func TestRecordsTail(t *testing.T) {
	p := CycleLaw(1000)
	tail := 0.0
	for k := 12; k < len(p); k++ {
		tail += p[k]
	}
	t.Logf("P(K_1000 >= 12) = %.5f", tail)
	near(t, "records tail", tail, 0.05635, 5e-6)
}
