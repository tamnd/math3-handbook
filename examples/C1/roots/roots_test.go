package roots

import (
	"fmt"
	"math"
	"testing"
)

// The test functions: x^3 - 2x - 5, x - cos x, x^2 - 2, e^x - 2 and x e^x - 1,
// with a bracket, a derivative and the root to 17 digits.
type problem struct {
	name   string
	f, df  Func
	a, b   float64
	root   float64
	fixedG Func // a fixed point form x = g(x) with |g'(p)| < 1
}

func cube(x float64) float64  { return float64(x*x*x) - float64(2*x) - 5 }
func dcube(x float64) float64 { return float64(3*x*x) - 2 }

const pCube = 2.0945514815423265

var problems = []problem{
	{"x^3-2x-5", cube, dcube, 2, 3, pCube,
		func(x float64) float64 { return math.Cbrt(2*x + 5) }},
	{"x-cos x", func(x float64) float64 { return x - math.Cos(x) },
		func(x float64) float64 { return 1 + math.Sin(x) }, 0, 1, 0.7390851332151607, math.Cos},
	{"x^2-2", func(x float64) float64 { return float64(x*x) - 2 },
		func(x float64) float64 { return 2 * x }, 1, 2, math.Sqrt2,
		func(x float64) float64 { return x - (float64(x*x)-2)/3 }},
	{"e^x-2", func(x float64) float64 { return math.Exp(x) - 2 }, math.Exp, 0, 1, math.Ln2,
		func(x float64) float64 { return x - (math.Exp(x)-2)/3 }},
	{"xe^x-1", func(x float64) float64 { return float64(x*math.Exp(x)) - 1 },
		func(x float64) float64 { return (1 + x) * math.Exp(x) }, 0, 1, 0.5671432904097838,
		func(x float64) float64 { return math.Exp(-x) }},
}

// close reports whether x is within k units of the last place of p.
func close(x, p float64, k float64) bool { return math.Abs(x-p) <= k*2*U*math.Abs(p) }

func last(x []float64) float64 { return x[len(x)-1] }

func TestAllMethodsFindTheRoots(t *testing.T) {
	for _, q := range problems {
		p := q.root
		if x := last(Bisect(q.f, q.a, q.b, 0)); !close(x, p, 4) {
			t.Errorf("%s: bisection %v", q.name, x)
		}
		if x := last(RegulaFalsi(q.f, q.a, q.b, 1e-15, 2000, true)); !close(x, p, 4) {
			t.Errorf("%s: Illinois %v", q.name, x)
		}
		if x := last(FixedPoint(q.fixedG, q.a, 1e-16, 2000)); !close(x, p, 8) {
			t.Errorf("%s: fixed point %v", q.name, x)
		}
		if x := last(Steffensen(q.fixedG, q.a, 1e-15, 50)); !close(x, p, 4) {
			t.Errorf("%s: Steffensen %v", q.name, x)
		}
		if x := last(Newton(q.f, q.df, q.b, 1e-15, 50)); !close(x, p, 4) {
			t.Errorf("%s: Newton %v", q.name, x)
		}
		if x := last(Secant(q.f, q.a, q.b, 1e-15, 50)); !close(x, p, 4) {
			t.Errorf("%s: secant %v", q.name, x)
		}
		if x, _ := Brent(q.f, q.a, q.b, 0); !close(x, p, 4) {
			t.Errorf("%s: Brent %v", q.name, x)
		}
	}
}

// The number of steps follows the order: from an error near 0.5 to 1e-15,
// order 1 with rate C takes about 50 / log2(1/C) steps, order q about
// log_q(50) steps, plus a few to start.
func TestStepsFollowTheOrder(t *testing.T) {
	for _, q := range problems {
		nb := len(Bisect(q.f, q.a, q.b, 0))
		nn := len(Newton(q.f, q.df, q.b, 1e-15, 50)) - 1
		ns := len(Secant(q.f, q.a, q.b, 1e-15, 50)) - 2
		_, st := Brent(q.f, q.a, q.b, 0)
		if nb < 45 || nb > 54 {
			t.Errorf("%s: bisection took %d steps", q.name, nb)
		}
		if nn > 8 || ns > 11 || ns < nn {
			t.Errorf("%s: Newton %d and secant %d steps", q.name, nn, ns)
		}
		if len(st) > 12 || len(st) > (nb+1)*(nb+1) {
			t.Errorf("%s: Brent took %d steps, bisection %d", q.name, len(st), nb)
		}
	}
}

