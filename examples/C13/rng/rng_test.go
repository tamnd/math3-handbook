package rng

import (
	"math"
	"math/big"
	"sort"
	"testing"
)

// Every test uses a fixed seed. The chi-squared tests compare with the
// bound at z = 5.5, so that a correct sampler fails with a probability
// far below 10^-6 for a seed chosen at random.

const nSamples = 200000

func cutsFor(F func(float64) float64, k int, lo, hi float64) []float64 {
	cuts := make([]float64, k-1)
	for j := 1; j < k; j++ {
		cuts[j-1], _ = QuantileBisect(F, float64(j)/float64(k), lo, hi, 1e-12)
	}
	return cuts
}

func chiContinuous(t *testing.T, name string, sample func() float64, F func(float64) float64, lo, hi float64) {
	t.Helper()
	const k = 50
	cuts := cutsFor(F, k, lo, hi)
	x := make([]float64, nSamples)
	for i := range x {
		x[i] = sample()
	}
	sort.Float64s(x)
	obs := make([]int, k)
	j := 0
	for _, v := range x {
		for j < len(cuts) && v > cuts[j] {
			j++
		}
		obs[j]++
	}
	exp := make([]float64, k)
	for i := range exp {
		exp[i] = float64(nSamples) / k
	}
	q, b := ChiSquared(obs, exp), ChiSquaredBound(k-1, 5.5)
	if q > b {
		t.Errorf("%s: chi-squared %.1f above the bound %.1f", name, q, b)
	}
}

func chiDiscrete(t *testing.T, name string, obs []int, p []float64) {
	t.Helper()
	n := 0
	for _, o := range obs {
		n += o
	}
	exp := make([]float64, len(p))
	for i := range p {
		exp[i] = float64(n) * p[i]
	}
	q, b := ChiSquared(obs, exp), ChiSquaredBound(len(p)-1, 5.5)
	if q > b {
		t.Errorf("%s: chi-squared %.1f above the bound %.1f", name, q, b)
	}
}

// splitmixBig computes the SplitMix64 outputs with math/big, as a check of
// the wrapping arithmetic of uint64.
func splitmixBig(seed uint64, n int) []uint64 {
	mod := new(big.Int).Lsh(big.NewInt(1), 64)
	mask := new(big.Int).Sub(mod, big.NewInt(1))
	g := new(big.Int).SetUint64(0x9e3779b97f4a7c15)
	m1 := new(big.Int).SetUint64(0xbf58476d1ce4e5b9)
	m2 := new(big.Int).SetUint64(0x94d049bb133111eb)
	x := new(big.Int).SetUint64(seed)
	out := make([]uint64, n)
	xorShift := func(z *big.Int, k uint) *big.Int {
		return new(big.Int).Xor(z, new(big.Int).Rsh(z, k))
	}
	for i := range out {
		x.Add(x, g).And(x, mask)
		z := xorShift(x, 30)
		z.Mul(z, m1).And(z, mask)
		z = xorShift(z, 27)
		z.Mul(z, m2).And(z, mask)
		z = xorShift(z, 31)
		out[i] = z.Uint64()
	}
	return out
}

func TestSplitMix64(t *testing.T) {
	want := splitmixBig(12345, 1000)
	g := NewSplitMix64(12345)
	for i, w := range want {
		if got := g.Uint64(); got != w {
			t.Fatalf("output %d: got %#x, want %#x", i, got, w)
		}
	}
	if got := NewSplitMix64(0).Uint64(); got != 0xe220a8397b1dcdaf {
		t.Errorf("seed 0: first output %#x", got)
	}
}

func TestUniformGrid(t *testing.T) {
	g := NewSplitMix64(1)
	for i := 0; i < 100000; i++ {
		u := Uniform(g)
		if u < 0 || u >= 1 || u*(1<<53) != math.Floor(u*(1<<53)) {
			t.Fatalf("value %v is not on the grid k 2^-53", u)
		}
		if v := UniformPos(g); v <= 0 || v > 1 {
			t.Fatalf("UniformPos gave %v", v)
		}
	}
}

