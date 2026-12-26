// Package symmetric holds the programs of C9 Chapter 3: the stream cipher
// ChaCha20 (alg:symc-chacha20), the block cipher AES-128 (alg:symc-aes), modes
// of operation, the padding oracle (alg:symc-padding-oracle), the meeting in
// the middle (alg:symc-meet-middle) and the differential attack on a toy
// cipher (alg:symc-differential). They are written for reading. They are slow,
// and their time depends on the key, so they are not fit for real data. For
// real data use the package crypto and its subpackages of the Go standard
// library.
package symmetric

import (
	"encoding/binary"
	"math/bits"
)

// region quarter
// Quarter mixes the four words a, b, c and d.
func Quarter(a, b, c, d uint32) (uint32, uint32, uint32, uint32) {
	a += b
	d = bits.RotateLeft32(d^a, 16)
	c += d
	b = bits.RotateLeft32(b^c, 12)
	a += b
	d = bits.RotateLeft32(d^a, 8)
	c += d
	b = bits.RotateLeft32(b^c, 7)
	return a, b, c, d
}

// endregion

// ChaChaBlock returns 64 bytes of the pad: the block with the number count.
func ChaChaBlock(key [32]byte, count uint32, nonce [12]byte) [64]byte {
	start := [16]uint32{0x61707865, 0x3320646e, 0x79622d32, 0x6b206574}
	for i := 0; i < 8; i++ {
		start[4+i] = binary.LittleEndian.Uint32(key[4*i:])
	}
	start[12] = count
	for i := 0; i < 3; i++ {
		start[13+i] = binary.LittleEndian.Uint32(nonce[4*i:])
	}
	s := start
	for round := 0; round < 20; round++ {
		for j := 0; j < 4; j++ {
			// Even rounds use the columns, odd rounds the diagonals.
			t := round % 2
			a, b, c, d := j, 4+(j+t)%4, 8+(j+2*t)%4, 12+(j+3*t)%4
			s[a], s[b], s[c], s[d] = Quarter(s[a], s[b], s[c], s[d])
		}
	}
	var out [64]byte
	for i := range s {
		binary.LittleEndian.PutUint32(out[4*i:], s[i]+start[i])
	}
	return out
}

// ChaCha20 adds the pad of (key, nonce), from the block count on, to the text
// m. The same call encrypts and decrypts.
func ChaCha20(key [32]byte, count uint32, nonce [12]byte, m []byte) []byte {
	out := make([]byte, len(m))
	for i := 0; i < len(m); i += 64 {
		pad := ChaChaBlock(key, count+uint32(i/64), nonce)
		for j := i; j < len(m) && j < i+64; j++ {
			out[j] = m[j] ^ pad[j-i]
		}
	}
	return out
}

// Xor adds two words of bytes. It stops at the end of the shorter one.
func Xor(a, b []byte) []byte {
	n := len(a)
	if len(b) < n {
		n = len(b)
	}
	out := make([]byte, n)
	for i := range out {
		out[i] = a[i] ^ b[i]
	}
	return out
}
