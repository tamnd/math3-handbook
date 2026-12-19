package forms

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

// dx returns the 1-form dx_{i+1} on R^n.
func dx(n, i int) Form { return NewForm(n, 1).Plus(1<<i, Const(1)) }

// randomField returns a polynomial vector field on R^n.
func randomField(r *rand.Rand, n int) []Poly {
	X := make([]Poly, n)
	for i := range X {
		X[i] = RandomPoly(r, n, 2, 3)
	}
	return X
}

// sgnDeg is (-1)^k.
func sgnDeg(k int) int64 {
	if k%2 == 0 {
		return 1
	}
	return -1
}

func TestSign(t *testing.T) {
	cases := []struct {
		p []int
		s int
	}{{[]int{0, 1, 2}, 1}, {[]int{1, 0, 2}, -1}, {[]int{1, 2, 0}, 1}, {[]int{2, 1, 0}, -1}, {[]int{1, 0, 3, 2}, 1}}
	for _, c := range cases {
		if Sign(c.p) != c.s {
			t.Errorf("Sign(%v) = %d, want %d", c.p, Sign(c.p), c.s)
		}
	}
	// dx3 ∧ dx1 ∧ dx2 = dx1 ∧ dx2 ∧ dx3, a cyclic shift of three.
	w := dx(3, 2).Wedge(dx(3, 0)).Wedge(dx(3, 1))
	if !w.Equal(NewForm(3, 3).Plus(7, Const(1))) {
		t.Errorf("dx3^dx1^dx2 = %v", w)
	}
}

func TestWedgeExamples(t *testing.T) {
	// (dx + dy) ∧ (dx - dy) = -2 dx ∧ dy.
	a := dx(2, 0).Add(dx(2, 1))
	b := dx(2, 0).Add(dx(2, 1).Scale(-1))
	if got := a.Wedge(b); !got.Equal(NewForm(2, 2).Plus(3, Const(-2))) {
		t.Errorf("(dx+dy)^(dx-dy) = %v", got)
	}
	// The basis count: the k-forms dx^I on R^n number n choose k.
	binom := [][]int{{1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}}
	for n := 1; n <= 4; n++ {
		r := rand.New(rand.NewSource(int64(n)))
		for k := 0; k <= n; k++ {
			if got := len(RandomForm(r, n, k, 0, 1).C); got > binom[n][k] {
				t.Errorf("n=%d k=%d: %d terms", n, k, got)
			}
		}
	}
	// The values of dx ∧ dy on two vectors are the signed area of their parallelogram.
	w := NewForm(2, 2).Plus(3, Const(1))
	u, v := []float64{2, 0.5}, []float64{0.5, 1.5}
	if got := w.Value([]float64{0, 0}, [][]float64{u, v}); math.Abs(got-2.75) > 1e-12 {
		t.Errorf("dx^dy(u, v) = %v, want 2.75", got)
	}
	if got := w.Value([]float64{0, 0}, [][]float64{v, u}); math.Abs(got+2.75) > 1e-12 {
		t.Errorf("dx^dy(v, u) = %v, want -2.75", got)
	}
}

func TestWedgeRules(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 30; trial++ {
		n := 4
		k, l, m := r.Intn(3), r.Intn(3), r.Intn(2)
		a, b, c := RandomForm(r, n, k, 2, 2), RandomForm(r, n, l, 2, 2), RandomForm(r, n, m, 2, 2)
		if !a.Wedge(b).Equal(b.Wedge(a).Scale(sgnDeg(k * l))) {
			t.Fatalf("graded commutativity fails for k=%d l=%d", k, l)
		}
		if !a.Wedge(b).Wedge(c).Equal(a.Wedge(b.Wedge(c))) {
			t.Fatalf("associativity fails")
		}
	}
	// A 1-form wedged with itself is 0, and a 2-form need not be: (dx1^dx2 + dx3^dx4)^2 = 2 dx1^dx2^dx3^dx4.
	r2 := rand.New(rand.NewSource(2))
	a := RandomForm(r2, 4, 1, 2, 2)
	if len(a.Wedge(a).C) != 0 {
		t.Errorf("a^a = %v for a 1-form", a.Wedge(a))
	}
	w := NewForm(4, 2).Plus(3, Const(1)).Plus(12, Const(1))
	if got := w.Wedge(w); !got.Equal(NewForm(4, 4).Plus(15, Const(2))) {
		t.Errorf("w^w = %v", got)
	}
}

