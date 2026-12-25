package postquantum

// This file belongs to Section 11.7. It holds the few-time scheme FORS of
// alg:pqcs-fors with small toy parameters, and the size formula of
// prop:pqcs-slh-sizes. It is a lesson: it does not follow the byte formats,
// the addresses or the hash calls of FIPS 205.

import (
	"bytes"
	"crypto/sha256"
	"encoding/binary"
)

// SLHParams holds the parameters of a set of SLH-DSA, with w = 16.
type SLHParams struct {
	Name              string
	N, H, D, HP, A, K int
}

// SLHSets are the six parameter sets of Table 2 of FIPS 205.
var SLHSets = []SLHParams{
	{"128s", 16, 63, 7, 9, 12, 14},
	{"128f", 16, 66, 22, 3, 6, 33},
	{"192s", 24, 63, 7, 9, 14, 17},
	{"192f", 24, 66, 22, 3, 8, 33},
	{"256s", 32, 64, 8, 8, 14, 22},
	{"256f", 32, 68, 17, 4, 9, 35},
}

// WOTSLen is the number of chains of a one-time key, len = 2n + 3
// (eq:pqcs-len).
func WOTSLen(n int) int { return 2*n + 3 }

// SLHSize is the number of bytes of a signature (eq:pqcs-slh-size):
// the randomizer, the FORS signature and the hypertree signature.
func SLHSize(p SLHParams) int {
	return (1 + p.K*(1+p.A) + p.H + p.D*WOTSLen(p.N)) * p.N
}

// FORSKey is a toy FORS key: K trees of 2^A leaves over SHA-256.
type FORSKey struct {
	K, A   int
	Secret [][][32]byte // Secret[i][j] = x_{i,j}
	Tree   [][][][32]byte
	Public [32]byte
}

// FORSSig holds, for each tree, the shown secret value and its path.
type FORSSig struct {
	Value [][32]byte
	Path  [][][32]byte
}

func hashOf(parts ...[]byte) [32]byte {
	h := sha256.New()
	for _, p := range parts {
		h.Write(p)
	}
	var out [32]byte
	copy(out[:], h.Sum(nil))
	return out
}

// NewFORSKey derives all secret values from seed. Tree[i][0] is the list of
// leaves of tree i and Tree[i][A] holds its root.
func NewFORSKey(seed []byte, k, a int) *FORSKey {
	t := 1 << a
	key := &FORSKey{K: k, A: a}
	var roots []byte
	for i := 0; i < k; i++ {
		xs := make([][32]byte, t)
		level := make([][32]byte, t)
		for j := 0; j < t; j++ {
			var idx [8]byte
			binary.BigEndian.PutUint32(idx[:4], uint32(i))
			binary.BigEndian.PutUint32(idx[4:], uint32(j))
			xs[j] = hashOf([]byte("secret"), seed, idx[:])
			level[j] = hashOf(xs[j][:])
		}
		levels := [][][32]byte{level}
		for len(level) > 1 {
			next := make([][32]byte, len(level)/2)
			for j := range next {
				next[j] = hashOf(level[2*j][:], level[2*j+1][:])
			}
			levels = append(levels, next)
			level = next
		}
		key.Secret = append(key.Secret, xs)
		key.Tree = append(key.Tree, levels)
		roots = append(roots, level[0][:]...)
	}
	key.Public = hashOf(roots)
	return key
}

// Sign shows x_{i,b_i} and the path of A hashes for each tree i
// (line 1 of alg:pqcs-fors).
func (key *FORSKey) Sign(b []int) FORSSig {
	var sig FORSSig
	for i := 0; i < key.K; i++ {
		j := b[i]
		sig.Value = append(sig.Value, key.Secret[i][j])
		var path [][32]byte
		for lev := 0; lev < key.A; lev++ {
			path = append(path, key.Tree[i][lev][j^1])
			j >>= 1
		}
		sig.Path = append(sig.Path, path)
	}
	return sig
}

// PublicFromSig computes the public key from a signature on b (lines 2 and
// 3 of alg:pqcs-fors, without the comparison).
func PublicFromSig(b []int, sig FORSSig, a int) [32]byte {
	var roots []byte
	for i, x := range sig.Value {
		node := hashOf(x[:])
		j := b[i]
		for lev := 0; lev < a; lev++ {
			if j&1 == 0 {
				node = hashOf(node[:], sig.Path[i][lev][:])
			} else {
				node = hashOf(sig.Path[i][lev][:], node[:])
			}
			j >>= 1
		}
		roots = append(roots, node[:]...)
	}
	return hashOf(roots)
}

// FORSVerify checks a signature on b against the public key.
func FORSVerify(pub [32]byte, b []int, sig FORSSig, a int) bool {
	got := PublicFromSig(b, sig, a)
	return bytes.Equal(got[:], pub[:])
}
