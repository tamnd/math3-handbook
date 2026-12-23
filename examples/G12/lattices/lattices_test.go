package lattices

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestReduceExamples(t *testing.T) {
	v, w := Reduce(Vec{7, 1}, Vec{5, 1})
	if Dot(v, v) != 2 || Dot(w, w) != 2 || Dot(v, w) != 0 || math.Abs(Det(v, w)) != 2 {
		t.Errorf("(7,1), (5,1) gives %v, %v", v, w)
	}
	v, w = Reduce(Vec{13, 5}, Vec{8, 3})
	if Dot(v, v) != 1 || Dot(w, w) != 1 || Dot(v, w) != 0 {
		t.Errorf("(13,5), (8,3) gives %v, %v", v, w)
	}
}

// 1000 random bases of lattices with integer points.
func TestReduceRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(12, 1))
	c := func() float64 { return float64(r.IntN(2001) - 1000) }
	for n := 0; n < 1000; {
		v, w := Vec{c(), c()}, Vec{c(), c()}
		d := math.Abs(Det(v, w))
		if d == 0 {
			continue
		}
		n++
		a, b := Reduce(v, w)
		if Dot(a, a) > Dot(b, b) || 2*math.Abs(Dot(a, b)) > Dot(a, a) || math.Abs(Det(a, b)) != d {
			t.Fatalf("%v, %v gives %v, %v", v, w, a, b)
		}
		// a is a shortest vector: try all small combinations of a and b.
		for i := -3.0; i <= 3; i++ {
			for j := -3.0; j <= 3; j++ {
				u := Vec{i*a[0] + j*b[0], i*a[1] + j*b[1]}
				if (i != 0 || j != 0) && Dot(u, u) < Dot(a, a) {
					t.Fatalf("%v is shorter than %v", u, a)
				}
			}
		}
	}
}

func TestRandomLattice(t *testing.T) {
	const n = 100000
	r := rand.New(rand.NewPCG(12, 2))
	R := math.Sqrt(5 / math.Pi)
	disk := func(p Vec) bool { return Dot(p, p) < R*R }
	// A half disk of area 5, which is not symmetric about 0.
	S := R * math.Sqrt2
	half := func(p Vec) bool { return p[1] > 0 && Dot(p, p) < S*S }
	var a, a2, b, b2 float64
	short := map[float64]int{0.5: 0, 1: 0, 1.02: 0, 1.05: 0}
	for range n {
		v, w := Random(r)
		if math.Abs(Det(v, w)-1) > 1e-9 || 2*math.Abs(Dot(v, w)) > Dot(v, v)+1e-9 {
			t.Fatalf("%v, %v is not reduced", v, w)
		}
		x := float64(Primitive(v, w, R, disk))
		y := float64(Primitive(v, w, S, half))
		a, a2, b, b2 = a+x, a2+x*x, b+y, b2+y*y
		for s := range short {
			if Shortest(v, w) < s {
				short[s]++
			}
		}
	}
	mean := 30 / (math.Pi * math.Pi)
	for _, c := range [][2]float64{{a, a2}, {b, b2}} {
		m := c[0] / n
		se := math.Sqrt((c[1]/n - m*m) / n)
		t.Logf("mean number of primitive points %.4f, standard error %.4f", m, se)
		near(t, "mean number of primitive points", m, mean, 4*se)
	}
	for s, k := range short {
		p := 3 * s * s / math.Pi
		if s > 1 { // the exact value on the modular domain
			p = law(s)
		}
		f := float64(k) / n
		t.Logf("P(l < %g) = %.4f, exact %.4f", s, f, p)
		near(t, "probability", f, p, 4*math.Sqrt(p*(1-p)/n))
	}
}

// law returns the share of the lattices with l < s, for s between 1 and the
// maximum. The rest is the part of the modular domain below y = 1/s^2.
func law(s float64) float64 {
	c, x0 := 1/(s*s), math.Sqrt(1-1/(s*s*s*s))
	const m = 20000
	sum, h := 0.0, (0.5-x0)/m
	for i := range m {
		x := x0 + (float64(i)+0.5)*h
		sum += (1/math.Sqrt(1-x*x) - 1/c) * h
	}
	return 1 - 3/math.Pi*2*sum
}

func TestOrbit(t *testing.T) {
	phi := (1 + math.Sqrt(5)) / 2
	low, at := math.Inf(1), 0.0
	for i := 0; i <= 200000; i++ {
		s := float64(i) / 200000 * 14
		if l := Orbit(phi, s); l < low {
			low, at = l, s
		}
	}
	near(t, "golden number", low, math.Sqrt2/phi, 1e-6)
	near(t, "its time", at, math.Log(phi), 1e-3)
	near(t, "0.8740", low, 0.8740, 5e-5)
	near(t, "22/7", Orbit(math.Pi, 3.337), 0.3520, 1e-4)
	near(t, "355/113", Orbit(math.Pi, 7.568), 0.0825, 1e-4)
	for i, want := range []float64{1, 0.8594, 0.9473, 0.3485, 0.1282} {
		near(t, "2/7", Orbit(2.0/7, float64(i)), want, 6e-5)
	}
	x, y := Shape(Vec{7, 1}, Vec{5, 1})
	near(t, "Re", x, 0, 1e-12)
	near(t, "Im", y, 1, 1e-12)
	near(t, "hexagonal", Shortest(Vec{math.Pow(4.0/3, 0.25), 0}, Vec{math.Pow(4.0/3, 0.25) / 2, math.Pow(0.75, 0.25)}), 1.0746, 5e-5)
}
