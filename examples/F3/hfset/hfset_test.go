package hfset

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestSmallCodes(t *testing.T) {
	want := []string{"∅", "{∅}", "{{∅}}", "{∅, {∅}}", "{{{∅}}}"}
	for n, w := range want {
		if got := String(Decode(big.NewInt(int64(n)))); got != w {
			t.Errorf("Decode(%d) = %s, want %s", n, got, w)
		}
	}
}

func TestRoundTrip(t *testing.T) {
	for n := int64(0); n < 1<<16; n++ {
		b := big.NewInt(n)
		if Encode(Decode(b)).Cmp(b) != 0 {
			t.Fatalf("Encode(Decode(%d)) differs", n)
		}
	}
}

func shuffle(r *rand.Rand, t Tree) Tree {
	u := Tree{}
	for _, y := range t {
		u = append(u, shuffle(r, y))
		if r.Intn(3) == 0 {
			u = append(u, shuffle(r, y)) // a repeated member
		}
	}
	r.Shuffle(len(u), func(i, j int) { u[i], u[j] = u[j], u[i] })
	return u
}

func TestEqualSetsEqualCodes(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n := int64(0); n < 4096; n++ {
		b := big.NewInt(n)
		if Encode(shuffle(r, Decode(b))).Cmp(b) != 0 {
			t.Fatalf("a reordered copy of the set with code %d has another code", n)
		}
	}
}

func TestPowerSize(t *testing.T) {
	for x := uint64(0); x < 1<<12; x++ {
		p := Power(x)
		count := 0
		for i := 0; i < p.BitLen(); i++ {
			count += int(p.Bit(i))
		}
		if count != 1<<Size(x) {
			t.Fatalf("the power set of %d has %d members, want 2^%d", x, count, Size(x))
		}
	}
}

func TestPairUnion(t *testing.T) {
	for a := uint64(0); a < 64; a++ {
		for b := uint64(0); b < 64; b++ {
			p := Pair(a, b)
			if !In(a, p) || !In(b, p) || Size(p) > 2 {
				t.Fatalf("Pair(%d, %d) = %d", a, b, p)
			}
			if Union(p) != a|b {
				t.Fatalf("the union of {%d, %d} is %d", a, b, Union(p))
			}
		}
	}
}

func TestUnionMembers(t *testing.T) {
	for x := uint64(0); x < 1<<16; x++ {
		u := Union(x)
		for z := uint64(0); z < 64; z++ {
			want := false
			for _, y := range Members(x) {
				want = want || In(z, y)
			}
			if In(z, u) != want {
				t.Fatalf("membership of %d in the union of %d", z, x)
			}
		}
	}
}

func TestMinimal(t *testing.T) {
	for x := uint64(1); x < 1<<16; x++ {
		m, ok := Minimal(x)
		if !ok || !In(m, x) || m&x != 0 {
			t.Fatalf("Minimal(%d) = %d is not an ∈-minimal member", x, m)
		}
	}
	if _, ok := Minimal(0); ok {
		t.Fatal("the empty set has no member")
	}
}

func TestMemberCodeSmaller(t *testing.T) {
	for y := uint64(1); y < 1<<16; y++ {
		for _, z := range Members(y) {
			if z >= y {
				t.Fatalf("the member %d of %d has a code that is not smaller", z, y)
			}
		}
	}
}

func TestSep(t *testing.T) {
	even := func(y uint64) bool { return y%2 == 0 }
	if got := Sep(0b111111, even); got != 0b010101 {
		t.Fatalf("Sep = %b", got)
	}
}

func TestStages(t *testing.T) {
	// H_n consists of the codes below t(n), where t(0) = 0 and t(n+1) = 2^t(n).
	tower := []int{0, 1, 2, 4, 16, 65536}
	for n := 0; n <= 5; n++ {
		var h *big.Int
		if n <= 4 {
			h = Stage(n)
		} else {
			h = Power(Stage(4).Uint64())
		}
		want := new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(1), uint(tower[n])), big.NewInt(1))
		if h.Cmp(want) != 0 {
			t.Fatalf("H_%d has the wrong code", n)
		}
	}
}

// TestPairProperty checks the property (a, b) = (c, d) ⇔ a = c and b = d on all pairs of sets with codes below 64,
// and that Coords recovers both coordinates.
func TestPairProperty(t *testing.T) {
	seen := map[[2]uint64][2]uint64{}
	for a := uint64(0); a < 64; a++ {
		for b := uint64(0); b < 64; b++ {
			ms := KPair(a, b)
			var key [2]uint64
			copy(key[:], ms)
			if old, dup := seen[key]; dup {
				t.Fatalf("pairs %v and (%d, %d) are equal", old, a, b)
			}
			seen[key] = [2]uint64{a, b}
			x, y, ok := Coords(ms)
			if !ok || x != a || y != b {
				t.Fatalf("Coords(KPair(%d, %d)) = %d, %d, %v", a, b, x, y, ok)
			}
		}
	}
	if len(seen) != 64*64 {
		t.Fatalf("%d different pairs, want %d", len(seen), 64*64)
	}
	if _, _, ok := Coords([]uint64{3}); ok {
		t.Fatal("{{0, 1}} is not a pair")
	}
	if _, _, ok := Coords([]uint64{2, 5}); ok {
		t.Fatal("{{1}, {0, 2}} is not a pair")
	}
}

// TestPairCodes compares the member codes of KPair with the codes of the trees {{a}, {a, b}} for small a and b.
func TestPairCodes(t *testing.T) {
	for a := uint64(0); a < 5; a++ {
		for b := uint64(0); b < 5; b++ {
			ta, tb := Decode(big.NewInt(int64(a))), Decode(big.NewInt(int64(b)))
			want := Encode(Tree{Tree{ta}, Tree{ta, tb}})
			got := new(big.Int)
			for _, m := range KPair(a, b) {
				got.SetBit(got, int(m), 1)
			}
			if got.Cmp(want) != 0 {
				t.Fatalf("pair (%d, %d): code %v, want %v", a, b, got, want)
			}
		}
	}
	got := new(big.Int)
	for _, m := range KPair(0, 1) {
		got.SetBit(got, int(m), 1)
	}
	if got.Int64() != 10 {
		t.Fatalf("code of (0, 1) = %v, want 10", got)
	}
}

// TestNat checks that code(n + 1) = code(n) + 2^code(n), that the members of n are 0, ..., n-1, and that each
// natural is a transitive set.
func TestNat(t *testing.T) {
	want := []int64{0, 1, 3, 11, 2059}
	for n, w := range want {
		if c := Nat(n); c.Int64() != w {
			t.Fatalf("code of %d = %v, want %d", n, c, w)
		}
	}
	for n := 0; n < 5; n++ {
		c := Nat(n)
		next := new(big.Int).Lsh(big.NewInt(1), uint(c.Int64()))
		next.Add(next, c)
		if Nat(n+1).Cmp(next) != 0 {
			t.Fatalf("code of %d + 1 is not code(n) + 2^code(n)", n)
		}
		ms := Decode(c)
		if len(ms) != n {
			t.Fatalf("%d has %d members", n, len(ms))
		}
		for i, m := range ms {
			if Encode(m).Cmp(Nat(i)) != 0 {
				t.Fatalf("member %d of %d is not the natural %d", i, n, i)
			}
		}
	}
	for n := 0; n < 4; n++ {
		if !Transitive(Nat(n).Uint64()) {
			t.Fatalf("%d is not transitive", n)
		}
	}
	if Transitive(2) {
		t.Fatal("{1} = {{∅}} is transitive")
	}
}
