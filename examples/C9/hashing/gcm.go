package hashing

import (
	"crypto/aes"
	"crypto/subtle"
	"encoding/binary"
)

// gfMul multiplies two blocks in the field of 2^128 elements of GCM, by
// Algorithm 1 of NIST SP 800-38D. Bit 0 is the top bit of byte 0.
func gfMul(x, y [16]byte) [16]byte {
	var z [16]byte
	v := y
	for i := 0; i < 128; i++ {
		if x[i/8]>>(7-uint(i%8))&1 == 1 {
			for j := range z {
				z[j] ^= v[j]
			}
		}
		lsb := v[15] & 1
		for j := 15; j > 0; j-- {
			v[j] = v[j]>>1 | v[j-1]<<7
		}
		v[0] >>= 1
		if lsb == 1 {
			v[0] ^= 0xe1
		}
	}
	return z
}

// inc32 adds 1 modulo 2^32 to the last four bytes of a counter block.
func inc32(b *[16]byte) {
	binary.BigEndian.PutUint32(b[12:], binary.BigEndian.Uint32(b[12:])+1)
}

// gcmInput is A || 0^v || C || 0^u || [len(A)]_64 || [len(C)]_64, with the
// lengths in bits, as in Step 5 of Algorithm 4 of SP 800-38D.
func gcmInput(header, c []byte) []byte {
	pad := func(x []byte) []byte {
		return append(append([]byte{}, x...), make([]byte, (16-len(x)%16)%16)...)
	}
	in := append(pad(header), pad(c)...)
	in = binary.BigEndian.AppendUint64(in, 8*uint64(len(header)))
	return binary.BigEndian.AppendUint64(in, 8*uint64(len(c)))
}

// region gcm
// ghash evaluates the polynomial code at the point h: with the blocks
// X_1, ..., X_m of the input it returns X_1 h^m + ... + X_m h.
func ghash(h [16]byte, in []byte) [16]byte {
	var y, x [16]byte
	for i := 0; i < len(in); i += 16 {
		copy(x[:], in[i:i+16])
		for j := range y {
			y[j] ^= x[j]
		}
		y = gfMul(y, h)
	}
	return y
}

// GCMSeal encrypts m with AES in counter mode and computes the tag over the
// header and the ciphertext. The nonce has 12 bytes.
func GCMSeal(key, nonce, header, m []byte) (c []byte, tag [16]byte) {
	block, err := aes.NewCipher(key)
	if err != nil {
		panic(err)
	}
	var h, j0, pad [16]byte
	block.Encrypt(h[:], h[:]) // H = E_K(0^128), the point
	copy(j0[:], nonce)
	j0[15] = 1 // J_0 = N || 0^31 || 1
	c = make([]byte, len(m))
	ctr := j0
	for i := 0; i < len(m); i += 16 {
		inc32(&ctr)
		block.Encrypt(pad[:], ctr[:])
		for j := i; j < len(m) && j < i+16; j++ {
			c[j] = m[j] ^ pad[j-i]
		}
	}
	s := ghash(h, gcmInput(header, c))
	block.Encrypt(pad[:], j0[:]) // E_K(J_0), the pad of the tag
	for j := range tag {
		tag[j] = s[j] ^ pad[j]
	}
	return c, tag
}

// endregion

// GCMOpen checks the tag over the header and the ciphertext, and only then
// decrypts. It returns false, the sign for rejection, if the tag does not
// match.
func GCMOpen(key, nonce, header, c []byte, tag [16]byte) ([]byte, bool) {
	block, err := aes.NewCipher(key)
	if err != nil {
		panic(err)
	}
	var h, j0, pad, want [16]byte
	block.Encrypt(h[:], h[:])
	copy(j0[:], nonce)
	j0[15] = 1
	s := ghash(h, gcmInput(header, c))
	block.Encrypt(pad[:], j0[:])
	for j := range want {
		want[j] = s[j] ^ pad[j]
	}
	if subtle.ConstantTimeCompare(want[:], tag[:]) != 1 {
		return nil, false
	}
	// Counter mode is its own inverse, so sealing c gives back m.
	m, _ := GCMSeal(key, nonce, header, c)
	return m, true
}
