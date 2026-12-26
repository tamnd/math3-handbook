package hashing

// LeafHash is the value of a leaf of a Merkle tree: SHA-256 of the byte 0x00
// followed by the data, as in RFC 6962.
func LeafHash(d []byte) [32]byte {
	return Sum256(append([]byte{0x00}, d...))
}

// NodeHash is the value of an inner node: SHA-256 of the byte 0x01 followed
// by the values of the left and the right child.
func NodeHash(l, r [32]byte) [32]byte {
	in := append([]byte{0x01}, l[:]...)
	return Sum256(append(in, r[:]...))
}

// levels returns the values of all nodes of the tree over the leaves, level
// by level from the leaves up. The number of leaves must be a power of two.
func levels(leaves [][]byte) [][][32]byte {
	n := len(leaves)
	if n == 0 || n&(n-1) != 0 {
		panic("hashing: the number of leaves must be a power of two")
	}
	lv := make([][32]byte, n)
	for i, d := range leaves {
		lv[i] = LeafHash(d)
	}
	out := [][][32]byte{lv}
	for len(lv) > 1 {
		up := make([][32]byte, len(lv)/2)
		for i := range up {
			up[i] = NodeHash(lv[2*i], lv[2*i+1])
		}
		out = append(out, up)
		lv = up
	}
	return out
}

// MerkleRoot returns the root value of the Merkle tree over the leaves.
func MerkleRoot(leaves [][]byte) [32]byte {
	lv := levels(leaves)
	return lv[len(lv)-1][0]
}

// MerkleProof returns the proof for the leaf i: the values of the siblings of
// the nodes on the path from the leaf to the root, from the bottom up.
func MerkleProof(leaves [][]byte, i int) [][32]byte {
	lv := levels(leaves)
	proof := make([][32]byte, 0, len(lv)-1)
	for j := 0; j < len(lv)-1; j++ {
		proof = append(proof, lv[j][(i>>j)^1])
	}
	return proof
}

// region merkle-verify

// MerkleVerify checks that d is the leaf i of a tree with the given root and
// with 2^len(proof) leaves. At level j, bit j of i says whether the value so
// far is the right child (bit 1) or the left child (bit 0).
func MerkleVerify(root [32]byte, i int, d []byte, proof [][32]byte) bool {
	if i < 0 || i>>len(proof) != 0 {
		return false
	}
	v := LeafHash(d)
	for j, p := range proof {
		if (i>>j)&1 == 1 {
			v = NodeHash(p, v)
		} else {
			v = NodeHash(v, p)
		}
	}
	return v == root
}

// endregion
