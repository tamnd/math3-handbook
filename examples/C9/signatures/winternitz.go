package signatures

import (
	"crypto/sha256"
	"io"
)

// region winternitz
// The parameters of the text: base w = 16 and hashes of n = 32 bytes, so
// the hash of a message has 64 digits and the checksum, at most 64*15 = 960,
// has 3 digits.
const (
	WotsW    = 16
	WotsN    = 32
	WotsLen1 = 64
	WotsLen2 = 3
	WotsLen  = WotsLen1 + WotsLen2
)

// Chain applies the step f = SHA-256 to x, steps times. Real schemes use a
// different step in each place of each chain; one hash keeps the lesson short.
func Chain(x [WotsN]byte, steps int) [WotsN]byte {
	for i := 0; i < steps; i++ {
		x = sha256.Sum256(x[:])
	}
	return x
}

// WotsDigits returns the digits that the hash h opens: its 64 digits in base
// 16, then the 3 digits of the checksum C = sum of (15 - a_i).
func WotsDigits(h [WotsN]byte) []int {
	d := make([]int, 0, WotsLen)
	for _, b := range h {
		d = append(d, int(b>>4), int(b&15))
	}
	c := 0
	for _, a := range d {
		c += WotsW - 1 - a
	}
	for i := WotsLen2 - 1; i >= 0; i-- {
		d = append(d, (c>>(4*i))&15)
	}
	return d
}

// WotsKey is a key pair: the starts and the ends of the 67 chains.
type WotsKey struct {
	Secret [WotsLen][WotsN]byte
	Public [WotsLen][WotsN]byte
}

// WotsKeyGen reads the starts of the chains from r and walks each chain to
// its end.
func WotsKeyGen(r io.Reader) (*WotsKey, error) {
	k := new(WotsKey)
	for i := range k.Secret {
		if _, err := io.ReadFull(r, k.Secret[i][:]); err != nil {
			return nil, err
		}
		k.Public[i] = Chain(k.Secret[i], WotsW-1)
	}
	return k, nil
}

// Sign opens the point f^a(x_i) in chain i for each digit a. A key may sign
// one message only.
func (k *WotsKey) Sign(msg []byte) [WotsLen][WotsN]byte {
	var sig [WotsLen][WotsN]byte
	for i, a := range WotsDigits(sha256.Sum256(msg)) {
		sig[i] = Chain(k.Secret[i], a)
	}
	return sig
}

// WotsVerify walks each opened point the remaining 15 - a steps and
// compares with the end of the chain.
func WotsVerify(pub *[WotsLen][WotsN]byte, msg []byte, sig *[WotsLen][WotsN]byte) bool {
	for i, a := range WotsDigits(sha256.Sum256(msg)) {
		if Chain(sig[i], WotsW-1-a) != pub[i] {
			return false
		}
	}
	return true
}

// endregion
