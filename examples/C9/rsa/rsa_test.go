package rsa

import (
	"math/big"
	"math/rand"
	"testing"
)

func b(x int64) *big.Int { return big.NewInt(x) }

func eq(t *testing.T, name string, got *big.Int, want int64) {
	t.Helper()
	if got == nil || got.Cmp(b(want)) != 0 {
		t.Errorf("%s = %v, want %d", name, got, want)
	}
}

func TestRunningKey(t *testing.T) {
	k := RunningKey()
	c := k.Encrypt(b(2024))
	eq(t, "2024^3 mod N", c, 461920)
	eq(t, "c^d mod N", k.Decrypt(c), 2024)
	eq(t, "CRT form", DecryptCRT(c, k.D, b(1019), b(1013)), 2024)
	// d is the inverse of 3 modulo lambda_C(N) = 515108.
	eq(t, "3d mod 515108", new(big.Int).Mod(new(big.Int).Mul(k.E, k.D), b(515108)), 1)
	// The inverse modulo phi(N) decrypts the same way.
	eq(t, "3^-1 mod phi", new(big.Int).ModInverse(b(3), b(1030216)), 686811)
	eq(t, "with 686811", new(big.Int).Exp(c, b(686811), k.N), 2024)
}

func TestFactorFromD(t *testing.T) {
	k := RunningKey()
	rng := rand.New(rand.NewSource(5))
	p, q, ok := FactorFromD(k.N, k.E, k.D, rng, 40)
	if !ok {
		t.Fatal("no factor found")
	}
	if p.Cmp(q) > 0 {
		p, q = q, p
	}
	eq(t, "p", p, 1013)
	eq(t, "q", q, 1019)
}

func TestBroadcast(t *testing.T) {
	ns := []*big.Int{b(1032247), b(1081519), b(1157551)}
	var cs []*big.Int
	for _, n := range ns {
		cs = append(cs, new(big.Int).Exp(b(2024), b(3), n))
	}
	eq(t, "c1", cs[0], 461920)
	eq(t, "c2", cs[1], 545170)
	eq(t, "c3", cs[2], 1089562)
	x, M := CRT(cs, ns)
	eq(t, "X", x, 8291469824)
	if M.String() != "1292283851377800343" {
		t.Errorf("M = %v", M)
	}
	m, ok := Broadcast(cs, ns, 3)
	if !ok {
		t.Fatal("no cube root")
	}
	eq(t, "m", m, 2024)
	// Two moduli are already enough here.
	x2, _ := CRT(cs[:2], ns[:2])
	eq(t, "X from two", x2, 8291469824)
}

func TestWiener(t *testing.T) {
	N := b(1032247)
	phi := b(1030216)
	qs, cs := Convergents(b(588695), N)
	want := []int64{0, 1, 1, 3, 17, 1, 6, 1, 1, 2, 2, 5, 1, 1, 7}
	if len(qs) != len(want) {
		t.Fatalf("%d partial quotients, want %d", len(qs), len(want))
	}
	for i, w := range want {
		eq(t, "a_i", qs[i], w)
	}
	conv := [][2]int64{{0, 1}, {1, 1}, {1, 2}, {4, 7}, {69, 121}, {73, 128}, {507, 889}, {580, 1017}}
	for i, c := range conv {
		eq(t, "k_i", cs[i].K, c[0])
		eq(t, "d_i", cs[i].D, c[1])
	}
	for _, c := range []struct{ d, e int64 }{{7, 588695}, {13, 396237}, {27, 763123}} {
		// e is the inverse of d modulo phi(N).
		eq(t, "e d mod phi", new(big.Int).Mod(new(big.Int).Mul(b(c.d), b(c.e)), phi), 1)
		d, P, Q, ok := Wiener(N, b(c.e))
		if c.d == 27 {
			if ok {
				t.Errorf("d = 27 found as %v", d)
			}
			// No convergent has the denominator 27.
			_, cs27 := Convergents(b(c.e), N)
			for _, k := range cs27 {
				if k.D.Cmp(b(27)) == 0 {
					t.Error("a convergent has the denominator 27")
				}
			}
			continue
		}
		if !ok {
			t.Errorf("d = %d not found", c.d)
			continue
		}
		eq(t, "d", d, c.d)
		eq(t, "P", P, 1019)
		eq(t, "Q", Q, 1013)
	}
}

