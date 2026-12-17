package mat

import (
	"math"
	"math/rand"
	"testing"
)

func TestNorms(t *testing.T) {
	A := FromRows([][]float64{{1, 2}, {3, 4}})
	if A.Norm1() != 6 || A.NormInf() != 7 || A.NormMax() != 4 {
		t.Fatalf("norms of A: %v %v %v", A.Norm1(), A.NormInf(), A.NormMax())
	}
	if math.Abs(A.NormFro()-math.Sqrt(30)) > 1e-15 {
		t.Fatalf("Frobenius norm %v", A.NormFro())
	}
	x := []float64{3, -4, 12}
	if Norm1Vec(x) != 19 || Norm2(x) != 13 || NormInfVec(x) != 12 {
		t.Fatalf("norms of x: %v %v %v", Norm1Vec(x), Norm2(x), NormInfVec(x))
	}
	if math.Abs(Norm2([]float64{3e200, 4e200})/5e200-1) > 1e-15 || math.Abs(Norm2([]float64{3e-200, 4e-200})/5e-200-1) > 1e-15 {
		t.Fatal("Norm2 does not scale")
	}
	if A.T().Norm1() != A.NormInf() {
		t.Fatal("‖Aᵀ‖₁ ≠ ‖A‖∞")
	}
}

func TestInverse(t *testing.T) {
	A := FromRows([][]float64{{1, 2}, {3, 4}})
	X, err := Inverse(A)
	if err != nil {
		t.Fatal(err)
	}
	want := []float64{-2, 1, 1.5, -0.5}
	for k, v := range X.Data {
		if math.Abs(v-want[k]) > 1e-15 {
			t.Fatalf("inverse %v", X.Data)
		}
	}
	if k := A.NormInf() * X.NormInf(); math.Abs(k-21) > 1e-13 {
		t.Fatalf("κ∞ = %v, want 21", k)
	}
	if _, err := Inverse(FromRows([][]float64{{1, 2}, {2, 4}})); err != ErrSingular {
		t.Fatal("singular matrix not found")
	}
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, n := range []int{1, 2, 5, 20} {
		A := New(n, n)
		for k := range A.Data {
			A.Data[k] = r.NormFloat64()
		}
		f, err := Factor(A)
		if err != nil {
			t.Fatal(err)
		}
		x := make([]float64, n)
		for i := range x {
			x[i] = r.NormFloat64()
		}
		b := A.MulVec(x)
		bt := A.MulTVec(x)
		y, yt := f.Solve(b), f.SolveT(bt)
		for i := range x {
			if math.Abs(y[i]-x[i]) > 1e-10 || math.Abs(yt[i]-x[i]) > 1e-10 {
				t.Fatalf("n = %d: solve error", n)
			}
		}
		E := Sub(Mul(A, f.Inverse()), Identity(n))
		if E.NormMax() > 1e-12 {
			t.Fatalf("n = %d: ‖AX − I‖ = %v", n, E.NormMax())
		}
		if d := Sub(Mul(A, A).T(), Mul(A.T(), A.T())).NormMax(); d > 1e-12 {
			t.Fatalf("(AA)ᵀ ≠ AᵀAᵀ: %v", d)
		}
	}
}
