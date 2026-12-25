package symmetric

import (
	"math/bits"
	"math/rand"
	"testing"
)

// TestToy checks the inverse, and that one changed bit changes about half of
// the bits of the output.
func TestToy(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	changed, runs := 0, 100000
	for i := 0; i < runs; i++ {
		k, x := uint16(rng.Uint32()), rng.Uint32()
		if ToyInverse(k, Toy(k, x)) != x {
			t.Fatal("the inverse is wrong")
		}
		changed += bits.OnesCount32(Toy(k, x) ^ Toy(k, x^1<<rng.Intn(32)))
	}
	if avg := float64(changed) / float64(runs); avg < 15.8 || avg > 16.2 {
		t.Fatalf("%.2f of 32 bits change", avg)
	}
}

// TestMeetMiddle is the example of Section 3.6.
func TestMeetMiddle(t *testing.T) {
	secret := KeyPair{0x1a2b, 0x3c4d}
	double := func(k KeyPair, m uint32) uint32 { return Toy(k.K2, Toy(k.K1, m)) }
	m1, m2 := uint32(0), uint32(1)
	c1, c2 := double(secret, m1), double(secret, m2)
	t.Logf("c1 = %08x, c2 = %08x", c1, c2)
	found := MeetMiddle(m1, c1)
	right := 0
	for _, k := range found {
		ok := double(k, m2) == c2
		t.Logf("candidate %04x %04x: %v", k.K1, k.K2, ok)
		if ok {
			right++
			if k != secret {
				t.Fatal("a wrong pair passes")
			}
		}
	}
	if right != 1 {
		t.Fatal("the pair was not found")
	}
}

// TestCandidates counts the wrong candidates for random keys.
func TestCandidates(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	wrong, runs := 0, 60
	for i := 0; i < runs; i++ {
		k, m := KeyPair{uint16(rng.Uint32()), uint16(rng.Uint32())}, rng.Uint32()
		wrong += len(MeetMiddle(m, Toy(k.K2, Toy(k.K1, m)))) - 1
	}
	t.Logf("%.2f wrong candidates on average", float64(wrong)/float64(runs))
	if wrong < 35 || wrong > 90 {
		t.Fatal("the number is far from 1")
	}
}
