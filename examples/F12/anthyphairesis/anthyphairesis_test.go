package anthyphairesis

import (
	"math"
	"math/big"
	"reflect"
	"testing"
)

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func TestNumbers(t *testing.T) {
	q, g, err := Numbers(21, 13)
	if err != nil {
		t.Fatal(err)
	}
	if want := []int64{1, 1, 1, 1, 1, 2}; !reflect.DeepEqual(q, want) || g != 1 {
		t.Errorf("Numbers(21, 13) = %v, %d; want %v, 1", q, g, want)
	}
	if _, _, err := Numbers(0, 5); err == nil {
		t.Error("Numbers(0, 5): no error")
	}
	// For numbers the process ends, and the last remainder is the greatest common measure (Exercise 8).
	for a := int64(1); a <= 60; a++ {
		for b := int64(1); b <= 60; b++ {
			_, g, _ := Numbers(a, b)
			if g != gcd(a, b) {
				t.Fatalf("Numbers(%d, %d) gives %d, gcd is %d", a, b, g, gcd(a, b))
			}
		}
	}
}

func mustQ(t *testing.T, p, q, r, n int64) Quadratic {
	t.Helper()
	x, err := NewQuadratic(p, q, r, n)
	if err != nil {
		t.Fatal(err)
	}
	return x
}

func TestQuadratic(t *testing.T) {
	// Diagonal to side: sqrt 2 = 1 + 1/(2 + 1/(2 + ...)), checked to 20 steps.
	got := mustQ(t, 0, 1, 1, 2).Anthyphairesis(20)
	for i, a := range got {
		want := int64(2)
		if i == 0 {
			want = 1
		}
		if a != want {
			t.Fatalf("sqrt 2, step %d: %d, want %d", i+1, a, want)
		}
	}
	// The golden number (1 + sqrt 5)/2, diagonal to side of the regular pentagon: all ones (Exercises 2 and 14).
	for i, a := range mustQ(t, 1, 1, 2, 5).Anthyphairesis(20) {
		if a != 1 {
			t.Fatalf("golden number, step %d: %d, want 1", i+1, a)
		}
	}
	// Three cases of Theodorus.
	cases := []struct {
		n    int64
		want []int64
	}{
		{3, []int64{1, 1, 2, 1, 2, 1, 2}},
		{5, []int64{2, 4, 4, 4, 4, 4, 4}},
		{17, []int64{4, 8, 8, 8, 8, 8, 8}},
	}
	for _, c := range cases {
		if got := mustQ(t, 0, 1, 1, c.n).Anthyphairesis(len(c.want)); !reflect.DeepEqual(got, c.want) {
			t.Errorf("sqrt %d: %v, want %v", c.n, got, c.want)
		}
	}
	// A negative coefficient: 2 - sqrt 2 = 0.585..., then 1/(2 - sqrt 2) = 1 + sqrt 2 / 2 = 1.707...
	if got := mustQ(t, 2, -1, 1, 2).Anthyphairesis(4); !reflect.DeepEqual(got, []int64{0, 1, 1, 2}) {
		t.Errorf("2 - sqrt 2: %v", got)
	}
	if _, err := NewQuadratic(0, 1, 1, 9); err == nil {
		t.Error("NewQuadratic with a square: no error")
	}
	if _, err := NewQuadratic(0, 1, 0, 2); err == nil {
		t.Error("NewQuadratic with r = 0: no error")
	}
}

func TestSideDiagonal(t *testing.T) {
	a, d := SideDiagonal(7)
	wa := []int64{1, 2, 5, 12, 29, 70, 169}
	wd := []int64{1, 3, 7, 17, 41, 99, 239}
	for i := range wa {
		if a[i].Int64() != wa[i] || d[i].Int64() != wd[i] {
			t.Fatalf("n = %d: (%v, %v), want (%d, %d)", i+1, a[i], d[i], wa[i], wd[i])
		}
	}
	// d_n^2 - 2 a_n^2 = (-1)^n, and |d_n/a_n - sqrt 2| < 1/a_n^2 (Exercise 7), for n up to 40.
	a, d = SideDiagonal(40)
	for i := range a {
		n := i + 1
		v := new(big.Int).Mul(d[i], d[i])
		v.Sub(v, new(big.Int).Lsh(new(big.Int).Mul(a[i], a[i]), 1))
		want := int64(1)
		if n%2 == 1 {
			want = -1
		}
		if v.Int64() != want {
			t.Fatalf("n = %d: d^2 - 2a^2 = %v, want %d", n, v, want)
		}
		if n <= 12 {
			an, dn := float64(a[i].Int64()), float64(d[i].Int64())
			if math.Abs(dn/an-math.Sqrt2) >= 1/(an*an) {
				t.Errorf("n = %d: |d/a - sqrt 2| is not below 1/a^2", n)
			}
		}
	}
	if a, d := SideDiagonal(0); a != nil || d != nil {
		t.Error("SideDiagonal(0) is not empty")
	}
}

func TestPolygonAreas(t *testing.T) {
	ar := PolygonAreas(20)
	want := []float64{2, 2.828427, 3.061467}
	for i, w := range want {
		if math.Abs(ar[i]-w) > 1e-6 {
			t.Errorf("polygon %d: area %.7f, want %.6f", 4<<i, ar[i], w)
		}
	}
	// Each doubling takes more than half of what is left of the circle (XII.2), and the areas tend to pi.
	for i := 1; i < len(ar); i++ {
		if ar[i]-ar[i-1] <= (math.Pi-ar[i-1])/2 {
			t.Errorf("doubling %d takes not more than half", i)
		}
	}
	if math.Abs(ar[len(ar)-1]-math.Pi) > 1e-10 {
		t.Errorf("last area %.12f is not close to pi", ar[len(ar)-1])
	}
}
