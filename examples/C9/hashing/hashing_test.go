package hashing

import (
	"crypto/sha256"
	"encoding/hex"
	"math/rand"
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
