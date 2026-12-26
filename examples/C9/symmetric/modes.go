package symmetric

import "encoding/binary"

// ECB encrypts each block of msg by itself. It is here to show why nobody
// should do this. The length of msg is a multiple of 16.
func ECB(key [16]byte, msg []byte) []byte {
	var out []byte
	for i := 0; i < len(msg); i += 16 {
		c := Encrypt(key, [16]byte(msg[i:i+16]))
		out = append(out, c[:]...)
	}
	return out
}

// region modes
// CBC encrypts msg, whose length is a multiple of 16, by cipher block
// chaining. The block c0 must be random.
func CBC(key, c0 [16]byte, msg []byte) []byte {
	out, last := c0[:], c0
	for ; len(msg) > 0; msg = msg[16:] {
		last = Encrypt(key, [16]byte(Xor(last[:], msg[:16])))
		out = append(out, last[:]...)
	}
	return out
}

// CTR encrypts or decrypts msg in counter mode. The nonce must be new.
func CTR(key [16]byte, nonce [12]byte, msg []byte) []byte {
	var out []byte
	for i := 0; i < len(msg); i += 16 {
		x := binary.BigEndian.AppendUint32(nonce[:], uint32(i/16))
		pad := Encrypt(key, [16]byte(x))
		out = append(out, Xor(pad[:], msg[i:])...)
	}
	return out
}

// endregion

// CBCDecrypt undoes CBC and returns the blocks of the message.
func CBCDecrypt(key [16]byte, c []byte) []byte {
	var out []byte
	for i := 16; i < len(c); i += 16 {
		x := Decrypt(key, [16]byte(c[i:i+16]))
		out = append(out, Xor(x[:], c[i-16:i])...)
	}
	return out
}
