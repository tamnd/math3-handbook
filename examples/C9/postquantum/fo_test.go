package postquantum

import "testing"

func toyKEM(check bool) *ToyKEM {
	g := RunningGroup
	k := &ToyKEM{Group: g, A: 123, H: PowMod(g.G, 123, g.P), S: 77,
		G: NewOracle(g.Order, 1), K: NewOracle(1<<32, 2), K2: NewOracle(1<<32, 3), Check: check}
	k.G.Set(key(530), 456)
	return k
}

// TestToyNumbers checks the numbers of ex:pqcs-reaction-toy.
func TestToyNumbers(t *testing.T) {
	g := RunningGroup
	if PowMod(g.G, g.Order, g.P) != 1 || PowMod(530, g.Order, g.P) != 1 {
		t.Fatal("4 and 530 must lie in the subgroup of order 1019")
	}
	h := PowMod(g.G, 123, g.P)
	if h != 572 {
		t.Fatalf("h = %d, want 572", h)
	}
	c := g.Enc(h, 530, 456)
	if c != (Ciphertext{1777, 930}) || g.Dec(123, c) != 530 {
		t.Fatalf("c* = %v", c)
	}
	c2 := Ciphertext{c.U * g.G % g.P, c.V * h % g.P}
	if c2 != (Ciphertext{991, 1820}) || g.Dec(123, c2) != 530 || g.Enc(h, 530, 457) != c2 {
		t.Fatalf("c' = %v", c2)
	}
	c3 := Ciphertext{c.U * 16 % g.P, c.V * h % g.P * h % g.P}
	if g.Dec(123, c3) != 530 || g.Enc(h, 530, 458) != c3 {
		t.Fatalf("c'' = %v", c3)
	}
}

// TestAttack checks prop:pqcs-reaction-attack: without the check the answer to
// c' is the real key, with the check it is H'(s, c') and differs from it.
func TestAttack(t *testing.T) {
	for _, check := range []bool{false, true} {
		k := toyKEM(check)
		c, k0 := k.Encaps(530)
		if c != (Ciphertext{1777, 930}) || k.Decaps(c) != k0 {
			t.Fatal("an honest ciphertext must give its key")
		}
		c2 := Ciphertext{c.U * k.Group.G % k.Group.P, c.V * k.H % k.Group.P}
		got := k.Decaps(c2)
		if !check && got != k0 {
			t.Fatal("without the check the attack must get K0")
		}
		if check && (got == k0 || got != k.K2.At(key(k.S, c2.U, c2.V))) {
			t.Fatal("with the check the answer must be H'(s, c')")
		}
	}
}

// TestHonestRoundTrip checks that every message of the group gives back its key.
func TestHonestRoundTrip(t *testing.T) {
	k := toyKEM(true)
	g := k.Group
	for e := int64(0); e < g.Order; e++ {
		m := PowMod(g.G, e, g.P)
		c, kk := k.Encaps(m)
		if k.Decaps(c) != kk {
			t.Fatalf("message %d", m)
		}
	}
}