// Brent stays within a multiple of bisection on a function where the secant
// method fails, x^(1/3) with the root 0 far from the start.
func TestBrentGuarantee(t *testing.T) {
	f := func(x float64) float64 { return math.Cbrt(x - 1e-3) }
	nb := len(Bisect(f, -1, 7, 1e-12))
	x, st := Brent(f, -1, 7, 1e-12)
	if math.Abs(x-1e-3) > 1e-11 || len(st) > 3*nb {
		t.Errorf("Brent: %v after %d steps, bisection %d", x, len(st), nb)
	}
}

func TestAitkenExactOnLinear(t *testing.T) {
	x := []float64{1}
	for n := 0; n < 10; n++ {
		x = append(x, 3+0.5*(x[n]-3)) // e_(n+1) = e_n / 2 exactly
	}
	for _, y := range Aitken(x) {
		if y != 3 {
			t.Errorf("Aitken on a linear sequence gave %v", y)
		}
	}
}

func TestHornerDeriv(t *testing.T) {
	a := []float64{-2, 5, -3, -1, 1} // (x - 1)^3 (x + 2)
	p, dp := HornerDeriv(a, 2)
	if p != 4 || dp != 13 {
		t.Errorf("HornerDeriv: %v %v", p, dp)
	}
	if q := Deflate(a, 1); fmt.Sprint(q) != "[2 -3 0 1]" {
		t.Errorf("Deflate: %v", q)
	}
	if q := DeflateBackward(a, 1); fmt.Sprint(q) != "[2 -3 0 1]" {
		t.Errorf("DeflateBackward: %v", q)
	}
}

// polyFromRoots returns the coefficients of (x - r[0]) ... (x - r[n-1]).
func polyFromRoots(r []float64) []float64 {
	a := []float64{1}
	for _, ri := range r {
		b := make([]float64, len(a)+1)
		for i := range a {
			b[i+1] += a[i]
			b[i] -= float64(ri * a[i])
		}
		a = b
	}
	return a
}

// deflationErrors finds the roots 2^-1, ..., 2^-n of their polynomial in the
// given order by Newton's method on the deflated polynomial, each run started
// 1% above the root, and returns the relative errors in that order.
func deflationErrors(n int, smallFirst, forward bool) []float64 {
	var roots []float64
	for k := 1; k <= n; k++ {
		roots = append(roots, math.Ldexp(1, -k))
	}
	q := polyFromRoots(roots)
	var errs []float64
	for i := range roots {
		k := i
		if smallFirst {
			k = n - 1 - i
		}
		r := PolyRootNewton(q, 1.01*roots[k], 1e-15)
		errs = append(errs, math.Abs(r-roots[k])/roots[k])
		if forward {
			q = Deflate(q, r)
		} else {
			q = DeflateBackward(q, r)
		}
	}
	return errs
}

func TestDeflation(t *testing.T) {
	worst := func(e []float64) float64 {
		m := 0.0
		for _, x := range e {
			m = math.Max(m, x)
		}
		return m
	}
	if w := worst(deflationErrors(14, true, true)); w > 1e-13 {
		t.Errorf("forward deflation, small roots first: %g", w)
	}
	if w := worst(deflationErrors(14, false, false)); w > 1e-13 {
		t.Errorf("backward deflation, large roots first: %g", w)
	}
	if w := worst(deflationErrors(14, false, true)); w < 1e-3 {
		t.Errorf("forward deflation, large roots first: %g", w)
	}
}

func circleParabola(v []float64) []float64 {
	return []float64{float64(v[0]*v[0]) + float64(v[1]*v[1]) - 4, float64(v[0]*v[0]) - 1 - v[1]}
}

