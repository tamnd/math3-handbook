package prng

import (
	"crypto/sha256"
	"fmt"
	"math"
	"math/rand"
	"reflect"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if !reflect.DeepEqual(got, want) {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func word(z []int) string {
	s := ""
	for _, b := range z {
		s += fmt.Sprint(b)
	}
	return s
}

func bitsOf(s string) []int {
	z := make([]int, len(s))
	for i := range z {
		z[i] = int(s[i] - '0')
	}
	return z
}

func TestRegister(t *testing.T) {
	z := Register(bitsOf("1100"), bitsOf("0001"), 30)
	same(t, "period", word(z), "000100110101111000100110101111")
	c, ok := Recover(z[:8], 4)
	same(t, "solution", word(c)+fmt.Sprint(ok), "1100true")
	same(t, "exercise", word(Register(bitsOf("1001"), bitsOf("1000"), 12)), "100011110101")
	// The solution predicts every later bit, also when it is not unique.
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 2000; i++ {
		n := 1 + rng.Intn(10)
		c, start := make([]int, n), make([]int, n)
		for j := range c {
			c[j], start[j] = rng.Intn(2), rng.Intn(2)
		}
		z := Register(c, start, 60)
		d, ok := Recover(z, n)
		if !ok || !reflect.DeepEqual(Register(d, z[:n], 60), z) {
			t.Fatalf("register %v from %v not predicted", c, start)
		}
	}
}

func TestRandu(t *testing.T) {
	x := Randu(1, 100000)
	same(t, "start", fmt.Sprint(x[:4]), "[65539 393225 1769499 7077969]")
	low := 0
	var bins [10]int
	for k, v := range x {
		if v < 1<<30 {
			low++
		}
		bins[v*10>>31]++
		if k >= 2 && (v+9*x[k-2])%(1<<31) != 6*x[k-1]%(1<<31) {
			t.Fatal("the relation of three outputs fails")
		}
	}
	same(t, "below one half", low, 49673)
	for _, b := range bins {
		if b < 9790 || b > 10136 {
			t.Errorf("a bin holds %d", b)
		}
	}
}

func TestDecodeExample(t *testing.T) {
	const x = 0b10110010
	oracle := Liar(x, 51)
	wrong := 0
	for r := uint32(0); r < 256; r++ {
		wrong += oracle(r) ^ Dot(x, r)
	}
	same(t, "wrong answers", wrong, 51)
	sample := make([]uint32, 6)
	for j := range sample {
		sample[j] = uint32(sha256.Sum256([]byte{'r', byte(j + 1)})[0])
	}
	same(t, "sample", fmt.Sprint(sample), "[65 107 119 116 197 209]")
	same(t, "votes", fmt.Sprint(Votes(8, sample, oracle, x)), "[50 50 48 54 48 50 50 48]")
	got, ok := Decode(8, sample, oracle, func(y uint32) bool { return y == x })
	same(t, "decoded", fmt.Sprint(got, ok), "178 true")
}

// The decoder gets a new sample until a candidate passes the check, which
// compares SHA-256 values.
func TestDecodeSixteenBits(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	hash := func(x uint32) [32]byte { return sha256.Sum256([]byte{byte(x >> 8), byte(x)}) }
	runs := 0
	for i := 0; i < 100; i++ {
		x := uint32(rng.Intn(1 << 16))
		y := hash(x)
		oracle := func(r uint32) int {
			if rng.Intn(10) < 2 {
				return Dot(x, r) ^ 1
			}
			return Dot(x, r)
		}
		for ok := false; !ok; {
			sample := make([]uint32, 7)
			for j := range sample {
				sample[j] = uint32(rng.Intn(1 << 16))
			}
			var got uint32
			got, ok = Decode(16, sample, oracle, func(c uint32) bool { return hash(c) == y })
			runs++
			if ok && got != x {
				t.Fatalf("decoded %d, want %d", got, x)
			}
		}
	}
	t.Log("runs for 100 words:", runs)
	if runs > 153 {
		t.Errorf("%d runs", runs)
	}
}

func TestBBS(t *testing.T) {
	const n, seed = 1050589, 2024
	same(t, "modulus", 1019*1031, n)
	same(t, "first state", seed*seed%n, 944809)
	same(t, "bits", word(BBS(n, seed, 16)), "1011100100110000")
	p := StatePeriod(n, seed)
	same(t, "state period", p, 25908)
	same(t, "bit period", BitPeriod(n, seed, p), 25908)
	ones := 0
	for _, b := range BBS(n, seed, p) {
		ones += b
	}
	same(t, "ones in a period", ones, 12948)
	same(t, "period modulo 209", StatePeriod(209, 2), 12)
}

func TestBBSSeeds(t *testing.T) {
	// The exercise with the seeds from 2 to 1000: 991 seeds give the
	// period 25908, and the other 8 give 508.
	const n = 1050589
	count := map[int]int{}
	var short []uint64
	for seed := uint64(2); seed <= 1000; seed++ {
		p := StatePeriod(n, seed)
		count[p]++
		if p != 25908 {
			short = append(short, seed)
		}
	}
	same(t, "periods", fmt.Sprint(count), "map[508:8 25908:991]")
	same(t, "short seeds", fmt.Sprint(short), "[264 371 412 513 518 619 660 767]")
}

func TestGGM(t *testing.T) {
	// The function on three bits with the toy generator and the key 2a.
	level := []byte{0x2a}
	for d := 0; d < 3; d++ {
		var next []byte
		for _, s := range level {
			left, right := Small(s)
			next = append(next, left, right)
		}
		level = next
	}
	same(t, "leaves", fmt.Sprintf("%x", level), "bcee9e8e3f396832")
	// A value on a short word gives the values on its extensions.
	k := sha256.Sum256([]byte("key"))
	short := GGM(k, bitsOf("101"))
	same(t, "extension", GGM(short, bitsOf("01")), GGM(k, bitsOf("10101")))
	seen := map[[32]byte]bool{}
	for x := 0; x < 1024; x++ {
		seen[GGM(k, bitsOf(fmt.Sprintf("%010b", x)))] = true
	}
	same(t, "different values", len(seen), 1024)
}

func randomRound(rng *rand.Rand, n int) Round {
	table := make([]uint64, 1<<n)
	for i := range table {
		table[i] = uint64(rng.Intn(1 << n))
	}
	return func(r uint64) uint64 { return table[r] }
}

func TestFeistel(t *testing.T) {
	f1 := func(r uint64) uint64 { return (r*r + 3) % 16 }
	f2 := func(r uint64) uint64 { return (5*r + 7) % 16 }
	l, r := Feistel([]Round{f1, f2}, 3, 9)
	same(t, "block (3, 9)", fmt.Sprint(l, r), "7 3")
	l, r = Feistel([]Round{f1, f2}, 5, 9)
	same(t, "block (5, 9)", fmt.Sprint(l, r), "1 5")
	g1 := func(r uint64) uint64 { return (3*r + 1) % 16 }
	g2 := func(r uint64) uint64 { return (r*r + 5) % 16 }
	l, r = Feistel([]Round{g1, g2}, 6, 11)
	same(t, "exercise", fmt.Sprint(l, r), "4 14")
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 100; i++ {
		f := make([]Round, 1+rng.Intn(5))
		for j := range f {
			f[j] = randomRound(rng, 4)
		}
		seen := map[[2]uint64]bool{}
		for b := uint64(0); b < 256; b++ {
			l, r := Feistel(f, b>>4, b&15)
			seen[[2]uint64{l, r}] = true
			if l, r = Unfeistel(f, l, r); l<<4|r != b {
				t.Fatal("the inverse fails")
			}
		}
		same(t, "different blocks", len(seen), 256)
	}
}

func TestAttacks(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	const runs = 20000
	two, three := 0, 0
	for i := 0; i < runs; i++ {
		f := []Round{randomRound(rng, 4), randomRound(rng, 4), randomRound(rng, 4)}
		if !TwoRounds(func(l, r uint64) (uint64, uint64) { return Feistel(f[:2], l, r) }) {
			t.Fatal("the attack on two rounds fails")
		}
		if !ThreeRounds(func(l, r uint64) (uint64, uint64) { return Feistel(f, l, r) },
			func(l, r uint64) (uint64, uint64) { return Unfeistel(f, l, r) }) {
			t.Fatal("the attack on three rounds fails")
		}
		p := rng.Perm(256)
		inv := make([]int, 256)
		for a, b := range p {
			inv[b] = a
		}
		e := func(l, r uint64) (uint64, uint64) { b := p[l<<4|r]; return uint64(b >> 4), uint64(b & 15) }
		d := func(l, r uint64) (uint64, uint64) { b := inv[l<<4|r]; return uint64(b >> 4), uint64(b & 15) }
		if TwoRounds(e) {
			two++
		}
		if ThreeRounds(e, d) {
			three++
		}
	}
	near(t, "random permutation, two queries", float64(two)/runs, 16.0/255, 0.006)
	near(t, "random permutation, three queries", float64(three)/runs, 1.0/16, 0.006)
	t.Log(two, three)
}
