package skew

import (
	"math/rand/v2"
	"testing"
)

var z = Zp{P}

type poly = Poly[int64]
type pp = Poly[Poly[int64]]

func rnd() *rand.Rand { return rand.New(rand.NewPCG(7, 11)) }

func randK(r *rand.Rand, deg int) poly {
	p := make(poly, r.IntN(deg+1)+1)
	for i := range p {
		p[i] = int64(r.IntN(7)) - 3
	}
	return Kx(z).trim(p)
}

func randOver(o Ore[Poly[int64]], r *rand.Rand, deg int) pp {
	p := make(pp, r.IntN(deg+1)+1)
	for i := range p {
		p[i] = randK(r, deg)
	}
	return o.trim(p)
}

func assoc[T any](t *testing.T, name string, o Ore[T], a, b, c Poly[T]) {
	t.Helper()
	if !Equal[Poly[T]](o, o.Mul(o.Mul(a, b), c), o.Mul(a, o.Mul(b, c))) {
		t.Errorf("%s: (ab)c != a(bc)", name)
	}
}

func rings() map[string]Ore[Poly[int64]] {
	q3 := z.ElementOfOrder(3)
	return map[string]Ore[Poly[int64]]{
		"plane q=2":     Plane(z, 2),
		"plane q=-1":    Plane(z, -1),
		"plane q=1":     Plane(z, 1),
		"plane order 3": Plane(z, q3),
		"qweyl q=3":     QWeyl(z, 3),
		"qweyl q=0":     QWeyl(z, 0),
		"weyl A1":       QWeyl(z, 1),
		"shift":         Shift(z),
		"square":        Square(z),
		"qweyl order 3": QWeyl(z, q3),
	}
}

// The operator X on R[t] and left multiplication L_r satisfy X L_r = L_sigma(r) X + L_delta(r) (Section 7.2).
func TestOperatorRule(t *testing.T) {
	r := rnd()
	for name, o := range rings() {
		k := o.R.(Ore[int64])
		for range 20 {
			c, f := randK(r, 3), randOver(o, r, 3)
			lhs := o.XTimes(o.leftScale(c, f))
			rhs := o.leftScale(o.Sigma(c), o.XTimes(f))
			if o.Delta != nil {
				rhs = o.Add(rhs, o.leftScale(o.Delta(c), f))
			}
			if !Equal[pp](o, lhs, rhs) {
				t.Fatalf("%s: X L_r != L_sigma(r) X + L_delta(r)", name)
			}
		}
		// X^i applied to 1 is t^i.
		v := o.One()
		for i := 1; i <= 5; i++ {
			v = o.XTimes(v)
			if !Equal[pp](o, v, o.Monomial(k.One(), i)) {
				t.Fatalf("%s: X^%d(1) != t^%d", name, i, i)
			}
		}
	}
}

// With sigma(x) = 2x and the ordinary derivative as delta, the rule x r = sigma(r) x + delta(r) is not
// associative: delta is not a sigma-derivation.
func TestWrongDerivation(t *testing.T) {
	k := Kx(z)
	s := Subst(k, k.Monomial(2, 1))
	bad := Ore[poly]{R: k, Sigma: s, Delta: OrdinaryDerivative(k, k.One())}
	x := bad.X()
	tt := bad.Const(k.X())
	if Equal[pp](bad, bad.Mul(bad.Mul(x, tt), tt), bad.Mul(x, bad.Mul(tt, tt))) {
		t.Fatal("the wrong derivation gave an associative product")
	}
	good := QWeyl(z, 2)
	assoc(t, "qweyl q=2", good, good.X(), tt, tt)
	// The right sigma-derivation rule delta(rs) = delta(r) sigma(s) + r delta(s) with x r = sigma(r) x + delta(r)
	// gives delta(t^2) = 2 t + ... in general; for sigma(t) = 2t, delta(t) = 1 the left rule gives (1 + 2) t.
	d2 := SigmaDerivation(k, s, k.One())(k.Monomial(1, 2))
	if !Equal[poly](k, d2, k.Monomial(3, 1)) {
		t.Fatalf("delta(t^2) = %v, want 3t", d2)
	}
}

func TestAssociativity(t *testing.T) {
	r := rnd()
	for name, o := range rings() {
		for range 15 {
			assoc(t, name, o, randOver(o, r, 3), randOver(o, r, 3), randOver(o, r, 3))
		}
	}
	a1, _, a2 := WeylTwo(z)
	_ = a1
	gens := weylTwoGens(a2)
	for range 10 {
		var e [3]A2Elem
		for j := range e {
			e[j] = a2.One()
			for range 3 {
				e[j] = a2.Mul(e[j], a2.Add(gens[r.IntN(4)], a2.Const(a2.R.One())))
			}
		}
		assoc(t, "A2", a2, e[0], e[1], e[2])
	}
}

