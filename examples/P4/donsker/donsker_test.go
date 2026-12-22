package donsker

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.5f, want %.5f within %g", what, got, want, tol)
	}
}

func phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// coin fills x with steps +1 and -1, and expo with exponential steps minus 1.
func coin(r *rand.Rand, x []float64) {
	var b uint64
	for i := range x {
		if i%64 == 0 {
			b = r.Uint64()
		}
		x[i] = float64(int(b&1)*2 - 1)
		b >>= 1
	}
}

func expo(r *rand.Rand, x []float64) {
	for i := range x {
		x[i] = r.ExpFloat64() - 1
	}
}

// u is the probability that a simple walk is at 0 at the time 2k.
func u(k int) float64 {
	p := 1.0
	for i := 1; i <= k; i++ {
		p *= float64(2*i-1) / float64(2*i)
	}
	return p
}

func arcsine(s float64) float64 { return 2 / math.Pi * math.Asin(math.Sqrt(s)) }

func TestDiscreteArcsine(t *testing.T) {
	const n = 10
	var pos, last [n + 1]float64
	steps := make([]float64, 2*n)
	for m := range uint32(1) << (2 * n) {
		for i := range steps {
			steps[i] = float64(int(m>>i&1)*2 - 1)
		}
		_, p, l := Functionals(Rescale(steps, 1))
		pos[int(math.Round(p*n))]++
		last[int(math.Round(l*n))]++
	}
	for k := range pos {
		want := u(k) * u(n-k)
		near(t, "time above 0", pos[k]/(1<<(2*n)), want, 1e-12)
		near(t, "last zero", last[k]/(1<<(2*n)), want, 1e-12)
		t.Logf("k = %2d: %.4f", k, want)
	}
}

type row struct{ mean, top, pos, count, last float64 }

func table(seed uint64, n, runs int, draw func(*rand.Rand, []float64)) (o row) {
	r := rng(seed)
	x := make([]float64, n)
	f := 1 / float64(runs)
	for range runs {
		draw(r, x)
		w := Rescale(x, 1)
		m, p, l := Functionals(w)
		o.mean += m * f
		if m >= 1-1e-12 {
			o.top += f
		}
		if p <= 0.1+1e-12 {
			o.pos += f
		}
		c := 0
		for _, y := range w[1:] {
			if y > 0 {
				c++
			}
		}
		if float64(c) <= 0.1*float64(n)+1e-9 {
			o.count += f
		}
		if l <= 0.1+1e-12 {
			o.last += f
		}
	}
	return o
}

func TestTable(t *testing.T) {
	for _, n := range []int{10, 100, 1000, 10000} {
		runs := 20000
		if n == 10000 {
			runs = 2000
		}
		t.Logf("n = %5d coin %.4f", n, table(1, n, runs, coin))
		t.Logf("n = %5d expo %.4f", n, table(2, n, runs, expo))
	}
	t.Logf("limits %.4f %.4f %.4f", math.Sqrt(2/math.Pi), 2-2*phi(1), arcsine(0.1))
}

func TestEmbed(t *testing.T) {
	x, p := []float64{-1, 0, 2}, []float64{0.4, 0.4, 0.2}
	r := rng(3)
	const runs = 100000
	freq := map[float64]float64{}
	mean := 0.0
	for range runs {
		a, b := Pair(r, x, p)
		s, l := Embed(r, a, b, 0.01)
		freq[l] += 1.0 / runs
		mean += s / runs
	}
	t.Logf("%.4f mean %.4f", freq, mean)
	for i, v := range x {
		near(t, "embedded law", freq[v], p[i], 0.005)
	}
	// five values with four pairs
	x, p = []float64{-2, -1, 1, 3}, []float64{0.2, 0.3, 0.4, 0.1}
	pairs := map[[2]float64]float64{}
	freq = map[float64]float64{}
	for range runs {
		a, b := Pair(r, x, p)
		pairs[[2]float64{a, b}] += 1.0 / runs
		_, l := Embed(r, a, b, 0.01)
		freq[l] += 1.0 / runs
	}
	t.Logf("%.4f %.4f", pairs, freq)
}

