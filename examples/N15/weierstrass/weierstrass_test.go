package weierstrass

import (
	"fmt"
	"math"
	"math/big"
	"math/cmplx"
	"testing"
)

func same(t *testing.T, name string, got []*big.Rat, want ...string) {
	t.Helper()
	for i, w := range want {
		if got[i].RatString() != w {
			t.Errorf("%s: term %d is %s, want %s", name, i, got[i].RatString(), w)
		}
	}
}

// exponential returns e^w - 1 - w + z.
func exponential(n, m int) Series {
	f := New(n, m).Set(1, 0, 1, 1)
	c := int64(1)
	for j := 2; j < m; j++ {
		c *= int64(j)
		f.Set(0, j, 1, c)
	}
	return f
}

func TestPrepareExponential(t *testing.T) {
	a := Prepare(exponential(4, 12), 2)
	same(t, "a1", a[1], "0", "-2/3", "4/135", "8/8505")
	same(t, "a2", a[2], "0", "2", "-1/9", "0")
	// The discriminant a1^2 - 4 a2.
	d := row(4)
	subProduct(d, a[1], a[1])
	for i := range d {
		d[i].Neg(d[i])
		d[i].Sub(d[i], new(big.Rat).Mul(big.NewRat(4, 1), a[2][i]))
	}
	same(t, "discriminant", d, "0", "-8", "8/9", "-16/405")
}

func TestPrepareSine(t *testing.T) {
	// sin w - z has one zero near 0, and it is arcsin z.
	f := New(6, 13).Set(1, 0, -1, 1)
	c := int64(1)
	for j := 1; j < 13; j++ {
		c *= int64(j)
		if j%4 == 1 {
			f.Set(0, j, 1, c)
		} else if j%4 == 3 {
			f.Set(0, j, -1, c)
		}
	}
	same(t, "a1", Prepare(f, 1)[1], "0", "-1", "0", "-1/6", "0", "-3/40")
}

func TestDivide(t *testing.T) {
	f := New(3, 12).Set(0, 2, 1, 1).Set(1, 0, -1, 1) // w^2 - z
	q, r := Divide(New(3, 12).Set(0, 3, 1, 1), f, 2)
	same(t, "q0", q[0], "0", "1", "0")
	same(t, "q1", q[1], "0", "0")
	same(t, "r1", r[1], "0", "1")
	q, r = Divide(New(3, 12).Set(0, 4, 1, 1), f, 2)
	same(t, "q0", q[0], "0", "0", "1")
	same(t, "q1", q[1], "1", "0")
	same(t, "r2", r[2], "1", "0")
	// w^2 = q*(e^w - 1 - w + z) + r, with r = -a1*w - a2.
	q, r = Divide(New(3, 12).Set(0, 2, 1, 1), exponential(3, 12), 2)
	same(t, "q0", q[0], "2", "-2/3", "1/18")
	same(t, "r1", r[1], "-2", "2/3")
}

func TestNorm(t *testing.T) {
	h := row(8)
	h[6].SetInt64(1)
	h[7].SetInt64(1)
	a := Norm(h, 4, 9) // h = t^6 + t^7 with z = t^4
	same(t, "a1", a[1], "0", "0", "0", "0", "0", "0", "0", "0", "0")
	same(t, "a2", a[2], "0", "0", "0", "-2", "0", "0", "0", "0", "0")
	same(t, "a3", a[3], "0", "0", "0", "0", "0", "-4", "0", "0", "0")
	same(t, "a4", a[4], "0", "0", "0", "0", "0", "0", "1", "-1", "0")
}

func TestPolygon(t *testing.T) {
	for _, c := range []struct {
		order []int
		want  string
	}{
		{[]int{2, 1, -1, 0}, "2:1/2 1:1"},        // w^3 - 3zw + z^2
		{[]int{6, 5, 3, -1, 0}, "4:3/2"},         // the quartic of the exercise
		{[]int{2, -1, -1, 0}, "3:2/3"},           // w^3 - z^2
		{[]int{-1, 5, 2, -1, 1, 0}, "3:2/3 1:3"}, // w^5 + zw^4 + z^2w^2 + z^5w
	} {
		s := ""
		for i, e := range Polygon(c.order) {
			if i > 0 {
				s += " "
			}
			s += fmt.Sprintf("%d:%s", e.Count, e.Order.RatString())
		}
		if s != c.want {
			t.Errorf("Polygon(%v) = %s, want %s", c.order, s, c.want)
		}
	}
}

// roots of w^3 - 3zw + z^2 by Newton's method from the two first terms.
func TestCubicRoots(t *testing.T) {
	for _, z := range []float64{1e-3, 1e-4} {
		for i, start := range []float64{z/3 + z*z/81, math.Sqrt(3*z) - z/6, -math.Sqrt(3*z) - z/6} {
			w := start
			for range 50 {
				w -= (w*w*w - 3*z*w + z*z) / (3*w*w - 3*z)
			}
			next := []float64{z * z * z, math.Pow(z, 1.5), math.Pow(z, 1.5)}[i]
			if math.Abs(w-start) > 0.03*next {
				t.Errorf("z = %g: root %d is %g, two terms give %g", z, i, w, start)
			}
		}
	}
}

func TestCircle(t *testing.T) {
	z := complex(0.1, 0)
	f := func(w complex128) complex128 { return cmplx.Exp(w) - 1 - w + z }
	df := func(w complex128) complex128 { return cmplx.Exp(w) - 1 }
	best := Circle(f, df, 2, 256, 1)
	for _, c := range []struct {
		N     int
		error float64
	}{{8, 1e-2}, {16, 1e-5}, {32, 1e-10}} {
		a := Circle(f, df, 2, c.N, 1)
		if e := cmplx.Abs(a[2] - best[2]); e > c.error {
			t.Errorf("N = %d: error %g", c.N, e)
		}
	}
	if e := cmplx.Abs(best[1] - (-2*z/3 + 4*z*z/135 + 8*z*z*z/8505)); e > 2e-8 {
		t.Errorf("a1 differs from three terms of the series by %g", e)
	}
	if e := cmplx.Abs(best[2] - (2*z - z*z/9)); e > 6e-8 {
		t.Errorf("a2 differs from three terms of the series by %g", e)
	}
	w := (cmplx.Sqrt(best[1]*best[1]-4*best[2]) - best[1]) / 2 // a zero of f
	if math.Abs(real(w)-0.0331847228) > 1e-9 || math.Abs(math.Abs(imag(w))-0.4447333076) > 1e-9 {
		t.Errorf("the zero is %v", w)
	}
}

// The smallest value of |e^w - 1 - w| on the circle |w| = 1 is 1/e.
func TestSmallest(t *testing.T) {
	m := math.Inf(1)
	for l := range 100000 {
		w := cmplx.Rect(1, 2*math.Pi*float64(l)/100000)
		m = min(m, cmplx.Abs(cmplx.Exp(w)-1-w))
	}
	if math.Abs(m-1/math.E) > 1e-9 || m < 3-math.E {
		t.Errorf("smallest value %g", m)
	}
}
