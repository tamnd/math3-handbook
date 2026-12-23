package entropy

import (
	"math"
	"math/rand/v2"
	"sort"
	"sync"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", what, got, want)
	}
}

func gen(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 5)) }

// thm:lsi-efron-stein and thm:lsi-cube for random functions on {-1, 1}^8, with
// normal values, with values that are 0 at most points, and near a constant.
func TestCubeInequalities(t *testing.T) {
	rng := gen(1)
	const n = 8
	least := math.Inf(1)
	for run := 0; run < 600; run++ {
		f := make([]float64, 1<<n)
		for k := range f {
			switch run % 3 {
			case 0:
				f[k] = rng.NormFloat64()
			case 1:
				if rng.IntN(20) == 0 {
					f[k] = rng.Float64()
				}
			case 2:
				f[k] = 1 + 0.01*rng.NormFloat64()
			}
		}
		v, e, d := Cube(f)
		if v > d/4+1e-12 {
			t.Fatalf("variance %g > %g", v, d/4)
		}
		if e > d/2+1e-12 {
			t.Fatalf("entropy %g > %g", e, d/2)
		}
		if e < -1e-12 {
			t.Fatalf("negative entropy %g", e)
		}
		least = min(least, d/4/v)
	}
	if least < 1 {
		t.Errorf("ratio %g < 1", least)
	}
}

// Linear functions give equality in thm:lsi-efron-stein.
func TestLinear(t *testing.T) {
	rng := gen(2)
	a := make([]float64, 9)
	want := 0.0
	for i := range a {
		a[i] = rng.NormFloat64()
		want += a[i] * a[i]
	}
	f := Tabulate(len(a), func(x []int) float64 {
		s := 3.0
		for i := range x {
			s += a[i] * float64(x[i])
		}
		return s
	})
	v, _, d := Cube(f)
	near(t, "variance", v, want, 1e-9)
	near(t, "bound", d/4, want, 1e-9)
}

func sum(x []int) float64 {
	s := 0
	for _, v := range x {
		s += v
	}
	return float64(s)
}

// The numbers of the example of sec:lsi-opening and of the tables.
func TestTable(t *testing.T) {
	v, _, d := Cube(Tabulate(3, func(x []int) float64 { return math.Abs(sum(x)) }))
	near(t, "Var |sum|, n = 3", v, 0.75, 1e-12)
	near(t, "bound", d/4, 1.5, 1e-12)

	const n = 10
	root := math.Sqrt(n)
	rows := []struct {
		name             string
		f                func(x []int) float64
		v, poi, ent, lsi float64
	}{
		{"linear", func(x []int) float64 { return sum(x) / root }, 1, 1, 0.708, 2},
		{"absolute", func(x []int) float64 { return math.Abs(sum(x)) / root }, 0.394, 1, 0.708, 2},
		{"product", func(x []int) float64 {
			p := 1
			for _, v := range x {
				p *= v
			}
			return float64(p)
		}, 1, 10, 0, 20},
		{"corner", func(x []int) float64 {
			if sum(x) == n {
				return 32
			}
			return 0
		}, 0.999, 5, 6.931, 10},
	}
	for _, r := range rows {
		v, e, d := Cube(Tabulate(n, r.f))
		t.Logf("%-9s %.5f %.5f %.5f %.5f", r.name, v, d/4, e, d/2)
		near(t, r.name+" variance", v, r.v, 6e-4)
		near(t, r.name+" Poincare", d/4, r.poi, 6e-4)
		near(t, r.name+" entropy", e, r.ent, 6e-4)
		near(t, r.name+" log-Sobolev", d/2, r.lsi, 6e-4)
		if r.name == "corner" {
			near(t, "corner quotient", e/(d/2), math.Ln2, 1e-9)
			near(t, "log 2", math.Ln2, 0.693, 5e-4)
		}
	}
}

// thm:lsi-variational and thm:lsi-pinsker for laws on ten points.
func TestDual(t *testing.T) {
	rng := gen(3)
	law := func() []float64 {
		p := make([]float64, 10)
		s := 0.0
		for i := range p {
			p[i] = rng.ExpFloat64()
			s += p[i]
		}
		for i := range p {
			p[i] /= s
		}
		return p
	}
	value := func(nu, mu, f []float64) float64 {
		s := -Relative(nu, mu)
		for i := range nu {
			s += nu[i] * f[i]
		}
		return s
	}
	for run := 0; run < 300; run++ {
		mu := law()
		f := make([]float64, 10)
		for i := range f {
			f[i] = 2 * rng.NormFloat64()
		}
		best, l := Tilt(mu, f)
		near(t, "value at the tilted law", value(best, mu, f), l, 1e-9)
		for k := 0; k < 20; k++ {
			nu := law()
			if value(nu, mu, f) > l+1e-12 {
				t.Fatal("a law gives more than the tilted law")
			}
			if tv := TotalVariation(nu, mu); 2*tv*tv > Relative(nu, mu)+1e-12 {
				t.Fatal("Pinsker's inequality fails")
			}
		}
	}
}

