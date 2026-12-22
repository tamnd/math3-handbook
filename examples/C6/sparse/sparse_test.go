package sparse

import (
	"math"
	"math/big"
	"math/cmplx"
	"os"
	"testing"
)

// want checks that x agrees with w to d decimal places, as printed in the text.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	if math.Abs(x-w) > 0.5000001*math.Pow(10, -float64(d)) {
		t.Errorf("%s = %.*f, want %.*f", name, d+2, x, d, w)
	}
}

func near(x, y []complex128) bool {
	for i := range x {
		if cmplx.Abs(x[i]-y[i]) > 1e-6 {
			return false
		}
	}
	return len(x) == len(y)
}

func list(t *testing.T, name string, x, w []float64) {
	t.Helper()
	if !near(Complex(x), Complex(w)) {
		t.Errorf("%s = %.6f, want %.6f", name, x, w)
	}
}

// signal returns the test signal of the chapter at n points.
func signal(n int) []float64 {
	f := make([]float64, n)
	for i := range f {
		switch t := (float64(i) + 0.5) / float64(n); {
		case t < 0.4:
			f[i] = 6 * t
		case t < 0.7:
			f[i] = -2
		default:
			f[i] = 3
		}
	}
	return f
}

// ex:sprs-harmonic and exr:sprs-two-entries.
func TestStechkin(t *testing.T) {
	x, one := make([]float64, 1000), 0.0
	for i := range x {
		x[i] = 1 / float64(i+1)
		one += x[i]
	}
	want(t, "1-norm", one, 5, 7.48547)
	want(t, "error 10", Tail(x, 10), 5, 0.30687)
	want(t, "bound 10", one/2/math.Sqrt(10), 5, 1.18356)
	want(t, "error 100", Tail(x, 100), 5, 0.09461)
	want(t, "bound 100", one/20, 5, 0.37427)
	y := []float64{5, -1, 0, 3, 2}
	want(t, "error 2", Tail(y, 2), 9, math.Sqrt(5))
	want(t, "bound 2", 11/(2*math.Sqrt2), 3, 3.889)
}

// The opening of the chapter: 20 of 256 coefficients in three bases.
func TestThreeBases(t *testing.T) {
	const n = 256
	f, h := signal(n), Haar(signal(n))
	norm := Norm(Complex(f))
	want(t, "Haar norm", Norm(Complex(h)), 9, norm)
	list(t, "inverse", InverseHaar(h), f)
	four := make([]float64, n)
	for k := range four {
		var c complex128
		for j := range f {
			c += cmplx.Conj(Sinusoid(n, k, j)) * complex(f[j], 0)
		}
		four[k] = cmplx.Abs(c)
	}
	want(t, "samples", Tail(f, 20)/norm, 4, 0.9216)
	want(t, "Fourier", Tail(four, 20)/norm, 4, 0.1959)
	want(t, "Haar", Tail(h, 20)/norm, 4, 0.0287)
}

// ex:sprs-step: the coefficients are integrals over [0, 1/3).
func TestStep(t *testing.T) {
	e := 1.0/3 - 1.0/9
	for j := range 15 { // level j; the interval of 1/3 starts at a
		w := math.Pow(2, -float64(j))
		a := math.Floor(1/(3*w)) * w
		s := 1.0/3 - a
		c := (min(s, w/2) - max(0, s-w/2)) / math.Sqrt(w)
		want(t, "square", c*c, 12, w/9)
		e -= c * c
		switch k := j + 2; k {
		case 4:
			want(t, "Haar 4", e, 6, 0.027778)
		case 8:
			want(t, "Haar 8", e, 7, 0.0017361)
		case 16:
			want(t, "Haar 16", e, 7, 0.0000068)
		}
	}
	e = 1.0/3 - 1.0/9
	for n := 1; n <= 16; n++ {
		e -= 2 * math.Pow(math.Sin(math.Pi*float64(n)/3)/(math.Pi*float64(n)), 2)
		switch n {
		case 4:
			want(t, "Fourier 9", e, 5, 0.02275)
		case 8:
			want(t, "Fourier 17", e, 5, 0.01119)
		case 16:
			want(t, "Fourier 33", e, 5, 0.00615)
		}
	}
	want(t, "prediction", 1/(16*math.Pi*math.Pi), 5, 0.00633)
	e = 1.0/3 - 1.0/9 // the best 17 terms: the pairs with n not divisible by 3
	for _, n := range []float64{1, 2, 4, 5, 7, 8, 10, 11} {
		e -= 2 * math.Pow(math.Sin(math.Pi*n/3)/(math.Pi*n), 2)
	}
	want(t, "best 17", e, 5, 0.00841)
	// The ramp t in 2^n steps: the error is 1/(sqrt 12 k).
	x := make([]float64, 1<<12)
	for i := range x {
		x[i] = (float64(i) + 0.5) / float64(len(x)) / math.Sqrt(float64(len(x)))
	}
	want(t, "ramp", Tail(Haar(x), 16)*16*math.Sqrt(12), 4, 1)
}

