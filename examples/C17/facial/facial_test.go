package facial

import (
	"math/big"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func eqInts(a, b []int64) bool {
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

// spans reports whether the columns of v span the same subspace as the
// columns of w.
func spans(v, w Mat) bool {
	if v.Cols() != w.Cols() {
		return false
	}
	both := NewMat(len(v), v.Cols()+w.Cols())
	for i := range v {
		for j := 0; j < v.Cols(); j++ {
			both[i][j].Set(v[i][j])
			both[i][v.Cols()+j].Set(w[i][j])
		}
	}
	return Kernel(both).Cols() == v.Cols() && Kernel(v).Cols() == 0
}

func basis(n int, idx ...int) Mat {
	m := NewMat(n, len(idx))
	for j, i := range idx {
		m[i-1][j].SetInt64(1)
	}
	return m
}

func TestPSD(t *testing.T) {
	m := NewMat(2, 2)
	m[0][1].SetInt64(1)
	m[1][0].SetInt64(1)
	m[1][1].SetInt64(5)
	if ok, _ := PSD(m); ok {
		t.Fatal("[[0,1],[1,5]] is not PSD")
	}
	u := Identity(3).Add(rat(1, 1), Unit(3, 1, 2))
	if ok, r := PSD(u); !ok || r != 2 {
		t.Fatalf("I + E12 + E21 has rank 2 and is PSD, got %v %d", ok, r)
	}
}

// region opening
func opening() System {
	a1 := Unit(3, 1, 2).Add(rat(1, 1), Unit(3, 3, 3))
	a1 = NewMat(3, 3).Add(rat(-1, 1), a1)
	a2 := NewMat(3, 3).Add(rat(-1, 1), Unit(3, 2, 2))
	return System{N: 3, A: []Mat{a1, a2}, B: []*big.Rat{rat(-1, 1), rat(0, 1)}}
}

// endregion opening

func TestOpening(t *testing.T) {
	res := Reduce(opening(), 2)
	if res.Infeasible || len(res.Steps) != 1 {
		t.Fatalf("want one step, got %+v", res)
	}
	st := res.Steps[0]
	if !eqInts(st.Y, []int64{0, -1}) {
		t.Fatalf("y = %v, want (0, -1)", st.Y)
	}
	if !st.Z.Add(rat(-1, 1), Unit(3, 2, 2)).IsZero() {
		t.Fatal("z is not E22")
	}
	if !spans(res.V, basis(3, 1, 3)) {
		t.Fatal("the face is not spanned by e1 and e3")
	}
	// E11 + E33 is a solution in the relative interior of the face: it is
	// feasible, and V^T X V is positive definite.
	x := Unit(3, 1, 1).Add(rat(1, 1), Unit(3, 3, 3))
	s := opening()
	if Inner(s.A[0], x).Cmp(s.B[0]) != 0 || Inner(s.A[1], x).Cmp(s.B[1]) != 0 {
		t.Fatal("E11 + E33 is not feasible")
	}
	if ok, r := PSD(res.V.T().Mul(x).Mul(res.V)); !ok || r != 2 {
		t.Fatal("E11 + E33 is not in the relative interior of the face")
	}
}

func TestTwoSteps(t *testing.T) {
	a2 := Unit(3, 3, 3).Add(rat(-1, 1), Unit(3, 1, 2))
	s := System{N: 3, A: []Mat{Unit(3, 1, 1), a2}, B: []*big.Rat{rat(0, 1), rat(0, 1)}}
	res := Reduce(s, 2)
	if res.Infeasible || len(res.Steps) != 2 {
		t.Fatalf("want two steps, got %d", len(res.Steps))
	}
	if !eqInts(res.Steps[0].Y, []int64{1, 0}) || !eqInts(res.Steps[1].Y, []int64{0, 1}) {
		t.Fatalf("y = %v, %v", res.Steps[0].Y, res.Steps[1].Y)
	}
	if !spans(res.V, basis(3, 2)) {
		t.Fatal("the final face is not the ray of E22")
	}
	// one step is not enough: A^* y has the entry 0 at (2, 2), so it is not
	// positive semidefinite when y_2 != 0
	for y1 := int64(-3); y1 <= 3; y1++ {
		for y2 := int64(-3); y2 <= 3; y2++ {
			if ok, _ := PSD(s.Adjoint([]int64{y1, y2})); ok && y2 != 0 {
				t.Fatalf("A^* (%d, %d) is PSD", y1, y2)
			}
		}
	}
}

func TestChain(t *testing.T) {
	s := Chain(5)
	res := Reduce(s, 2)
	if res.Infeasible || len(res.Steps) != 4 {
		t.Fatalf("want four steps, got %d", len(res.Steps))
	}
	for i, st := range res.Steps {
		e := make([]int64, 4)
		e[i] = 1
		if !eqInts(st.Y, e) || !st.Z.Add(rat(-1, 1), s.A[i]).IsZero() {
			t.Fatalf("step %d: y = %v", i+1, st.Y)
		}
		t.Logf("step %d: y = %v, face of dimension %d", i+1, st.Y, st.V.Cols())
	}
	if !spans(res.V, basis(5, 5)) {
		t.Fatal("the final face is not the ray of E55")
	}
}

func TestCompletion(t *testing.T) {
	n := 4
	s := System{N: n}
	for i := 1; i <= n; i++ {
		s.A = append(s.A, Unit(n, i, i))
		s.B = append(s.B, rat(1, 1))
	}
	s.A = append(s.A, Unit(n, 1, 2), Unit(n, 2, 3), Unit(n, 3, 4))
	s.B = append(s.B, rat(2, 1), rat(1, 1), rat(2, 1)) // 2 X_ij = 2 a_ij
	res := Reduce(s, 1)
	if res.Infeasible || len(res.Steps) != 1 {
		t.Fatalf("want one step, got %d", len(res.Steps))
	}
	if !eqInts(res.Steps[0].Y, []int64{1, 1, 1, 1, -1, 0, -1}) {
		t.Fatalf("y = %v", res.Steps[0].Y)
	}
	uv := NewMat(4, 2)
	for _, p := range [][2]int{{0, 0}, {1, 0}, {2, 1}, {3, 1}} {
		uv[p[0]][p[1]].SetInt64(1)
	}
	if !spans(res.V, uv) {
		t.Fatal("the face is not spanned by u and v")
	}
	// the completion of the text is feasible and has rank 2
	x := NewMat(4, 4)
	h := []int64{2, 2, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 2, 2}
	for k, e := range h {
		x[k/4][k%4].SetFrac64(e, 2)
	}
	for i := range s.A {
		if Inner(s.A[i], x).Cmp(s.B[i]) != 0 {
			t.Fatalf("constraint %d fails", i)
		}
	}
	if ok, r := PSD(x); !ok || r != 2 {
		t.Fatal("the completion is not PSD of rank 2")
	}
}

func TestInfeasible(t *testing.T) {
	s := System{N: 2, A: []Mat{Unit(2, 1, 1)}, B: []*big.Rat{rat(-1, 1)}}
	res := Reduce(s, 2)
	if !res.Infeasible || !eqInts(res.Cert, []int64{1}) {
		t.Fatalf("want the certificate y = 1, got %+v", res)
	}
}

func TestSturmExample(t *testing.T) {
	a2 := Unit(3, 3, 3).Add(rat(-1, 1), Unit(3, 1, 2))
	for _, sv := range [][2]int64{{1, 2}, {1, 3}, {2, 7}, {1, 10}} {
		s := rat(sv[0], sv[1])
		eps := new(big.Rat).Mul(s, s)
		eps.Mul(eps, eps) // eps = s^4
		half := rat(1, 2)
		s2 := new(big.Rat).Mul(s, s)
		x := NewMat(3, 3)
		x[0][0].Set(eps)
		x[0][1].Mul(half, s2) // (1/2) eps^{1/2}
		x[1][0].Set(x[0][1])
		x[1][1].SetInt64(1)
		x[1][2].Mul(half, s) // (1/2) eps^{1/4}
		x[2][1].Set(x[1][2])
		x[2][2].Set(s2) // eps^{1/2}
		ok, r := PSD(x)
		if !ok || r != 3 {
			t.Fatalf("s = %v: X is not positive definite", s)
		}
		// det = (1/2) eps^{3/2} = s^6 / 2
		det := new(big.Rat)
		det.Mul(x[0][0], new(big.Rat).Sub(new(big.Rat).Mul(x[1][1], x[2][2]), new(big.Rat).Mul(x[1][2], x[2][1])))
		det.Sub(det, new(big.Rat).Mul(x[0][1], new(big.Rat).Mul(x[1][0], x[2][2])))
		want := new(big.Rat).Mul(s2, new(big.Rat).Mul(s2, s2))
		want.Mul(want, half)
		if det.Cmp(want) != 0 {
			t.Fatalf("s = %v: det = %v, want %v", s, det, want)
		}
		if Inner(Unit(3, 1, 1), x).Cmp(eps) != 0 || Inner(a2, x).Sign() != 0 {
			t.Fatalf("s = %v: the residual is not (eps, 0)", s)
		}
		// the squared distance to each t E22 is at least 2 (s/2)^2 = eps^{1/2} / 2
		lb := new(big.Rat).Mul(rat(2, 1), new(big.Rat).Mul(x[1][2], x[1][2]))
		if lb.Cmp(new(big.Rat).Mul(half, s2)) != 0 {
			t.Fatalf("s = %v: wrong lower bound", s)
		}
	}
}