// ex:lsi-coins.
func TestCoins(t *testing.T) {
	d := Relative([]float64{0.6, 0.4}, []float64{0.5, 0.5})
	near(t, "D", d, 0.0201, 5e-5)
	near(t, "bound for one toss", math.Sqrt(d/2), 0.1003, 5e-5)
	near(t, "bound", math.Sqrt(10*d/2), 0.317, 5e-4)
	nu, mu := make([]float64, 11), make([]float64, 11)
	b := 1.0
	for k := range nu {
		nu[k] = b * math.Pow(0.6, float64(k)) * math.Pow(0.4, float64(10-k))
		mu[k] = b / 1024
		b = b * float64(10-k) / float64(k+1)
	}
	tv := TotalVariation(nu, mu)
	t.Logf("tv %.5f", tv)
	near(t, "total variation", tv, 0.256, 5e-4)
}

// chains has the lengths of 2000 samples of 10^4 points. Two tests use them.
var chains = sync.OnceValue(func() []float64 { return SampleChain(gen(4), 10_000, 2000) })

// ex:lsi-chain-tails: the length of a longest chain bounds itself.
func TestChain(t *testing.T) {
	m, v := MeanVar(chains())
	t.Logf("n = 10^4: mean %.3f, sd %.3f, root of the mean %.3f", m, math.Sqrt(v), math.Sqrt(m))
	near(t, "mean", m, 192.3, 0.05)
	near(t, "sd", math.Sqrt(v), 4.0, 0.05)
	near(t, "bound for the sd", math.Sqrt(m), 13.9, 0.05)
	up, down := 0.0, 0.0
	for m*Rate(up/m) < math.Log(40) {
		up += 0.001
	}
	for m*Rate(-down/m) < math.Log(40) {
		down += 0.001
	}
	t.Logf("window -%.2f +%.2f", down, up)
	near(t, "lower end of the window", down, 36.4, 0.05)
	near(t, "upper end of the window", up, 38.9, 0.05)
	rng := gen(9)
	for run := 0; run < 200; run++ { // the definition, on small samples
		y := make([]float64, 12)
		for i := range y {
			y[i] = rng.Float64()
		}
		z, s := Chain(y), 0
		for i := range y {
			d := z - Chain(append(append([]float64{}, y[:i]...), y[i+1:]...))
			if d != 0 && d != 1 {
				t.Fatal("one point changes the length by more than 1")
			}
			s += d
		}
		if s > z {
			t.Fatal("the sum of the changes is larger than the length")
		}
	}
}

// exr:lsi-different-values, compared with a simulation.
func TestDifferent(t *testing.T) {
	mean, v, once := Different(100, 100)
	t.Logf("%.4f %.4f %.4f", mean, v, once)
	near(t, "mean", mean, 63.4, 0.05)
	near(t, "variance", v, 9.74, 5e-3)
	near(t, "once", once, 37.0, 0.05)
	rng := gen(6)
	x := make([]float64, 20000)
	for r := range x {
		var seen [100]bool
		for i := 0; i < 100; i++ {
			if k := rng.IntN(100); !seen[k] {
				seen[k] = true
				x[r]++
			}
		}
	}
	m2, v2 := MeanVar(x)
	near(t, "simulated mean", m2, mean, 0.1)
	near(t, "simulated variance", v2, v, 0.4)
}

// exr:lsi-best-constant: the quotient for n = 2 by a search.
func TestBestConstant(t *testing.T) {
	quotient := func(f []float64) float64 {
		_, e, d := Cube(f)
		return e / d
	}
	rng := gen(7)
	best := 0.0
	var at []float64
	for run := 0; run < 200_000; run++ {
		f := []float64{1, 0, 0, 0}
		for k := 1; k < 4; k++ {
			f[k] = 2*rng.Float64() - 1
		}
		if q := quotient(f); q > best {
			best, at = q, f
		}
	}
	t.Logf("best of the random search %.5f at %.3f", best, at)
	if best > 0.5 || best < 0.49 {
		t.Errorf("best quotient %g", best)
	}
	near(t, "corner", quotient([]float64{1, 0, 0, 0}), math.Log(4)/4, 1e-12)
	near(t, "corner", math.Log(4)/4, 0.347, 5e-4)
	want := map[float64]float64{0.5: 0.389, 0.1: 0.496, 0.01: 0.49996}
	for _, s := range []float64{0.5, 0.1, 0.01} {
		q := quotient([]float64{1 + 2*s, 1, 1, 1 - 2*s})
		t.Logf("1 + s(x1 + x2), s = %g: %.5f", s, q)
		if q > 0.5 {
			t.Errorf("quotient %g > 1/2", q)
		}
		tol := 5e-4
		if s == 0.01 {
			tol = 5e-6
		}
		near(t, "quotient", q, want[s], tol)
	}
	near(t, "best quotient", best, 0.4998, 5e-5)
	for k, y := range []float64{1, 0.968, 0.942, 0.911} {
		near(t, "value of the best function", at[k], y, 5e-4)
	}
}