// prop:sprs-largest-noise and the example after thm:sprs-oracle.
func TestRisk(t *testing.T) {
	const n = 1024
	l := math.Sqrt(2 * math.Log(n))
	want(t, "level", l, 4, 3.7233)
	want(t, "largest noise", 1/math.Sqrt(math.Pi*math.Log(n)), 4, 0.2143)
	want(t, "independent", 1-math.Pow(1-2*Phi(-l), n), 4, 0.1824)
	want(t, "risk at 0", Risk(0, l), 6, 0.000021)
	want(t, "risk at 8", Risk(8, l), 4, 14.8629)
	want(t, "limit", Risk(30, l), 6, 1+l*l)
	total := 1004*Risk(0, l) + 20*Risk(8, l)
	want(t, "total", total, 1, 297.3)
	want(t, "bound", (l*l+1)*21, 1, 312.1)
	for m := 0.0; m < 12; m += 0.01 {
		if Risk(m, l) > (1+l*l)*(1.0/n+min(m*m, 1)) {
			t.Errorf("risk at %.2f above the bound", m)
		}
	}
	r, s := Rand(1), 0.0
	const trials = 10000
	for range trials {
		for i := range n {
			m := 0.0
			if i < 20 {
				m = 8
			}
			d := Soft(m+r.Normal(), l) - m
			s += d * d
		}
	}
	if s /= trials; math.Abs(s/total-1) > 0.01 {
		t.Errorf("mean risk %.2f, want %.2f", s, total)
	}
}

// ex:sprs-block and exr:sprs-soft.
func TestBlock(t *testing.T) {
	c := Haar([]float64{3, 5, 4, 8, 13, 11, 7, 5})
	w := math.Sqrt2
	list(t, "coefficients", c, []float64{28 / w, -8 / w, -2, 6, -w, -2 * w, w, w})
	for i := 1; i < 8; i++ {
		c[i] = Soft(c[i], 2)
	}
	for i, v := range []float64{19.80, -3.66, 0, 4, 0, -0.83, 0, 0} {
		want(t, "threshold", c[i], 2, v)
	}
	f := InverseHaar(c)
	for i, v := range []float64{5.71, 5.71, 5.12, 6.29, 10.29, 10.29, 6.29, 6.29} {
		want(t, "result", f[i], 2, v)
	}
	for i, v := range []float64{3, -0.5, -2, 1.2} {
		want(t, "soft", Soft(v, 1), 9, []float64{2, 0, -1, 0.2}[i])
	}
}

// The record of fig:sprs-threshold.
func TestDenoise(t *testing.T) {
	const n = 1024
	f, y, r := signal(n), make([]float64, n), Rand(3)
	for i := range y {
		y[i] = f[i] + 0.5*r.Normal()
	}
	g, sigma, level := Denoise(y)
	before, after, kept, large, oracle := 0.0, 0.0, 0, 0, 0.25
	for i := range y {
		before += (y[i] - f[i]) * (y[i] - f[i])
		after += (g[i] - f[i]) * (g[i] - f[i])
	}
	h := Haar(g)
	for i, v := range Haar(f) {
		oracle += min(v*v, 0.25)
		if i > 0 && math.Abs(h[i]) > 1e-9 {
			kept++
		}
	}
	for _, v := range Haar(y)[1:] {
		if math.Abs(v) > 8 {
			large++
		}
	}
	want(t, "sigma", sigma, 4, 0.4966)
	want(t, "level", level, 4, 1.8488)
	want(t, "before", before, 1, 253.7)
	want(t, "after", after, 1, 73.5)
	want(t, "oracle bound", oracle*(2*math.Log(n)+1), 1, 128.4)
	if kept != 21 || large != 7 {
		t.Errorf("kept %d, above 8: %d", kept, large)
	}
}

