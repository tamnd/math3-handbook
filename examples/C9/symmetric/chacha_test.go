package symmetric

import (
	"encoding/hex"
	"fmt"
	"math"
	"math/bits"
	"math/rand"
	"reflect"
	"strings"
	"testing"
)

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if !reflect.DeepEqual(got, want) {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func unhex(s string) []byte {
	b, err := hex.DecodeString(strings.ReplaceAll(s, " ", ""))
	if err != nil {
		panic(err)
	}
	return b
}

func count32() (k [32]byte) {
	for i := range k {
		k[i] = byte(i)
	}
	return k
}

// The vector of RFC 8439, Section 2.1.1, and the words after each of the four
// steps of the worked example ex:symc-quarter.
func TestQuarter(t *testing.T) {
	a, b, c, d := Quarter(0x11111111, 0x01020304, 0x9b8d6f43, 0x01234567)
	same(t, "quarter", fmt.Sprintf("%08x %08x %08x %08x", a, b, c, d), "ea2a92f4 cb1cf8ce 4581472e 5881c4bb")
	// The small example: only the lowest bit of a is set.
	a, b, c, d = Quarter(1, 0, 0, 0)
	same(t, "one bit", fmt.Sprintf("%08x %08x %08x %08x", a, b, c, d), "10000001 80808808 01010110 01000110")
	same(t, "all zero", fmt.Sprint(Quarter(0, 0, 0, 0)), "0 0 0 0")
}

// The vector of RFC 8439, Section 2.3.2.
func TestChaChaBlock(t *testing.T) {
	var nonce [12]byte
	copy(nonce[:], unhex("000000090000004a00000000"))
	out := ChaChaBlock(count32(), 1, nonce)
	want := unhex("10 f1 e7 e4 d1 3b 59 15 50 0f dd 1f a3 20 71 c4 c7 d1 f4 c7 33 c0 68 03 04 22 aa 9a c3 d4 6c 4e " +
		"d2 82 64 46 07 9f aa 09 14 c2 d7 05 d9 8b 02 a2 b5 12 9c d1 de 16 4e b9 cb d0 83 e8 a2 50 3c 4e")
	same(t, "block", hex.EncodeToString(out[:]), hex.EncodeToString(want))
}

// The vector of RFC 8439, Section 2.4.2.
func TestChaCha20(t *testing.T) {
	var nonce [12]byte
	copy(nonce[:], unhex("000000000000004a00000000"))
	m := "Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, " +
		"sunscreen would be it."
	c := ChaCha20(count32(), 1, nonce, []byte(m))
	same(t, "length", len(c), 114)
	same(t, "start", hex.EncodeToString(c[:16]), "6e2e359a2568f98041ba0728dd0d6981")
	same(t, "end", hex.EncodeToString(c[112:]), "874d")
	same(t, "back", string(ChaCha20(count32(), 1, nonce, c)), m)
}

// spread returns the mean number of state bits that change after the given
// number of rounds when one bit of the nonce changes, over n random states.
func spread(rounds, n int, rng *rand.Rand) float64 {
	run := func(s [16]uint32) [16]uint32 {
		for r := 0; r < rounds; r++ {
			for j := 0; j < 4; j++ {
				t := r % 2
				a, b, c, d := j, 4+(j+t)%4, 8+(j+2*t)%4, 12+(j+3*t)%4
				s[a], s[b], s[c], s[d] = Quarter(s[a], s[b], s[c], s[d])
			}
		}
		return s
	}
	total := 0
	for i := 0; i < n; i++ {
		var s [16]uint32
		for j := range s {
			s[j] = rng.Uint32()
		}
		u := s
		bit := rng.Intn(96)
		u[13+bit/32] ^= 1 << (bit % 32)
		s, u = run(s), run(u)
		for j := range s {
			total += bits.OnesCount32(s[j] ^ u[j])
		}
	}
	return float64(total) / float64(n)
}

func TestSpread(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for r := 1; r <= 6; r++ {
		t.Logf("rounds %d: %.1f bits", r, spread(r, 20000, rng))
	}
	if s := spread(5, 20000, rng); math.Abs(s-256) > 1 {
		t.Errorf("after 5 rounds %.2f bits change, not about 256", s)
	}
}
