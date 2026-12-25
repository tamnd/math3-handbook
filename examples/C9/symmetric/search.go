package symmetric

import "math/bits"

// Toy is a cipher for experiments. It has blocks of 32 bits and keys of only
// 16 bits: 8 rounds of a Feistel network with the S-box of AES.
func Toy(key uint16, block uint32) uint32 {
	l, r := uint16(block>>16), uint16(block)
	for _, k := range toyKeys(key) {
		l, r = r, l^toyMix(r^k)
	}
	return uint32(r)<<16 | uint32(l)
}

// ToyInverse undoes Toy: the same rounds, last round first.
func ToyInverse(key uint16, block uint32) uint32 {
	l, r := uint16(block>>16), uint16(block)
	rk := toyKeys(key)
	for i := 7; i >= 0; i-- {
		l, r = r, l^toyMix(r^rk[i])
	}
	return uint32(r)<<16 | uint32(l)
}

// toyMix sends both bytes through the S-box and mixes the result.
func toyMix(x uint16) uint16 {
	y := uint16(SBox[x>>8])<<8 | uint16(SBox[x&255])
	return y ^ bits.RotateLeft16(y, 5) ^ bits.RotateLeft16(y, 11)
}

func toyKeys(key uint16) (rk [8]uint16) {
	for i := range rk {
		key = toyMix(key ^ uint16(i))
		rk[i] = key
	}
	return rk
}

// KeyPair holds the two keys of a double encryption.
type KeyPair struct{ K1, K2 uint16 }

// region meet
// MeetMiddle returns all pairs with Toy(k2, Toy(k1, m)) = c.
func MeetMiddle(m, c uint32) (found []KeyPair) {
	table := make(map[uint32][]uint16)
	for k := 0; k < 1<<16; k++ {
		y := Toy(uint16(k), m)
		table[y] = append(table[y], uint16(k))
	}
	for k := 0; k < 1<<16; k++ {
		for _, k1 := range table[ToyInverse(uint16(k), c)] {
			found = append(found, KeyPair{k1, uint16(k)})
		}
	}
	return found
}

// endregion
