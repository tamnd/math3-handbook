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