// Sections 9.4 to 9.6.
func TestDictionaries(t *testing.T) {
	want(t, "spikes and sinusoids", Coherence(Spikes(64, Sinusoid)), 9, 0.125)
	mu := Coherence(Spikes(64, Cosine))
	want(t, "spikes and cosines", mu, 5, 0.17672)
	want(t, "formula", mu, 9, math.Sqrt(2.0/64)*math.Cos(math.Pi/128))
	want(t, "uniqueness", (1+1/mu)/2, 2, 3.33)
	want(t, "two bases", 1/mu, 2, 5.66)
	want(t, "spikes and cosines, 16", Coherence(Spikes(16, Cosine)), 5, 0.35185)
	want(t, "Welch", math.Sqrt(1.0/127), 4, 0.0887)
	want(t, "Welch, 10 by 100", math.Sqrt(90.0/990), 3, 0.302)
	s := math.Sqrt(3) / 2
	want(t, "three vectors", Coherence([][]complex128{{1, 0}, {-0.5, complex(s, 0)}, {-0.5, complex(-s, 0)}}), 9, 0.5)

	comb, p, q := make([]complex128, 64), 0, 0
	for i := 0; i < 64; i += 8 {
		comb[i] = complex(1/math.Sqrt(8), 0)
	}
	for j, a := range Spikes(64, Sinusoid) {
		if cmplx.Abs(Dot(a, comb)) > 1e-9 {
			if j < 64 {
				p++
			} else {
				q++
			}
		}
	}
	if p != 8 || q != 8 {
		t.Errorf("comb: %d and %d", p, q)
	}
	b := new(big.Int).Binomial(128, 10)
	if b.String() != "226846154180800" {
		t.Errorf("binomial %s", b)
	}
	years, _ := new(big.Float).SetInt(b).Float64()
	want(t, "years", years/1e6/3600/24/365.25, 2, 7.19)
}

func col(d float64, v ...float64) []complex128 {
	c := Complex(v)
	for i := range c {
		c[i] /= complex(d, 0)
	}
	return c
}

// The small examples of Sections 9.7 and 9.8 and of the exercises.
func TestByHand(t *testing.T) {
	e1, e2, e3 := col(1, 1, 0, 0), col(1, 0, 1, 0), col(1, 0, 0, 1)
	for _, c := range []struct {
		name     string
		a        [][]complex128
		y        []float64
		one, end []float64 // after one step and at the end
	}{
		{"ex:sprs-pursuit-hand", [][]complex128{e1, e2, e3, col(3, 1, 2, 2)}, []float64{3, 2, 2},
			[]float64{0, 0, 0, 11.0 / 3}, []float64{2, 0, 0, 3}},
		{"exr:sprs-two-steps", [][]complex128{e1, e2, e3, col(3, 2, 1, 2)}, []float64{2, 1, 4},
			[]float64{0, 0, 0, 13.0 / 3}, []float64{0, 0, 2, 3}},
		{"exr:sprs-greedy-fails", [][]complex128{e1, e2, col(3, 2, 2, 1), col(3, 1, -2, -2)}, []float64{1, 1, 0},
			[]float64{0, 0, 4.0 / 3, 0}, []float64{0, 0.6, 1.2, 0.6}},
	} {
		y := Complex(c.y)
		list(t, c.name, Real(Pursuit(c.a, y, 1, 1e-9)), c.one)
		list(t, c.name, Real(Pursuit(c.a, y, 3, 1e-9)), c.end)
		if c.name == "exr:sprs-greedy-fails" {
			list(t, "basis pursuit", BasisPursuit(Columns(c.a), c.y), []float64{1, 1, 0, 0})
			nu := Complex([]float64{1, 1, -1.5})
			want(t, "third product", real(Dot(c.a[2], nu)), 9, 5.0/6)
			want(t, "fourth product", real(Dot(c.a[3], nu)), 9, 2.0/3)
		}
	}
	a := [][]float64{{1, 0}, {0, 1}, {0.6, 0.8}}
	list(t, "ex:sprs-certificate 1", BasisPursuit(a, []float64{1.6, 0.8}), []float64{1, 0, 1})
	list(t, "ex:sprs-certificate 2", BasisPursuit(a, []float64{-0.4, 0.8}), []float64{-0.4, 0.8, 0})
}

// The greedy method on 1000 random vectors within the bound of thm:sprs-pursuit.
func TestPursuit(t *testing.T) {
	// Columns that do not span the space: the method stops at the projection.
	a := [][]complex128{col(1, 1, 0, 0), col(1, 0, 1, 0)}
	if x := Pursuit(a, col(1, 1, 2, 3), 2, 1e-9); !near(x, col(1, 1, 2)) {
		t.Error("outside the span:", x)
	}
	if x := Pursuit(a, col(1, 0, 0, 3), 2, 1e-9); !near(x, col(1, 0, 0)) {
		t.Error("orthogonal to all columns:", x)
	}
	a, r := Spikes(64, Sinusoid), Rand(9)
	for range 1000 {
		k := 1 + r.Int(4)
		x := Complex(r.Sparse(128, k))
		if !near(Pursuit(a, Apply(a, x), k, 1e-9), x) {
			t.Fatalf("a vector with %d entries was not found", k)
		}
	}
}

