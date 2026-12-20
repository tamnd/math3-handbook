// Package kolm holds the examples of F5, Chapter 12: binary strings and
// their numbers, the self-delimiting code, the small description language D
// with its shortest descriptions (alg:kolm-upper), upper bounds from the
// compressor compress/flate, the counting argument checked by listing
// (alg:kolm-count), lower approximations of the halting probability of a
// small prefix-free machine (alg:kolm-omega), and the crossing sequences of
// a one-tape machine.
package kolm

import (
	"bytes"
	"compress/flate"
	"crypto/sha256"
	"fmt"
	"math/big"
	"strconv"
	"strings"
)

// Str is the binary string with the number n: the binary digits of n + 1
// without the leading 1. So Str(0) is the empty string, Str(1) = "0",
// Str(2) = "1" and Str(3) = "00".
func Str(n int) string {
	return strconv.FormatInt(int64(n)+1, 2)[1:]
}

// Num is the number of the binary string x, the inverse of Str.
func Num(x string) int {
	v, err := strconv.ParseInt("1"+x, 2, 64)
	if err != nil {
		panic(err)
	}
	return int(v) - 1
}

// Code is the self-delimiting code 1^|s| 0 s of the string s, of length
// 2|s| + 1. No code is a prefix of another code.
func Code(s string) string {
	return strings.Repeat("1", len(s)) + "0" + s
}

// DecodeCode reads a code from the front of p and returns the string s and
// the rest of p. It reports false when p does not start with a code.
func DecodeCode(p string) (s, rest string, ok bool) {
	k := 0
	for k < len(p) && p[k] == '1' {
		k++
	}
	if k == len(p) || len(p) < 2*k+1 {
		return "", "", false
	}
	return p[k+1 : 2*k+1], p[2*k+1:], true
}

// RunD is the machine D of the text: the program 1u prints u, and the
// program 0 Code(s) u prints u repeated Num(s) times. Every other program,
// the empty one among them, has no output, and RunD reports false.
func RunD(p string) (string, bool) {
	// region rund
	if p == "" {
		return "", false
	}
	if p[0] == '1' {
		return p[1:], true
	}
	s, u, ok := DecodeCode(p[1:])
	if !ok {
		return "", false
	}
	return strings.Repeat(u, Num(s)), true
	// endregion rund
}

// DescribeD is the shortest D-program of x (alg:kolm-upper): the literal
// 1x, or 0 Code(Str(n/d)) u for a block u of length d with x = u^(n/d),
// whichever is shortest, the first found on a tie.
func DescribeD(x string) string {
	// region describe
	best := "1" + x
	n := len(x)
	for d := 1; d <= n; d++ {
		if n%d != 0 || strings.Repeat(x[:d], n/d) != x {
			continue
		}
		p := "0" + Code(Str(n/d)) + x[:d]
		if len(p) < len(best) {
			best = p
		}
	}
	return best
	// endregion describe
}

// CD is the length of the shortest D-program of x, the complexity C_D(x).
func CD(x string) int { return len(DescribeD(x)) }

// Pattern is the string 0101... of length n.
func Pattern(n int) string {
	return strings.Repeat("01", n/2+1)[:n]
}

// PiBits is the string of the first n binary digits of π, from the 11 of the
// integer part on, by Machin's formula π = 16 arctan(1/5) − 4 arctan(1/239)
// in fixed point with 64 guard bits.
func PiBits(n int) string {
	const guard = 64
	one := new(big.Int).Lsh(big.NewInt(1), uint(n+guard))
	arctanInv := func(x int64) *big.Int {
		s := new(big.Int)
		t := new(big.Int).Div(one, big.NewInt(x))
		xx := big.NewInt(x * x)
		q := new(big.Int)
		for k, sign := int64(1), 1; t.Sign() > 0; k, sign = k+2, -sign {
			q.Div(t, big.NewInt(k))
			if sign > 0 {
				s.Add(s, q)
			} else {
				s.Sub(s, q)
			}
			t.Div(t, xx)
		}
		return s
	}
	p := new(big.Int).Mul(big.NewInt(16), arctanInv(5))
	p.Sub(p, new(big.Int).Mul(big.NewInt(4), arctanInv(239)))
	p.Rsh(p, guard+2)
	b := p.Text(2)
	if len(b) != n {
		panic("kolm: PiBits")
	}
	return b
}

// Flips is a string of n bits that stands in for coin flips: the bits of
// the SHA-256 hashes of "coin0", "coin1", ... in turn, each byte from its
// highest bit down.
func Flips(n int) string {
	var sb strings.Builder
	for i := 0; sb.Len() < n; i++ {
		h := sha256.Sum256([]byte(fmt.Sprintf("coin%d", i)))
		for _, b := range h {
			fmt.Fprintf(&sb, "%08b", b)
		}
	}
	return sb.String()[:n]
}

// Pack packs a string of bits, of a length that is a multiple of 8, into
// bytes, each byte from its highest bit down.
func Pack(x string) []byte {
	if len(x)%8 != 0 {
		panic("kolm: Pack needs a multiple of 8 bits")
	}
	out := make([]byte, len(x)/8)
	for i := range out {
		v, _ := strconv.ParseUint(x[8*i:8*i+8], 2, 8)
		out[i] = byte(v)
	}
	return out
}

// FlateBytes is the number of bytes that compress/flate at its best level
// makes of the packed bits of x.
func FlateBytes(x string) int {
	var buf bytes.Buffer
	w, err := flate.NewWriter(&buf, flate.BestCompression)
	if err != nil {
		panic(err)
	}
	w.Write(Pack(x))
	w.Close()
	return buf.Len()
}

// Bounds are two upper bounds on C(x), each up to its own constant: the
// length of the shortest D-program, and 8 times the flate size in bytes
// (0 when the length of x is not a multiple of 8).
type Bounds struct {
	D, Flate int
}

// Upper returns the two bounds of alg:kolm-upper for x.
func Upper(x string) Bounds {
	b := Bounds{D: CD(x)}
	if len(x)%8 == 0 {
		b.Flate = 8 * FlateBytes(x)
	}
	return b
}