// weylTwoGens returns x_1, d_1, x_2, d_2 in A_2 = A_1[x_2][d_2; d/dx_2].
func weylTwoGens(a2 Ore[BElem]) [4]A2Elem {
	b := a2.R.(Ore[A1Elem])
	a1 := b.R.(Ore[Poly[int64]])
	k := a1.R.(Ore[int64])
	x1 := a2.Const(b.Const(a1.Const(k.X())))
	d1 := a2.Const(b.Const(a1.X()))
	x2 := a2.Const(b.X())
	d2 := a2.X()
	return [4]A2Elem{x1, d1, x2, d2}
}

func TestWeylTwo(t *testing.T) {
	_, _, a2 := WeylTwo(z)
	g := weylTwoGens(a2)
	one := a2.One()
	for i := range 4 {
		for j := range 4 {
			br := Bracket[A2Elem](a2, g[i], g[j])
			want := a2.Zero()
			switch {
			case i == 1 && j == 0, i == 3 && j == 2:
				want = one
			case i == 0 && j == 1, i == 2 && j == 3:
				want = a2.Neg(one)
			}
			if !Equal[A2Elem](a2, br, want) {
				t.Errorf("[g%d, g%d] is wrong", i, j)
			}
		}
	}
}

func TestQuantumPlane(t *testing.T) {
	for _, q := range []int64{2, -1, 1, 5} {
		o := Plane(z, q)
		x, y := PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
		if !Equal[pp](o, o.Mul(y, x), PlaneMono(o, q, 1, 1)) {
			t.Fatalf("q = %d: y x != q x y", q)
		}
		// y^2 x^2 = q^4 x^2 y^2, and y^b x^a = q^(ab) x^a y^b.
		for a := range 4 {
			for b := range 4 {
				lhs := o.Mul(Pow[pp](o, y, b), Pow[pp](o, x, a))
				if !Equal[pp](o, lhs, PlaneMono(o, z.PowInt(q, int64(a*b)), a, b)) {
					t.Fatalf("q = %d: y^%d x^%d is wrong", q, b, a)
				}
			}
		}
		sq := Pow[pp](o, o.Add(x, y), 2)
		want := o.Add(o.Add(PlaneMono(o, 1, 2, 0), PlaneMono(o, 1+q, 1, 1)), PlaneMono(o, 1, 0, 2))
		if !Equal[pp](o, sq, want) {
			t.Fatalf("q = %d: (x + y)^2 is wrong", q)
		}
		// x y = y x exactly when q = 1.
		if Equal[pp](o, o.Mul(x, y), o.Mul(y, x)) != (q == 1) {
			t.Fatalf("q = %d: x y = y x is %v", q, q != 1)
		}
	}
}

func binomCheck(o Ore[Poly[int64]], zz Zp, q int64, n int, reversed bool, qq int64) bool {
	x, y := PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
	lhs := Pow[pp](o, o.Add(x, y), n)
	var rhs pp
	for i := 0; i <= n; i++ {
		c := GaussBinom(n, i).Eval(zz, qq)
		var m pp
		if reversed {
			m = o.Mul(Pow[pp](o, y, n-i), Pow[pp](o, x, i))
		} else {
			m = o.Mul(Pow[pp](o, x, i), Pow[pp](o, y, n-i))
		}
		rhs = o.Add(rhs, o.leftScale(o.R.(Ore[int64]).Const(c), m))
	}
	return Equal[pp](o, lhs, rhs)
}

// (x + y)^n = sum_i [n, i]_q x^i y^(n-i) when y x = q x y, for n <= 8 (Section 7.6).
func TestBinomial(t *testing.T) {
	qs := []int64{1, -1, 2, 3, z.ElementOfOrder(3), z.ElementOfOrder(4), 0}
	for _, q := range qs {
		o := Plane(z, q)
		for n := 0; n <= 8; n++ {
			if !binomCheck(o, z, q, n, false, q) {
				t.Errorf("q = %d, n = %d: the binomial formula fails", q, n)
			}
		}
		if q != 1 && q != -1 && q != 0 {
			if binomCheck(o, z, q, 2, false, z.Inv(q)) {
				t.Errorf("q = %d: the formula with q^(-1) was accepted", q)
			}
			if binomCheck(o, z, q, 2, true, q) {
				t.Errorf("q = %d: the formula in the order y^(n-i) x^i was accepted", q)
			}
		}
	}
	// Small characteristics: F_2 with q = 1 = -1, F_3 with q = -1.
	for _, c := range []struct{ p, q int64 }{{2, 1}, {3, -1}, {5, 2}, {7, 3}} {
		zz := Zp{c.p}
		o := Plane(zz, c.q)
		for n := 0; n <= 8; n++ {
			if !binomCheck(o, zz, c.q, n, false, zz.Of(c.q)) {
				t.Errorf("p = %d, q = %d, n = %d: the binomial formula fails", c.p, c.q, n)
			}
		}
	}
}

