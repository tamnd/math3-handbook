package julia

import (
	"fmt"
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

// For c = 0 the filled Julia set is the closed unit disc.
func TestEscapeDisc(t *testing.T) {
	g := Grid(0, -1.5, 1.5, -1.5, 1.5, 61, 61, 200)
	for j, row := range g {
		for i, n := range row {
			z := complex(-1.5+0.05*float64(i), -1.5+0.05*float64(j))
			r := cmplx.Abs(z)
			if r < 0.999 && n != 0 || r > 1.001 && n == 0 {
				t.Fatalf("c = 0: z = %v, escape time %d", z, n)
			}
		}
	}
}

// For c = -2 the filled Julia set is the interval [-2, 2].
func TestEscapeInterval(t *testing.T) {
	for x := -2.0; x <= 2.0; x += 0.001 {
		if _, esc := Escape(-2, complex(x, 0), 1000); esc {
			t.Fatalf("c = -2: %v escapes", x)
		}
		if _, esc := Escape(-2, complex(x, 0.01), 1000); !esc {
			t.Fatalf("c = -2: %v + 0.01i stays", x)
		}
	}
	// f^n(2 cos t) = 2 cos(2^n t)
	for _, th := range []float64{0.3, 1, 2.5} {
		got := Iterate(-2, complex(2*math.Cos(th), 0), 5)
		if math.Abs(real(got)-2*math.Cos(32*th)) > 1e-9 {
			t.Fatalf("Chebyshev: %v", got)
		}
	}
}

// Points outside the disc of radius R grow at least geometrically.
func TestEscapeRadius(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for k := 0; k < 10000; k++ {
		c := complex(6*rng.Float64()-3, 6*rng.Float64()-3)
		R := Radius(c)
		z := cmplx.Rect(R+0.01+rng.Float64(), 2*math.Pi*rng.Float64())
		for n := 0; n < 5; n++ {
			w := z*z + c
			if cmplx.Abs(w) < cmplx.Abs(z) {
				t.Fatalf("c = %v: |f(z)| < |z| at z = %v", c, z)
			}
			z = w
		}
		if cmplx.Abs(c) > 2 && InM(c, 2) {
			t.Fatalf("c = %v in M", c)
		}
		if cmplx.Abs(c) > 2 && cmplx.Abs(Iterate(c, 0, 2)) <= cmplx.Abs(c) {
			t.Fatalf("c = %v: |f^2(0)| <= |c|", c)
		}
	}
}

// The main cardioid, the disc of period 2 and the real points of M.
func TestCardioid(t *testing.T) {
	for _, l := range []complex128{0, 0.5, -0.9, 0.99i, cmplx.Rect(0.95, 2)} {
		c := l/2 - l*l/4
		z, m := Cycle(c, l/2+0.01, 1)
		if cmplx.Abs(z-l/2) > 1e-12 || cmplx.Abs(m-l) > 1e-12 {
			t.Fatalf("l = %v: fixed point %v multiplier %v", l, z, m)
		}
		if !InM(c, 5000) || !InCardioidOrDisc(c) {
			t.Fatalf("c = %v not in M", c)
		}
	}
	for _, c := range []complex128{-1, -1.1 + 0.1i, -0.8} {
		z, m := Cycle(c, (-1+cmplx.Sqrt(-3-4*c))/2+0.01, 2)
		if cmplx.Abs(m-4*(c+1)) > 1e-12 || cmplx.Abs(Iterate(c, z, 1)-z) < 1e-6 {
			t.Fatalf("c = %v: 2-cycle multiplier %v", c, m)
		}
	}
	for c := -2.0; c <= 0.25; c += 0.001 {
		if !InM(complex(c, 0), 1000) {
			t.Fatalf("%v not in M", c)
		}
	}
	for _, c := range []float64{-2.001, 0.2501, 0.3, 1} {
		if InM(complex(c, 0), 200000) {
			t.Fatalf("%v in M", c)
		}
	}
}

// The rabbit, and the centres of the period doubling cascade.
func TestCentres(t *testing.T) {
	c := Centre(3, -0.1+0.7i)
	if cmplx.Abs(c*c*c+2*c*c+c+1) > 1e-12 || cmplx.Abs(c-(-0.12256116687665362+0.7448617666197442i)) > 1e-12 {
		t.Fatalf("rabbit %v", c)
	}
	if a := Centre(3, -1.7); math.Abs(real(a)+1.7548776662466927) > 1e-12 {
		t.Fatalf("airplane %v", a)
	}
	prev := Centre(2, -1)
	if cmplx.Abs(prev+1) > 1e-14 {
		t.Fatalf("basilica %v", prev)
	}
}

// Inverse iteration stays on J for c = 0 and c = -2, and inverts f.
func TestInverse(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for _, z := range Inverse(0, 1, 1000, 0, rng) {
		if math.Abs(cmplx.Abs(z)-1) > 1e-12 {
			t.Fatalf("c = 0: |z| = %v", cmplx.Abs(z))
		}
	}
	for _, z := range Inverse(-2, 2, 1000, 0, rng) {
		if math.Abs(imag(z)) > 1e-12 || math.Abs(real(z)) > 2+1e-12 {
			t.Fatalf("c = -2: %v", z)
		}
	}
	c := -0.12256116687665362 + 0.7448617666197442i
	pts := Inverse(c, 0.5+cmplx.Sqrt(0.25-c), 500, 0, rng)
	for k := 1; k < len(pts); k++ {
		if cmplx.Abs(pts[k]*pts[k]+c-pts[k-1]) > 1e-12 {
			t.Fatalf("not inverse at %d", k)
		}
	}
}

// Newton's method for z^3 - 1 commutes with the rotation by a third of a turn.
func TestNewton(t *testing.T) {
	w := cmplx.Rect(1, 2*math.Pi/3)
	for _, z := range []complex128{2, 0.5 + 0.1i, -0.3 + 0.2i, -1, 0.1 - 0.9i} {
		k, _ := NewtonRoot(z, 100)
		k2, _ := NewtonRoot(z*w, 100)
		if k < 0 || k2 != (k+1)%3 {
			t.Fatalf("z = %v: roots %d %d", z, k, k2)
		}
	}
	if k, _ := NewtonRoot(0, 100); k >= 0 {
		// 0 is a pole of the Newton map
		t.Fatalf("0 converges to %d", k)
	}
	if k, n := NewtonRoot(-1, 100); k != 0 || n > 10 {
		// -1 goes to -1/3 and then to 1
		t.Fatalf("-1 converges to %d in %d steps", k, n)
	}
}

func TestReport(t *testing.T) {
	c := Centre(3, -0.1+0.7i)
	fmt.Printf("rabbit c = %.10f %+.10fi\n", real(c), imag(c))
	a, m := Cycle(c, -0.3+0.5i, 1)
	fmt.Printf("rabbit alpha = %.6f %+.6fi |mult| = %.6f arg/2pi = %.6f\n", real(a), imag(a), cmplx.Abs(m), cmplx.Phase(m)/(2*math.Pi))
	b, mb := Cycle(c, 1, 1)
	fmt.Printf("rabbit beta = %.6f %+.6fi |mult| = %.6f\n", real(b), imag(b), cmplx.Abs(mb))
	fmt.Printf("airplane c = %.10f\n", real(Centre(3, -1.7)))
	// the centres of period 2^k on the real axis, and their ratios
	cs := []float64{0, -1}
	for k := 2; k <= 7; k++ {
		n := len(cs)
		guess := cs[n-1] + (cs[n-1]-cs[n-2])/4.669
		cs = append(cs, real(Centre(1<<k, complex(guess, 0))))
	}
	for k := 2; k < len(cs); k++ {
		fmt.Printf("centre period %d: %.10f ratio %.6f\n", 1<<k<<0, cs[k], (cs[k-1]-cs[k-2])/(cs[k]-cs[k-1]))
	}
	// escape time of c = -0.75 + 0.1i
	n, esc := Escape(-0.75+0.1i, 0, 10000)
	fmt.Printf("critical orbit of -0.75+0.1i escapes %v at n = %d\n", esc, n)
	for _, e := range []float64{0.1, 0.01, 0.001} {
		n, _ := Escape(complex(-0.75, e), 0, 1000000)
		fmt.Printf("c = -0.75 + %gi: escape at %d, n*eps = %.4f\n", e, n, float64(n)*e)
	}
	for _, e := range []float64{0.01, 0.0001, 0.000001} {
		n, _ := Escape(complex(0.25+e, 0), 0, 100000000)
		fmt.Printf("c = 1/4 + %g: escape at %d, n*sqrt(eps) = %.4f\n", e, n, float64(n)*math.Sqrt(e))
	}
	for _, h := range []float64{0.01, 0.005, 0.0025} {
		for _, nmax := range []int{100, 1000, 10000} {
			ar, bd := Area(h, nmax)
			fmt.Printf("area h = %g nmax = %d: %.5f border %.5f\n", h, nmax, ar, bd)
		}
	}
	// fixed points of z^2 - 2 and of z^2 + i
	for _, cc := range []complex128{-2, 1i, -1} {
		for _, z0 := range []complex128{2, -1, 1 + 1i, -1 - 1i} {
			z, m := Cycle(cc, z0, 1)
			fmt.Printf("c = %v: fixed point %.6f %+.6fi multiplier |%.6f|\n", cc, real(z), imag(z), cmplx.Abs(m))
		}
	}
	// orbit of 0 for c = i
	fmt.Println("orbit of 0 for c = i:", Iterate(1i, 0, 1), Iterate(1i, 0, 2), Iterate(1i, 0, 3), Iterate(1i, 0, 4))
	// Newton basins: share of a grid
	cnt := [4]int{}
	for j := 0; j < 400; j++ {
		for i := 0; i < 400; i++ {
			k, _ := NewtonRoot(complex(-2+4*(float64(i)+0.5)/400, -2+4*(float64(j)+0.5)/400), 200)
			cnt[k+1]++
		}
	}
	fmt.Println("newton basin counts (none, 1, w, w^2):", cnt)
	// the parabolic point c = 1/4: the orbit of 0 creeps up to 1/2
	for _, n := range []int{10, 100, 1000, 10000} {
		x := real(Iterate(0.25, 0, n))
		fmt.Printf("c = 1/4: n = %d, n*(1/2 - x_n) = %.4f\n", n, float64(n)*(0.5-x))
	}
	// the parabolic point c = -3/4: f^n(0) + 1/2 alternates in sign and shrinks like 1/sqrt(2n)
	for _, n := range []int{100, 1000, 10000, 100000} {
		y := real(Iterate(-0.75, 0, n)) + 0.5
		fmt.Printf("c = -3/4: n = %d, sqrt(2n)*|f^n(0) + 1/2| = %.4f, sign %+.0f\n", n, math.Sqrt(2*float64(n))*math.Abs(y), math.Copysign(1, y))
	}
	// centres of the bulbs p/q = 1/4, 1/5, 2/5 of the main cardioid
	for _, b := range []struct {
		q     int
		guess complex128
	}{{4, 0.28 + 0.53i}, {5, 0.38 + 0.33i}, {5, -0.5 + 0.56i}} {
		cb := Centre(b.q, b.guess)
		al := 0.5 - cmplx.Sqrt(0.25-cb)
		fmt.Printf("bulb centre period %d: %.6f %+.6fi, alpha multiplier |%.6f| arg/2pi = %.6f\n",
			b.q, real(cb), imag(cb), cmplx.Abs(2*al), cmplx.Phase(2*al)/(2*math.Pi))
	}
	// Cantor: c = -2.5, r = 2.2
	r := 2.2
	fmt.Printf("c=-2.5 r=2.2: r^2 - r = %.4f, kappa = %.4f, r* = %.4f\n", r*r-r, 1/(2*math.Sqrt(2.5-r)), (1+math.Sqrt(11))/2)
	fmt.Printf("threshold (5+2sqrt5)/4 = %.6f, (3+sqrt6)/2 = %.6f\n", (5+2*math.Sqrt(5))/4, (3+math.Sqrt(6))/2)
}

// TestBulbs checks that Centre finds the centre of the bulb 1/4, where 0 has
// period exactly 4, and that the multiplier of the fixed point alpha turns by
// about a quarter of a turn there, as at the root c = 1/4 + i/2 of the bulb.
func TestBulbs(t *testing.T) {
	c := Centre(4, 0.28+0.53i)
	if cmplx.Abs(Iterate(c, 0, 4)) > 1e-12 || cmplx.Abs(Iterate(c, 0, 2)) < 0.1 {
		t.Fatalf("centre %v: f^4(0) = %v, f^2(0) = %v", c, Iterate(c, 0, 4), Iterate(c, 0, 2))
	}
	al := 0.5 - cmplx.Sqrt(0.25-c)
	if a := cmplx.Phase(2*al) / (2 * math.Pi); math.Abs(a-0.25) > 0.02 || cmplx.Abs(2*al) <= 1 {
		t.Fatalf("alpha multiplier %v", 2*al)
	}
	root := complex(0.25, 0.5)
	if l := 1 - cmplx.Sqrt(1-4*root); cmplx.Abs(l-1i) > 1e-12 {
		t.Fatalf("root multiplier %v", l)
	}
	// the parabolic point: n (1/2 - x_n) tends to 1
	if v := 10000 * (0.5 - real(Iterate(0.25, 0, 10000))); math.Abs(v-1) > 0.01 {
		t.Fatalf("n (1/2 - x_n) = %v", v)
	}
}
