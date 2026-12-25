package symmetric

import (
	"bytes"
	"math/rand"
	"testing"
)

// TestPad checks Pad and Unpad for all short lengths.
func TestPad(t *testing.T) {
	for n := 0; n < 50; n++ {
		m := bytes.Repeat([]byte{7}, n)
		p := Pad(m)
		u, ok := Unpad(p)
		if len(p)%16 != 0 || !ok || !bytes.Equal(u, m) {
			t.Fatalf("length %d fails", n)
		}
	}
	if _, ok := Unpad([]byte{1, 2, 3, 3}); ok {
		t.Fatal("a wrong padding passes")
	}
}

// TestPaddingExample reads the block of the example in Section 3.5.
func TestPaddingExample(t *testing.T) {
	key := [16]byte(unhex("000102030405060708090a0b0c0d0e0f"))
	c0 := [16]byte(unhex("3243f6a8885a308d313198a2e0370734"))
	c := CBC(key, c0, Pad([]byte("MEET AT PIER 9")))
	queries := 0
	x := Preimage(func(r, c [16]byte) bool {
		queries++
		_, ok := Unpad(CBCDecrypt(key, append(r[:], c[:]...)))
		return ok
	}, [16]byte(c[16:]))
	m := Xor(x[:], c0[:])
	t.Logf("c1 = %x", c[16:])
	t.Logf("x = %x, message %q, %d queries", x, m, queries)
	if string(m[:14]) != "MEET AT PIER 9" {
		t.Fatal("wrong message")
	}
}

// TestPaddingAverage counts the queries for random blocks.
func TestPaddingAverage(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	total, most, runs := 0, 0, 20000
	for n := 0; n < runs; n++ {
		var x [16]byte
		rng.Read(x[:])
		queries := 0
		got := Preimage(func(r, _ [16]byte) bool {
			queries++
			_, ok := Unpad(Xor(x[:], r[:]))
			return ok
		}, [16]byte{})
		if got != x {
			t.Fatalf("wrong block %x for %x", got, x)
		}
		total += queries
		most = max2(most, queries)
	}
	t.Logf("%d blocks: %.1f queries on average, at most %d", runs, float64(total)/float64(runs), most)
	if avg := float64(total) / float64(runs); avg < 2040 || avg > 2075 {
		t.Fatal("the average is far from 16 * 128.5 + 1")
	}
}

func max2(a, b int) int {
	if a > b {
		return a
	}
	return b
}