// halfWidth returns the least t for which 95 percent of the numbers are at
// most t away from their mean.
func halfWidth(x []float64) float64 {
	m, _ := MeanVar(x)
	d := make([]float64, len(x))
	for i, v := range x {
		d[i] = math.Abs(v - m)
	}
	sort.Float64s(d)
	return d[len(d)*95/100-1]
}

// top returns the largest eigenvalue of a random symmetric n x n matrix of
// signs: Lanczos steps with full reorthogonalization, then bisection.
func top(rng *rand.Rand, n, steps int) float64 {
	a := make([]float64, n*n)
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			a[i*n+j] = float64(2*rng.IntN(2) - 1)
			a[j*n+i] = a[i*n+j]
		}
	}
	dot := func(x, y []float64) float64 {
		s := 0.0
		for i := range x {
			s += x[i] * y[i]
		}
		return s
	}
	q := make([]float64, n)
	for i := range q {
		q[i] = rng.NormFloat64()
	}
	r := math.Sqrt(dot(q, q))
	for i := range q {
		q[i] /= r
	}
	var basis [][]float64
	var diag, off []float64
	for k := 0; k < steps; k++ {
		basis = append(basis, q)
		w := make([]float64, n)
		for i := range w {
			w[i] = dot(a[i*n:i*n+n], q)
		}
		diag = append(diag, dot(w, q))
		for _, b := range basis {
			c := dot(w, b)
			for i := range w {
				w[i] -= c * b[i]
			}
		}
		r = math.Sqrt(dot(w, w))
		off = append(off, r)
		for i := range w {
			w[i] /= r
		}
		q = w
	}
	lo, hi := 0.0, float64(n) // all eigenvalues are at most n
	for hi-lo > 1e-9 {
		x := (lo + hi) / 2
		below, d := true, 1.0 // below: all pivots of T - x are negative
		for k := range diag {
			p := diag[k] - x
			if k > 0 {
				p -= off[k-1] * off[k-1] / d
			}
			if d = p; d >= 0 {
				below = false
				break
			}
		}
		if below {
			hi = x
		} else {
			lo = x
		}
	}
	return hi
}

// The table of half widths in sec:lsi-computing.
func TestWindows(t *testing.T) {
	both, half := math.Log(40), math.Log(80)
	near(t, "signs, bounded differences", math.Sqrt(2*both), 2.72, 5e-3)
	near(t, "signs, convex distance", 4*math.Sqrt(half), 8.37, 5e-3)
	near(t, "exponent of thm:cms-gauss", 2/(math.Pi*math.Pi), 0.203, 5e-4)
	near(t, "chk:lsi-herbst", math.Sqrt(2*math.Log(100)), 3.03, 5e-3)
	near(t, "maximum, rotation", math.Pi*math.Sqrt(both/2), 4.27, 5e-3)
	near(t, "chain, bounded differences", math.Sqrt(1e4*both/2), 136, 0.5)
	near(t, "matrix, bounded differences", math.Sqrt(4*5050*both/2), 193, 0.5)
	near(t, "matrix, convex distance", math.Sqrt(32*half), 11.8, 0.05)
	near(t, "matrix, Chebyshev", math.Sqrt(4/0.05), 8.9, 0.05)
	near(t, "matrix, Chebyshev, 0.99", math.Sqrt(4/0.01), 20, 1e-9)
	near(t, "matrix, convex distance, 0.99", math.Sqrt(32*math.Log(400)), 13.8, 0.05)

	rng := gen(8)
	x := make([]float64, 200_000)
	for r := range x {
		x[r] = math.Sqrt2 * math.Erfinv(2*math.Pow(rng.Float64(), 1e-3)-1)
	}
	h := halfWidth(x)
	t.Logf("maximum %.4f", h)
	near(t, "maximum", h, 0.7, 0.05)
	near(t, "chain", halfWidth(chains()), 8, 0.5)
	x = x[:600]
	for r := range x {
		x[r] = top(rng, 100, 45)
	}
	m, v := MeanVar(x)
	h = halfWidth(x)
	t.Logf("matrix: mean %.3f, variance %.3f, half width %.3f", m, v, h)
	near(t, "matrix", h, 1, 0.2)
}
