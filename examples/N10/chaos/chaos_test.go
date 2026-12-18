package chaos

import (
	"math"
	"testing"
)

// TestCat checks the exponents of the cat map, +-log((3 + sqrt 5)/2).
func TestCat(t *testing.T) {
	f, j := Cat()
	l := Lyapunov(f, j, []float64{0.1, 0.3}, 0, 100000)
	want := math.Log((3 + math.Sqrt(5)) / 2)
	if math.Abs(l[0]-want) > 1e-4 || math.Abs(l[1]+want) > 1e-4 {
		t.Errorf("cat exponents %v, want +-%v", l, want)
	}
}

// TestLogistic checks the exponent log 2 of the logistic map at mu = 4, and
// the exponent of the attracting fixed point at mu = 2.5, log |2 - mu|.
func TestLogistic(t *testing.T) {
	for _, c := range []struct{ mu, want, tol float64 }{{4, math.Ln2, 5e-3}, {2.5, math.Log(0.5), 1e-6}} {
		mu := c.mu
		f := func(x []float64) []float64 { return []float64{mu * x[0] * (1 - x[0])} }
		j := func(x []float64) [][]float64 { return [][]float64{{mu * (1 - 2*x[0])}} }
		l := Lyapunov(f, j, []float64{0.3}, 1000, 200000)
		if math.Abs(l[0]-c.want) > c.tol {
			t.Errorf("mu = %v: exponent %v, want %v", mu, l[0], c.want)
		}
	}
}

// TestHenon checks that the exponents of the Hénon map at a = 1.4, b = 0.3
// add up to log b, the logarithm of |det J|, and that the first is near 0.42.
func TestHenon(t *testing.T) {
	f, j := Henon(1.4, 0.3)
	l := Lyapunov(f, j, []float64{0, 0}, 1000, 200000)
	if math.Abs(l[0]+l[1]-math.Log(0.3)) > 1e-9 {
		t.Errorf("sum %v, want log 0.3 = %v", l[0]+l[1], math.Log(0.3))
	}
	if math.Abs(l[0]-0.42) > 0.01 {
		t.Errorf("first exponent %v", l[0])
	}
	if d := KaplanYorke(l); math.Abs(d-1.26) > 0.01 {
		t.Errorf("Kaplan-Yorke dimension %v", d)
	}
}

// TestLorenz checks the exponents of the Lorenz system: the sum is the
// divergence -41/3, the middle exponent is 0 and the first is near 0.9.
func TestLorenz(t *testing.T) {
	f, j := Lorenz(10, 28, 8.0/3)
	l := LyapunovFlow(f, j, []float64{1, 1, 1}, 0.005, 20, 4000, 10000)
	if s := l[0] + l[1] + l[2]; math.Abs(s+41.0/3) > 1e-4 {
		t.Errorf("sum %v, want %v", s, -41.0/3)
	}
	if math.Abs(l[1]) > 0.02 || math.Abs(l[0]-0.9) > 0.05 {
		t.Errorf("exponents %v", l)
	}
	if d := KaplanYorke(l); math.Abs(d-2.06) > 0.01 {
		t.Errorf("Kaplan-Yorke dimension %v", d)
	}
}

func TestKaplanYorke(t *testing.T) {
	for _, c := range []struct {
		l    []float64
		want float64
	}{{[]float64{0.5, -1}, 1.5}, {[]float64{-0.1, -1}, 0}, {[]float64{1, 0, -4}, 2.25}, {[]float64{1, 1}, 2}} {
		if d := KaplanYorke(c.l); math.Abs(d-c.want) > 1e-12 {
			t.Errorf("KaplanYorke(%v) = %v, want %v", c.l, d, c.want)
		}
	}
}

// TestLaps checks the lap counts of the logistic map: 2^n at mu = 4, 2n at
// mu = 3.2, the counts of the text at mu = 3.83, and the entropy estimates.
func TestLaps(t *testing.T) {
	logistic := func(mu float64) func(float64) float64 {
		return func(x float64) float64 { return mu * x * (1 - x) }
	}
	l, err := Laps(logistic(4), 0.5, 40)
	if err != nil {
		t.Fatal(err)
	}
	for n, v := range l {
		if v != int64(1)<<(n+1) {
			t.Errorf("mu = 4: %d laps of f^%d", v, n+1)
		}
	}
	l, _ = Laps(logistic(3.2), 0.5, 30)
	for n, v := range l {
		if v != int64(2*(n+1)) {
			t.Errorf("mu = 3.2: %d laps of f^%d", v, n+1)
		}
	}
	l, _ = Laps(logistic(3.83), 0.5, 60)
	for n, v := range []int64{2, 4, 8, 14, 24, 40, 66, 108} {
		if l[n] != v {
			t.Errorf("mu = 3.83: %d laps of f^%d, want %d", l[n], n+1, v)
		}
	}
	phi := (1 + math.Sqrt(5)) / 2
	if h := Entropy(l); math.Abs(h-math.Log(phi)) > 1e-9 {
		t.Errorf("mu = 3.83: entropy %v, want log phi = %v", h, math.Log(phi))
	}
	if _, err := Laps(logistic(4), 0.5, 63); err != ErrTooMany {
		t.Errorf("n = 63: error %v", err)
	}
}

// TestBox checks the box-counting dimension of a segment, of the Cantor set
// and of the Hénon attractor.
func TestBox(t *testing.T) {
	var seg, cantor [][2]float64
	for i := 0; i < 1<<14; i++ {
		seg = append(seg, [2]float64{(float64(i) + 0.5) / (1 << 14), 0.3})
		x, p := 0.0, 1.0
		for k := 0; k < 14; k++ { // the binary digits of i become ternary digits 0 and 2
			p /= 3
			if i>>k&1 == 1 {
				x += 2 * p
			}
		}
		cantor = append(cantor, [2]float64{x + 0.5*p, 0}) // the middle of a piece of level 14
	}
	if d := BoxDimension(seg, Dyadic(2, 10)); math.Abs(d-1) > 1e-9 {
		t.Errorf("segment: %v", d)
	}
	var triadic []float64
	for k := 1; k <= 8; k++ {
		triadic = append(triadic, math.Pow(3, -float64(k)))
	}
	if d := BoxDimension(cantor, triadic); math.Abs(d-math.Log(2)/math.Log(3)) > 1e-9 {
		t.Errorf("Cantor set, boxes 3^-k: %v", d)
	}
	if d := BoxDimension(cantor, Dyadic(2, 10)); math.Abs(d-math.Log(2)/math.Log(3)) > 0.05 {
		t.Errorf("Cantor set, boxes 2^-k: %v", d)
	}
	f, _ := Henon(1.4, 0.3)
	if d := BoxDimension(Orbit(f, []float64{0, 0}, 1000, 1000000), Dyadic(3, 10)); math.Abs(d-1.24) > 0.01 {
		t.Errorf("Hénon attractor: %v", d)
	}
}
