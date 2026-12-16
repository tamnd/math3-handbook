package wellorder

import (
	"math/rand"
	"testing"
)

func TestTotalOrdersPass(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for n := 0; n <= 9; n++ {
		for k := 0; k < 30; k++ {
			p := rng.Perm(n)
			list, ok := Check(FromList(p))
			if !ok || len(list) != n {
				t.Fatalf("the order %v failed", p)
			}
			for i := range p {
				if list[i] != p[i] {
					t.Fatalf("order %v listed as %v", p, list)
				}
			}
		}
	}
}

func TestBadRelationsFail(t *testing.T) {
	cyc := New(3) // 0 < 1 < 2 < 0
	cyc.Less[0][1], cyc.Less[1][2], cyc.Less[2][0] = true, true, true
	refl := FromList([]int{0, 1, 2})
	refl.Less[1][1] = true
	part := New(2) // 0 and 1 are not comparable
	sym := FromList([]int{0, 1})
	sym.Less[1][0] = true
	for i, r := range []Relation{cyc, refl, part, sym} {
		if _, ok := Check(r); ok {
			t.Errorf("relation %d passed", i)
		}
	}
}

func TestCompareAgreesWithSizes(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for k := 0; k < 200; k++ {
		m, n := rng.Intn(8), rng.Intn(8)
		a, b := FromList(rng.Perm(m)), FromList(rng.Perm(n))
		f, c, ok := Compare(a, b)
		if !ok {
			t.Fatal("well-orders were rejected")
		}
		want := 0
		if m < n {
			want = -1
		} else if m > n {
			want = 1
		}
		if c != want || len(f) != min(m, n) {
			t.Fatalf("sizes %d, %d: case %d with %d pairs", m, n, c, len(f))
		}
		for x := range f { // f keeps the order
			for y := range f {
				if a.Less[x][y] != b.Less[f[x]][f[y]] {
					t.Fatalf("f does not keep the order at %d, %d", x, y)
				}
			}
		}
	}
}

func TestOrderType(t *testing.T) {
	// the Compute exercise: 3 < 1 < 4 < 0 < 2 has order type 5, and 4 has 2 elements below it
	list, ok := Check(FromList([]int{3, 1, 4, 0, 2}))
	if !ok || len(list) != 5 || list[2] != 4 {
		t.Fatalf("got %v", list)
	}
}
