package weights

import (
	"math"
	"math/rand"
	"testing"
)

func want(t *testing.T, name string, x, w, tol float64) {
	t.Helper()
	if math.Abs(x-w) > tol {
		t.Errorf("%s = %v, want %v", name, x, w)
	}
}

// power returns the means of |x|^a over n equal cells of [lo, hi].
func power(a, lo, hi float64, n int) []float64 {
	prim := func(x float64) float64 {
		return math.Copysign(math.Pow(math.Abs(x), a+1)/(a+1), x)
	}
	h := (hi - lo) / float64(n)
	out := make([]float64, n)
	for i := range out {
		x := lo + float64(i)*h
		out[i] = (prim(x+h) - prim(x)) / h
	}
	return out
}

func TestSquareRoot(t *testing.T) {
	const n = 1000
	w, v := power(0.5, 0, 1, n), power(-0.5, 0, 1, n)
	sumW, sumV := 0.0, 0.0
	for i := range w {
		sumW += w[i] / n
		sumV += v[i] / n
	}
	want(t, "mean of w", sumW, 2.0/3, 1e-6)
	want(t, "mean of 1/w", sumV, 2, 1e-6)
	want(t, "product", sumW*sumV, 4.0/3, 1e-6)
	c, _, _ := Characteristic(w, v, 2)
	want(t, "characteristic on [0, 1]", c, 4.0/3, 1e-6)

	w, v = power(0.5, -1, 1, 2*n), power(-0.5, -1, 1, 2*n)
	c, from, to := Characteristic(w, v, 2)
	left, right := float64(from)/n-1, float64(to+1)/n-1
	s := math.Min(-left, right) / math.Max(-left, right)
	t.Logf("characteristic %.6f on [%.3f, %.3f], quotient %.4f", c, left, right, s)
	want(t, "characteristic on [-1, 1]", c, 1.5, 1e-5)
	// Each interval with this quotient of its parts gives the same product.
	// So rounding decides the ends, and the test asserts only the quotient.
	want(t, "best s", s, 7-4*math.Sqrt(3), 2e-3)
	want(t, "7-4*sqrt3", 7-4*math.Sqrt(3), 0.0718, 5e-5)
}

func TestSquareRootFormula(t *testing.T) {
	for s := 0.0; s <= 1; s += 0.01 {
		x := math.Sqrt(s) / (1 + s)
		f := 4.0 / 3 * (1 + x - 2*x*x)
		g := 4.0 / 3 * (1 + math.Pow(s, 1.5)) * (1 + math.Sqrt(s)) / ((1 + s) * (1 + s))
		want(t, "formula", f, g, 1e-12)
		if g > 1.5+1e-12 {
			t.Errorf("product %v at s = %v", g, s)
		}
	}
}

func TestJump(t *testing.T) {
	for _, x := range []float64{0.1, 0.5, 2, 9} {
		w := make([]float64, 400)
		for i := range w {
			w[i] = 1
			if i >= 200 {
				w[i] = x
			}
		}
		c, _, _ := Characteristic(w, Dual(w, 2), 2)
		want(t, "jump", c, (1+x)*(1+x)/(4*x), 1e-9)
	}
}

// The dual weight has the characteristic [w]^(p'-1).
func TestDuality(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for _, p := range []float64{1.5, 2, 3} {
		w := make([]float64, 100)
		for i := range w {
			w[i] = math.Exp(2 * r.NormFloat64())
		}
		v := Dual(w, p)
		q := p / (p - 1)
		c, _, _ := Characteristic(w, v, p)
		d, _, _ := Characteristic(v, w, q)
		want(t, "dual characteristic", d/math.Pow(c, q-1), 1, 1e-9)
		if c < 1 {
			t.Errorf("characteristic %v below 1", c)
		}
	}
}