// [n, i]_q [i]_q! [n-i]_q! = [n]_q! as polynomials, and the other recursion [n, i] = q^(n-i) [n-1, i-1] + [n-1, i].
func TestGaussIdentities(t *testing.T) {
	for n := 0; n <= 9; n++ {
		for i := 0; i <= n; i++ {
			lhs := qmul(qmul(GaussBinom(n, i), QFact(i)), QFact(n-i))
			if !qeq(lhs, QFact(n)) {
				t.Fatalf("[%d, %d] [%d]! [%d]! != [%d]!", n, i, i, n-i, n)
			}
			if n >= 1 && i >= 1 && i <= n-1 {
				other := qadd(qshift(GaussBinom(n-1, i-1), n-i), GaussBinom(n-1, i))
				if !qeq(other, GaussBinom(n, i)) {
					t.Fatalf("the second recursion fails at n = %d, i = %d", n, i)
				}
				wrong := qadd(qshift(GaussBinom(n-1, i-1), i), GaussBinom(n-1, i))
				if n >= 3 && i != n-i && qeq(wrong, GaussBinom(n, i)) {
					t.Fatalf("a wrong recursion was accepted at n = %d, i = %d", n, i)
				}
			}
		}
	}
	// [3, 1] = 1 + q + q^2 and [4, 2] = 1 + q + 2q^2 + q^3 + q^4.
	if !qeq(GaussBinom(3, 1), QPoly{1, 1, 1}) || !qeq(GaussBinom(4, 2), QPoly{1, 1, 2, 1, 1}) {
		t.Fatal("wrong small Gaussian binomials")
	}
	// At q = 1 the Gaussian binomials are the ordinary ones.
	if GaussBinom(8, 3).Eval(z, 1) != 56 {
		t.Fatal("[8, 3] at q = 1 is not 56")
	}
}

func qeq(a, b QPoly) bool {
	a, b = qadd(a, nil), qadd(b, nil)
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// For q of order l >= 2 the middle Gaussian binomials vanish and (x + y)^l = x^l + y^l.
func TestRootOfUnity(t *testing.T) {
	for _, l := range []int{2, 3, 4} {
		q := z.ElementOfOrder(l)
		if q == 0 || z.OrderAtMost(q, l) != l {
			t.Fatalf("no element of order %d", l)
		}
		for i := 1; i < l; i++ {
			if v := GaussBinom(l, i).Eval(z, q); v != 0 {
				t.Errorf("l = %d: [l, %d]_q = %d", l, i, v)
			}
			if v := QInt(i).Eval(z, q); v == 0 {
				t.Errorf("l = %d: [%d]_q = 0", l, i)
			}
		}
		if QInt(l).Eval(z, q) != 0 {
			t.Errorf("l = %d: [l]_q != 0", l)
		}
		o := Plane(z, q)
		x, y := PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
		if !Equal[pp](o, Pow[pp](o, o.Add(x, y), l), o.Add(Pow[pp](o, x, l), Pow[pp](o, y, l))) {
			t.Errorf("l = %d: (x + y)^l != x^l + y^l", l)
		}
		// For n = l + 1 the identity does not hold.
		if Equal[pp](o, Pow[pp](o, o.Add(x, y), l+1), o.Add(Pow[pp](o, x, l+1), Pow[pp](o, y, l+1))) {
			t.Errorf("l = %d: (x + y)^(l+1) = x^(l+1) + y^(l+1)", l)
		}
	}
	// q = 2 has large order: (x + y)^3 has the middle coefficient 1 + 2 + 4 = 7.
	o := Plane(z, 2)
	x, y := PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
	if PlaneCoeff(o, Pow[pp](o, o.Add(x, y), 3), 1, 2) != 7 {
		t.Error("the coefficient of x y^2 in (x + y)^3 for q = 2 is not 7")
	}
	// q = -1: (x + y)^3 = x^3 + x^2 y + x y^2 + y^3, since [3, 1]_(-1) = 1.
	o = Plane(z, -1)
	x, y = PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
	c := Pow[pp](o, o.Add(x, y), 3)
	for i := 0; i <= 3; i++ {
		if PlaneCoeff(o, c, i, 3-i) != 1 {
			t.Errorf("q = -1: coefficient of x^%d y^%d in (x + y)^3 is not 1", i, 3-i)
		}
	}
}

// The center of the quantum plane in degrees at most D, by linear algebra: the kernel of f -> ([x, f], [y, f]).
func centerKernel(o Ore[Poly[int64]], d int) [][]int64 {
	x, y := PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
	idx := func(i, j int) int { return i*(d+2) + j }
	rows := 2 * (d + 2) * (d + 2)
	cols := (d + 1) * (d + 1)
	m := make([][]int64, rows)
	for i := range m {
		m[i] = make([]int64, cols)
	}
	for i := 0; i <= d; i++ {
		for j := 0; j <= d; j++ {
			c := i*(d+1) + j
			f := PlaneMono(o, 1, i, j)
			bx, by := Bracket[pp](o, x, f), Bracket[pp](o, y, f)
			for a := 0; a <= d+1; a++ {
				for b := 0; b <= d+1; b++ {
					m[idx(a, b)][c] = PlaneCoeff(o, bx, a, b)
					m[(d+2)*(d+2)+idx(a, b)][c] = PlaneCoeff(o, by, a, b)
				}
			}
		}
	}
	return NullSpace(z, m, cols)
}

func TestCenter(t *testing.T) {
	const d = 8
	for _, l := range []int{1, 2, 3, 4} {
		q := z.ElementOfOrder(l)
		if l == 1 {
			q = 1
		}
		ker := centerKernel(Plane(z, q), d)
		want := (d/l + 1) * (d/l + 1)
		if len(ker) != want {
			t.Errorf("l = %d: center has dimension %d in degrees <= %d, want %d", l, len(ker), d, want)
		}
		// Each kernel vector lives on monomials x^i y^j with l | i and l | j.
		for _, v := range ker {
			for c, e := range v {
				i, j := c/(d+1), c%(d+1)
				if e != 0 && (i%l != 0 || j%l != 0) {
					t.Errorf("l = %d: central element with the monomial x^%d y^%d", l, i, j)
				}
			}
		}
	}
	// q = 2 has order above 2d in F_P, so in these degrees the center is k.
	if z.OrderAtMost(2, 2*d) != 0 {
		t.Fatal("2 has small order")
	}
	if ker := centerKernel(Plane(z, 2), d); len(ker) != 1 {
		t.Errorf("q = 2: center has dimension %d, want 1", len(ker))
	}
	// A false claim is refused: for l = 3 the monomial x^3 y is not central.
	o := Plane(z, z.ElementOfOrder(3))
	// [y, x^3 y] = 0 since q^3 = 1, but [x, x^3 y] is not 0.
	if !Equal[pp](o, Bracket[pp](o, PlaneMono(o, 1, 0, 1), PlaneMono(o, 1, 3, 1)), o.Zero()) {
		t.Error("[y, x^3 y] != 0")
	}
	if Equal[pp](o, Bracket[pp](o, PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 3, 1)), o.Zero()) {
		t.Error("x^3 y commutes with x for q of order 3")
	}
}

