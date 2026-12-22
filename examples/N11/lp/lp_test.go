package lp

import (
	"math"
	"math/rand"
	"testing"
)

func random(n int, seed int64) [][]float64 {
	r := rand.New(rand.NewSource(seed))
	f := Grid(n, func(x, y float64) float64 { return 0 })
	mean := 0.0
	for i := range f {
		for j := range f[i] {
			f[i][j] = r.NormFloat64()
			mean += f[i][j] / float64(n*n)
		}
	}
	for i := range f {
		for j := range f[i] {
			f[i][j] -= mean
		}
	}
	return f
}

func TestCubes(t *testing.T) {
	n := 256
	f := Grid(n, func(x, y float64) float64 {
		a := math.Hypot(x-0.3, y-0.62) + 0.002
		b := math.Hypot(x-0.71, y-0.33) + 0.002
		return 0.15/a - 0.06/(b*math.Sqrt(b))
	})
	for _, h := range []float64{2, 3, 5, 8} {
		if m := mean(f, 0, 0, n); m > h {
			t.Fatalf("mean %v above %v", m, h)
		}
		q := Cubes(f, h)
		cells, in := 0, make(map[[2]int]bool)
		for _, c := range q {
			if c.Mean <= h || c.Mean > 4*h {
				t.Errorf("height %v: mean %v", h, c.Mean)
			}
			cells += c.Side * c.Side
			for i := c.I; i < c.I+c.Side; i++ {
				for j := c.J; j < c.J+c.Side; j++ {
					if in[[2]int{i, j}] {
						t.Fatal("two squares meet")
					}
					in[[2]int{i, j}] = true
				}
			}
		}
		vol := float64(cells) / float64(n*n)
		if vol > Norm(f, 1)/h {
			t.Errorf("volume %v above %v", vol, Norm(f, 1)/h)
		}
		g := Good(f, q)
		if Norm(g, math.Inf(1)) > 4*h {
			t.Errorf("good part %v", Norm(g, math.Inf(1)))
		}
		for i := range f {
			for j := range f[i] {
				if !in[[2]int{i, j}] && math.Abs(f[i][j]) > h {
					t.Fatal("large value outside")
				}
			}
		}
		t.Logf("height %v: %d squares, volume %.4f", h, len(q), vol)
	}
}

func TestSymbolL2(t *testing.T) {
	for seed := int64(1); seed < 4; seed++ {
		f := random(64, seed)
		// Remove the frequency n/2, where the mixed symbol has no sign.
		z := Transform2(toComplex(f), -1)
		for i := range z {
			for j := range z[i] {
				if 2*i == 64 || 2*j == 64 {
					z[i][j] = 0
				}
				z[i][j] /= 64 * 64
			}
		}
		f = toReal(Transform2(z, 1))
		a, b, c := Second(f, 0, 0), Second(f, 0, 1), Second(f, 1, 1)
		sum := math.Pow(Norm(a, 2), 2) + 2*math.Pow(Norm(b, 2), 2) + math.Pow(Norm(c, 2), 2)
		if d := math.Abs(sum - math.Pow(Norm(f, 2), 2)); d > 1e-10 {
			t.Errorf("seed %d: difference %v", seed, d)
		}
	}
}

func wave(x, y float64) (f, mixed float64) {
	p := 2 * math.Pi
	s, c := math.Sin(p*x), math.Cos(p*x)
	S, C := math.Sin(p*(x+y)), math.Cos(p*(x+y))
	e := math.Exp(s + C)
	ux, uy := p*(c-S), -p*S
	uxx, uyy, uxy := p*p*(-s-C), -p*p*C, -p*p*C
	return -e * (ux*ux + uy*uy + uxx + uyy), e * (ux*uy + uxy)
}

func TestAccuracy(t *testing.T) {
	last := 0.0
	for _, n := range []int{8, 16, 32} {
		f := Grid(n, func(x, y float64) float64 { v, _ := wave(x, y); return v })
		w := Second(f, 0, 1)
		last = 0
		for i := range w {
			for j := range w[i] {
				_, m := wave(float64(i)/float64(n), float64(j)/float64(n))
				last = math.Max(last, math.Abs(w[i][j]-m))
			}
		}
		t.Logf("n = %d: error %.2e", n, last)
	}
	if last > 1e-8 {
		t.Errorf("error %v", last)
	}
}

// Bounded right side: Laplace u = f with f = 4xy/r^2 near 0.
func bounded(x, y float64) float64 {
	a, b := math.Sin(math.Pi*x), math.Sin(math.Pi*y)
	if a*a+b*b < 1e-20 {
		return 0
	}
	return math.Sin(2*math.Pi*x) * math.Sin(2*math.Pi*y) / (a*a + b*b)
}

func TestBounded(t *testing.T) {
	old := 0.0
	for _, n := range []int{64, 128, 256} {
		f := Grid(n, bounded)
		w := Second(f, 0, 1)
		top := Norm(w, math.Inf(1))
		t.Logf("n = %4d: max f %.4f, max d12 %.4f, step %.4f, L2 %.4f, L4 ratio %.4f, L16 ratio %.4f", n,
			Norm(f, math.Inf(1)), top, top-old, Norm(w, 2)/Norm(f, 2), Norm(w, 4)/Norm(f, 4), Norm(w, 16)/Norm(f, 16))
		if n > 64 && math.Abs(top-old-math.Ln2) > 0.01 {
			t.Errorf("n = %d: step %v", n, top-old)
		}
		old = top
	}
}

func TestPowerRatio(t *testing.T) {
	for _, p := range []float64{2, 3, 4, 8, 16, 32, 64} {
		r := PowerRatio(p)
		t.Logf("p = %v: %.4f, norm %.4f", p, r, (p-1)/2)
		if r > (p-1)/2 {
			t.Errorf("p = %v: %v above the norm", p, r)
		}
	}
}
