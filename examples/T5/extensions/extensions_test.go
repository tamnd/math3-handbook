package extensions

import (
	"math/big"
	"math/rand"
	"reflect"
	"testing"
)

func field(t *testing.T, p, n int, a []int, g [][]int) *Field {
	t.Helper()
	k, err := New(p, n, a, g)
	if err != nil {
		t.Fatal(err)
	}
	return k
}

// The fields of the tests: Q_2(zeta_3, cbrt 2), an unramified field, a wild
// field, and a field with an Eisenstein polynomial over the unramified step.
func fields(t *testing.T) []*Field {
	return []*Field{
		field(t, 2, 12, []int{1, 1}, [][]int{{-2, 0}, {0, 0}, {0, 0}}),
		field(t, 5, 8, []int{2, 0}, [][]int{{-5, 0}}),
		field(t, 3, 12, []int{0}, [][]int{{3}, {0}, {-3}}),
		field(t, 3, 9, []int{1, 0}, [][]int{{3, 3}, {0, 6}}),
	}
}

func random(k *Field, r *rand.Rand) Elem {
	x := k.Zero()
	for j := range x {
		for i := range x[j] {
			x[j][i] = r.Intn(k.M)
		}
	}
	return x
}

func TestFieldLaws(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for _, k := range fields(t) {
		for i := 0; i < 60; i++ {
			x, y, z := random(k, r), random(k, r), random(k, r)
			if !reflect.DeepEqual(k.Mul(x, y), k.Mul(y, x)) ||
				!reflect.DeepEqual(k.Mul(k.Mul(x, y), z), k.Mul(x, k.Mul(y, z))) ||
				!reflect.DeepEqual(k.Mul(x, k.Add(y, 1, z)), k.Add(k.Mul(x, y), 1, k.Mul(x, z))) {
				t.Fatal("a ring law fails")
			}
			if a, b := k.Val(x), k.Val(y); a+b < k.E*(k.N-2) && k.Val(k.Mul(x, y)) != a+b {
				t.Fatalf("v(xy) = %d, want %d + %d", k.Val(k.Mul(x, y)), a, b)
			}
			if k.Val(x) == 0 {
				y, err := k.Inv(x)
				if err != nil || !reflect.DeepEqual(k.Mul(x, y), k.Int(1)) {
					t.Fatal("wrong inverse", err)
				}
			}
		}
		if k.Val(k.Pi()) != 1 || k.Val(k.Int(k.P)) != k.E {
			t.Error("wrong valuation of Pi or of p")
		}
	}
}

func TestInverseExample(t *testing.T) {
	k := fields(t)[0] // Pi^3 = 2, so 3(1+Pi)^(-1) = 1 - Pi + Pi^2
	y, err := k.Inv(k.Add(k.Int(1), 1, k.Pi()))
	if err != nil {
		t.Fatal(err)
	}
	want := Elem{{1, 0}, {k.M - 1, 0}, {1, 0}}
	if got := k.Mul(k.Int(3), y); !reflect.DeepEqual(got, want) {
		t.Errorf("got %v", got)
	}
	x := Elem{{0, 2}, {0, 0}, {1, 0}} // 2z + Pi^2
	if k.Val(x) != 2 {
		t.Errorf("valuation %d, want 2", k.Val(x))
	}
	// 1 + z + Pi is a unit, z^2 = -1 - z.
	if k.Val(Elem{{1, 1}, {1, 0}, {0, 0}}) != 0 {
		t.Error("1 + z + Pi is not a unit")
	}
}

func TestRoots(t *testing.T) {
	k := fields(t)
	for _, c := range []struct {
		k    *Field
		h    []int
		want int
	}{
		{k[0], []int{-2, 0, 0}, 3}, {k[0], []int{1, 1}, 2}, {k[0], []int{2, 2, 0}, 3},
		{k[1], []int{-3, 0}, 2}, {k[1], []int{-5, 0}, 0},
		{k[2], []int{1, -3, 0}, 3}, {k[2], []int{-2, 0, 0}, 0},
	} {
		if got, err := c.k.Roots(c.h); err != nil || got != c.want {
			t.Errorf("Roots(%v) = %d, %v, want %d", c.h, got, err, c.want)
		}
	}
}

// 1 - zeta: x^p - 1 has p roots in the field of the shifted polynomial, for
// zeta - 1 a root of ((x+1)^(p^n) - 1)/((x+1)^(p^(n-1)) - 1).
func TestCyclotomic(t *testing.T) {
	for _, c := range []struct {
		p, m int
		g    []int
	}{
		{2, 4, []int{2, 2}}, {3, 3, []int{3, 3}}, {5, 5, []int{5, 10, 10, 5}}, {3, 9, []int{3, 9, 18, 21, 15, 6}},
	} {
		rows := make([][]int, len(c.g))
		for i, a := range c.g {
			rows[i] = []int{a}
		}
		k := field(t, c.p, 10, []int{0}, rows)
		zeta := k.Add(k.Pi(), 1, k.Int(1))
		z, norm := k.Int(1), k.Int(1)
		for a := 1; a < c.m; a++ {
			z = k.Mul(z, zeta)
			if a%c.p != 0 {
				norm = k.Mul(norm, k.Add(k.Int(1), -1, z))
			}
		}
		if !reflect.DeepEqual(k.Mul(z, zeta), k.Int(1)) {
			t.Errorf("zeta^%d is not 1", c.m)
		}
		if !reflect.DeepEqual(norm, k.Int(c.p)) {
			t.Errorf("m = %d: the norm of 1 - zeta is not %d", c.m, c.p)
		}
	}
}

func TestMassFormula(t *testing.T) {
	for _, c := range []struct{ p, n, m, classes int }{
		{2, 2, 4, 6}, {3, 2, 2, 2}, {5, 2, 2, 2}, {2, 3, 2, 1}, {3, 3, 3, 9}, {5, 3, 2, 1},
	} {
		list, err := List(c.p, c.n, c.m, 12)
		if err != nil {
			t.Fatal(err)
		}
		total := 0
		for _, k := range list {
			total += k.Number
		}
		mass := new(big.Rat)
		for _, k := range list {
			q := big.NewRat(1, 1)
			for i := 0; i < k.D-c.n+1; i++ {
				q.Mul(q, big.NewRat(1, int64(c.p)))
			}
			share := new(big.Rat).Mul(q, big.NewRat(1, int64(k.Aut)))
			if share.Cmp(big.NewRat(int64(k.Number), int64(total))) != 0 {
				t.Errorf("p = %d, %v: share %v, found %d of %d", c.p, k.G, share, k.Number, total)
			}
			mass.Add(mass, new(big.Rat).Mul(q, big.NewRat(int64(c.n), int64(k.Aut))))
			t.Logf("p=%d n=%d g=%v d=%d aut=%d number=%d of %d", c.p, c.n, k.G, k.D, k.Aut, k.Number, total)
		}
		if len(list) != c.classes || mass.Cmp(big.NewRat(int64(c.n), 1)) != 0 {
			t.Errorf("p = %d, n = %d: %d classes, mass %v", c.p, c.n, len(list), mass)
		}
	}
}

func TestErrors(t *testing.T) {
	if _, err := New(2, 8, []int{0}, [][]int{{4}, {0}}); err == nil {
		t.Error("x^2 + 4 is not an Eisenstein polynomial")
	}
	if _, err := New(2, 40, []int{0}, [][]int{{2}, {0}}); err == nil {
		t.Error("the precision is too large")
	}
	k := fields(t)[0]
	if _, err := k.Inv(k.Pi()); err == nil {
		t.Error("Pi is not a unit")
	}
}
