package zones

import (
	"math/rand/v2"
	"testing"
)

func run(z *Tape, rounds int, d func(t int) int) {
	for t := 1; t <= rounds; t++ {
		z.Move(d(t))
	}
}

// The head moves right in each of 1024 rounds (ex:tihi-zones).
func TestOneDirection(t *testing.T) {
	for m := 1; m <= 12; m++ {
		z := New("")
		run(z, 1<<m, func(int) int { return 1 })
		if want := (m + 2) << m; z.Moved != want {
			t.Fatalf("2^%d rounds: %d symbols, want %d", m, z.Moved, want)
		}
	}
	z := New("")
	run(z, 1024, func(int) int { return 1 })
	if z.Moved != 12288 || z.Last[0] != 512 || z.Last[5] != 16 || z.Last[9] != 1 || z.Last[10] != 1 {
		t.Fatal(z.Moved, z.Last)
	}
	if 10*z.Moved != 12*1024*10 {
		t.Fatal("12288 is not 1.2 * 1024 * 10")
	}
}

// The head goes to and fro (ex:tihi-zones and exr:tihi-to-and-fro).
func TestToAndFro(t *testing.T) {
	z := New("")
	run(z, 1024, func(t int) int { return 2*(t%2) - 1 })
	if z.Moved != 2048 || z.Last[0] != 1024 {
		t.Fatal(z.Moved, z.Last)
	}
}

// The zones hold the same tape as a plain tape, and the excess of each zone obeys the bounds of the proof.
func TestAgainstPlainTape(t *testing.T) {
	rng := rand.New(rand.NewPCG(14, 1))
	for try := 0; try < 12; try++ {
		const N = 700
		w := make([]byte, rng.IntN(300))
		plain := map[int]byte{}
		for i := range w {
			w[i] = byte('0' + rng.IntN(2))
			plain[i] = w[i]
		}
		z, pos := New(string(w)), 0
		at := func(i int) byte {
			if b, ok := plain[i]; ok {
				return b
			}
			return Blank
		}
		for r := 1; r <= N; r++ {
			b := byte('0' + rng.IntN(3))
			z.Center, plain[pos] = b, b
			d := rng.IntN(3) - 1
			if try%2 == 0 { // long walks in one direction
				d = 1 - 2*((r/(20*try+7))%2)
			}
			z.Move(d)
			pos += d
			left := 0
			for i := range z.Left {
				e := z.Excess(i)
				if len(z.Left[i])+len(z.Right[i]) != 6<<i || e < -2 || e > 2 || r%(2<<i) == 0 && (e < -1 || e > 1) {
					t.Fatalf("round %d, zone %d: excess %d", r, i, e)
				}
				left += len(z.Left[i])
			}
			for i, b := range []byte(z.Word()) {
				if b != at(pos-left+i) {
					t.Fatalf("round %d: wrong symbol at cell %d", r, pos-left+i)
				}
			}
		}
	}
}

// walk gives the moved symbols for each round, in thousandths, for a random walk of the head (exr:tihi-random-walk).
func walk(rounds int, seed uint64) int {
	rng := rand.New(rand.NewPCG(seed, 0))
	z := New("")
	run(z, rounds, func(int) int { return 2*rng.IntN(2) - 1 })
	return z.Moved * 1000 / rounds
}

func TestRandomWalk(t *testing.T) {
	want := map[int][3]int{10: {2914, 2888, 2916}, 13: {3034, 3088, 3051}, 16: {3054, 3074, 3049}, 19: {3059, 3069, 3075}}
	for m, w := range want {
		for seed := range w {
			if got := walk(1<<m, uint64(seed+1)); got != w[seed] || got > 3100 {
				t.Errorf("2^%d rounds, seed %d: %d, want %d", m, seed+1, got, w[seed])
			}
		}
	}
}
