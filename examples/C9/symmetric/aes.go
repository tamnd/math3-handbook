package symmetric

import "math/bits"

// Mul multiplies two elements of the field with 256 elements. A byte holds
// the coefficients of a polynomial over F_2, taken modulo
// x^8 + x^4 + x^3 + x + 1.
func Mul(a, b byte) byte {
	var p byte
	for ; b > 0; b >>= 1 {
		if b&1 == 1 {
			p ^= a
		}
		carry := a >> 7
		a <<= 1
		if carry == 1 {
			a ^= 0x1b
		}
	}
	return p
}

// Inverse returns the inverse of a in the field, and 0 for a = 0. It is the
// power a^254.
func Inverse(a byte) byte {
	p := byte(1)
	for i := 0; i < 254; i++ {
		p = Mul(p, a)
	}
	return p
}

// SBox is the S-box of AES and InvSBox its inverse.
var SBox, InvSBox = tables()

func tables() (s, inv [256]byte) {
	for i := range s {
		b := Inverse(byte(i))
		r := b
		for j := 1; j <= 4; j++ {
			r ^= bits.RotateLeft8(b, j)
		}
		s[i] = r ^ 0x63
		inv[s[i]] = byte(i)
	}
	return s, inv
}

// State holds the 16 bytes of a block. Byte i stands in row i%4 and column
// i/4 of the square.
type State [16]byte

// ExpandKey returns the 11 round keys of AES-128.
func ExpandKey(key [16]byte) (rk [11]State) {
	rk[0] = key
	c := byte(1)
	for r := 1; r <= 10; r++ {
		for i := 0; i < 16; i++ {
			switch {
			case i < 4:
				rk[r][i] = rk[r-1][i] ^ SBox[rk[r-1][12+(i+1)%4]]
			default:
				rk[r][i] = rk[r-1][i] ^ rk[r][i-4]
			}
		}
		// The constant enters in the first word, so it reaches all four.
		for i := 0; i < 16; i += 4 {
			rk[r][i] ^= c
		}
		c = Mul(c, 2)
	}
	return rk
}

// SubBytes applies the S-box to each byte.
func (s *State) SubBytes() {
	for i := range s {
		s[i] = SBox[s[i]]
	}
}

// ShiftRows moves row i by i places to the left.
func (s *State) ShiftRows() {
	old := *s
	for i := range s {
		s[i] = old[(i+4*(i%4))%16]
	}
}

// MixColumns multiplies each column by the circulant matrix (2, 3, 1, 1).
func (s *State) MixColumns() {
	for c := 0; c < 16; c += 4 {
		a := [4]byte{s[c], s[c+1], s[c+2], s[c+3]}
		for i := 0; i < 4; i++ {
			s[c+i] = Mul(2, a[i]) ^ Mul(3, a[(i+1)%4]) ^ a[(i+2)%4] ^ a[(i+3)%4]
		}
	}
}

// AddRoundKey adds the round key k.
func (s *State) AddRoundKey(k State) {
	for i := range s {
		s[i] ^= k[i]
	}
}

// region encrypt
// Encrypt sends one block through AES-128.
func Encrypt(key, block [16]byte) [16]byte {
	rk := ExpandKey(key)
	s := State(block)
	s.AddRoundKey(rk[0])
	for r := 1; r <= 10; r++ {
		s.SubBytes()
		s.ShiftRows()
		if r < 10 {
			s.MixColumns()
		}
		s.AddRoundKey(rk[r])
	}
	return s
}

// endregion

// Decrypt undoes Encrypt: the inverse steps in the reverse order.
func Decrypt(key, block [16]byte) [16]byte {
	rk := ExpandKey(key)
	s := State(block)
	for r := 10; r >= 1; r-- {
		s.AddRoundKey(rk[r])
		if r < 10 {
			// MixColumns has order 4 as a linear map.
			s.MixColumns()
			s.MixColumns()
			s.MixColumns()
		}
		old := s
		for i := range s {
			s[(i+4*(i%4))%16] = InvSBox[old[i]]
		}
	}
	s.AddRoundKey(rk[0])
	return s
}

// Differences returns the table of differences of a map s on the numbers
// 0, ..., len(s)-1: the entry (a, b) counts the x with s(x) + s(x+a) = b.
func Differences(s []byte) [][]int {
	d := make([][]int, len(s))
	for a := range d {
		d[a] = make([]int, len(s))
		for x := range s {
			d[a][s[x]^s[x^a]]++
		}
	}
	return d
}
