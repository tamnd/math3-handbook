package dlog

import (
	"crypto/rand"
	"math"
	"math/big"
	mrand "math/rand"
	"testing"
)

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func n(x int64) *big.Int { return big.NewInt(x) }

func TestGroups(t *testing.T) {
	for _, gr := range []Group{Running(), Group256()} {
		if !gr.P.ProbablyPrime(30) || !gr.Q.ProbablyPrime(30) {
			t.Fatalf("P or Q is not prime: %v", gr.P)
		}
		pm := new(big.Int).Lsh(gr.Q, 1)
		same(t, "2Q+1 = P", pm.Add(pm, n(1)).Cmp(gr.P), 0)
		same(t, "g^Q", gr.Exp(gr.G, gr.Q).Cmp(n(1)), 0)
	}
	same(t, "bits of P", Group256().P.BitLen(), 256)
}

func TestExchange(t *testing.T) {
	gr := Running()
	A, B, K := Exchange(gr, n(123), n(456))
	same(t, "A", A.Int64(), int64(572))
	same(t, "B", B.Int64(), int64(1777))
	same(t, "K", K.Int64(), int64(348))
	same(t, "A^b", gr.Exp(A, n(456)).Int64(), int64(348))
	E, KA, KB := Middle(gr, n(123), n(456), n(789))
	same(t, "E", E.Int64(), int64(1332))
	same(t, "Alice's key", KA.Int64(), int64(386))
	same(t, "Bob's key", KB.Int64(), int64(360))
	same(t, "adversary's key with Alice", gr.Exp(A, n(789)).Int64(), int64(386))
}

func TestElGamal(t *testing.T) {
	gr := Running()
	h := gr.Exp(gr.G, n(123))
	c1, c2 := ElGamalEncrypt(gr, h, n(530), n(456))
	same(t, "c1", c1.Int64(), int64(1777))
	same(t, "c2", c2.Int64(), int64(930))
	m0, ok := ElGamalDecrypt(gr, n(123), c1, c2)
	same(t, "decryption", ok && m0.Int64() == 530, true)
	// 7 is a primitive root, not a square modulo 2039, so (c1, 7) is refused.
	_, ok = ElGamalDecrypt(gr, n(123), c1, n(7))
	same(t, "7 refused", ok, false)
	// Multiplying c2 by g = 4 multiplies the text by 4: 1681 decrypts to 81.
	m4, _ := ElGamalDecrypt(gr, n(123), c1, gr.Mul(c2, gr.G))
	same(t, "c2 g", gr.Mul(c2, gr.G).Int64(), int64(1681))
	same(t, "text 4m", m4.Int64(), int64(81))
	// The text 2m: multiply c2 by 2, which is a square modulo 2039.
	same(t, "2 is a square", gr.Exp(n(2), gr.Q).Int64(), int64(1))
	c2x := gr.Mul(c2, n(2))
	same(t, "changed c2", c2x.Int64(), int64(1860))
	m2, _ := ElGamalDecrypt(gr, n(123), c1, c2x)
	same(t, "changed text", m2.Int64(), int64(1060))
	// The group of 256 bits.
	g256 := Group256()
	x, _ := rand.Int(rand.Reader, g256.Q)
	r, _ := rand.Int(rand.Reader, g256.Q)
	m := g256.Exp(g256.G, n(987654321))
	h256 := g256.Exp(g256.G, x)
	d1, d2 := ElGamalEncrypt(g256, h256, m, r)
	m256, ok := ElGamalDecrypt(g256, x, d1, d2)
	same(t, "256-bit round trip", ok && m256.Cmp(m) == 0, true)
}

func TestCramerShoup(t *testing.T) {
	// A fixed source, so that the test does not depend on luck: in the
	// running group a changed ciphertext passes the full check for about 2 in
	// 1019 keys.
	src := mrand.New(mrand.NewSource(9))
	for _, gr := range []Group{Running(), Group256()} {
		sk := CSSecret{}
		for _, p := range []**big.Int{&sk.X1, &sk.X2, &sk.Y1, &sk.Y2, &sk.Z1, &sk.Z2} {
			*p, _ = rand.Int(src, gr.Q)
		}
		w, _ := rand.Int(src, new(big.Int).Sub(gr.Q, n(1)))
		g2 := gr.Exp(gr.G, w.Add(w, n(1)))
		pk := CSKey(gr, g2, sk, []byte("hash key"))
		m := gr.Exp(gr.G, n(530))
		for _, full := range []bool{false, true} {
			r, _ := rand.Int(src, gr.Q)
			ct := CSEncrypt(gr, pk, m, r, full)
			got, ok := CSDecrypt(gr, pk, sk, ct, full)
			same(t, "valid", ok, true)
			same(t, "round trip", got.Cmp(m), 0)
			// A changed v is refused.
			bad := ct
			bad.V = gr.Mul(ct.V, gr.G)
			_, ok = CSDecrypt(gr, pk, sk, bad, full)
			same(t, "changed v refused", ok, false)
			// Multiplying e by g1 keeps the light scheme valid and gives m g1;
			// the full scheme refuses it, since the hash changes.
			mal := ct
			mal.E = gr.Mul(ct.E, gr.G)
			got, ok = CSDecrypt(gr, pk, sk, mal, full)
			if full {
				same(t, "full scheme refuses e g1", ok, false)
			} else {
				same(t, "light scheme accepts e g1", ok, true)
				same(t, "light scheme gives m g1", got.Cmp(gr.Mul(m, gr.G)), 0)
			}
		}
	}
}