func circleParabolaJ(v []float64) [][]float64 {
	return [][]float64{{2 * v[0], 2 * v[1]}, {2 * v[0], -1}}
}

func TestNewtonSystemQuadratic(t *testing.T) {
	p := []float64{math.Sqrt((1 + math.Sqrt(13)) / 2), (math.Sqrt(13) - 1) / 2}
	xs := NewtonSystem(circleParabola, circleParabolaJ, []float64{1, 1}, 1e-15, 20)
	var e []float64
	for _, v := range xs {
		e = append(e, math.Max(math.Abs(v[0]-p[0]), math.Abs(v[1]-p[1])))
	}
	for n := 1; n+1 < len(e) && e[n] > 1e-6; n++ {
		if e[n+1] > 2*e[n]*e[n] {
			t.Errorf("step %d: error %g after %g", n, e[n+1], e[n])
		}
	}
	if last := e[len(e)-1]; last > 4*U || len(xs) > 8 {
		t.Errorf("final error %g after %d steps", last, len(xs)-1)
	}
}

func Example_brackets() {
	b := Bisect(cube, 2, 3, 0)
	fmt.Println("bisection   ", len(b), last(b))
	r := RegulaFalsi(cube, 2, 3, 1e-15, 100, false)
	fmt.Printf("regula falsi %d %.17g rate %.4f\n", len(r), last(r), (r[20]-pCube)/(r[19]-pCube))
	il := RegulaFalsi(cube, 2, 3, 1e-15, 100, true)
	fmt.Println("Illinois    ", len(il), last(il))
	for _, x := range il {
		fmt.Printf(" %.1e", x-pCube)
	}
	fmt.Println()
	// Output:
	// bisection    52 2.094551481542327
	// regula falsi 33 2.0945514815423261 rate 0.3684
	// Illinois     8 2.0945514815423265
	//  -3.6e-02 -1.3e-02 3.3e-03 -2.5e-05 -4.6e-08 4.6e-08 -8.9e-16 0.0e+00
}

func Example_fixedPoint() {
	x := FixedPoint(math.Cos, 1, 1e-15, 200)
	p := 0.7390851332151607
	fmt.Printf("%d steps, error %.1e, rate %.4f, -sin p = %.4f\n", len(x)-1, last(x)-p,
		(x[30]-p)/(x[29]-p), -math.Sin(p))
	a := Aitken(x)
	for _, n := range []int{0, 5, 10, 20} {
		fmt.Printf("n = %2d: x_n %9.2e  Aitken %9.2e\n", n, x[n]-p, a[n]-p)
	}
	for _, y := range Steffensen(math.Cos, 1, 1e-15, 20) {
		fmt.Printf(" %.1e", y-p)
	}
	fmt.Println()
	// Output:
	// 87 steps, error -3.3e-16, rate -0.6736, -sin p = -0.6736
	// n =  0: x_n  2.61e-01  Aitken -1.11e-02
	// n =  5: x_n -3.77e-02  Aitken -2.09e-04
	// n = 10: x_n  5.15e-03  Aitken -3.96e-06
	// n = 20: x_n  9.93e-05  Aitken -1.47e-09
	//  2.6e-01 -1.1e-02 -1.8e-05 -4.9e-11 0.0e+00
}

func ExampleNewton() {
	x := Newton(cube, dcube, 3, 1e-15, 20)
	for n := 0; x[n+1] != pCube; n++ {
		e, e1 := x[n]-pCube, x[n+1]-pCube
		fmt.Printf("%d %.17g %9.2e %.4f\n", n, x[n], e, e1/(e*e))
	}
	y := 0.7 // 1/sqrt(2) without a division
	for n := 0; n < 4; n++ {
		y = y * (3 - float64(2*y*y)) / 2
		fmt.Printf(" %.1e", 1-float64(2*y*y))
	}
	fmt.Println()
	// Output:
	// 0 3  9.05e-01 0.3238
	// 1 2.3599999999999999  2.65e-01 0.4633
	// 2 2.1271967801588163  3.26e-02 0.5485
	// 3 2.095136036933634  5.85e-04 0.5627
	// 4 2.0945516738242675  1.92e-07 0.5645
	//  3.0e-04 6.8e-08 3.3e-15 -2.2e-16
}