func TestRabin(t *testing.T) {
	p, q := b(1019), b(1031)
	N := new(big.Int).Mul(p, q)
	eq(t, "N", N, 1050589)
	c := new(big.Int).Exp(b(2024), b(2), N)
	eq(t, "2024^2 mod N", c, 944809)
	roots := RabinRoots(c, p, q)
	for i, w := range []int64{2024, 354626, 695963, 1048565} {
		eq(t, "root", roots[i], w)
	}
	eq(t, "gcd(2024 - 354626, N)", new(big.Int).GCD(nil, nil, new(big.Int).Sub(b(354626), b(2024)), N), 1031)
	eq(t, "gcd(2024 - 695963, N)", new(big.Int).GCD(nil, nil, new(big.Int).Sub(b(695963), b(2024)), N), 1019)
}

func TestGoldwasserMicali(t *testing.T) {
	p, q := b(1019), b(1013)
	N := new(big.Int).Mul(p, q)
	z := b(2)
	if big.Jacobi(z, p) != -1 || big.Jacobi(z, q) != -1 || big.Jacobi(z, N) != 1 {
		t.Fatal("z = 2 is not a nonsquare of Jacobi symbol 1")
	}
	c0 := GMEncrypt(N, z, b(1000), 0)
	c1 := GMEncrypt(N, z, b(1000), 1)
	eq(t, "c for 0", c0, 1000000)
	eq(t, "c for 1", c1, 967753)
	eq(t, "967753^509 mod 1019", new(big.Int).Exp(c1, b(509), p), 1018)
	if GMDecrypt(c0, p) != 0 || GMDecrypt(c1, p) != 1 {
		t.Error("wrong decryption")
	}
	// The product of two ciphertexts encrypts the sum of the bits modulo 2.
	prod := new(big.Int).Mul(c1, b(1048565-2024))
	prod.Mod(prod, N)
	rng := rand.New(rand.NewSource(7))
	for i := 0; i < 200; i++ {
		b1, b2 := uint(rng.Intn(2)), uint(rng.Intn(2))
		x1 := new(big.Int).Add(new(big.Int).Rand(rng, b(1032000)), b(2))
		x2 := new(big.Int).Add(new(big.Int).Rand(rng, b(1032000)), b(2))
		if new(big.Int).GCD(nil, nil, x1, N).Cmp(one) != 0 || new(big.Int).GCD(nil, nil, x2, N).Cmp(one) != 0 {
			continue
		}
		c := new(big.Int).Mul(GMEncrypt(N, z, x1, b1), GMEncrypt(N, z, x2, b2))
		c.Mod(c, N)
		if GMDecrypt(c, p) != b1^b2 {
			t.Fatal("the product does not encrypt the sum")
		}
	}
}

func TestSieveToy(t *testing.T) {
	N := b(1005799)
	eq(t, "607 * 1657", b(607*1657), 1005799)
	base, _ := FactorBase(N, 11)
	if len(base) != 5 || base[0] != 2 || base[4] != 11 {
		t.Fatalf("base = %v, want [2 3 5 7 11]", base)
	}
	for _, p := range []int64{13, 17, 19} {
		if big.Jacobi(N, b(p)) != -1 {
			t.Errorf("(N/%d) is not -1", p)
		}
	}
	rels := SieveRelations(N, base, 20)
	var xs []int64
	for _, r := range rels {
		xs = append(xs, r.X.Int64())
	}
	if len(xs) != 3 || xs[0] != 1003 || xs[1] != 1006 || xs[2] != 1007 {
		t.Fatalf("relations at %v, want 1003, 1006, 1007", xs)
	}
	deps := Dependencies(rels, len(base))
	if len(deps) != 1 || len(deps[0]) != 3 {
		t.Fatalf("dependencies %v", deps)
	}
	X, Y := SquarePair(N, base, rels, deps[0])
	eq(t, "X", X, 224136)
	eq(t, "Y", Y, 103950)
	eq(t, "gcd(X - Y, N)", new(big.Int).GCD(nil, nil, new(big.Int).Sub(X, Y), N), 607)
	eq(t, "gcd(X + Y, N)", new(big.Int).GCD(nil, nil, new(big.Int).Add(X, Y), N), 1657)
	g, ok := QuadraticSieve(N, 11, 20)
	if !ok || (g.Int64() != 607 && g.Int64() != 1657) {
		t.Errorf("QuadraticSieve(1005799) = %v, %v", g, ok)
	}
}