// q = -1: x^i y^j = (x^(2a) y^(2b)) (x^e y^f) with i = 2a + e, j = 2b + f, so 1, x, y, x y is a basis over k[x^2, y^2].
func TestMinusOne(t *testing.T) {
	o := Plane(z, -1)
	for i := range 7 {
		for j := range 7 {
			c := PlaneMono(o, 1, 2*(i/2), 2*(j/2))
			b := PlaneMono(o, 1, i%2, j%2)
			if !Equal[pp](o, o.Mul(c, b), PlaneMono(o, 1, i, j)) {
				t.Fatalf("x^%d y^%d is not the product", i, j)
			}
		}
	}
	// In characteristic 2, q = -1 = 1 and the plane is commutative.
	o2 := Plane(Zp{2}, -1)
	if !Equal[pp](o2, Bracket[pp](o2, PlaneMono(o2, 1, 1, 0), PlaneMono(o2, 1, 0, 1)), o2.Zero()) {
		t.Fatal("characteristic 2: x y != y x")
	}
}

// The maps x -> a x, y -> b y keep y x = q x y; the swap of x and y keeps it exactly when q^2 = 1.
func TestAutomorphisms(t *testing.T) {
	for _, q := range []int64{2, -1, 1, z.ElementOfOrder(4)} {
		o := Plane(z, q)
		a, b := int64(3), int64(5)
		ax, by := PlaneMono(o, a, 1, 0), PlaneMono(o, b, 0, 1)
		if !Equal[pp](o, o.Mul(by, ax), o.leftScale(o.R.(Ore[int64]).Const(q), o.Mul(ax, by))) {
			t.Errorf("q = %d: the scaling is not a homomorphism", q)
		}
		// Swap: the images of x, y are y, x; the relation needs x y = q y x.
		x, y := PlaneMono(o, 1, 1, 0), PlaneMono(o, 1, 0, 1)
		ok := Equal[pp](o, o.Mul(x, y), o.leftScale(o.R.(Ore[int64]).Const(q), o.Mul(y, x)))
		if ok != z.Eq(z.Mul(q, q), 1) {
			t.Errorf("q = %d: the swap test gave %v", q, ok)
		}
	}
}

