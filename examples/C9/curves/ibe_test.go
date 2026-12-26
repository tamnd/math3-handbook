package curves

import (
	"bytes"
	"fmt"
	"testing"
)

func toyIBE(s int64) IBE {
	return IBE{E: super2, N: 17, P: pairP, Pub: super2.Mul(s, pairP)}
}

// The example of Section 7.7: master key s = 5, identity "bob", r = 3.
func TestIBEExample(t *testing.T) {
	S := toyIBE(5)
	Q := S.H1([]byte("bob"))
	d := S.Extract(5, []byte("bob"))
	k := int64(0)
	for a := int64(1); a < 17; a++ {
		if super2.Mul(a, pairP) == Q {
			k = a
		}
	}
	m := []byte("hi")
	U, V := S.Encrypt([]byte("bob"), m, 3)
	g := super2.F.Pow(super2.Pairing(17, Q, S.Pub), 3)
	t.Logf("Pub = %v, Q = %v = %dP, d = %v, U = %v, g^r = %v, V = %x", S.Pub, Q, k, d, U, g, V)
	if k == 0 || !super2.On(Q) {
		t.Fatal("H1(bob) is not in the group of P")
	}
	if got := S.Decrypt(d, U, V); !bytes.Equal(got, m) {
		t.Fatalf("Decrypt = %q", got)
	}
	if super2.Pairing(17, d, U) != g {
		t.Fatal("e(d, U) != g^r")
	}
}

func TestIBECorrect(t *testing.T) {
	m := []byte("a message of 22 bytes!")
	for s := int64(1); s < 17; s++ {
		S := toyIBE(s)
		for i := 0; i < 20; i++ {
			id := []byte(fmt.Sprintf("user%d", i))
			d := S.Extract(s, id)
			for r := int64(1); r < 17; r++ {
				U, V := S.Encrypt(id, m, r)
				if !bytes.Equal(S.Decrypt(d, U, V), m) {
					t.Fatalf("s = %d, id = %s, r = %d", s, id, r)
				}
			}
		}
	}
}

// In the toy group of order 17 many identities share a key: count the
// distinct values of H1 on 100 identities.
func TestIBEToySize(t *testing.T) {
	S := toyIBE(5)
	seen := map[Point2]bool{}
	for i := 0; i < 100; i++ {
		Q := S.H1([]byte(fmt.Sprintf("user%d", i)))
		if super2.Mul(17, Q) != (Point2{Inf: true}) || Q.Inf {
			t.Fatal("H1 is not of order 17")
		}
		seen[Q] = true
	}
	t.Logf("H1 takes %d values on 100 identities", len(seen))
	if len(seen) > 16 {
		t.Fatal("more than 16 points of order 17")
	}
}