// prime20 returns the least prime >= a random number of 20 digits.
func prime20(rng *rand.Rand) *big.Int {
	lo := new(big.Int).Exp(b(10), b(19), nil)
	x := new(big.Int).Rand(rng, new(big.Int).Mul(lo, b(9)))
	x.Add(x, lo)
	for !x.ProbablyPrime(30) {
		x.Add(x, one)
	}
	return x
}

func TestSieveTwentyDigits(t *testing.T) {
	if testing.Short() {
		t.Skip("long test")
	}
	rng := rand.New(rand.NewSource(2024))
	p, q := prime20(rng), prime20(rng)
	N := new(big.Int).Mul(p, q)
	t.Logf("N = %v = %v * %v", N, p, q)
	g, ok := QuadraticSieve(N, 60000, 200000000)
	if !ok {
		t.Fatal("no factor found")
	}
	if g.Cmp(p) != 0 && g.Cmp(q) != 0 {
		t.Errorf("factor %v is neither %v nor %v", g, p, q)
	}
}

func TestOrder(t *testing.T) {
	N := b(1032247)
	r, ok := Order(b(2), N, 2000000)
	if !ok || r != 46828 {
		t.Fatalf("order of 2 = %d, want 46828", r)
	}
	rp, _ := Order(b(2), b(1019), 2000)
	rq, _ := Order(b(2), b(1013), 2000)
	if rp != 1018 || rq != 92 {
		t.Errorf("orders %d and %d, want 1018 and 92", rp, rq)
	}
	eq(t, "2^23414 mod N", new(big.Int).Exp(b(2), b(23414), N), 687826)
	g1, g2, ok := FactorWithOrder(b(2), N, 2000000)
	if !ok {
		t.Fatal("a = 2 fails")
	}
	eq(t, "gcd(y - 1, N)", g1, 1019)
	eq(t, "gcd(y + 1, N)", g2, 1013)
}

// The numbers of the exercises of the chapter: exr:rsac-order-compute,
// exr:rsac-common-modulus, exr:rsac-multiplicative and exr:rsac-crt-fault.
func TestExerciseNumbers(t *testing.T) {
	N := b(1032247)
	for _, c := range []struct{ a, r, g1, g2 int64 }{{3, 515108, 1019, 1013}, {6, 257554, 1013, 1019}} {
		r, ok := Order(b(c.a), N, 2000000)
		if !ok || int64(r) != c.r {
			t.Fatalf("order of %d = %d, want %d", c.a, r, c.r)
		}
		g1, g2, ok := FactorWithOrder(b(c.a), N, 2000000)
		if !ok {
			t.Fatalf("a = %d fails", c.a)
		}
		eq(t, "gcd(y - 1, N)", g1, c.g1)
		eq(t, "gcd(y + 1, N)", g2, c.g2)
	}
	// common modulus: c1 = m^3, c2 = m^5, and 2*3 - 1*5 = 1
	c1 := new(big.Int).Exp(b(2024), b(3), N)
	c2 := new(big.Int).Exp(b(2024), b(5), N)
	eq(t, "c2", c2, 991695)
	inv := new(big.Int).ModInverse(c2, N)
	eq(t, "c2^-1", inv, 65750)
	m := new(big.Int).Mul(c1, c1)
	m.Mul(m, inv).Mod(m, N)
	eq(t, "c1^2 c2^-1", m, 2024)
	// multiplicative attack with r = 3 on the ciphertext 777777
	k := RunningKey()
	cq := new(big.Int).Mul(b(777777), b(27))
	cq.Mod(cq, N)
	eq(t, "c'", cq, 355039)
	ans := k.Decrypt(cq)
	eq(t, "answer", ans, 819837)
	ans.Mul(ans, new(big.Int).ModInverse(b(3), N)).Mod(ans, N)
	eq(t, "m", ans, 273279)
	// a fault in the half modulo q: m2 = 1010 in place of 1011
	h := new(big.Int).Mul(b(849), b(1005-1010))
	h.Mod(h, b(1019))
	eq(t, "h", h, 850)
	bad := new(big.Int).Mul(h, b(1013))
	bad.Add(bad, b(1010))
	eq(t, "faulty m", bad, 862060)
	diff := new(big.Int).Exp(bad, b(3), N)
	diff.Sub(diff, b(461920))
	eq(t, "gcd(m'^3 - c, N)", new(big.Int).GCD(nil, nil, diff.Abs(diff), N), 1019)
}

