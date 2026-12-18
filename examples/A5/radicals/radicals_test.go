package radicals

import (
	"math"
	"math/cmplx"
	"slices"
	"testing"
)

const tol = 1e-9

func c(x float64) complex128 { return complex(x, 0) }

func TestCasusIrreducibilis(t *testing.T) {
	// x^3 - 15x - 4: u^3 = 2 + 11i, u = 2 + i, v = 2 - i, root 4.
	p, q := c(-15), c(-4)
	if d := q*q/4 + p*p*p/27; d != -121 {
		t.Errorf("q^2/4 + p^3/27 = %v", d)
	}
	if u := Cbrt(2 + 11i); cmplx.Abs(u-(2+1i)) > tol {
		t.Errorf("cube root of 2 + 11i: %v", u)
	}
	r := Cardano(p, q)
	if cmplx.Abs(r[0]-4) > tol {
		t.Errorf("first root %v", r[0])
	}
	want := []complex128{4, c(-2 + math.Sqrt(3)), c(-2 - math.Sqrt(3))}
	if !SameRoots(r[:], want, tol) {
		t.Errorf("roots %v", r)
	}
	for _, x := range r {
		if math.Abs(imag(x)) > tol {
			t.Errorf("root %v is not real", x)
		}
	}
}

func TestCardanoExercises(t *testing.T) {
	// x^3 - 6x - 9 = (x - 3)(x^2 + 3x + 3)
	r := Cardano(-6, -9)
	s := math.Sqrt(3) / 2
	if !SameRoots(r[:], []complex128{3, complex(-1.5, s), complex(-1.5, -s)}, tol) {
		t.Errorf("x^3 - 6x - 9: %v", r)
	}
	// x^3 - 3x + 1 has the real roots 2cos(2 pi k/9), k = 1, 2, 4, and
	// u^3 = (-1 + i sqrt 3)/2 is not real.
	r = Cardano(-3, 1)
	var want []complex128
	for _, k := range []float64{1, 2, 4} {
		want = append(want, c(2*math.Cos(2*math.Pi*k/9)))
	}
	if !SameRoots(r[:], want, tol) {
		t.Errorf("x^3 - 3x + 1: %v", r)
	}
	if d := cmplx.Sqrt(1.0/4 - 1); math.Abs(real(d)) > tol {
		t.Errorf("the square root should be imaginary: %v", d)
	}
}

func TestFerrari(t *testing.T) {
	// x^4 - 2x^2 - 8x - 3 = (x^2 - 2x - 1)(x^2 + 2x + 3); resolvent root m = 2
	r := Ferrari(0, -2, -8, -3)
	s := math.Sqrt(2)
	want := []complex128{c(1 + s), c(1 - s), complex(-1, s), complex(-1, -s)}
	if !SameRoots(r[:], want, tol) {
		t.Errorf("roots %v", r)
	}
	m := Cubic(-2, (4+12)/4.0, -64.0/8)
	if !SameRoots(m[:], []complex128{2, 2i, -2i}, tol) {
		t.Errorf("resolvent roots %v", m)
	}
}

func TestFifthRoots(t *testing.T) {
	// x^4 + x^3 + x^2 + x + 1 = (x^5 - 1)/(x - 1): its roots are the four primitive fifth roots of unity
	r := Ferrari(1, 1, 1, 1)
	for _, z := range r {
		if cmplx.Abs(z*z*z*z*z-1) > tol || cmplx.Abs(z-1) < 0.5 {
			t.Errorf("root %v is not a primitive fifth root of unity", z)
		}
	}
	want := make([]complex128, 4)
	for k := 1; k <= 4; k++ {
		want[k-1] = cmplx.Exp(complex(0, 2*math.Pi*float64(k)/5))
	}
	if !SameRoots(r[:], want, tol) {
		t.Errorf("roots %v, want %v", r, want)
	}
}