func TestKolmogorovDistance(t *testing.T) {
	for _, n := range []int{10, 100, 1000} {
		// steps +1 and -1: the exact law of the maximum by reflection
		s := make([]float64, 2*n+2) // P(S_n = k) at k + n
		lg := func(k int) float64 { v, _ := math.Lgamma(float64(k) + 1); return v }
		for j := 0; j <= n; j++ {
			s[2*j] = math.Exp(lg(n) - lg(j) - lg(n-j) - float64(n)*math.Ln2)
		}
		d, F := 0.0, 0.0
		for a := 0; a <= n; a++ {
			G := 2*phi(float64(a)/math.Sqrt(float64(n))) - 1
			d = max(d, math.Abs(F-G))
			F += s[a+n] + s[a+1+n]
			d = max(d, math.Abs(F-G))
		}
		// exponential steps by simulation
		r := rng(4)
		const runs = 100000
		m := make([]float64, runs)
		x := make([]float64, n)
		for i := range m {
			expo(r, x)
			m[i], _, _ = Functionals(Rescale(x, 1))
		}
		slices.Sort(m)
		e := 0.0
		for i := 0; i < runs; {
			j := i
			for j < runs && m[j] == m[i] {
				j++
			}
			G := 2*phi(m[i]) - 1
			e = max(e, math.Abs(float64(i)/runs-G), math.Abs(float64(j)/runs-G))
			i = j
		}
		zero := 0
		for zero < runs && m[zero] == 0 {
			zero++
		}
		t.Logf("n = %4d: coin %.4f, exponential %.4f (atom at 0: %.4f)", n, d, e, float64(zero)/runs)
	}
}

func TestQuakes(t *testing.T) {
	q, err := data.Earthquakes("../data")
	if err != nil {
		t.Fatal(err)
	}
	a := time.Date(1990, 1, 1, 0, 0, 0, 0, time.UTC)
	b := time.Date(2020, 1, 1, 0, 0, 0, 0, time.UTC)
	v := make([]float64, len(q))
	for i, e := range q {
		v[i] = e.Time.Sub(a).Seconds() / b.Sub(a).Seconds()
	}
	slices.Sort(v)
	d := KS(v)
	s := math.Sqrt(float64(len(v))) * d
	t.Logf("n = %d, D = %.4f, sqrt(n) D = %.4f, p = %.4f", len(v), d, s, 1-K(s))
	for i, x := range v {
		if g := max(float64(i+1)/float64(len(v))-x, x-float64(i)/float64(len(v))); g == d {
			t.Logf("at %d, %.4f, %v, F_n %.4f", i+1, x, a.Add(time.Duration(x*float64(b.Sub(a)))), float64(i+1)/float64(len(v)))
		}
	}
	c, err := data.Coal("../data")
	if err != nil {
		t.Fatal(err)
	}
	gaps := make([]float64, 0, len(c))
	m, ss := 0.0, 0.0
	for i := 1; i < len(c); i++ {
		gaps = append(gaps, 365.25*(c[i]-c[i-1]))
		m += gaps[i-1]
	}
	m /= float64(len(gaps))
	for _, g := range gaps {
		ss += (g - m) * (g - m)
	}
	sd := math.Sqrt(ss / float64(len(gaps)))
	st, at := Cusum(gaps, sd)
	t.Logf("coal: n = %d mean %.1f sd %.1f, stat %.4f at %d (%v), p = %.2g", len(gaps), m, sd, st, at, data.CoalDate(c[at]), 1-K(st))
}

func TestFitted(t *testing.T) {
	r := rng(5)
	const n, runs = 100, 20000
	fixed, fitted := 0, 0
	all := make([]float64, runs)
	x, v := make([]float64, n), make([]float64, n)
	for i := range runs {
		m, s := 0.0, 0.0
		for j := range x {
			x[j] = r.NormFloat64()
			m += x[j] / n
		}
		for _, y := range x {
			s += (y - m) * (y - m) / (n - 1)
		}
		slices.Sort(x)
		for j, y := range x {
			v[j] = phi(y)
		}
		if 10*KS(v) > 1.358 {
			fixed++
		}
		for j, y := range x {
			v[j] = phi((y - m) / math.Sqrt(s))
		}
		all[i] = 10 * KS(v)
		if all[i] > 1.358 {
			fitted++
		}
	}
	slices.Sort(all)
	t.Logf("fixed %.4f fitted %.5f, 95%% point %.4f; K(1.358) = %.4f", float64(fixed)/runs, float64(fitted)/runs, all[runs*95/100], K(1.358))
}
