package stabilize

import (
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
)

func rats(a ...int64) []*big.Rat {
	r := make([]*big.Rat, len(a))
	for i, x := range a {
		r[i] = big.NewRat(x, 1)
	}
	return r
}

func samePoly(p, q []*big.Rat) bool {
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i].Cmp(q[i]) != 0 {
			return false
		}
	}
	return true
}

// The broom on the cart, eq:stbz-cart with lambda^2 = 981/100.
func cart() (a, b linsys.Rat) {
	a = linsys.Ints([][]int64{{0, 1, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 1}, {0, 0, 0, 0}})
	a[3][2].SetFrac64(981, 100)
	b = linsys.Ints([][]int64{{0}, {1}, {0}, {-1}})
	return a, b
}

// ex:stbz-cart-gains and chk:stbz-opening: the three rows of gains.
func TestCartGains(t *testing.T) {
	a, b := cart()
	for _, c := range []struct {
		p    []int64
		want [4][2]int64
	}{
		{[]int64{6, 13, 12, 4}, [4][2]int64{{400, 981}, {400, 327}, {2277661, 98100}, {2362, 327}}},
		{[]int64{8, 24, 32, 16}, [4][2]int64{{1600, 981}, {3200, 981}, {3476761, 98100}, {11048, 981}}},
		{[]int64{8, 32, 64, 64}, [4][2]int64{{6400, 981}, {6400, 981}, {4741561, 98100}, {14248, 981}}},
		{[]int64{12, 54, 108, 81}, [4][2]int64{{900, 109}, {1200, 109}, {785529, 10900}, {2508, 109}}},
	} {
		k, ok := Ackermann(a, b, rats(c.p...))
		if !ok {
			t.Fatal("the cart is controllable")
		}
		for j, w := range c.want {
			if k[0][j].Cmp(big.NewRat(w[0], w[1])) != 0 {
				t.Errorf("p = %v: k_%d = %s, want %d/%d", c.p, j+1, k[0][j], w[0], w[1])
			}
		}
		if got := linsys.CharPoly(ClosedLoop(a, b, k)); !samePoly(got, rats(c.p...)) {
			t.Errorf("p = %v: closed loop has %v", c.p, got)
		}
	}
}

// ex:stbz-double-integrator and chk:stbz-ackermann.
func TestDoubleIntegrator(t *testing.T) {
	a := linsys.Ints([][]int64{{0, 1}, {0, 0}})
	b := linsys.Ints([][]int64{{0}, {1}})
	for _, c := range []struct{ p, k []int64 }{{[]int64{2, 1}, []int64{-1, -2}}, {[]int64{2, 2}, []int64{-2, -2}}} {
		k, _ := Ackermann(a, b, rats(c.p...))
		if !linsys.EqualRat(k, linsys.Ints([][]int64{c.k})) {
			t.Errorf("p = %v: K = %v, want %v", c.p, k, c.k)
		}
	}
	if !linsys.EqualRat(PolyAt(rats(2, 1), a), linsys.Ints([][]int64{{1, 2}, {0, 1}})) {
		t.Error("p(A) differs from [[1, 2], [0, 1]]")
	}
	// n = 1: a = 3, b = 2 and the root -5 give K = -4.
	k, _ := Ackermann(linsys.Ints([][]int64{{3}}), linsys.Ints([][]int64{{2}}), rats(5))
	if k[0][0].Cmp(big.NewRat(-4, 1)) != 0 {
		t.Errorf("n = 1: K = %s, want -4", k[0][0])
	}
	// An uncontrollable pair is refused.
	if _, ok := Ackermann(linsys.Ints([][]int64{{1, 0}, {0, -1}}), linsys.Ints([][]int64{{1}, {0}}), rats(4, 4)); ok {
		t.Error("diag(1, -1) with b = e_1 is not controllable")
	}
}

// ex:stbz-heymann: A = 0, B = I, F = [[0, 0], [1, 0]] and k = (-3, -2).
func TestHeymann(t *testing.T) {
	a := linsys.NewRat(2, 2)
	bb := linsys.IdentityRat(2)
	f := linsys.Ints([][]int64{{0, 0}, {1, 0}})
	e1 := linsys.Ints([][]int64{{1}, {0}})
	af := ClosedLoop(a, bb, f)
	k, ok := Ackermann(af, e1, rats(3, 2))
	if !ok || !linsys.EqualRat(k, linsys.Ints([][]int64{{-3, -2}})) {
		t.Fatalf("k = %v, %v", k, ok)
	}
	kk := Add(f, linsys.MulRat(e1, k))
	if !linsys.EqualRat(kk, linsys.Ints([][]int64{{-3, -2}, {1, 0}})) {
		t.Errorf("K = %v", kk)
	}
	if got := linsys.CharPoly(ClosedLoop(a, bb, kk)); !samePoly(got, rats(3, 2)) {
		t.Errorf("closed loop has %v", got)
	}
}

// ex:stbz-separation-double: the double integrator with y = x_1, K = (-1, -2)
// and L = (4, 4) gives (s + 1)^2 (s + 2)^2.
func TestSeparation(t *testing.T) {
	a := linsys.Ints([][]int64{{0, 1}, {0, 0}})
	b := linsys.Ints([][]int64{{0}, {1}})
	c := linsys.Ints([][]int64{{1, 0}})
	k := linsys.Ints([][]int64{{-1, -2}})
	l := linsys.Ints([][]int64{{4}, {4}})
	got := Monic(linsys.CharPoly(ObserverLoop(a, b, c, k, l)))
	ctrl := Monic(linsys.CharPoly(ClosedLoop(a, b, k)))
	obs := Monic(linsys.CharPoly(Add(a, Neg(linsys.MulRat(l, c)))))
	if !samePoly(got, PolyMul(ctrl, obs)) || !samePoly(got, rats(1, 6, 13, 12, 4)) {
		t.Errorf("loop polynomial %v, product %v", got, PolyMul(ctrl, obs))
	}
}

// ex:stbz-kleinman-double: K = -(6/T^2, 4/T); and a scalar a with B = 1
// gives A + BK = -a coth(aT).
func TestKleinmanBass(t *testing.T) {
	a := linsys.Matrix{{0, 1}, {0, 0}}
	b := linsys.Matrix{{0}, {1}}
	for _, T := range []float64{1, 2} {
		k := KleinmanBass(a, b, T)
		if math.Abs(k[0][0]+6/(T*T)) > 1e-9 || math.Abs(k[0][1]+4/T) > 1e-9 {
			t.Errorf("T = %g: K = %v", T, k[0])
		}
	}
	for _, s := range []float64{1, -0.5} {
		k := KleinmanBass(linsys.Matrix{{s}}, linsys.Matrix{{1}}, 1)
		if got, want := s+k[0][0], -s/math.Tanh(s); math.Abs(got-want) > 1e-9 {
			t.Errorf("a = %g: a + K = %g, want %g", s, got, want)
		}
	}
}

// ex:stbz-room: x tends to r and z to d - 2r for three disturbances.
func TestRoom(t *testing.T) {
	for _, d := range []float64{0, 1, -2} {
		x, z := Room(d, 0.5, 30, 1e-3)
		if math.Abs(x-0.5) > 1e-6 || math.Abs(z-(d-1)) > 1e-6 {
			t.Errorf("d = %g: x = %g, z = %g", d, x, z)
		}
	}
}