func TestInterior(t *testing.T) {
	// i_X (dx ∧ dy) = dy for X = ∂/∂x, and i_X (dx ∧ dy ∧ dz) = dy ∧ dz.
	X := []Poly{Const(1), Const(0), Const(0)}
	if got := NewForm(3, 2).Plus(3, Const(1)).Interior(X); !got.Equal(dx(3, 1)) {
		t.Errorf("i_X dx^dy = %v", got)
	}
	if got := NewForm(3, 3).Plus(7, Const(1)).Interior(X); !got.Equal(NewForm(3, 2).Plus(6, Const(1))) {
		t.Errorf("i_X dx^dy^dz = %v", got)
	}
	// i_X is an antiderivation, and i_X i_X = 0.
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 20; trial++ {
		k, l := 1+r.Intn(2), r.Intn(3)
		a, b := RandomForm(r, 4, k, 2, 2), RandomForm(r, 4, l, 2, 2)
		Y := randomField(r, 4)
		lhs := a.Wedge(b).Interior(Y)
		rhs := a.Interior(Y).Wedge(b).Add(a.Wedge(b.Interior(Y)).Scale(sgnDeg(k)))
		if l == 0 {
			rhs = a.Interior(Y).Wedge(b)
		}
		if !lhs.Equal(rhs) {
			t.Fatalf("antiderivation fails for k=%d l=%d", k, l)
		}
		if got := a.Interior(Y).Interior(Y); k >= 2 && len(got.C) != 0 {
			t.Fatalf("i_X i_X = %v", got)
		}
	}
}

func TestPolarPullback(t *testing.T) {
	// The pullback of x dy - y dx by (r, t) -> (r(1 - t^2), 2rt), a rational parametrization of the circles
	// scaled by 1 + t^2, is 2 r^2 (1 + t^2) dt. With x = r cos t and y = r sin t it would be r^2 dt.
	x, y := Var(0), Var(1)
	eta := NewForm(2, 1).Plus(2, x).Plus(1, y.Scale(-1))
	r, s := Var(0), Var(1)
	F := []Poly{r.Mul(Const(1).Add(s.Mul(s).Scale(-1))), r.Mul(s).Scale(2)}
	got := eta.Pullback(F, 2)
	want := NewForm(2, 1).Plus(2, r.Mul(r).Scale(2).Add(r.Mul(r).Mul(s).Mul(s).Scale(2)))
	if !got.Equal(want) {
		t.Errorf("pullback = %v", got)
	}
}

func TestTopPullback(t *testing.T) {
	// F^*(dx1 ∧ dx2 ∧ dx3) = det(DF) dy1 ∧ dy2 ∧ dy3, with the determinant by the sum over permutations.
	r := rand.New(rand.NewSource(4))
	vol := NewForm(3, 3).Plus(7, Const(1))
	for trial := 0; trial < 10; trial++ {
		F := randomField(r, 3)
		det := Poly{}
		perms := [][]int{{0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}}
		for _, p := range perms {
			term := Const(int64(Sign(p)))
			for j := 0; j < 3; j++ {
				term = term.Mul(F[p[j]].Deriv(j))
			}
			det = det.Add(term)
		}
		if got := vol.Pullback(F, 3); !got.Equal(NewForm(3, 3).Plus(7, det)) {
			t.Fatalf("top pullback fails")
		}
	}
}

func TestDD(t *testing.T) {
	// d∘d = 0 on random forms of each degree on R^4.
	r := rand.New(rand.NewSource(5))
	count := 0
	for trial := 0; trial < 200; trial++ {
		k := trial % 4
		w := RandomForm(r, 4, k, 4, 4)
		if got := w.D().D(); len(got.C) != 0 {
			t.Fatalf("d d w = %v for w = %v", got, w)
		}
		count++
	}
	if count != 200 {
		t.Fatal(count)
	}
}

