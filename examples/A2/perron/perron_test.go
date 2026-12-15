package perron

import (
	"math"
	"testing"
)

func TestPositive(t *testing.T) {
	// The matrix of the example of Section 13.6: r = 3, x = (1, 2)/3.
	a := [][]float64{{1, 1}, {2, 2}}
	res, err := Vector(a, 1e-12, 1000)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(res.Upper-3) > 1e-10 || math.Abs(res.X[0]-1.0/3) > 1e-10 {
		t.Fatalf("result %+v", res)
	}
	if !(res.Lower <= 3+1e-12 && 3 <= res.Upper+1e-12) {
		t.Fatalf("bounds %v %v miss 3", res.Lower, res.Upper)
	}
}

func TestPeriodic(t *testing.T) {
	// The cyclic shift on three states is irreducible, not primitive,
	// and has the Perron root 1 with the vector (1, 1, 1)/3.
	a := [][]float64{{0, 1, 0}, {0, 0, 1}, {1, 0, 0}}
	ok, _ := IsIrreducible(a)
	prim, _, _ := IsPrimitive(a)
	if !ok || prim {
		t.Fatalf("irreducible %v primitive %v", ok, prim)
	}
	res, err := Vector(a, 1e-12, 100)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(res.Upper-1) > 1e-12 {
		t.Fatalf("root %v", res.Upper)
	}
}

func TestStochastic(t *testing.T) {
	// A column-stochastic matrix has the Perron root 1.
	p := [][]float64{{0.5, 0.2, 0.3}, {0.3, 0.6, 0.3}, {0.2, 0.2, 0.4}}
	res, err := Vector(p, 1e-13, 1000)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(res.Lower-1) > 1e-12 || math.Abs(res.Upper-1) > 1e-12 {
		t.Fatalf("bounds %v %v", res.Lower, res.Upper)
	}
}

func TestPatterns(t *testing.T) {
	red := [][]float64{{1, 1}, {0, 1}}
	if ok, _ := IsIrreducible(red); ok {
		t.Fatal("upper triangular is reducible")
	}
	// Wielandt's matrix of order n needs the power (n-1)^2 + 1.
	n := 5
	w := make([][]float64, n)
	for i := range w {
		w[i] = make([]float64, n)
		if i+1 < n {
			w[i][i+1] = 1
		}
	}
	w[n-1][0], w[n-1][1] = 1, 1
	prim, k, _ := IsPrimitive(w)
	if !prim || k != (n-1)*(n-1)+1 {
		t.Fatalf("primitive %v at %d", prim, k)
	}
	if _, err := Vector([][]float64{{-1}}, 1e-9, 10); err != ErrNegative {
		t.Fatal("want ErrNegative")
	}
}
