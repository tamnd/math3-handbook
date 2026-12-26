package symmetric

import (
	"math/rand"
	"sort"
	"testing"
)

// TestSmall checks the parts of the small cipher and prints a row of its table.
func TestSmall(t *testing.T) {
	for x := 0; x < 1<<16; x++ {
		if Move(Move(uint16(x))) != uint16(x) || Sub(Box4Inv, Sub(Box4, uint16(x))) != uint16(x) {
			t.Fatal("a part of the cipher is not a permutation")
		}
	}
	top := 0
	table := Differences(Box4[:])
	for a := 1; a < 16; a++ {
		t.Logf("%x: %v", a, table[a])
		for _, n := range table[a] {
			if n > top {
				top = n
			}
		}
	}
	if top != 8 || table[11][2] != 8 || table[4][6] != 6 || table[2][5] != 6 {
		t.Fatal("wrong table of differences")
	}
}

// attack encrypts n pairs with the first difference of the trail and returns
// the counts for the guesses of the last round key.
func attack(rng *rand.Rand, rk [5]uint16, b Trail, n int) map[uint16]int {
	pairs := make([][2]uint16, n)
	for i := range pairs {
		x := uint16(rng.Uint32())
		pairs[i] = [2]uint16{Small(rk, x), Small(rk, x^b.In[0])}
	}
	return Count(pairs, b.In[3], Mask(b.In[3]))
}

// TestTrails searches all trails over three rounds and runs the attack of
// Section 3.7 with the best one.
func TestTrails(t *testing.T) {
	best := map[uint16]Trail{}
	var b Trail
	for a, u := range Trails() {
		if m := Mask(uint16(a)); u.P > best[m].P {
			best[m] = u
		}
		if u.P > b.P {
			b = u
		}
	}
	if b.P != 9.0/256 || b.In != [4]uint16{0xb0b0, 0x00a0, 0x2000, 0x0808} {
		t.Fatalf("best trail %04x with %v", b.In, b.P)
	}
	for m, u := range best {
		t.Logf("mask %04x: %04x, probability %.5f", m, u.In, u.P)
	}

	rng := rand.New(rand.NewSource(8))
	for _, n := range []int{50, 100, 200, 400} {
		hits, wins, runs := 0, 0, 200
		for run := 0; run < runs; run++ {
			var rk [5]uint16
			for i := range rk {
				rk[i] = uint16(rng.Uint32())
			}
			right := rk[4] & 0x0f0f
			count := attack(rng, rk, b, n)
			second := 0
			for g, c := range count {
				if g != right && c > second {
					second = c
				}
			}
			hits += count[right]
			if count[right] > second {
				wins++
			}
		}
		t.Logf("%d pairs: right guess counted %.2f times on average, first in %d of %d runs",
			n, float64(hits)/float64(runs), wins, runs)
		if n == 400 && wins < 195 {
			t.Fatal("the attack fails too often")
		}
	}
}

// TestLastKey is the example of Section 3.7.
func TestLastKey(t *testing.T) {
	rk := [5]uint16{0x3a94, 0xd63f, 0x4d62, 0x9e17, 0x5b2c}
	b := Trail{In: [4]uint16{0xb0b0, 0x00a0, 0x2000, 0x0808}}
	count := attack(rand.New(rand.NewSource(9)), rk, b, 400)
	guesses := make([]uint16, 0, len(count))
	for g := range count {
		guesses = append(guesses, g)
	}
	sort.Slice(guesses, func(i, j int) bool {
		a, b := count[guesses[i]], count[guesses[j]]
		return a > b || a == b && guesses[i] < guesses[j]
	})
	for _, g := range guesses[:5] {
		t.Logf("  %04x: %d", g, count[g])
	}
	if guesses[0] != rk[4]&0x0f0f {
		t.Fatal("the attack fails")
	}
}