func TestTorus(t *testing.T) {
	r := rnd()
	for _, q := range []int64{2, -1, z.ElementOfOrder(3), 1} {
		tor := Torus{z, q}
		rand3 := func() TElem {
			f := TElem{}
			for range 4 {
				f = tor.Add(f, tor.Mono(int64(r.IntN(5)+1), r.IntN(5)-2, r.IntN(5)-2))
			}
			return f
		}
		for range 10 {
			a, b, c := rand3(), rand3(), rand3()
			if !tor.Equal(tor.Mul(tor.Mul(a, b), c), tor.Mul(a, tor.Mul(b, c))) {
				t.Fatalf("q = %d: the torus is not associative", q)
			}
		}
		x, xi := tor.Mono(1, 1, 0), tor.Mono(1, -1, 0)
		y, yi := tor.Mono(1, 0, 1), tor.Mono(1, 0, -1)
		if !tor.Equal(tor.Mul(x, xi), tor.Mono(1, 0, 0)) || !tor.Equal(tor.Mul(yi, y), tor.Mono(1, 0, 0)) {
			t.Fatal("x or y is not a unit")
		}
		if !tor.Equal(tor.Mul(y, x), tor.Mono(q, 1, 1)) {
			t.Fatal("y x != q x y in the torus")
		}
		// Conjugation: x m x^(-1) = q^(-b) m and y m y^(-1) = q^a m for m = x^a y^b.
		for a := -2; a <= 2; a++ {
			for b := -2; b <= 2; b++ {
				m := tor.Mono(1, a, b)
				if !tor.Equal(tor.Mul(tor.Mul(x, m), xi), tor.Mono(z.PowInt(q, int64(-b)), a, b)) {
					t.Fatalf("q = %d: x m x^(-1) is wrong for (%d, %d)", q, a, b)
				}
				if !tor.Equal(tor.Mul(tor.Mul(y, m), yi), tor.Mono(z.PowInt(q, int64(a)), a, b)) {
					t.Fatalf("q = %d: y m y^(-1) is wrong for (%d, %d)", q, a, b)
				}
			}
		}
		// The step of the proof: f - q^b0 x f x^(-1) has no term at (a0, b0) and keeps the terms with b != b0.
		f := tor.Add(tor.Add(tor.Mono(1, 0, 0), tor.Mono(1, 1, 1)), tor.Mono(1, -1, 2))
		g := tor.Add(f, tor.Scale(-1, tor.Scale(z.PowInt(q, 0), tor.Mul(tor.Mul(x, f), xi))))
		if _, ok := g[[2]int{0, 0}]; ok {
			t.Fatal("the term at (0, 0) did not cancel")
		}
		if q == 2 && len(g) != 2 {
			t.Fatalf("q = 2: the step left %d terms, want 2", len(g))
		}
	}
}

// The matrices X = diag(1, q^(-1), ..., q^(-(l-1))) and the cyclic shift Y satisfy Y X = q X Y and X^l = Y^l = 1.
func TestTorusMatrices(t *testing.T) {
	for _, l := range []int{1, 2, 3, 4} {
		q := int64(1)
		if l > 1 {
			q = z.ElementOfOrder(l)
		}
		X, Y := torusMatrices(q, l)
		if !meq(mmul(Y, X), mscale(q, mmul(X, Y))) {
			t.Errorf("l = %d: Y X != q X Y", l)
		}
		if l >= 3 && meq(mmul(X, Y), mscale(q, mmul(Y, X))) {
			t.Errorf("l = %d: the wrong order X Y = q Y X was accepted", l)
		}
		if !meq(mpow(X, l), ident(l)) || !meq(mpow(Y, l), ident(l)) {
			t.Errorf("l = %d: X^l or Y^l is not 1", l)
		}
		// Y^b X^c = q^(bc) X^c Y^b for b, c in 0..l.
		for b := 0; b <= l; b++ {
			for c := 0; c <= l; c++ {
				if !meq(mmul(mpow(Y, b), mpow(X, c)), mscale(z.PowInt(q, int64(b*c)), mmul(mpow(X, c), mpow(Y, b)))) {
					t.Errorf("l = %d: Y^%d X^%d is wrong", l, b, c)
				}
			}
		}
	}
}

func torusMatrices(q int64, l int) (X, Y [][]int64) {
	X, Y = make([][]int64, l), make([][]int64, l)
	for i := range l {
		X[i], Y[i] = make([]int64, l), make([]int64, l)
	}
	for i := range l {
		X[i][i] = z.PowInt(q, int64(-i))
		Y[(i+1)%l][i] = 1
	}
	return X, Y
}

func ident(l int) [][]int64 {
	m := make([][]int64, l)
	for i := range l {
		m[i] = make([]int64, l)
		m[i][i] = 1
	}
	return m
}

