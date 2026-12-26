package symmetric

// Pad appends p bytes with the value p, 1 <= p <= 16, so that the length
// becomes a multiple of 16.
func Pad(msg []byte) []byte {
	p := 16 - len(msg)%16
	out := append([]byte{}, msg...)
	for i := 0; i < p; i++ {
		out = append(out, byte(p))
	}
	return out
}

// Unpad removes the bytes of Pad. It reports false if they are not right.
func Unpad(msg []byte) ([]byte, bool) {
	if len(msg) == 0 {
		return nil, false
	}
	p := int(msg[len(msg)-1])
	if p < 1 || p > 16 || p > len(msg) {
		return nil, false
	}
	for _, b := range msg[len(msg)-p:] {
		if int(b) != p {
			return nil, false
		}
	}
	return msg[:len(msg)-p], true
}

// region oracle
// Preimage finds x = D_k(c) from the answers of valid(r, c), which tells
// whether the block x + r ends in a correct padding.
func Preimage(valid func(r, c [16]byte) bool, c [16]byte) (x [16]byte) {
	for j := 15; j >= 0; j-- {
		p := byte(16 - j)
		var r [16]byte
		for i := j + 1; i < 16; i++ {
			r[i] = x[i] ^ p
		}
		for g := 0; g < 256; g++ {
			r[j] = byte(g)
			if !valid(r, c) {
				continue
			}
			if j == 15 { // is the padding really one byte 01?
				s := r
				s[14] ^= 1
				if !valid(s, c) {
					continue
				}
			}
			x[j] = byte(g) ^ p
			break
		}
	}
	return x
}

// endregion
