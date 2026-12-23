package liealgebra

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

func dim(t *testing.T, name string, basis []Matrix, want int) {
	t.Helper()
	if len(basis) != want {
		t.Errorf("%s: dimension %d, want %d", name, len(basis), want)
	}
}

func TestDimensions(t *testing.T) {
	for m := 1; m <= 5; m++ {
		for p := 0; p <= m; p++ {
			q := m - p
			dim(t, "O(p,q)", O(p, q), m*(m-1)/2)
			dim(t, "U(p,q)", U(p, q), m*m)
			dim(t, "SU(p,q)", SU(p, q), m*m-1)
		}
		n := m
		dim(t, "GL(n,R)", Algebra(n), n*n)
		dim(t, "GL(n,C)", Algebra(2*n, Commute(ImaginaryUnit(n))), 2*n*n)
		dim(t, "SL(n,R)", Algebra(n, Pairing(Diag(n, 0))), n*n-1)
		dim(t, "SL(n,C)", Algebra(2*n, append(ComplexTrace(n), Commute(ImaginaryUnit(n)))...), 2*n*n-2)
		dim(t, "O(n,C)", OComplex(n), n*(n-1))
		dim(t, "Sp(2n,R)", SpReal(n), n*(2*n+1))
	}
}

func TestQuaternionic(t *testing.T) {
	for n := 1; n <= 5; n++ {
		dim(t, "Sp(n)", Sp(n), n*(2*n+1))
		dim(t, "Sp(2n,C)", SpComplex(n), 2*n*(2*n+1))
		dim(t, "GL(n,H)", GLH(n), 4*n*n)
	}
	// the matrices of sp(n) commute with J
	for _, x := range Sp(2) {
		for _, r := range Bracket(x, blocks(Skew(2), -1, 0, 0, 1)) {
			for _, e := range r {
				if e.Sign() != 0 {
					t.Fatal("an element of sp(2) does not commute with J")
				}
			}
		}
	}
}

func TestInvariants(t *testing.T) {
	heis := []Matrix{Unit(3, 0, 1, 1), Unit(3, 1, 2, 1), Unit(3, 0, 2, 1)}
	aff := []Matrix{Unit(2, 0, 0, 1), Unit(2, 0, 1, 1)}
	for _, c := range []struct {
		name                     string
		basis                    []Matrix
		dim, center, plus, minus int
	}{
		{"SO(3)", O(3, 0), 3, 0, 0, 3},
		{"SU(2)", SU(2, 0), 3, 0, 0, 3},
		{"SL(2,R)", Algebra(2, Pairing(Diag(2, 0))), 3, 0, 2, 1},
		{"U(2)", U(2, 0), 4, 1, 0, 3},
		{"SO(1,3)", O(1, 3), 6, 0, 3, 3},
		{"SU(3)", SU(3, 0), 8, 0, 0, 8},
		{"Sp(2)", Sp(2), 10, 0, 0, 10},
		{"SO(5)", O(5, 0), 10, 0, 0, 10},
		{"ax+b", aff, 2, 0, 1, 0},
		{"Heis", heis, 3, 1, 0, 0},
		{"E(2)", Affine(2, O(2, 0)), 3, 0, 0, 1},
		{"Poincare", Affine(4, O(1, 3)), 10, 0, 3, 3},
	} {
		s, ok := Structure(c.basis)
		if !ok {
			t.Fatalf("%s: not closed", c.name)
		}
		plus, minus := Signature(Killing(s))
		if len(c.basis) != c.dim || len(Center(s)) != c.center || plus != c.plus || minus != c.minus {
			t.Errorf("%s: %d, %d, (%d, %d)", c.name, len(c.basis), len(Center(s)), plus, minus)
		}
	}
	if _, ok := Structure(heis[:2]); ok {
		t.Error("x and y do not span a subalgebra")
	}
}

func equal(a, b Matrix) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// The boost K_1 and the translations P_0 and P_1: [K_1, P_1] = P_0 and [K_1, P_0] = P_1.
func TestBoost(t *testing.T) {
	k := New(5, 5)
	k[0][1].SetInt64(1)
	k[1][0].SetInt64(1)
	p0, p1 := Unit(5, 0, 4, 1), Unit(5, 1, 4, 1)
	if !equal(Bracket(k, p1), p0) || !equal(Bracket(k, p0), p1) {
		t.Error("wrong bracket of a boost and a translation")
	}
}

func TestDegenerateForm(t *testing.T) {
	// the group of the form x1^2 on R^2: the matrices with first row (+-1, 0)
	dim(t, "x1^2", Algebra(2, Preserve(Ints([]int64{1, 0}, []int64{0, 0}))), 2)
}

func TestCubic(t *testing.T) {
	xyz := Cubic{{1, 1, 1}: 1}
	dim(t, "xyz", Algebra(3, xyz.Equations()), 2)
	for _, x := range Algebra(3, xyz.Equations()) {
		tr := new(big.Rat)
		for i := range x {
			for j := range x {
				if i != j && x[i][j].Sign() != 0 {
					t.Error("not diagonal")
				}
			}
			tr.Add(tr, x[i][i])
		}
		if tr.Sign() != 0 {
			t.Error("the trace is not 0")
		}
	}
	fermat := Cubic{{3, 0, 0}: 1, {0, 3, 0}: 1, {0, 0, 3}: 1}
	dim(t, "x^3+y^3+z^3", Algebra(3, fermat.Equations()), 0)
	r := rand.New(rand.NewSource(1))
	for k := 0; k < 100; k++ {
		f := Cubic{}
		for a := 0; a <= 3; a++ {
			for b := 0; a+b <= 3; b++ {
				f[[3]int{a, b, 3 - a - b}] = int64(r.Intn(19) - 9)
			}
		}
		dim(t, "random cubic", Algebra(3, f.Equations()), 0)
	}
	dim(t, "x^3", Algebra(3, Cubic{{3, 0, 0}: 1}.Equations()), 6)
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: %v, want %v", name, got, want)
	}
}

func TestFourTurns(t *testing.T) {
	v := FourTurns(0.1).Vector()
	near(t, "angle", Norm(v), 0.00999, 0.000005)
	near(t, "angle in degrees", Norm(v)*180/math.Pi, 0.5725, 0.00005)
	for i, w := range []float64{0.0005, -0.0005, -0.00997} {
		near(t, "vector", v[i], w, 0.000005)
	}
	for _, x := range []float64{0.01, 0.1, 0.5, 1, 1.5, 1.9} {
		s := math.Sin(x / 2)
		near(t, "formula", Norm(FourTurns(x).Vector()), 4*math.Asin(s*s), 1e-9)
	}
	// 90 degrees: e1 to -e2, e2 to e3, e3 to -e1, a turn by 120 degrees
	want := Rotation{{0, 0, -1}, {-1, 0, 0}, {0, 1, 0}}
	got := FourTurns(math.Pi / 2)
	for i := range got {
		for j := range got {
			near(t, "quarter turns", got[i][j], want[i][j], 1e-12)
		}
	}
	near(t, "quarter turns", Norm(got.Vector())*180/math.Pi, 120, 1e-9)
	near(t, "60 degrees", Norm(FourTurns(math.Pi/3).Vector())*180/math.Pi, 57.9, 0.05)
	small := 7.575 * math.Pi / 180
	near(t, "one degree", Norm(FourTurns(small).Vector())*180/math.Pi, 1, 0.0005)
	half := FourTurns(math.Pi)
	for i := range half {
		near(t, "half turns", half[i][i], 1, 1e-12)
	}
}
