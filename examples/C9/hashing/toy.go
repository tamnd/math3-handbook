package hashing

// Q is the prime of the toy hash: its blocks and chain values are the
// numbers 0, ..., Q-1.
const Q = 1019

// ToyCompress is the compression function of the toy hash of the chapter,
// h(z, x) = (z + x)^3 + z modulo Q. It is broken on purpose: collisions are
// easy to find.
func ToyCompress(z, x uint64) uint64 {
	s := (z + x) % Q
	return (s*s%Q*s + z) % Q
}

// ToyHash is the Merkle-Damgård chain of ToyCompress from the start value 1
// over the blocks, followed by a block that holds their number.
func ToyHash(blocks []uint64) uint64 {
	z := uint64(1)
	for _, x := range blocks {
		z = ToyCompress(z, x)
	}
	return ToyCompress(z, uint64(len(blocks))%Q)
}

// ToyExtend continues the chain from the value t = ToyHash(b) of some n
// blocks b, without knowing them: it returns ToyHash of b, then the length
// block n, then the blocks y.
func ToyExtend(t uint64, n int, y []uint64) uint64 {
	z := t
	for _, x := range y {
		z = ToyCompress(z, x)
	}
	return ToyCompress(z, uint64(n+1+len(y))%Q)
}