func mmul(a, b [][]int64) [][]int64 {
	n := len(a)
	c := make([][]int64, n)
	for i := range n {
		c[i] = make([]int64, n)
		for j := range n {
			for k := range n {
				c[i][j] = z.Add(c[i][j], z.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return c
}

func mscale(s int64, a [][]int64) [][]int64 {
	c := make([][]int64, len(a))
	for i := range a {
		c[i] = make([]int64, len(a))
		for j := range a {
			c[i][j] = z.Mul(s, a[i][j])
		}
	}
	return c
}

func mpow(a [][]int64, n int) [][]int64 {
	c := ident(len(a))
	for range n {
		c = mmul(c, a)
	}
	return c
}

func meq(a, b [][]int64) bool {
	for i := range a {
		for j := range a {
			if !z.Eq(a[i][j], b[i][j]) {
				return false
			}
		}
	}
	return true
}

func TestQuantumWeyl(t *testing.T) {
	for _, q := range []int64{2, 3, -1, z.ElementOfOrder(3), 0, 1} {
		o := QWeyl(z, q)
		k := o.R.(Ore[int64])
		x, y := o.Const(k.X()), o.X()
		one := o.One()
		if !Equal[pp](o, Sub[pp](o, o.Mul(y, x), o.leftScale(k.Const(q), o.Mul(x, y))), one) {
			t.Fatalf("q = %d: y x - q x y != 1", q)
		}
		zz := Sub[pp](o, o.Mul(y, x), o.Mul(x, y))
		if !Equal[pp](o, zz, o.Add(one, o.leftScale(k.Const(q-1), o.Mul(x, y)))) {
			t.Fatalf("q = %d: y x - x y != 1 + (q - 1) x y", q)
		}
		if !Equal[pp](o, o.Mul(y, zz), o.leftScale(k.Const(q), o.Mul(zz, y))) {
			t.Fatalf("q = %d: y z != q z y", q)
		}
		if !Equal[pp](o, o.Mul(zz, x), o.leftScale(k.Const(q), o.Mul(x, zz))) {
			t.Fatalf("q = %d: z x != q x z", q)
		}
		if q != 1 && q != -1 && Equal[pp](o, o.Mul(zz, y), o.leftScale(k.Const(q), o.Mul(y, zz))) {
			t.Fatalf("q = %d: the wrong rule z y = q y z was accepted", q)
		}
		// delta(x^n) = [n]_q x^(n-1).
		for n := 1; n <= 6; n++ {
			if !Equal[poly](k, o.Delta(k.Monomial(1, n)), k.Monomial(QInt(n).Eval(z, q), n-1)) {
				t.Fatalf("q = %d: delta(x^%d) is wrong", q, n)
			}
		}
		if q == 0 {
			// z x = 0 and y z = 0, with z = 1 - x y != 0.
			if !o.IsZero(o.Mul(zz, x)) || !o.IsZero(o.Mul(y, zz)) || o.IsZero(zz) {
				t.Fatal("q = 0: z x or y z is not 0")
			}
			// z is idempotent.
			if !Equal[pp](o, o.Mul(zz, zz), zz) {
				t.Fatal("q = 0: z^2 != z")
			}
		}
	}
}

// In R[x; delta] the coefficients of x^n r are r, n delta(r), ... (Section 7.7), here for A_1 = k[x][d; d/dx].
func TestLeibniz(t *testing.T) {
	o := QWeyl(z, 1)
	k := o.R.(Ore[int64])
	r := rnd()
	for range 20 {
		c := randK(r, 4)
		for n := 1; n <= 5; n++ {
			p := o.Mul(o.Monomial(k.One(), n), o.Const(c))
			nd := k.Mul(k.Const(int64(n)), o.Delta(c))
			if !Equal[poly](k, o.Coeff(p, n), c) || !Equal[poly](k, o.Coeff(p, n-1), nd) {
				t.Fatalf("x^%d r has the wrong top coefficients", n)
			}
		}
	}
}

// The inner sigma-derivation delta(r) = a r - sigma(r) a: then (x - a) r = sigma(r) (x - a).
func TestInnerChange(t *testing.T) {
	k := Kx(z)
	s := Subst(k, k.Monomial(2, 1))
	a := k.Add(k.X(), k.One())
	inner := func(f poly) poly { return Sub[poly](k, k.Mul(a, f), k.Mul(s(f), a)) }
	o := Ore[poly]{R: k, Sigma: s, Delta: inner}
	r := rnd()
	xa := Sub[pp](o, o.X(), o.Const(a))
	for range 10 {
		c := randK(r, 4)
		if !Equal[pp](o, o.Mul(xa, o.Const(c)), o.Mul(o.Const(s(c)), xa)) {
			t.Fatal("(x - a) r != sigma(r) (x - a)")
		}
		assoc(t, "inner", o, randOver(o, r, 2), randOver(o, r, 2), randOver(o, r, 2))
	}
	// The other sign is refused: (x + a) r != sigma(r) (x + a) for r = t.
	xp := o.Add(o.X(), o.Const(a))
	if Equal[pp](o, o.Mul(xp, o.Const(k.X())), o.Mul(o.Const(s(k.X())), xp)) {
		t.Fatal("x + a was accepted")
	}
}

func TestShiftAndDomain(t *testing.T) {
	o := Shift(z)
	k := o.R.(Ore[int64])
	y, x := o.Const(k.X()), o.X()
	if !Equal[pp](o, o.Mul(x, y), o.Mul(o.Add(y, o.One()), x)) {
		t.Fatal("x y != (y + 1) x")
	}
	r := rnd()
	for name, oo := range rings() {
		if name == "qweyl q=0" {
			continue // sigma(x) = 0 is not injective
		}
		for range 20 {
			a, b := randOver(oo, r, 3), randOver(oo, r, 3)
			if oo.IsZero(a) || oo.IsZero(b) {
				continue
			}
			ab := oo.Mul(a, b)
			if oo.Deg(ab) != oo.Deg(a)+oo.Deg(b) {
				t.Fatalf("%s: deg(ab) != deg a + deg b", name)
			}
		}
	}
	// With sigma(x) = 0 the degree can drop: y x = 1 has degree 0, while deg y + deg x = 1.
	o0 := QWeyl(z, 0)
	k0 := o0.R.(Ore[int64])
	if o0.Deg(o0.Mul(o0.X(), o0.Const(k0.X()))) != 0 {
		t.Fatal("q = 0: y x does not have degree 0")
	}
}

// In k[y][x; sigma] with sigma(y) = y^2, the coefficient of x^n in c y x^i (i < n) lies in (y^2).
func TestSquareNotNoetherian(t *testing.T) {
	o := Square(z)
	k := o.R.(Ore[int64])
	r := rnd()
	y := o.Const(k.X())
	for range 30 {
		c := randOver(o, r, 3)
		for i := range 3 {
			p := o.Mul(o.Mul(c, y), o.Monomial(k.One(), i))
			for n := i + 1; n <= o.Deg(p); n++ {
				cf := o.Coeff(p, n)
				if !k.IsZero(cf) && (!k.R.IsZero(k.Coeff(cf, 0)) || !k.R.IsZero(k.Coeff(cf, 1))) {
					t.Fatalf("coefficient of x^%d in c y x^%d is not in (y^2)", n, i)
				}
			}
		}
	}
	// With sigma(y) = y + 1 (onto) the claim fails: x y has the coefficient y + 1 at x^1.
	s := Shift(z)
	p := s.Mul(s.X(), s.Const(k.X()))
	if cf := s.Coeff(p, 1); k.R.IsZero(k.Coeff(cf, 0)) {
		t.Fatal("the shift algebra gave a coefficient in (y^2)")
	}
}

// R = F_p[y]/(y^p) with delta = d/dy: R is delta-simple, delta is not inner, and x^p is central in R[x; delta].
func TestCharP(t *testing.T) {
	for _, p := range []int64{2, 3, 5, 7} {
		tr := Trunc{Zp{p}, int(p)}
		o := DerivationOver[[]int64](tr, tr.D)
		y := o.Const(tr.Y(1))
		xp := o.Monomial(tr.One(), int(p))
		if !Equal[Poly[[]int64]](o, o.Mul(xp, y), o.Mul(y, xp)) {
			t.Errorf("p = %d: x^p does not commute with y", p)
		}
		xq := o.Monomial(tr.One(), int(p)-1)
		if p > 1 && Equal[Poly[[]int64]](o, o.Mul(xq, y), o.Mul(y, xq)) {
			t.Errorf("p = %d: x^(p-1) commutes with y", p)
		}
		// delta(y^m) = m y^(m-1) is not in (y^m) for 1 <= m <= p - 1.
		for m := 1; m < int(p); m++ {
			d := tr.D(tr.Y(m))
			if len(d) != m || tr.Z.IsZero(d[m-1]) {
				t.Errorf("p = %d: delta(y^%d) lies in (y^%d)", p, m, m)
			}
		}
		// y^p = 0 in R.
		if !tr.IsZero(tr.Y(int(p))) {
			t.Errorf("p = %d: y^p != 0", p)
		}
		// delta is a derivation: delta(ab) = a delta(b) + delta(a) b on monomials.
		for i := range int(p) {
			for j := range int(p) {
				a, b := tr.Y(i), tr.Y(j)
				if !Equal[[]int64](tr, tr.D(tr.Mul(a, b)), tr.Add(tr.Mul(a, tr.D(b)), tr.Mul(tr.D(a), b))) {
					t.Errorf("p = %d: Leibniz fails", p)
				}
			}
		}
	}
}

func TestZeroRing(t *testing.T) {
	o := Plane(Zp{1}, 2)
	if !o.IsZero(o.One()) || !o.IsZero(o.X()) {
		t.Fatal("over the zero ring 1 or y is not 0")
	}
	if Plane(Zp{2}, 1).IsZero(Plane(Zp{2}, 1).One()) {
		t.Fatal("over F_2 the element 1 is 0")
	}
}

// C[t; conj]: (t + i)^2 = t^2 - 1, t^2 + 1 = (t + i)(t + i) + 2, the center is R[t^2], and division on both sides.
func TestConj(t *testing.T) {
	o := ConjPoly()
	F := QI{}
	tt := o.X()
	i := o.Const(G(0, 1))
	ti := o.Add(tt, i)
	if !Equal[Poly[GaussRat]](o, o.Mul(ti, ti), o.Add(o.Mul(tt, tt), o.Const(G(-1, 0)))) {
		t.Fatal("(t + i)^2 != t^2 - 1")
	}
	tmi := Sub[Poly[GaussRat]](o, tt, i)
	if !Equal[Poly[GaussRat]](o, o.Mul(tmi, tmi), o.Add(o.Mul(tt, tt), o.Const(G(-1, 0)))) {
		t.Fatal("(t - i)^2 != t^2 - 1")
	}
	t2 := o.Mul(tt, tt)
	if !Equal[Poly[GaussRat]](o, o.Mul(t2, i), o.Mul(i, t2)) || Equal[Poly[GaussRat]](o, o.Mul(tt, i), o.Mul(i, tt)) {
		t.Fatal("t^2 is not central, or t commutes with i")
	}
	f := o.Add(t2, o.One())
	q, r := LeftDivide[GaussRat](o, F, f, ti)
	if !Equal[Poly[GaussRat]](o, q, ti) || !Equal[Poly[GaussRat]](o, r, o.Const(G(2, 0))) {
		t.Fatalf("t^2 + 1 = q (t + i) + r with q = %v, r = %v", q, r)
	}
	// The worked example: t^3 = (t^2 - i t + 1)(t + i) - i = (t + i)(t^2 + i t + 1) - i.
	t3 := o.Mul(t2, tt)
	q, r = LeftDivide[GaussRat](o, F, t3, ti)
	wantL := o.Add(o.Add(t2, o.Monomial(G(0, -1), 1)), o.One())
	if !Equal[Poly[GaussRat]](o, q, wantL) || !Equal[Poly[GaussRat]](o, r, o.Const(G(0, -1))) {
		t.Fatalf("left division of t^3 by t + i: q = %v, r = %v", q, r)
	}
	q2, r2 := RightDivide[GaussRat](o, F, Conj, t3, ti)
	wantR := o.Add(o.Add(t2, o.Monomial(G(0, 1), 1)), o.One())
	if !Equal[Poly[GaussRat]](o, q2, wantR) || !Equal[Poly[GaussRat]](o, r2, o.Const(G(0, -1))) {
		t.Fatalf("right division of t^3 by t + i: q = %v, r = %v", q2, r2)
	}
	// A larger case: f = t^3 + 2i t + 1 and g = (1 + i) t - 1.
	f = o.Add(o.Add(t3, o.Monomial(G(0, 2), 1)), o.One())
	g := o.Add(o.Monomial(G(1, 1), 1), o.Const(G(-1, 0)))
	ql, rl := LeftDivide[GaussRat](o, F, f, g)
	qr, rr := RightDivide[GaussRat](o, F, Conj, f, g)
	if !Equal[Poly[GaussRat]](o, o.Add(o.Mul(ql, g), rl), f) || o.Deg(rl) >= 1 ||
		!Equal[Poly[GaussRat]](o, o.Add(o.Mul(g, qr), rr), f) || o.Deg(rr) >= 1 {
		t.Fatal("division of t^3 + 2i t + 1 by (1 + i) t - 1 fails")
	}
	if Equal[Poly[GaussRat]](o, q, q2) {
		t.Error("the two quotients agree")
	}
	// The quotient of the left division is refused as a right quotient.
	if Equal[Poly[GaussRat]](o, o.Add(o.Mul(ti, q), r), t3) {
		t.Error("the left quotient also divides on the right")
	}
}

// The center of C[t; conj] in degrees <= 5 over R: sum a_j t^j commutes with t and i iff a_j is real and a_j = 0 for
// odd j. We test the two conditions on monomials.
func TestConjCenter(t *testing.T) {
	o := ConjPoly()
	tt := o.X()
	i := o.Const(G(0, 1))
	for j := 0; j <= 5; j++ {
		for _, c := range []GaussRat{G(1, 0), G(0, 1), G(2, 3)} {
			m := o.Monomial(c, j)
			central := Equal[Poly[GaussRat]](o, o.Mul(m, tt), o.Mul(tt, m)) && Equal[Poly[GaussRat]](o, o.Mul(m, i), o.Mul(i, m))
			want := j%2 == 0 && c.Im.Sign() == 0
			if central != want {
				t.Errorf("%v t^%d central: %v", c, j, central)
			}
		}
	}
}
