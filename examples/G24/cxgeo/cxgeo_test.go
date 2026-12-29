package cxgeo

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

const tol = 1e-9

func near(z, w complex128) bool { return cmplx.Abs(z-w) <= tol*(1+cmplx.Abs(z)+cmplx.Abs(w)) }

// foot is the foot of the perpendicular from z to the line ab, computed with a dot product.
func foot(z, a, b complex128) complex128 {
	t := real((z-a)*Conj(b-a)) / real((b-a)*Conj(b-a))
	return a + complex(t, 0)*(b-a)
}

// meet is the common point of the line through a with direction u and the line through c with direction v.
func meet(a, u, c, v complex128) complex128 {
	t := imag(Conj(c-a)*v) / imag(Conj(u)*v)
	return a + complex(t, 0)*u
}

func weightedIncentre(a, b, c complex128) complex128 {
	la, lb, lc := cmplx.Abs(b-c), cmplx.Abs(c-a), cmplx.Abs(a-b)
	return (complex(la, 0)*a + complex(lb, 0)*b + complex(lc, 0)*c) / complex(la+lb+lc, 0)
}

func excentreA(a, b, c complex128) complex128 {
	la, lb, lc := cmplx.Abs(b-c), cmplx.Abs(c-a), cmplx.Abs(a-b)
	return (complex(-la, 0)*a + complex(lb, 0)*b + complex(lc, 0)*c) / complex(lb+lc-la, 0)
}

func TestDictionary(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	pt := func() complex128 { return complex(6*r.Float64()-3, 6*r.Float64()-3) }
	on := func() complex128 { return cmplx.Rect(1, 2*math.Pi*r.Float64()) }
	for k := 0; k < 1000; k++ {
		a, b, c, z := on(), on(), on(), pt()
		if !near(Foot(a, b, z), foot(z, a, b)) {
			t.Fatalf("foot: %v %v %v", a, b, z)
		}
		if !near(TangentsMeet(a, b), meet(a, 1i*a, b, 1i*b)) {
			t.Fatalf("tangents: %v %v", a, b)
		}
		d := on()
		if !near(ChordsMeet(a, b, c, d), meet(a, b-a, c, d-c)) {
			t.Fatalf("chords: %v %v %v %v", a, b, c, d)
		}
		h := Orthocentre(a, b, c)
		if math.Abs(real((h-a)*Conj(b-c))) > tol {
			t.Fatalf("orthocentre: %v %v %v", a, b, c)
		}
		if !near(Incentre(a, b, c), weightedIncentre(a, b, c)) {
			t.Fatalf("incentre: %v %v %v", a, b, c)
		}
		u, v, w := SquareRoots(a, b, c)
		if !near(-(-u*v + v*w + w*(-u)), excentreA(a, b, c)) {
			t.Fatalf("wrong choice is not the excentre: %v %v %v", a, b, c)
		}
		e := on() * 2
		if math.Abs(imag(CrossQuotient(a, b, c, e))) < 1e-6 {
			t.Fatalf("cross quotient real for a point off the circle")
		}
		if math.Abs(imag(CrossQuotient(a, b, c, d))) > 1e-6*cmplx.Abs(CrossQuotient(a, b, c, d)) {
			t.Fatalf("cross quotient not real on the circle")
		}
	}
}

func TestNapoleon(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	pt := func() complex128 { return complex(6*r.Float64()-3, 6*r.Float64()-3) }
	for k := 0; k < 1000; k++ {
		a, b, c := pt(), pt(), pt()
		p, q, s := Napoleon(a, b, c)
		if !near(p+Omega*q+Omega*Omega*s, 0) || !near((p+q+s)/3, (a+b+c)/3) {
			t.Fatalf("napoleon: %v %v %v", a, b, c)
		}
		alpha, beta := pt(), pt()
		o := SimilarityCentre(alpha, beta)
		if !near(alpha*o+beta, o) {
			t.Fatalf("centre: %v %v", alpha, beta)
		}
	}
	// a clockwise equilateral triangle gives one point
	a, b := 1+0i, 2+1i
	c := b + Conj(Omega)*(b-a)
	p, q, s := Napoleon(a, b, c)
	if !near(p, q) || !near(q, s) {
		t.Fatalf("degenerate napoleon: %v %v %v", p, q, s)
	}
}

func TestGuess(t *testing.T) {
	// True: the reflection of H in the line bc is on the circle.
	refl := func(a, b, c complex128) complex128 {
		h := Orthocentre(a, b, c)
		return complex(cmplx.Abs(2*Foot(b, c, h)-h)-1, 0)
	}
	wr := Worst(refl, 10000, 7)
	t.Logf("reflection of H: worst %.1e", wr)
	if wr > 1e-9 {
		t.Errorf("reflection of H: worst %g", wr)
	}
	// True: the foot of the altitude from A is at the distance 1/2 from n = (a + b + c)/2.
	// region foot
	foot := func(a, b, c complex128) complex128 {
		return complex(cmplx.Abs(Foot(b, c, a)-(a+b+c)/2)-0.5, 0)
	}
	// endregion
	wf := Worst(foot, 10000, 7)
	t.Logf("foot of the altitude: worst %.1e", wf)
	if wf > 1e-9 {
		t.Errorf("foot of the altitude: worst %g", wf)
	}
	// False: the incentre is on the line OH.
	oih := func(a, b, c complex128) complex128 {
		return complex(imag(Incentre(a, b, c)*Conj(Orthocentre(a, b, c))), 0)
	}
	w := Worst(oih, 10000, 7)
	t.Logf("O, I, H collinear: worst %.3f", w)
	if w < 0.1 {
		t.Errorf("the false guess passed: worst %g", w)
	}
}

// TestFalseGuess is Exercise exr:cxg-false-guess: the centres of the squares outside the sides do not form an
// equilateral triangle, but AP and QR are equal and perpendicular.
func TestFalseGuess(t *testing.T) {
	// region squares
	cen := func(x, y complex128) complex128 { return ((1+1i)*x + (1-1i)*y) / 2 }
	guess := func(a, b, c complex128) complex128 {
		if Cross(a, b, c) < 0 {
			b, c = c, b
		}
		p, q, r := cen(b, c), cen(c, a), cen(a, b)
		one := cmplx.Abs(p + Omega*q + Omega*Omega*r)
		other := cmplx.Abs(p + Omega*Omega*q + Omega*r)
		return complex(math.Min(one, other), 0)
	}
	// endregion
	w := Worst(guess, 10000, 7)
	t.Logf("PQR equilateral: worst %.3f", w)
	if w < 0.1 {
		t.Errorf("the false guess passed: worst %g", w)
	}
	right := func(a, b, c complex128) complex128 {
		if Cross(a, b, c) < 0 {
			b, c = c, b
		}
		p, q, r := cen(b, c), cen(c, a), cen(a, b)
		return p - a - 1i*(r-q)
	}
	if w := Worst(right, 10000, 7); w > 1e-9 {
		t.Errorf("AP = i QR: worst %g", w)
	}
}