func TestAgainstNewton(t *testing.T) {
	cubics := [][3]complex128{{0, -15, -4}, {1, -2, 5}, {-3, 0, 7}, {2i, 1, -1 + 1i}}
	for _, k := range cubics {
		a, b, cc := k[0], k[1], k[2]
		r := Cubic(a, b, cc)
		n := NewtonRoots([]complex128{cc, b, a, 1})
		if !SameRoots(r[:], n, 1e-7) {
			t.Errorf("cubic %v: Cardano %v, Newton %v", k, r, n)
		}
	}
	quartics := [][4]complex128{{0, -2, -8, -3}, {1, 1, 1, 1}, {-4, 6, -4, 1 - 16}, {0, 5, 0, 4}, {2, -3, 1i, 5}}
	for _, k := range quartics {
		r := Ferrari(k[0], k[1], k[2], k[3])
		n := NewtonRoots([]complex128{k[3], k[2], k[1], k[0], 1})
		if !SameRoots(r[:], n, 1e-7) {
			t.Errorf("quartic %v: Ferrari %v, Newton %v", k, r, n)
		}
	}
}

func TestResolvent(t *testing.T) {
	// the roots of x^3 - 3x + 1 in the cyclic order a -> a^2 - 2
	var r []complex128
	for k := range 3 {
		r = append(r, c(2*math.Cos(2*math.Pi*math.Pow(2, float64(k))/9)))
	}
	for i := range 3 {
		if cmplx.Abs(r[i]*r[i]-2-r[(i+1)%3]) > tol {
			t.Errorf("a^2 - 2 does not permute the roots cyclically")
		}
	}
	r1 := Resolvent(r, Omega)
	r2 := Resolvent(r, Omega*Omega)
	if cmplx.Abs(r1*r1*r1-27*Omega) > tol || cmplx.Abs(r1*r2-9) > tol {
		t.Errorf("r1^3 = %v, r1 r2 = %v", r1*r1*r1, r1*r2)
	}
	if cmplx.Abs(Resolvent(r, 1)) > tol {
		t.Error("the sum of the roots is not 0")
	}
	// the roots from the resolvents: 3 a_0 = r0 + r1 + r2
	if cmplx.Abs((r1+r2)/3-r[0]) > tol {
		t.Error("a_0 is not (r1 + r2)/3")
	}
	// x^5 - 2: the resolvent of the roots 2^(1/5) z^k with z = e^(2 pi i/5)
	z := cmplx.Exp(complex(0, 2*math.Pi/5))
	var f []complex128
	for k := range 5 {
		f = append(f, c(math.Pow(2, 0.2))*cmplx.Pow(z, complex(float64(k), 0)))
	}
	// with the weight z^-1 the resolvent is 5 * 2^(1/5), and its fifth power 5^5 * 2 = 6250
	if r := Resolvent(f, 1/z); cmplx.Abs(r*r*r*r*r-6250) > tol {
		t.Errorf("fifth power %v", r*r*r*r*r)
	}
}

func TestPythagorean(t *testing.T) {
	for m := 2; m < 8; m++ {
		for n := 1; n < m; n++ {
			a, b, cc := Pythagorean(m, n)
			if a*a+b*b != cc*cc {
				t.Errorf("m = %d, n = %d", m, n)
			}
			// sigma(beta)/beta = (a - bi)/c has norm 1
			beta := complex(float64(m), float64(n))
			q := cmplx.Conj(beta) / beta
			if cmplx.Abs(q-complex(float64(a), -float64(b))/c(float64(cc))) > tol {
				t.Errorf("quotient %v", q)
			}
		}
	}
	if a, b, cc := Pythagorean(2, 1); a != 3 || b != 4 || cc != 5 {
		t.Error("(2, 1)")
	}
	if a, b, cc := Pythagorean(3, 2); a != 5 || b != 12 || cc != 13 {
		t.Error("(3, 2)")
	}
}

func TestDerivedSeries(t *testing.T) {
	cases := []struct {
		name string
		n    int
		gens []Perm
		want []int
	}{
		{"S3", 3, Symmetric(3), []int{6, 3, 1}},
		{"S4", 4, Symmetric(4), []int{24, 12, 4, 1}},
		{"F20", 5, Affine(5), []int{20, 5, 1}},
		{"F42", 7, Affine(7), []int{42, 7, 1}},
		{"S5", 5, Symmetric(5), []int{120, 60}},
	}
	for _, k := range cases {
		if got := DerivedSeries(k.n, k.gens); !slices.Equal(got, k.want) {
			t.Errorf("%s: %v, want %v", k.name, got, k.want)
		}
	}
	// Z/6 x| (Z/6)^x has order 12, the group of x^6 - 2 over Q
	if g := Generate(6, Affine(6)); len(g) != 12 {
		t.Errorf("order %d", len(g))
	}
}