func TestLeibniz(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 100; trial++ {
		k, l := r.Intn(3), r.Intn(3)
		a, b := RandomForm(r, 4, k, 3, 3), RandomForm(r, 4, l, 3, 3)
		lhs := a.Wedge(b).D()
		rhs := a.D().Wedge(b).Add(a.Wedge(b.D()).Scale(sgnDeg(k)))
		if !lhs.Equal(rhs) {
			t.Fatalf("product rule fails for k=%d l=%d", k, l)
		}
	}
}

func TestPullbackCommutes(t *testing.T) {
	// F^*(dw) = d(F^*w) and F^*(a ∧ b) = F^*a ∧ F^*b for a polynomial map F: R^3 -> R^4.
	r := rand.New(rand.NewSource(7))
	for trial := 0; trial < 20; trial++ {
		F := make([]Poly, 4)
		for i := range F {
			F[i] = RandomPoly(r, 3, 2, 3)
		}
		k := r.Intn(3)
		w := RandomForm(r, 4, k, 2, 2)
		if !w.D().Pullback(F, 3).Equal(w.Pullback(F, 3).D()) {
			t.Fatalf("pullback does not commute with d for k=%d", k)
		}
		b := RandomForm(r, 4, 1, 2, 2)
		if !w.Wedge(b).Pullback(F, 3).Equal(w.Pullback(F, 3).Wedge(b.Pullback(F, 3))) {
			t.Fatalf("pullback does not commute with the wedge")
		}
	}
}

func TestCartan(t *testing.T) {
	// L_X w = d i_X w + i_X d w, and L_X d = d L_X, on random forms and fields on R^4.
	r := rand.New(rand.NewSource(8))
	for trial := 0; trial < 100; trial++ {
		k := trial % 5
		w := RandomForm(r, 4, k, 3, 3)
		X := randomField(r, 4)
		rhs := w.D().Interior(X)
		if k > 0 {
			rhs = rhs.Add(w.Interior(X).D())
		}
		if !w.Lie(X).Equal(rhs) {
			t.Fatalf("Cartan's formula fails for k=%d", k)
		}
		if k < 4 && !w.D().Lie(X).Equal(w.Lie(X).D()) {
			t.Fatalf("L_X d != d L_X for k=%d", k)
		}
	}
}

func TestInvariantFormula(t *testing.T) {
	// dw(X, Y) = X(w(Y)) - Y(w(X)) - w([X, Y]) for a 1-form w, with [X, Y]^i = X(Y^i) - Y(X^i).
	r := rand.New(rand.NewSource(9))
	n := 3
	apply := func(X []Poly, f Poly) Poly {
		s := Poly{}
		for i := 0; i < n; i++ {
			s = s.Add(X[i].Mul(f.Deriv(i)))
		}
		return s
	}
	for trial := 0; trial < 30; trial++ {
		w := RandomForm(r, n, 1, 3, 3)
		X, Y := randomField(r, n), randomField(r, n)
		B := make([]Poly, n)
		for i := range B {
			B[i] = apply(X, Y[i]).Add(apply(Y, X[i]).Scale(-1))
		}
		lhs := w.D().Interior(X).Interior(Y).C[0]
		wX, wY, wB := w.Interior(X).C[0], w.Interior(Y).C[0], w.Interior(B).C[0]
		rhs := apply(X, wY).Add(apply(Y, wX).Scale(-1)).Add(wB.Scale(-1))
		if !lhs.Equal(rhs) {
			t.Fatalf("invariant formula fails")
		}
	}
}