func TestBelow(t *testing.T) {
	g := NewSplitMix64(2)
	obs := make([]int, 7)
	for i := 0; i < nSamples; i++ {
		obs[Below(g, 7)]++
	}
	p := make([]float64, 7)
	for i := range p {
		p[i] = 1.0 / 7
	}
	chiDiscrete(t, "Below(7)", obs, p)
}

func TestRANDU(t *testing.T) {
	g := NewRANDU(1)
	x0, x1 := g.Next(), g.Next()
	seen := map[int64]bool{}
	for i := 0; i < 1000000; i++ {
		x2 := g.Next()
		if r := (9*x0 + x2 - 6*x1 + 6*(1<<31)) % (1 << 31); r != 0 {
			t.Fatalf("step %d: 9x0 - 6x1 + x2 = %d mod 2^31", i, r)
		}
		v := (9*int64(x0) - 6*int64(x1) + int64(x2)) / (1 << 31)
		seen[v] = true
		x0, x1 = x1, x2
	}
	for v := range seen {
		if v < -5 || v > 9 {
			t.Errorf("plane %d is outside -5..9", v)
		}
	}
	if len(seen) != 15 {
		t.Errorf("triples lie on %d planes, want 15", len(seen))
	}
	if n := PlaneCount([]int64{9, -6, 1}); n != 15 {
		t.Errorf("PlaneCount(9, -6, 1) = %d", n)
	}
	c, n := MinPlanes(65539, 1<<31, 3)
	if n > 15 {
		t.Errorf("MinPlanes for RANDU: %v with %d planes", c, n)
	}
}

func TestMinPlanesBound(t *testing.T) {
	for _, a := range []int64{16807, 48271, 69621} {
		m := int64(1<<31 - 1)
		for d := 2; d <= 3; d++ {
			_, n := MinPlanes(a, m, d)
			if float64(n) > math.Pow(fact(d)*float64(m), 1/float64(d)) {
				t.Errorf("a = %d, d = %d: %d planes, above the bound", a, d, n)
			}
		}
	}
}

func TestZigguratTable(t *testing.T) {
	// Values published by Marsaglia and Tsang (2000): the right end r and
	// the common area v of the layers for N = 128 and N = 256.
	for _, c := range []struct {
		n    int
		r, v float64
	}{
		{128, 3.442619855899, 9.91256303526217e-3},
		{256, 3.6541528853610088, 4.92867323399e-3},
	} {
		z := NewZiggurat(c.n)
		if math.Abs(z.R-c.r) > 1e-11 || math.Abs(z.V-c.v)/c.v > 1e-10 {
			t.Errorf("N = %d: r = %.15g, v = %.15g", c.n, z.R, z.V)
		}
		for i := 1; i < c.n; i++ {
			area := z.X[i] * (z.F[i-1] - z.F[i])
			if math.Abs(area-z.V) > 1e-9*z.V {
				t.Errorf("N = %d: layer %d has area %g, not v = %g", c.n, i, area, z.V)
			}
		}
	}
}

func TestInversion(t *testing.T) {
	g := NewSplitMix64(3)
	chiContinuous(t, "Exponential", func() float64 { return Exponential(g) },
		func(x float64) float64 { return 1 - math.Exp(-x) }, 0, 50)
	chiContinuous(t, "Cauchy", func() float64 { return Cauchy(g) },
		func(x float64) float64 { return 0.5 + math.Atan(x)/math.Pi }, -1e7, 1e7)
	chiContinuous(t, "Weibull(2)", func() float64 { return Weibull(g, 2) },
		func(x float64) float64 { return 1 - math.Exp(-x*x) }, 0, 10)
	const p = 0.3
	obs := make([]int, 11)
	probs := make([]float64, 11)
	for k := 1; k <= 10; k++ {
		probs[k-1] = p * math.Pow(1-p, float64(k-1))
	}
	probs[10] = math.Pow(1-p, 10)
	for i := 0; i < nSamples; i++ {
		k := Geometric(g, p)
		if k < 1 {
			t.Fatalf("Geometric gave %d", k)
		}
		if k > 11 {
			k = 11
		}
		obs[k-1]++
	}
	chiDiscrete(t, "Geometric(0.3)", obs, probs)
}