func TestExerciseNumbersTwo(t *testing.T) {
	// Wiener's attack by hand
	N, e := b(1300547), b(826163)
	_, cs := Convergents(e, N)
	want := [][2]int64{{0, 1}, {1, 1}, {1, 2}, {2, 3}, {5, 8}, {7, 11}}
	for i, w := range want {
		if cs[i].K.Int64() != w[0] || cs[i].D.Int64() != w[1] {
			t.Errorf("convergent %d = %v/%v, want %d/%d", i, cs[i].K, cs[i].D, w[0], w[1])
		}
	}
	d, P, Q, ok := Wiener(N, e)
	if !ok {
		t.Fatal("Wiener failed on 1300547")
	}
	eq(t, "d", d, 11)
	eq(t, "P", P, 1259)
	eq(t, "Q", Q, 1033)
	// Rabin with a repeated block of 10 bits
	Nr := b(1091 * 1103)
	c := new(big.Int).Exp(b(717500), b(2), Nr)
	eq(t, "c", c, 873854)
	roots := RabinRoots(c, b(1091), b(1103))
	seen := map[int64]bool{}
	pattern := 0
	for _, r := range roots {
		seen[r.Int64()] = true
		x := r.Int64()
		if x < 1<<20 && x>>10 == x&1023 {
			pattern++
		}
	}
	for _, x := range []int64{416384, 485873, 717500, 786989} {
		if !seen[x] {
			t.Errorf("root %d missing", x)
		}
	}
	if pattern != 1 {
		t.Errorf("%d roots have the pattern, want 1", pattern)
	}
	// one step of the quadratic sieve
	Ns := b(1607329)
	base, _ := FactorBase(Ns, 13)
	if len(base) != 5 || base[3] != 11 || base[4] != 13 {
		t.Fatalf("base = %v, want [2 3 5 11 13]", base)
	}
	rels := SieveRelations(Ns, base, 60)
	at := map[int64]int{}
	for i, r := range rels {
		at[r.X.Int64()] = i
	}
	for _, s := range []struct {
		xs   []int64
		X, Y int64
		g    int64
	}{
		{[]int64{1268, 1279, 1313}, 1283040, 1283040, 1607329},
		{[]int64{1273, 1279, 1327}, 327433, 1173884, 1031},
		{[]int64{1268, 1273, 1313, 1327}, 268524, 1390252, 1031},
		{[]int64{1295}, 1295, 264, 1031},
	} {
		var set []int
		for _, x := range s.xs {
			i, ok := at[x]
			if !ok {
				t.Fatalf("no relation at %d", x)
			}
			set = append(set, i)
		}
		X, Y := SquarePair(Ns, base, rels, set)
		eq(t, "X", X, s.X)
		eq(t, "Y", Y, s.Y)
		eq(t, "gcd(X - Y, N)", new(big.Int).GCD(nil, nil, new(big.Int).Sub(X, Y), Ns), s.g)
	}
}