func TestCurlGradDiv(t *testing.T) {
	// d of f is grad f, d of a 1-form is curl, and d of a 2-form is div, in R^3.
	r := rand.New(rand.NewSource(10))
	f := RandomPoly(r, 3, 3, 4)
	F := randomField(r, 3)
	one := NewForm(3, 1).Plus(1, F[0]).Plus(2, F[1]).Plus(4, F[2])
	curl := []Poly{F[2].Deriv(1).Add(F[1].Deriv(2).Scale(-1)), F[0].Deriv(2).Add(F[2].Deriv(0).Scale(-1)),
		F[1].Deriv(0).Add(F[0].Deriv(1).Scale(-1))}
	want := NewForm(3, 2).Plus(6, curl[0]).Plus(5, curl[1].Scale(-1)).Plus(3, curl[2])
	if !one.D().Equal(want) {
		t.Errorf("d of a 1-form is not the curl form")
	}
	two := NewForm(3, 2).Plus(6, F[0]).Plus(5, F[1].Scale(-1)).Plus(3, F[2])
	div := F[0].Deriv(0).Add(F[1].Deriv(1)).Add(F[2].Deriv(2))
	if !two.D().Equal(NewForm(3, 3).Plus(7, div)) {
		t.Errorf("d of a 2-form is not the divergence form")
	}
	if !Diff(3, f).D().Equal(NewForm(3, 2)) {
		t.Errorf("curl grad f != 0")
	}
	// L_X vol = (div X) vol, so a field with div X = 0 keeps the volume form.
	vol := NewForm(3, 3).Plus(7, Const(1))
	if !vol.Lie(F).Equal(NewForm(3, 3).Plus(7, div)) {
		t.Errorf("L_X vol != div X vol")
	}
	G := []Poly{Var(1).Mul(Var(2)), Var(0).Mul(Var(0)).Mul(Var(2)), Var(0).Mul(Var(1))}
	if len(vol.Lie(G).C) != 0 {
		t.Errorf("a divergence-free field moves the volume: %v", vol.Lie(G))
	}
}

// areaForm is x dy ∧ dz + y dz ∧ dx + z dx ∧ dy on R^3, whose restriction to S^2 is the area form.
func areaForm() Form {
	x, y, z := Var(0), Var(1), Var(2)
	return NewForm(3, 2).Plus(6, x).Plus(5, y.Scale(-1)).Plus(3, z)
}

func TestRotationKeepsArea(t *testing.T) {
	// The rotation field (-y, x, 0) keeps the form; d i_X of it is 0 and so is i_X d of it, since d of it is 3 vol.
	X := []Poly{Var(1).Scale(-1), Var(0), Const(0)}
	w := areaForm()
	if len(w.Lie(X).C) != 0 {
		t.Errorf("L_X area = %v", w.Lie(X))
	}
	if !w.D().Equal(NewForm(3, 3).Plus(7, Const(3))) {
		t.Errorf("d area = %v", w.D())
	}
	// i_X of the form is -x z dx - y z dy + (x^2 + y^2) dz = dz - z (x dx + y dy + z dz) + (x^2 + y^2 + z^2 - 1) dz,
	// which is dz on the tangent spaces of S^2.
	want := NewForm(3, 1).Plus(1, Var(0).Mul(Var(2)).Scale(-1)).Plus(2, Var(1).Mul(Var(2)).Scale(-1)).
		Plus(4, Var(0).Mul(Var(0)).Add(Var(1).Mul(Var(1))))
	if got := w.Interior(X); !got.Equal(want) {
		t.Errorf("i_X area = %v", got)
	}
}

func TestHopfPullback(t *testing.T) {
	// The Hopf map h(x1, y1, x2, y2) = (2(x1 x2 + y1 y2), 2(y1 x2 - x1 y2), x1^2 + y1^2 - x2^2 - y2^2) pulls the
	// area form back to -4 (dx1 ∧ dy1 + dx2 ∧ dy2) on the tangent spaces of S^3.
	x1, y1, x2, y2 := Var(0), Var(1), Var(2), Var(3)
	h := []Poly{x1.Mul(x2).Add(y1.Mul(y2)).Scale(2), y1.Mul(x2).Add(x1.Mul(y2).Scale(-1)).Scale(2),
		x1.Mul(x1).Add(y1.Mul(y1)).Add(x2.Mul(x2).Scale(-1)).Add(y2.Mul(y2).Scale(-1))}
	pb := areaForm().Pullback(h, 4)
	kahler := NewForm(4, 2).Plus(3, Const(-4)).Plus(12, Const(-4))
	r := rand.New(rand.NewSource(11))
	tangent := func(p []float64) []float64 {
		v := []float64{r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()}
		d := 0.0
		for i := range v {
			d += v[i] * p[i]
		}
		for i := range v {
			v[i] -= d * p[i]
		}
		return v
	}
	for trial := 0; trial < 20; trial++ {
		p := []float64{r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()}
		s := math.Sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2] + p[3]*p[3])
		for i := range p {
			p[i] /= s
		}
		u, v := tangent(p), tangent(p)
		a, b := pb.Value(p, [][]float64{u, v}), kahler.Value(p, [][]float64{u, v})
		if math.Abs(a-b) > 1e-9 {
			t.Fatalf("h^* area = %v, want %v", a, b)
		}
		// The fibre field V = (-y1, x1, -y2, x2) lies in the kernel of h^* area.
		V := []float64{-p[1], p[0], -p[3], p[2]}
		if c := pb.Value(p, [][]float64{V, u}); math.Abs(c) > 1e-9 {
			t.Fatalf("h^* area(V, u) = %v", c)
		}
	}
	// -4 (dx1 ∧ dy1 + dx2 ∧ dy2) = d of -2 (x1 dy1 - y1 dx1 + x2 dy2 - y2 dx2).
	alpha := NewForm(4, 1).Plus(2, x1.Scale(-2)).Plus(1, y1.Scale(2)).Plus(8, x2.Scale(-2)).Plus(4, y2.Scale(2))
	if !alpha.D().Equal(kahler) {
		t.Errorf("d alpha = %v", alpha.D())
	}
}