// decaying returns a vector with k entries of the sizes 1, 0.8, 0.64, ...
func decaying(r *Rand, n, k int) []float64 {
	x := make([]float64, n)
	for v := 1.0; k > 0; {
		if j := r.Int(n); x[j] == 0 {
			x[j] = v
			if r.Float() < 0.5 {
				x[j] = -v
			}
			v *= 0.8
			k--
		}
	}
	return x
}

// The experiment of fig:sprs-recovery and exr:sprs-compute. The test solves
// the problems for a few k only; SPARSE_ALL=1 prints the whole table.
func TestRecovery(t *testing.T) {
	const trials = 50
	a := Spikes(64, Cosine)
	columns := Columns(a)
	shares := []map[int][2]int{
		{1: {50, 50}, 2: {50, 50}, 3: {50, 50}, 9: {50, 50}, 20: {23, 50}, 25: {0, 26}},
		{3: {50, 50}, 20: {50, 46}, 25: {50, 31}},
	}
	for kind, draw := range []func(k int, r *Rand) []float64{
		func(k int, r *Rand) []float64 { return r.Sparse(128, k) },
		func(k int, r *Rand) []float64 { return decaying(r, 128, k) },
	} {
		r := Rand(1)
		for k := 1; k <= 30; k++ {
			w, listed := shares[kind][k]
			all := os.Getenv("SPARSE_ALL") != ""
			got := [2]int{}
			for range trials {
				x := draw(k, &r)
				if !listed && !all {
					continue
				}
				y := Apply(a, Complex(x))
				if near(Pursuit(a, y, k, 1e-9), Complex(x)) {
					got[0]++
				}
				if near(Complex(BasisPursuit(columns, Real(y))), Complex(x)) {
					got[1]++
				}
			}
			if all {
				t.Logf("kind %d, k = %2d: greedy %2d, basis pursuit %2d", kind, k, got[0], got[1])
			}
			if listed && got != w {
				t.Errorf("kind %d, k = %d: %v, want %v", kind, k, got, w)
			}
		}
	}
}

// ex:sprs-bars, from the data 1 to 8 and from the data 17 to 24.
func TestLearn(t *testing.T) {
	bars := Bars(4)
	want(t, "coherence of the bars", Coherence(bars), 9, 0.25)
	r, y, size := Rand(3), make([][]complex128, 200), 0.0
	for i := range y {
		y[i] = Apply(bars, Complex(r.Sparse(8, 2)))
		size += real(Dot(y[i], y[i]))
	}
	size = math.Sqrt(size)
	for _, c := range []struct{ start, found int }{{0, 8}, {16, 6}} {
		d := make([][]complex128, 8)
		for j := range d {
			d[j] = append([]complex128(nil), y[c.start+j]...)
			n := complex(Norm(d[j]), 0)
			for i := range d[j] {
				d[j][i] /= n
			}
		}
		x, errs := Learn(d, y, 2, 40)
		for i := 1; i < len(errs); i++ {
			if errs[i] > errs[i-1]+1e-9 {
				t.Errorf("start %d: the error grows in round %d", c.start, i+1)
			}
		}
		for j := range d {
			want(t, "norm of a column", Norm(d[j]), 9, 1)
		}
		for i := range x {
			nonzero := 0
			for _, v := range x[i] {
				if v != 0 {
					nonzero++
				}
			}
			if nonzero > 2 {
				t.Errorf("code %d has %d entries", i, nonzero)
			}
		}
		found := 0
		for _, b := range bars {
			for _, v := range d {
				if cmplx.Abs(Dot(b, v)) > 0.99 {
					found++
				}
			}
		}
		if found != c.found {
			t.Errorf("start %d: %d bars, want %d", c.start, found, c.found)
		}
		t.Logf("start %d: relative errors %.4f ... %.4f", c.start, errs[0]/size, errs[39]/size)
		if c.start == 0 {
			want(t, "round 1", errs[0]/size, 3, 0.512)
			want(t, "round 4", errs[3]/size, 3, 0.044)
			if errs[8]/size > 0.001 || errs[39]/size > 1e-6 {
				t.Errorf("round 9: %.5f, round 40: %.2g", errs[8]/size, errs[39]/size)
			}
		} else {
			want(t, "round 40", errs[39]/size, 3, 0.271)
		}
	}
}