func Example_multipleRoot() {
	a := []float64{-2, 5, -3, -1, 1} // (x - 1)^3 (x + 2)
	f := func(x float64) float64 { p, _ := HornerDeriv(a, x); return p }
	df := func(x float64) float64 { _, d := HornerDeriv(a, x); return d }
	x := Newton(f, df, 2, 0, 40)
	fmt.Printf("plain: %.1e %.1e rate %.4f\n", x[10]-1, x[30]-1, (x[20]-1)/(x[19]-1))
	y := 2.0
	for n := 0; n < 4; n++ {
		p, d := HornerDeriv(a, y)
		y -= 3 * p / d
		fmt.Printf(" %.1e", y-1)
	}
	fmt.Println()
	// Output:
	// plain: 2.0e-02 5.9e-06 rate 0.6667
	//  7.7e-02 6.4e-04 4.5e-08 4.5e-08
}

func ExampleSecant() {
	x := Secant(cube, 3, 2, 1e-15, 20)
	for n := 1; x[n+1] != pCube; n++ {
		e := x[n] - pCube
		c := (x[n+1] - pCube) / (e * (x[n-1] - pCube))
		fmt.Printf("%d %.17g %9.2e %.4f\n", n, x[n], e, c)
	}
	// Output:
	// 1 2 -9.46e-02 0.4173
	// 2 2.0588235294117645 -3.57e-02 0.5942
	// 3 2.0965586368192448  2.01e-03 0.5707
	// 4 2.0945105535565185 -4.09e-05 0.5625
	// 5 2.0945514353309673 -4.62e-08 0.5631
}

func ExampleBrent() {
	x, steps := Brent(cube, 2, 3, 0)
	for n, s := range steps {
		fmt.Printf("%d %-17s %.17g %9.2e\n", n+1, s.Kind, s.X, s.X-pCube)
	}
	fmt.Println(x)
	// Output:
	// 1 secant            2.0588235294117645 -3.57e-02
	// 2 inverse quadratic 2.0956589322913497  1.11e-03
	// 3 secant            2.094528891117347 -2.26e-05
	// 4 secant            2.0945514674640098 -1.41e-08
	// 5 inverse quadratic 2.094551481542327  4.44e-16
	// 6 secant            2.0945514815423261 -4.44e-16
	// 2.094551481542327
}

func ExampleNewtonSystem() {
	p := []float64{math.Sqrt((1 + math.Sqrt(13)) / 2), (math.Sqrt(13) - 1) / 2}
	for n, v := range NewtonSystem(circleParabola, circleParabolaJ, []float64{1, 1}, 1e-15, 20) {
		e := math.Max(math.Abs(v[0]-p[0]), math.Abs(v[1]-p[1]))
		fmt.Printf("%d %.17g %.17g %.1e\n", n, v[0], v[1], e)
	}
	// Output:
	// 0 1 1 5.2e-01
	// 1 1.6666666666666667 1.3333333333333333 1.5e-01
	// 2 1.5242424242424242 1.3030303030303032 6.8e-03
	// 3 1.5175048765213659 1.3027756557168322 1.5e-05
	// 4 1.5174899136257489 1.3027756377319948 7.4e-11
	// 5 1.5174899135519797 1.3027756377319946 0.0e+00
	// 6 1.5174899135519797 1.3027756377319946 0.0e+00
}

func ExampleDeflate() {
	for _, o := range [][2]bool{{true, true}, {false, true}} {
		fmt.Printf("%.0e\n", deflationErrors(14, o[0], o[1])[:8])
	}
	// Output:
	// [3e-16 3e-16 9e-16 1e-15 2e-15 3e-15 4e-15 3e-15]
	// [0e+00 1e-16 1e-12 4e-09 4e-06 2e-03 2e-01 2e+00]
}
