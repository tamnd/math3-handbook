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
	t.Parallel()
	const n = 8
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
	t.Parallel()
	const e = 0.00005
	for _, c := range []struct {
		n          int
		coin, expo row
	}{
		{10, row{0.6634, 0.2313, 0.2480, 0.3703, 0.2500}, row{0.6093, 0.2341, 0.3000, 0.3432, 0.3733}},
		{100, row{0.7554, 0.3220, 0.2199, 0.2496, 0.2250}, row{0.7347, 0.2874, 0.2306, 0.2356, 0.2615}},
		{1000, row{0.7859, 0.3134, 0.2070, 0.2166, 0.2108}, row{0.7838, 0.3148, 0.2142, 0.2147, 0.2250}},
	} {
		for i, got := range []row{table(1, c.n, 20000, coin), table(2, c.n, 20000, expo)} {
			want := []row{c.coin, c.expo}[i]
			t.Logf("n = %4d %.4f", c.n, got)
			near(t, "mean of the maximum", got.mean, want.mean, e+1e-9)
			near(t, "P(maximum >= 1)", got.top, want.top, e+1e-9)
			near(t, "P(time above 0 <= 0.1)", got.pos, want.pos, e+1e-9)
			near(t, "P(positive values <= 0.1)", got.count, want.count, e+1e-9)
			near(t, "P(last zero <= 0.1)", got.last, want.last, e+1e-9)
		}
	}
	near(t, "mean at n = 10^4", table(1, 10000, 2000, coin).mean, math.Sqrt(2/math.Pi), 0.02)
	near(t, "mean limit", math.Sqrt(2/math.Pi), 0.7979, e)
	near(t, "P(|B| >= 1)", 2-2*phi(1), 0.3173, e)
	near(t, "arcsine law at 0.1", arcsine(0.1), 0.2048, e)
}

func TestEmbed(t *testing.T) {
	t.Parallel()
	x, p := []float64{-1, 0, 2}, []float64{0.4, 0.4, 0.2}
	r := rng(3)
	const runs = 20000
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
		near(t, "embedded law", freq[v], p[i], 0.01)
	}
	for i, w := range []float64{0.4013, 0.4009, 0.1977} {
		near(t, "quoted fraction", freq[x[i]], w, 0.0001)
	}
	near(t, "mean time", mean, 1.2, 0.05)
	near(t, "quoted mean time", mean, 1.1992, 0.0001)
	// four values with four pairs
	x, p = []float64{-2, -1, 1, 3}, []float64{0.2, 0.3, 0.4, 0.1}
	pairs := map[[2]float64]float64{}
	freq = map[float64]float64{}
	for range runs {
		a, b := Pair(r, x, p)
		pairs[[2]float64{a, b}] += 1.0 / runs
		_, l := Embed(r, a, b, 0.02)
		freq[l] += 1.0 / runs
	}
	t.Logf("%.4f %.4f", pairs, freq)
	for i, v := range x {
		near(t, "second embedded law", freq[v], p[i], 0.015)
	}
	near(t, "pair -2, 3", pairs[[2]float64{-2, 3}], 5*0.2*0.1/0.7, 0.01)
}

func TestKolmogorovDistance(t *testing.T) {
	t.Parallel()
	coin := map[int]float64{10: 0.2461, 100: 0.0796, 1000: 0.0252}
	quoted := map[int]float64{10: 0.247, 100: 0.081, 1000: 0.024}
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
		const runs = 20000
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
		near(t, "coin distance", d, coin[n], 0.00005)
		near(t, "exponential distance", e, quoted[n], 0.0006)
	}
}

func TestQuakes(t *testing.T) {
	t.Parallel()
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
	t.Logf("n = %d, D = %.5f, sqrt(n) D = %.4f, p = %.4f", len(v), d, s, 1-K(s))
	for i, x := range v {
		if g := max(float64(i+1)/float64(len(v))-x, x-float64(i)/float64(len(v))); g == d {
			t.Logf("at %d, %.4f, %v, F_n %.4f", i+1, x, a.Add(time.Duration(x*float64(b.Sub(a)))), float64(i+1)/float64(len(v)))
		}
	}
	near(t, "D", d, 0.03028, 0.000005)
	near(t, "sqrt(n) D", s, 0.647, 0.0005)
	near(t, "p-value", 1-K(0.647), 0.80, 0.005)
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
	near(t, "gaps", float64(len(gaps)), 190, 0)
	near(t, "mean gap", m, 213.4, 0.05)
	near(t, "sd of the gaps", sd, 312.7, 0.05)
	near(t, "coal statistic", st, 2.836, 0.0005)
	near(t, "coal index", float64(at), 124, 0)
	near(t, "coal p-value", 1-K(st), 2.1e-7, 0.05e-7)
}

func TestFitted(t *testing.T) {
	t.Parallel()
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
	near(t, "fixed", float64(fixed)/runs, 0.0428, 0.00005)
	near(t, "fitted", float64(fitted)/runs, 0.00015, 0.000001)
	near(t, "95 percent point", all[runs*95/100], 0.894, 0.0005)
}

func TestNumbers(t *testing.T) {
	near(t, "4 P(B >= 1.96)", 4*phi(-1.96), 0.100, 0.00005)
	near(t, "P(both levels) bound", 4*phi(-5.88), 0, 1e-7)
	for _, c := range []struct{ log10, bound, p, tol float64 }{{6, 2.29, 0.022, 0.0005}, {100, 3.30, 0.00097, 0.000005}} {
		b := math.Sqrt(2 * math.Log(c.log10*math.Ln10))
		t.Logf("%g: %.4f %.6f %.6f", c.log10, b, 2*phi(-b), 2*phi(-c.bound))
		near(t, "bound", b, c.bound, 0.005)
		near(t, "outside", 2*phi(-c.bound), c.p, c.tol)
	}
	near(t, "P(|B| <= 1)", 2*phi(1)-1, 0.6827, 0.00005)
	near(t, "2 P(B >= 2)", 2*phi(-2), 0.0455, 0.00005)
	near(t, "P(B >= 2)", phi(-2), 0.0228, 0.00005)
	near(t, "K(1.358)", K(1.358), 0.95, 0.00005)
}

// upTail returns P(S_m >= b) for the simple walk; m + b must be even.
func upTail(m, b int) float64 {
	sum := 0.0
	for k := (m + b) / 2; k <= m; k++ {
		a, _ := math.Lgamma(float64(m + 1))
		c, _ := math.Lgamma(float64(k + 1))
		d, _ := math.Lgamma(float64(m - k + 1))
		sum += math.Exp(a - c - d - float64(m)*math.Ln2)
	}
	return sum
}

// TestPassage checks the numbers of the example on the passage time: the
// walk reaches 10 by the time m with the probability P(S_m >= 10) + P(S_m > 10).
func TestPassage(t *testing.T) {
	for _, c := range []struct {
		m             int
		approx, exact float64
	}{{100, 0.317, 0.320}, {220, 0.500, 0.501}, {10000, 1 - 0.080, 1 - 0.080}} {
		near(t, "approximation", 2*(1-phi(10/math.Sqrt(float64(c.m)))), c.approx, 6e-4)
		near(t, "exact", upTail(c.m, 10)+upTail(c.m, 12), c.exact, 6e-4)
	}
	near(t, "median", 2*(1-phi(0.6745)), 0.5, 1e-4)
}