func TestCramerShoupExample(t *testing.T) {
	gr := Running()
	sk := CSSecret{n(11), n(22), n(0), n(0), n(33), n(44)}
	pk := CSKey(gr, n(1024), sk, nil)
	same(t, "g2", gr.Exp(gr.G, n(5)).Int64(), int64(1024))
	same(t, "c", pk.C.Int64(), int64(1565))
	same(t, "h", pk.H.Int64(), int64(681))
	ct := CSEncrypt(gr, pk, n(530), n(456), false)
	same(t, "u1", ct.U1.Int64(), int64(1777))
	same(t, "u2", ct.U2.Int64(), int64(386))
	same(t, "e", ct.E.Int64(), int64(1641))
	same(t, "v", ct.V.Int64(), int64(1016))
	m, ok := CSDecrypt(gr, pk, sk, ct, false)
	same(t, "decrypts", ok && m.Int64() == 530, true)
	mal := ct
	mal.E = gr.Mul(ct.E, gr.G)
	same(t, "e g1", mal.E.Int64(), int64(447))
	m, ok = CSDecrypt(gr, pk, sk, mal, false)
	same(t, "changed e decrypts to 81", ok && m.Int64() == 81, true)
	bad := ct
	bad.U2 = gr.Mul(ct.U2, gr.G)
	_, ok = CSDecrypt(gr, pk, sk, bad, false)
	same(t, "changed u2 refused", ok, false)
}

func TestKangaroo(t *testing.T) {
	const p, q, g = 2039, 1019, 4
	x, ok, jumps := Kangaroo(p, q, g, 572, 0, q-1, 7, 48)
	same(t, "found", ok, true)
	same(t, "log of 572", x, int64(123))
	same(t, "jumps", jumps, 102)
	total, worst := 0, 0
	for e := int64(0); e < q; e++ {
		x, ok, jumps := Kangaroo(p, q, g, powMod(g, e, p), 0, q-1, 7, 48)
		if !ok || x != e {
			t.Fatalf("kangaroo failed on %d", e)
		}
		total += jumps
		worst = max(worst, jumps)
	}
	same(t, "jumps over all 1019 targets", total, 91034)
	same(t, "worst case", worst, 123)
}

// TestKangarooSettings checks the table of the exercise exr:dlgc-compute:
// the run for 572 and the count of failures over all targets for four
// choices of k and N.
func TestKangarooSettings(t *testing.T) {
	const p, q, g = 2039, 1019, 4
	cases := []struct {
		k, n, jumps, fails int
		ok                 bool
	}{
		{5, 20, 215, 0, true},
		{6, 32, 166, 802, false},
		{7, 48, 102, 0, true},
		{8, 64, 77, 2, true},
	}
	for _, c := range cases {
		x, ok, jumps := Kangaroo(p, q, g, 572, 0, q-1, c.k, c.n)
		same(t, "found 572", ok, c.ok)
		same(t, "jumps for 572", jumps, c.jumps)
		if ok {
			same(t, "log of 572", x, int64(123))
		}
		fails := 0
		for e := int64(0); e < q; e++ {
			xe, oke, _ := Kangaroo(p, q, g, powMod(g, e, p), 0, q-1, c.k, c.n)
			if !oke {
				fails++
			} else if xe != e {
				t.Fatalf("wrong logarithm %d for %d", xe, e)
			}
		}
		same(t, "failures", fails, c.fails)
	}
}

func TestRho(t *testing.T) {
	const q = 1048889 // the least safe prime above 2^20
	p := int64(2*q + 1)
	if !big.NewInt(q).ProbablyPrime(20) || !big.NewInt(p).ProbablyPrime(20) {
		t.Fatal("not a safe prime")
	}
	rnd := mrand.New(mrand.NewSource(6))
	const runs = 200
	total := 0
	for i := 0; i < runs; i++ {
		h := powMod(4, 1+rnd.Int63n(q-1), p)
		total += RhoLength(p, q, 4, h, rnd)
	}
	ratio := float64(total) / runs / math.Sqrt(math.Pi*q/2)
	if ratio < 0.9 || ratio > 1.1 {
		t.Errorf("mean rho length / sqrt(pi q/2) = %.3f, want within 10 percent of 1", ratio)
	}
	t.Logf("ratio %.3f", ratio)
}

func TestIndexCalculus(t *testing.T) {
	const p, r = 2039, 7
	base := []int64{2, 3, 5, 7}
	logs, used := FactorBase(p, r, base, []int64{2, 1019})
	want := []int64{1344, 1278, 664, 1}
	for i := range want {
		same(t, "log of base prime", logs[i], want[i])
		same(t, "check", powMod(r, logs[i], p), base[i])
	}
	same(t, "relations kept", len(used), 4)
	for i, k := range []int64{1, 232, 276, 312} {
		same(t, "kept relation", used[i], k)
	}
	l572, s := TargetLog(p, r, 572, base, logs)
	same(t, "s", s, int64(4))
	same(t, "log_7 572", l572, int64(468))
	l4, _ := TargetLog(p, r, 4, base, logs)
	same(t, "log_7 4", l4, int64(650))
	// 4^x = 572 means 650 x = 468 mod 2038, so 325 x = 234 mod 1019.
	x := 234 * powMod(325, 1019-2, 1019) % 1019
	same(t, "log_4 572", x, int64(123))
	smooth := 0
	for k := int64(1); k < p-1; k++ {
		if _, ok := Smooth(powMod(r, k, p), base); ok {
			smooth++
		}
	}
	same(t, "smooth powers", smooth, 188)
}
