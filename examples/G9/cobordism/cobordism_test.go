package cobordism

import (
	"math/big"
	"math/rand"
	"reflect"
	"testing"
)

func sigma(t *testing.T, a [][]int64) int {
	t.Helper()
	p, n, err := Signature(a)
	if err != nil {
		t.Fatal(err)
	}
	return p - n
}

func negative(a [][]int64) [][]int64 { return Tensor([][]int64{{-1}}, a) }

func TestSignature(t *testing.T) {
	one := [][]int64{{1}}
	for _, c := range []struct {
		name     string
		a        [][]int64
		pos, neg int
	}{
		{"empty", nil, 0, 0},
		{"zero", [][]int64{{0, 0}, {0, 0}}, 0, 0},
		{"CP2", one, 1, 0},
		{"-CP2", negative(one), 0, 1},
		{"S2xS2", Hyperbolic(), 1, 1},
		{"E8", E8(), 8, 0},
		{"K3", Sum(negative(E8()), negative(E8()), Hyperbolic(), Hyperbolic(), Hyperbolic()), 3, 19},
		{"CP2 + CP2 - CP2", Sum(one, one, negative(one)), 2, 1},
		{"the example of the text", [][]int64{{0, 1, 2}, {1, 0, 3}, {2, 3, 1}}, 1, 2},
		{"singular", [][]int64{{1, 2}, {2, 4}}, 1, 0},
	} {
		p, n, err := Signature(c.a)
		if err != nil || p != c.pos || n != c.neg {
			t.Errorf("%s: %d, %d, %v", c.name, p, n, err)
		}
	}
	for _, bad := range [][][]int64{{{1, 2}, {3, 4}}, {{1, 2}}} {
		if _, _, err := Signature(bad); err != ErrForm {
			t.Errorf("%v: %v", bad, err)
		}
	}
}

// slides changes the basis by k random slides with coefficient 1 or -1. A
// slide that makes an entry larger than the limit is undone.
func slides(r *rand.Rand, a [][]int64, k int) {
	const limit = 1 << 40
	for ; k > 0; k-- {
		i, j := r.Intn(len(a)), r.Intn(len(a))
		if i == j {
			continue
		}
		m := int64(2*r.Intn(2) - 1)
		Slide(a, i, j, m)
		for _, x := range a[i] {
			if x > limit || x < -limit {
				Slide(a, i, j, -m)
				break
			}
		}
	}
}

func TestBaseChange(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	for range 300 {
		n := 1 + r.Intn(8)
		a := make([][]int64, n)
		for i := range a {
			a[i] = make([]int64, n)
		}
		for i := range a {
			for j := 0; j <= i; j++ {
				x := int64(r.Intn(7) - 3)
				a[i][j], a[j][i] = x, x
			}
		}
		p, q, err := Signature(a)
		if err != nil {
			t.Fatal(err)
		}
		slides(r, a, 30)
		p2, q2, err := Signature(a)
		if err != nil || p != p2 || q != q2 {
			t.Fatalf("%v: %d, %d is not %d, %d", a, p2, q2, p, q)
		}
	}
}

func TestProducts(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	random := func() [][]int64 {
		var f [][][]int64
		for range 1 + r.Intn(3) {
			f = append(f, [][][]int64{{{1}}, {{-1}}, Hyperbolic(), {{2, 1}, {1, 1}}}[r.Intn(4)])
		}
		a := Sum(f...)
		slides(r, a, 5)
		return a
	}
	for range 100 {
		a, b := random(), random()
		if sigma(t, Tensor(a, b)) != sigma(t, a)*sigma(t, b) {
			t.Fatalf("%v, %v", a, b)
		}
		if sigma(t, Sum(a, b)) != sigma(t, a)+sigma(t, b) {
			t.Fatalf("%v, %v", a, b)
		}
	}
}