// The weight max(1, log(1/|x|)) satisfies the condition A_1 with 2 + log 2.
func TestLogWeight(t *testing.T) {
	prim := func(x float64) float64 {
		y := math.Abs(x)
		v := 0.0
		if y > 0 {
			v = y * (1 + math.Log(1/y))
		}
		if y > 1/math.E {
			v = 2/math.E + y - 1/math.E
		}
		return math.Copysign(v, x)
	}
	val := func(x float64) float64 { return math.Max(1, -math.Log(math.Abs(x))) }
	best := 0.0
	for i := 1; i <= 300; i++ {
		b := math.Exp(-float64(i)/30 + 1.5)
		for k := -200; k < 200; k++ {
			a := b * float64(k) / 200
			best = math.Max(best, (prim(b)-prim(a))/(b-a)/val(b))
		}
	}
	t.Logf("largest quotient %.4f", best)
	if best > 2+math.Log(2) || best < 2 {
		t.Errorf("quotient %v", best)
	}
	if 2+math.Log(2) >= 2.7 {
		t.Error("2 + log 2")
	}
}

func TestMajorant(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for try := 0; try < 20; try++ {
		h := make([]float64, 256)
		for i := range h {
			if r.Intn(8) == 0 {
				h[i] = r.Float64()
			}
		}
		h[r.Intn(256)] += 1
		g := Majorant(h, Maximal, 4, 20)
		m := Maximal(g)
		top := 0.0
		for i := range g {
			if g[i] < h[i] {
				t.Fatalf("g < h at %d", i)
			}
			top = math.Max(top, m[i]/g[i])
		}
		if top > 8*(1+1e-12) {
			t.Errorf("Mg <= %v g", top)
		}
		if Norm(g) > 1.2*Norm(h) {
			t.Errorf("norm quotient %v", Norm(g)/Norm(h))
		}
		if try < 3 {
			t.Logf("largest Mg/g %.3f, norm quotient %.3f, norm of M at least %.3f",
				top, Norm(g)/Norm(h), Norm(Maximal(h))/Norm(h))
		}
	}
}

func TestNorms(t *testing.T) {
	table := map[float64][2]float64{0.5: {1.333, 3.142}, 0.8: {2.778, 7.463}, 0.9: {5.263, 14.65}, 0.95: {10.256, 28.91},
		-0.5: {1.333, 1.394}, -0.9: {5.263, 2.351}, -0.95: {10.256, 3.213}}
	for _, a := range []float64{0, 0.5, 0.8, 0.9, 0.95, -0.5, -0.8, -0.9, -0.95} {
		c := 1 / (1 - a*a)
		d := DyadicNorm(a, 1500, 60)
		low := 1 / (2 - math.Pow(2, (a+1)/2))
		t.Logf("a %.2f: characteristic %.3f, M_d %.4f, formula %.4f", a, c, d, low)
		if e, ok := table[a]; ok {
			want(t, "characteristic", c, e[0], 5e-4)
			want(t, "norm of M_d", d/e[1], 1, 4e-4)
		}
		if d > 4*c {
			t.Errorf("norm %v above the bound %v", d, 4*c)
		}
		if a > 0 {
			want(t, "formula", d/low, 1, 1e-2)
		}
		if a == 0.95 {
			want(t, "quotient at 0.95", d/c, 2.8, 0.05)
		}
	}
	const a = 1 - 1e-6
	limit := (1 - a*a) / (2 - math.Pow(2, (a+1)/2))
	want(t, "limit of the quotient", limit, 2/math.Ln2, 1e-4)
	want(t, "2/log 2", 2/math.Ln2, 2.89, 5e-3)
}

func TestHilbert(t *testing.T) {
	table := map[float64][3]float64{
		0: {0.984, 0.990, 0.993}, 0.5: {1.456, 1.533, 1.602}, -0.5: {1.456, 1.533, 1.602},
		0.8: {1.935, 2.103, 2.263}, 0.9: {2.144, 2.359, 2.569},
	}
	for a, row := range table {
		x := HilbertNorm(a, 100, 40)
		y := HilbertNorm(a, 200, 40)
		z := HilbertNorm(a, 400, 40)
		t.Logf("a %.2f: H at least %.4f, %.4f, %.4f; limit %.4f", a, x, y, z, 1/math.Tan(math.Pi*(1-math.Abs(a))/4))
		want(t, "100 cells", x, row[0], 0.00051)
		want(t, "200 cells", y, row[1], 0.00051)
		want(t, "400 cells", z, row[2], 0.00051)
	}
	factor := math.Tan(math.Pi * 0.95 / 2)
	want(t, "factor for a = 0.9", factor, 12.7, 0.05)
	want(t, "factor times 1 - a^2", factor*(1-0.81), 2.4, 0.05)
}