func TestPoissonSearch(t *testing.T) {
	g := NewSplitMix64(4)
	const mu = 10.0
	pmf := PoissonPMF(mu, 60)
	guide := NewGuide(pmf, 60)
	seq := make([]int, 26)
	gd := make([]int, 26)
	for i := 0; i < nSamples; i++ {
		u := Uniform(g)
		k1, c1 := SequentialSearch(u, func(k int) float64 {
			if k == len(pmf)-1 {
				return 1 // the last cell takes the rest, as in the guide
			}
			return pmf[k]
		})
		k2, _ := guide.Sample(u)
		if k1 != k2 || c1 != k1+1 {
			t.Fatalf("u = %v: sequential %d (%d comparisons), guide %d", u, k1, c1, k2)
		}
		k3, _ := PoissonSequential(g, mu)
		seq[min(k3, 25)]++
		gd[min(k1, 25)]++
	}
	probs := make([]float64, 26)
	rest := 1.0
	for k := 0; k < 25; k++ {
		probs[k] = pmf[k]
		rest -= pmf[k]
	}
	probs[25] = rest
	chiDiscrete(t, "PoissonSequential(10)", seq, probs)
	chiDiscrete(t, "Guide(10)", gd, probs)
}

func normalCDF(x float64) float64 { return Normal01(x) }

func TestNormalSamplers(t *testing.T) {
	g := NewSplitMix64(5)
	half := func(x float64) float64 { return math.Erf(x / math.Sqrt2) }
	chiContinuous(t, "HalfNormalSqueeze", func() float64 { x, _, _ := HalfNormalSqueeze(g); return x }, half, 0, 40)
	chiContinuous(t, "NormalRatio", func() float64 { x, _ := NormalRatio(g); return x }, normalCDF, -40, 40)
	chiContinuous(t, "BoxMuller", func() float64 { x, _ := BoxMuller(g); return x }, normalCDF, -40, 40)
	chiContinuous(t, "Zig128", func() float64 { return Zig128.Normal(g) }, normalCDF, -40, 40)
	z8 := NewZiggurat(8)
	chiContinuous(t, "Zig8", func() float64 { return z8.Normal(g) }, normalCDF, -40, 40)
	phi := func(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }
	chiContinuous(t, "LogConcave(normal)", func() float64 { x, _ := LogConcave(g, phi, 0, phi(0)); return x }, normalCDF, -40, 40)
	// The tail beyond r = 2: P(X - 2 <= x | X > 2).
	tail := func(x float64) float64 { return 1 - math.Erfc((2+x)/math.Sqrt2)/math.Erfc(math.Sqrt2) }
	chiContinuous(t, "NormalTail(2)", func() float64 { return NormalTail(g, 2) }, tail, 0, 40)
	// The upper end of the 128-layer table, which the base uses.
	r := Zig128.R
	tailR := func(x float64) float64 { return 1 - math.Erfc((r+x)/math.Sqrt2)/math.Erfc(r/math.Sqrt2) }
	chiContinuous(t, "NormalTail(r)", func() float64 { return NormalTail(g, r) }, tailR, 0, 40)
}

func TestGamma(t *testing.T) {
	g := NewSplitMix64(6)
	chiContinuous(t, "Gamma(1)", func() float64 { x, _ := Gamma(g, 1); return x },
		func(x float64) float64 { return 1 - math.Exp(-x) }, 0, 60)
	chiContinuous(t, "Gamma(2)", func() float64 { x, _ := Gamma(g, 2); return x },
		func(x float64) float64 { return 1 - math.Exp(-x)*(1+x) }, 0, 60)
	chiContinuous(t, "Gamma(1/2)", func() float64 { x, _ := Gamma(g, 0.5); return x },
		func(x float64) float64 { return math.Erf(math.Sqrt(x)) }, 0, 60)
	// The efficiencies that Marsaglia and Tsang give in their abstract.
	for _, c := range []struct{ a, lo float64 }{{1, 0.951}, {2, 0.981}, {4, 0.992}, {8, 0.996}} {
		if e := GammaAcceptance(c.a, 1e-4); e < c.lo || e > 1 {
			t.Errorf("a = %g: acceptance %.5f", c.a, e)
		}
	}
}