func TestMaxwell(t *testing.T) {
	// On R^4 with the coordinates (t, x, y, z), F = dA is closed, and A + df gives the same F.
	r := rand.New(rand.NewSource(12))
	for trial := 0; trial < 20; trial++ {
		A := RandomForm(r, 4, 1, 3, 3)
		f := RandomPoly(r, 4, 3, 4)
		F := A.D()
		if len(F.D().C) != 0 {
			t.Fatalf("dF != 0")
		}
		if !A.Add(Diff(4, f)).D().Equal(F) {
			t.Fatalf("gauge changes F")
		}
	}
}

func TestSymplectic(t *testing.T) {
	// On T^*R^2 with the coordinates (q1, q2, p1, p2): lambda = p1 dq1 + p2 dq2, omega = -d lambda = dq1^dp1 + dq2^dp2,
	// omega^2 = -2 dq1^dq2^dp1^dp2 is nowhere 0, and X_H = (H_p, -H_q) has i_X omega = dH, L_X omega = 0, X_H H = 0.
	p1, p2 := Var(2), Var(3)
	lambda := NewForm(4, 1).Plus(1, p1).Plus(2, p2)
	omega := lambda.D().Scale(-1)
	if !omega.Equal(NewForm(4, 2).Plus(5, Const(1)).Plus(10, Const(1))) {
		t.Errorf("omega = %v", omega)
	}
	if got := omega.Wedge(omega); !got.Equal(NewForm(4, 4).Plus(15, Const(-2))) {
		t.Errorf("omega^2 = %v", got)
	}
	r := rand.New(rand.NewSource(13))
	for trial := 0; trial < 20; trial++ {
		H := RandomPoly(r, 4, 4, 5)
		X := []Poly{H.Deriv(2), H.Deriv(3), H.Deriv(0).Scale(-1), H.Deriv(1).Scale(-1)}
		if !omega.Interior(X).Equal(Diff(4, H)) {
			t.Fatalf("i_X omega != dH")
		}
		if len(omega.Lie(X).C) != 0 {
			t.Fatalf("L_X omega != 0")
		}
		if got := Fn(4, H).Lie(X); len(got.C) != 0 {
			t.Fatalf("X_H H = %v", got)
		}
	}
}

func ExampleForm_D() {
	// w = x1 x2 dx3 + x4^2 dx1 on R^4, as in the compute exercise.
	x1, x2, x4 := Var(0), Var(1), Var(3)
	w := NewForm(4, 1).Plus(4, x1.Mul(x2)).Plus(1, x4.Mul(x4))
	fmt.Println(w.D())
	fmt.Println(w.D().D())
	// Output:
	// (x2) dx1^dx3 + (x1) dx2^dx3 + (-2*x4) dx1^dx4
	// 0
}

func ExampleForm_Wedge() {
	a := NewForm(2, 1).Plus(1, Const(1)).Plus(2, Const(1))
	b := NewForm(2, 1).Plus(1, Const(1)).Plus(2, Const(-1))
	fmt.Println(a.Wedge(b))
	// Output:
	// (-2) dx1^dx2
}
