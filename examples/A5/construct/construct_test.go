package construct

import (
	"math"
	"math/cmplx"
	"strings"
	"testing"
)

func TestTowerSqrt2PlusSqrt3(t *testing.T) {
	// sqrt(2 + sqrt 3) = (sqrt 6 + sqrt 2)/2, the length of Exercise rcc-sqrt-2-sqrt-3.
	e := Sqrt{Add(N(2), Sqrt{N(3)})}
	if got, want := real(e.Eval()), (math.Sqrt(6)+math.Sqrt(2))/2; math.Abs(got-want) > 1e-12 {
		t.Errorf("value %v, want %v", got, want)
	}
	tw := Tower(e)
	if strings.Join(tw, "; ") != "3; (2 + sqrt(3))" {
		t.Errorf("tower %v", tw)
	}
	if DegreeBound(e) != 4 {
		t.Errorf("bound %d, want 4", DegreeBound(e))
	}
}

func TestTowerPentagon(t *testing.T) {
	// cos 72 degrees = (sqrt 5 - 1)/4, one square root.
	e := Div(Sub(Sqrt{N(5)}, N(1)), N(4))
	if math.Abs(real(e.Eval())-math.Cos(2*math.Pi/5)) > 1e-12 {
		t.Errorf("cos 72 = %v", e.Eval())
	}
	if DegreeBound(e) != 2 {
		t.Errorf("bound %d", DegreeBound(e))
	}
	// sqrt(9/4) needs no step, and a repeated root counts once.
	f := Add(Sqrt{Q(9, 4)}, Mul(Sqrt{N(5)}, Sqrt{N(5)}))
	if DegreeBound(f) != 2 || math.Abs(real(f.Eval())-6.5) > 1e-12 {
		t.Errorf("bound %d value %v", DegreeBound(f), f.Eval())
	}
}

func TestTowerHeptadecagon(t *testing.T) {
	// Gauss's value of 16 cos(2 pi/17), with four nested square roots.
	s17 := Sqrt{N(17)}
	a := Sqrt{Sub(N(34), Mul(N(2), s17))}
	b := Sqrt{Add(N(34), Mul(N(2), s17))}
	inner := Sqrt{Sub(Sub(Add(N(17), Mul(N(3), s17)), a), Mul(N(2), b))}
	e := Add(Add(Add(N(-1), s17), a), Mul(N(2), inner))
	if got, want := real(e.Eval()), 16*math.Cos(2*math.Pi/17); math.Abs(got-want) > 1e-9 {
		t.Errorf("16 cos(2pi/17) = %v, want %v", got, want)
	}
	if DegreeBound(e) != 16 {
		t.Errorf("bound %d, want 16", DegreeBound(e))
	}
}

func TestComplexRoot(t *testing.T) {
	// sqrt(-1) = i, and sqrt(i) = e^(i pi/4).
	i := Sqrt{N(-1)}
	z := Sqrt{i}
	if cmplx.Abs(z.Eval()-cmplx.Exp(complex(0, math.Pi/4))) > 1e-12 {
		t.Errorf("sqrt(i) = %v", z.Eval())
	}
	if DegreeBound(z) != 4 {
		t.Errorf("bound %d", DegreeBound(z))
	}
}

func TestPolygons(t *testing.T) {
	for _, n := range []int{3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 51, 85, 255, 257, 65537} {
		if !Constructible(n) {
			t.Errorf("%d-gon should pass", n)
		}
	}
	for _, n := range []int{7, 9, 11, 13, 14, 18, 25, 49, 100} {
		if Constructible(n) {
			t.Errorf("%d-gon should fail", n)
		}
	}
	var list []int
	for n := 3; n <= 100; n++ {
		if Constructible(n) {
			list = append(list, n)
		}
	}
	if len(list) != 24 {
		t.Errorf("%d constructible n up to 100: %v", len(list), list)
	}
	for _, p := range []int{3, 5, 17, 257, 65537} {
		if !FermatPrime(p) {
			t.Errorf("%d is a Fermat prime", p)
		}
	}
	if FermatPrime(9) || FermatPrime(65) || FermatPrime(2) {
		t.Error("9, 65 and 2 are not Fermat primes")
	}
}

func TestPhiAgrees(t *testing.T) {
	// The test of Gauss agrees with "phi(n) is a power of 2" for n <= 300.
	count := 0
	for n := 3; n <= 300; n++ {
		if Constructible(n) != PowerOfTwo(Phi(n)) {
			t.Errorf("n = %d: phi = %d", n, Phi(n))
		}
		if Constructible(n) {
			count++
		}
	}
	if count != 37 {
		t.Errorf("%d constructible n up to 300", count)
	}
	if Phi(17) != 16 || Phi(7) != 6 || Phi(9) != 6 || Phi(60) != 16 {
		t.Error("phi")
	}
}

func TestHeptagonCubic(t *testing.T) {
	// 2cos(2 pi k/7) for k = 1, 2, 3 are the roots of x^3 + x^2 - 2x - 1.
	for k := 1; k <= 3; k++ {
		x := Cos2PiOver(k, 7)
		if v := x*x*x + x*x - 2*x - 1; math.Abs(v) > 1e-12 {
			t.Errorf("k = %d: %v", k, v)
		}
	}
	// 2cos 20 degrees is a root of x^3 - 3x - 1.
	x := Cos2PiOver(1, 18)
	if v := x*x*x - 3*x - 1; math.Abs(v) > 1e-12 {
		t.Errorf("cos 20: %v", v)
	}
}