func TestVectors(t *testing.T) {
	g := NewSplitMix64(7)
	S := [][]float64{{4, 2}, {2, 3}}
	L, err := Cholesky(S)
	if err != nil {
		t.Fatal(err)
	}
	if _, err := Cholesky([][]float64{{1, 2}, {2, 1}}); err == nil {
		t.Error("Cholesky accepted an indefinite matrix")
	}
	mu := []float64{1, -1}
	// X_1 ~ N(1, 4) and X_2 - X_1/2 ~ N(-3/2, 2) are independent normals.
	x1 := make([]float64, 0, nSamples)
	x2 := make([]float64, 0, nSamples)
	for i := 0; i < nSamples; i++ {
		x := GaussianVector(g, mu, L)
		x1 = append(x1, (x[0]-1)/2)
		x2 = append(x2, (x[1]-x[0]/2+1.5)/math.Sqrt2)
	}
	i1, i2 := 0, 0
	chiContinuous(t, "GaussianVector x1", func() float64 { i1++; return x1[i1-1] }, normalCDF, -40, 40)
	chiContinuous(t, "GaussianVector x2", func() float64 { i2++; return x2[i2-1] }, normalCDF, -40, 40)
	// The height of a uniform point on S^2 is uniform on [-1, 1].
	chiContinuous(t, "Sphere height", func() float64 { return Sphere(g, 3)[2] },
		func(x float64) float64 { return (x + 1) / 2 }, -1, 1)
	for i := 0; i < 1000; i++ {
		p := Sphere(g, 5)
		n := 0.0
		for _, c := range p {
			n += c * c
		}
		if math.Abs(n-1) > 1e-12 {
			t.Fatalf("point of length^2 %v", n)
		}
	}
}

func TestShuffle(t *testing.T) {
	g := NewSplitMix64(8)
	index := map[[4]int]int{}
	obs := make([]int, 24)
	for i := 0; i < nSamples; i++ {
		a := []int{0, 1, 2, 3}
		if c := Shuffle(g, a); c != 3 {
			t.Fatalf("%d calls", c)
		}
		key := [4]int{a[0], a[1], a[2], a[3]}
		j, ok := index[key]
		if !ok {
			j = len(index)
			index[key] = j
		}
		obs[j]++
	}
	if len(index) != 24 {
		t.Fatalf("%d orders seen", len(index))
	}
	p := make([]float64, 24)
	for i := range p {
		p[i] = 1.0 / 24
	}
	chiDiscrete(t, "Shuffle(4)", obs, p)
}

func TestReservoir(t *testing.T) {
	g := NewSplitMix64(9)
	index := map[[2]int]int{}
	obs := make([]int, 15)
	for i := 0; i < nSamples; i++ {
		r, _ := Reservoir(g, 6, 2)
		if r[0] > r[1] {
			r[0], r[1] = r[1], r[0]
		}
		key := [2]int{r[0], r[1]}
		j, ok := index[key]
		if !ok {
			j = len(index)
			index[key] = j
		}
		obs[j]++
	}
	if len(index) != 15 {
		t.Fatalf("%d subsets seen", len(index))
	}
	p := make([]float64, 15)
	for i := range p {
		p[i] = 1.0 / 15
	}
	chiDiscrete(t, "Reservoir(6, 2)", obs, p)
}

func TestPoissonProcess(t *testing.T) {
	g := NewSplitMix64(10)
	const rho, T = 2.0, 3.0
	// The number of points in [0, 1] is Poisson(2) for both constructions.
	pmf := PoissonPMF(rho, 12)
	probs := append([]float64(nil), pmf[:11]...)
	rest := 1.0
	for _, q := range probs {
		rest -= q
	}
	probs = append(probs, rest)
	for _, c := range []struct {
		name string
		f    func(Source, float64, float64) []float64
	}{{"gaps", PoissonGaps}, {"uniform", PoissonUniform}} {
		obs := make([]int, 12)
		for i := 0; i < nSamples; i++ {
			n := 0
			for _, p := range c.f(g, rho, T) {
				if p <= 1 {
					n++
				}
			}
			obs[min(n, 11)]++
		}
		chiDiscrete(t, "Poisson process "+c.name, obs, probs)
	}
}
