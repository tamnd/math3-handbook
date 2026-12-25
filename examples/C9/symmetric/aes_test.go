package symmetric

import (
	"crypto/aes"
	"encoding/hex"
	"math/rand"
	"testing"
)

func block(s string) (b [16]byte) {
	copy(b[:], unhex(s))
	return b
}

func hexof(b [16]byte) string { return hex.EncodeToString(b[:]) }

func TestField(t *testing.T) {
	same(t, "57*83", Mul(0x57, 0x83), byte(0xc1))
	same(t, "inverse of 53", Inverse(0x53), byte(0xca))
	same(t, "S(00) S(53)", [2]byte{SBox[0], SBox[0x53]}, [2]byte{0x63, 0xed})
	same(t, "S(01)", SBox[1], byte(0x7c))
	seen := map[byte]bool{}
	fixed := 0
	for x, y := range SBox {
		seen[y] = true
		if y == byte(x) || y == byte(x)^0xff {
			fixed++
		}
	}
	same(t, "values, fixed points", [2]int{len(seen), fixed}, [2]int{256, 0})
}

// The vector with the key 00 01 ... 0f is that of FIPS 197 (2001), Appendix
// C.1. The other one is that of Appendix B.
func TestAES(t *testing.T) {
	k, m := block("000102030405060708090a0b0c0d0e0f"), block("00112233445566778899aabbccddeeff")
	same(t, "C.1", hexof(Encrypt(k, m)), "69c4e0d86a7b0430d8cdb78070b4c55a")
	k, m = block("2b7e151628aed2a6abf7158809cf4f3c"), block("3243f6a8885a308d313198a2e0370734")
	same(t, "B", hexof(Encrypt(k, m)), "3925841d02dc09fbdc118597196a0b32")
	rk := ExpandKey(k)
	same(t, "round key 1", hexof(rk[1]), "a0fafe1788542cb123a339392a6c7605")
	same(t, "round key 10", hexof(rk[10]), "d014f9a8c9ee2589e13f0cc8b6630ca6")
	// Round 1 of Appendix B, step by step.
	s := State(m)
	s.AddRoundKey(rk[0])
	same(t, "start", hexof(s), "193de3bea0f4e22b9ac68d2ae9f84808")
	s.SubBytes()
	same(t, "SubBytes", hexof(s), "d42711aee0bf98f1b8b45de51e415230")
	s.ShiftRows()
	same(t, "ShiftRows", hexof(s), "d4bf5d30e0b452aeb84111f11e2798e5")
	s.MixColumns()
	same(t, "MixColumns", hexof(s), "046681e5e0cb199a48f8d37a2806264c")
}

func TestAESAgainstLibrary(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 2000; i++ {
		var k, m, c [16]byte
		rng.Read(k[:])
		rng.Read(m[:])
		lib, _ := aes.NewCipher(k[:])
		lib.Encrypt(c[:], m[:])
		same(t, "encrypt", Encrypt(k, m), c)
		same(t, "decrypt", Decrypt(k, c), m)
	}
}

// Every row of a nonzero input difference holds one 4 and 126 times 2.
func TestSBoxDifferences(t *testing.T) {
	d := Differences(SBox[:])
	for a := 1; a < 256; a++ {
		n := map[int]int{}
		for _, v := range d[a] {
			n[v]++
		}
		same(t, "row", n, map[int]int{0: 129, 2: 126, 4: 1})
	}
}

func weight(b []byte) (w int) {
	for _, x := range b {
		if x != 0 {
			w++
		}
	}
	return w
}

// det returns the determinant over the field of the submatrix of MixColumns
// with the given rows and columns.
func det(rows, cols []int) byte {
	m := [4]byte{2, 3, 1, 1}
	if len(rows) == 0 {
		return 1
	}
	var d byte
	for j, c := range cols {
		rest := append(append([]int{}, cols[:j]...), cols[j+1:]...)
		d ^= Mul(m[(c-rows[0]+4)%4], det(rows[1:], rest))
	}
	return d
}

func subset(s int) (out []int) {
	for i := 0; i < 4; i++ {
		if s>>i&1 == 1 {
			out = append(out, i)
		}
	}
	return out
}

// All 69 square submatrices of the matrix are invertible, so the branch number
// is 5. The words of weight 1 and 2 are tried as well.
func TestBranchNumber(t *testing.T) {
	count := 0
	for r := 1; r < 16; r++ {
		for c := 1; c < 16; c++ {
			if len(subset(r)) == len(subset(c)) {
				count++
				if det(subset(r), subset(c)) == 0 {
					t.Errorf("minor %v %v is 0", subset(r), subset(c))
				}
			}
		}
	}
	same(t, "minors", count, 69)
	same(t, "determinant", det(subset(15), subset(15)), byte(1))
	least := 8
	for i := 0; i < 4; i++ {
		for j := i; j < 4; j++ {
			for x := 1; x < 256; x++ {
				for y := 1; y < 256; y++ {
					var s State
					s[i], s[j] = byte(x), byte(y)
					in := weight(s[:4])
					s.MixColumns()
					if w := in + weight(s[:4]); w < least {
						least = w
					}
				}
			}
		}
	}
	same(t, "branch number", least, 5)
	// MixColumns has order 4.
	s := State(block("00112233445566778899aabbccddeeff"))
	u := s
	for i := 0; i < 4; i++ {
		u.MixColumns()
	}
	same(t, "order 4", u, s)
}

// One changed byte: 4 bytes differ after one round and 16 after two.
func TestDiffusion(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 1000; i++ {
		var key [16]byte
		var a State
		rng.Read(key[:])
		rng.Read(a[:])
		rk := ExpandKey(key)
		b := a
		b[rng.Intn(16)] ^= byte(1 + rng.Intn(255))
		for r := 1; r <= 2; r++ {
			for _, s := range []*State{&a, &b} {
				s.SubBytes()
				s.ShiftRows()
				s.MixColumns()
				s.AddRoundKey(rk[r])
			}
			same(t, "changed bytes", weight(Xor(a[:], b[:])), map[int]int{1: 4, 2: 16}[r])
		}
	}
}

// TestWeightFive counts the columns u with wt(u) + wt(Mu) = 5. Those with at
// least three nonzero bytes are the images under the inverse matrix, M^3.
func TestWeightFive(t *testing.T) {
	count := 0
	for _, times := range []int{1, 3} {
		for i := 0; i < 4; i++ {
			for j := i; j < 4; j++ {
				for x := 1; x < 256; x++ {
					for y := 1; y < 256; y++ {
						if i == j && x != y {
							continue
						}
						var s State
						s[i], s[j] = byte(x), byte(y)
						in := weight(s[:4])
						for k := 0; k < times; k++ {
							s.MixColumns()
						}
						if in+weight(s[:4]) == 5 {
							count++
						}
					}
				}
			}
		}
	}
	same(t, "words of weight 5", count, 14280)
}
