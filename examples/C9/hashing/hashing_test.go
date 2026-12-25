package hashing

import (
	"crypto/sha256"
	"encoding/hex"
	"math/bits"
	"math/rand"
	"strings"
	"testing"
)

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestSum256(t *testing.T) {
	h := Sum256([]byte("abc"))
	same(t, "SHA-256(abc)", hex.EncodeToString(h[:]),
		"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
	rng := rand.New(rand.NewSource(4))
	for i := 0; i < 1000; i++ {
		m := make([]byte, rng.Intn(300))
		rng.Read(m)
		if Sum256(m) != sha256.Sum256(m) {
			t.Fatalf("text %d of %d bytes differs from crypto/sha256", i, len(m))
		}
	}
}

func TestFirstCollision32(t *testing.T) {
	a, b, v := FirstCollision32()
	same(t, "first pair", [2]int{a, b}, [2]int{69235, 95303})
	same(t, "value", v, uint32(0xc11eb5e6))
	same(t, "Prefix32(69235)", Prefix32(69235), Prefix32(95303))
}

func TestRhoCollision(t *testing.T) {
	f := Trunc(32)
	x, y, ok := RhoCollision(f, 0)
	same(t, "collision found", ok, true)
	same(t, "x", x, uint64(0x6b7690d5))
	same(t, "y", y, uint64(0x7dab59cd))
	same(t, "f(x)", f(x), uint64(0x933d034c))
	same(t, "f(y)", f(y), uint64(0x933d034c))
	g := Trunc(12)
	for x0 := uint64(0); x0 < 50; x0++ {
		x, y, ok := RhoCollision(g, x0)
		if ok && (x == y || g(x) != g(y)) {
			t.Fatalf("start %d: %x and %x are no collision", x0, x, y)
		}
	}
}

func TestToyExtension(t *testing.T) {
	tag := ToyHash([]uint64{345, 3, 141})
	same(t, "tag of (3, 141) under the key 345", tag, uint64(459))
	same(t, "forged tag", ToyExtend(tag, 3, []uint64{500}), uint64(350))
	same(t, "true tag", ToyHash([]uint64{345, 3, 141, 3, 500}), uint64(350))
	rng := rand.New(rand.NewSource(7))
	for i := 0; i < 1000; i++ {
		b := make([]uint64, 1+rng.Intn(8))
		y := make([]uint64, rng.Intn(5))
		for j := range b {
			b[j] = uint64(rng.Intn(Q))
		}
		for j := range y {
			y[j] = uint64(rng.Intn(Q))
		}
		full := append(append(append([]uint64{}, b...), uint64(len(b))), y...)
		if ToyExtend(ToyHash(b), len(b), y) != ToyHash(full) {
			t.Fatalf("extension %d fails", i)
		}
	}
}

func TestMerkleExample(t *testing.T) {
	var leaves [][]byte
	for _, c := range "abcdefgh" {
		leaves = append(leaves, []byte(string(c)))
	}
	root := MerkleRoot(leaves)
	same(t, "root", hex.EncodeToString(root[:]),
		"a5dac6b1ff1dca13dcf9423dcbf1bbb4dbce7e8cbf7f4c014cf40c6c8171a2bd")
	proof := MerkleProof(leaves, 5)
	var got []string
	for _, p := range proof {
		got = append(got, hex.EncodeToString(p[:4]))
	}
	same(t, "proof of f", strings.Join(got, " "), "2824a7cc 49dac0ee 33376a3b")
	if !MerkleVerify(root, 5, []byte("f"), proof) || MerkleVerify(root, 5, []byte("F"), proof) {
		t.Fatal("the proof of the leaf f does not behave")
	}
}

func TestMerkleRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	for trial := 0; trial < 1000; trial++ {
		n := 1 << rng.Intn(7)
		leaves := make([][]byte, n)
		for i := range leaves {
			leaves[i] = make([]byte, 1+rng.Intn(40))
			for k := range leaves[i] {
				leaves[i][k] = byte(rng.Intn(256))
			}
		}
		root := MerkleRoot(leaves)
		i := rng.Intn(n)
		proof := MerkleProof(leaves, i)
		if len(proof) != bits.Len(uint(n))-1 || !MerkleVerify(root, i, leaves[i], proof) {
			t.Fatalf("trial %d: a correct proof fails", trial)
		}
		if n > 1 && string(leaves[i]) != string(leaves[i^1]) && MerkleVerify(root, i^1, leaves[i], proof) {
			t.Fatalf("trial %d: a proof passes at the wrong place", trial)
		}
		old := append([]byte{}, leaves[i]...)
		leaves[i][rng.Intn(len(leaves[i]))] ^= byte(1 + rng.Intn(255))
		if MerkleRoot(leaves) == root || MerkleVerify(root, i, leaves[i], proof) {
			t.Fatalf("trial %d: a changed leaf keeps the root", trial)
		}
		if !MerkleVerify(root, i, old, proof) {
			t.Fatalf("trial %d: the old leaf fails", trial)
		}
	}
}