// TestEven is the computation of the exercise on even unimodular forms.
func TestEven(t *testing.T) {
	r := rand.New(rand.NewSource(88))
	seen := map[int]int{}
	for range 1000 {
		var f [][][]int64
		want := 0
		for range r.Intn(3) {
			if r.Intn(2) == 0 {
				f, want = append(f, E8()), want+8
			} else {
				f, want = append(f, negative(E8())), want-8
			}
		}
		for range 1 + r.Intn(3) {
			f = append(f, Hyperbolic())
		}
		a := Sum(f...)
		slides(r, a, 100)
		for i := range a {
			if a[i][i]%2 != 0 {
				t.Fatal("an odd diagonal entry")
			}
		}
		s := sigma(t, a)
		if s != want || s%8 != 0 {
			t.Fatalf("signature %d, not %d", s, want)
		}
		seen[s]++
	}
	t.Log("signatures of 1000 even unimodular forms:", seen)
	odd := map[int]int{}
	for range 1000 {
		var f [][][]int64
		for range 1 + r.Intn(9) {
			f = append(f, [][]int64{{int64(2*r.Intn(2) - 1)}})
		}
		a := Sum(f...)
		slides(r, a, 100)
		odd[((sigma(t, a)%8)+8)%8]++
	}
	t.Log("remainders modulo 8 of 1000 odd unimodular forms:", odd)
	if len(odd) != 8 {
		t.Error("a remainder is missing")
	}
}

func ints(b []*big.Int) []int64 {
	v := make([]int64, len(b))
	for i := range b {
		v[i] = b[i].Int64()
	}
	return v
}

func TestRanks(t *testing.T) {
	if got := ints(Unoriented(12)); !reflect.DeepEqual(got, []int64{1, 0, 1, 0, 2, 1, 3, 1, 5, 3, 8, 5, 12}) {
		t.Error(got)
	}
	or := ints(Oriented(40))
	for n, x := range or {
		if n%4 != 0 && x != 0 {
			t.Error(n, x)
		}
	}
	for k, p := range []int64{1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42} {
		if or[4*k] != p {
			t.Error(k, or[4*k])
		}
	}
	// Count the partitions of n without a part 2^j - 1 in a second way.
	var parts func(n, largest int) int64
	parts = func(n, largest int) int64 {
		if n == 0 {
			return 1
		}
		var s int64
		for d := min(n, largest); d > 0; d-- {
			if d != 1 && d != 3 && d != 7 && d != 15 && d != 31 {
				s += parts(n-d, d)
			}
		}
		return s
	}
	un := Unoriented(100)
	for n := range 41 {
		if un[n].Int64() != parts(n, n) {
			t.Error(n)
		}
	}
	t.Log("dimensions of N_13 to N_20:", un[13:21], " N_100:", un[100])
	t.Log("rank of Omega_100:", Oriented(100)[100])
}

func TestClass(t *testing.T) {
	// CP^2 x CP^2 - CP^4 has the signature 0 and is not 0.
	c := Class([]Term{{1, []int{2, 2}}, {-1, []int{4}}})
	if len(c) != 2 || SignatureOf(c) != 0 {
		t.Error(c)
	}
	// Products with an odd factor are torsion, and the order plays no role.
	c = Class([]Term{{1, []int{1, 3}}, {2, []int{2, 4}}, {-2, []int{4, 0, 2}}, {5, []int{3, 3}}})
	if len(c) != 0 {
		t.Error(c)
	}
}

func TestPontryagin(t *testing.T) {
	for _, c := range []struct {
		factors  []int
		p1sq, p2 int64
	}{
		{[]int{4}, 25, 10}, {[]int{2, 2}, 18, 9}, {[]int{1, 3}, 0, 0}, {[]int{1, 1, 2}, 0, 0}, {[]int{1, 1, 1, 1}, 0, 0},
	} {
		p1sq, p2 := Pontryagin(c.factors)
		if p1sq != c.p1sq || p2 != c.p2 {
			t.Error(c.factors, p1sq, p2)
		}
		if s := SignatureOf(Class([]Term{{1, c.factors}})); 45*s != 7*p2-p1sq {
			t.Error(c.factors, s)
		}
	}
	// The quaternionic projective plane has p_1^2 = 4 and p_2 = 7.
	x, y := Decompose(4, 7)
	if x.Cmp(big.NewRat(3, 1)) != 0 || y.Cmp(big.NewRat(-2, 1)) != 0 {
		t.Error(x, y)
	}
	t.Log("HP^2 =", x, "[CP^2 x CP^2] +", y, "[CP^4]")
}
