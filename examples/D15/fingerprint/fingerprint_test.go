package fingerprint

import (
	"math/big"
	"math/rand/v2"
	"testing"
)

// TestFreivaldsAllTwoByTwo runs the test of Freivalds on all 2^12 triples A, B, C of 2 by 2 matrices with entries
// in {0, 1}, with all four vectors r in {0, 1}^2. If AB = C every r accepts. If AB != C at most half of the r
// accept, and the share 1/2 occurs, so the bound of the theorem is exact.
func TestFreivaldsAllTwoByTwo(t *testing.T) {
	mat := func(k int) Mat {
		return Mat{{int64(k & 1), int64(k >> 1 & 1)}, {int64(k >> 2 & 1), int64(k >> 3 & 1)}}
	}
	half := big.NewRat(1, 2)
	hist := map[string]int{}
	wrong, binary := 0, 0
	for a := 0; a < 16; a++ {
		for b := 0; b < 16; b++ {
			ab := MatMul(mat(a), mat(b))
			if ab[0][0] <= 1 && ab[0][1] <= 1 && ab[1][0] <= 1 && ab[1][1] <= 1 {
				binary++ // exactly one C in {0,1}^(2x2) equals AB
			}
			for c := 0; c < 16; c++ {
				cm := mat(c)
				equal := ab[0][0] == cm[0][0] && ab[0][1] == cm[0][1] && ab[1][0] == cm[1][0] && ab[1][1] == cm[1][1]
				s := FreivaldsAcceptShare(mat(a), mat(b), cm)
				if equal {
					if s.Cmp(big.NewRat(1, 1)) != 0 {
						t.Fatalf("AB = C but share %v", s)
					}
					continue
				}
				wrong++
				hist[s.RatString()]++
				if s.Cmp(half) > 0 {
					t.Fatalf("share %v above 1/2", s)
				}
			}
		}
	}
	if wrong != 4096-binary || hist["1/2"] == 0 {
		t.Fatalf("wrong %d, shares %v", wrong, hist)
	}
	t.Logf("pairs with AB in {0,1}: %d; triples with AB != C: %d; shares of accepting r: %v", binary, wrong, hist)
}

// TestIsolationShares draws weights for K_{3,3} and K_{4,4} and compares the share of weight vectors with a unique
// least perfect matching with the exact counts and with the bound 1 - m/N.
func TestIsolationShares(t *testing.T) {
	const runs = 100000
	rng := rand.New(rand.NewPCG(2026, 4))
	full := func(n int) [][]bool {
		adj := make([][]bool, n)
		for i := range adj {
			adj[i] = make([]bool, n)
			for j := range adj[i] {
				adj[i][j] = true
			}
		}
		return adj
	}
	exact := map[int]float64{9: 327958452.0 / 387420489.0, 18: 182708082828.0 / 198359290368.0}
	for _, N := range []int{9, 18} {
		ok := UniqueMinShare(rng, full(3), N, runs)
		share := float64(ok) / runs
		bound := 1 - 9.0/float64(N)
		if share < bound || share-exact[N] > 0.01 || exact[N]-share > 0.01 {
			t.Fatalf("K33 N=%d share %v exact %v bound %v", N, share, exact[N], bound)
		}
		t.Logf("K33 N=%d runs=%d unique=%d share=%.5f exact=%.5f bound=%.3f", N, runs, ok, share, exact[N], bound)
	}
	for _, N := range []int{16, 32, 64} {
		ok := UniqueMinShare(rng, full(4), N, runs)
		share := float64(ok) / runs
		bound := 1 - 16.0/float64(N)
		if share < bound {
			t.Fatalf("K44 N=%d share %v bound %v", N, share, bound)
		}
		t.Logf("K44 N=%d runs=%d unique=%d share=%.5f bound=%.3f", N, runs, ok, share, bound)
	}
}

// TestMVVRandomGraphs runs MVV on 1000 random bipartite graphs with n = 3, ..., 6 vertices on each side, each edge
// present with probability 0.6, and weights uniform in {1, ..., 2m}. It compares with augmenting paths and with
// all perfect matchings.
func TestMVVRandomGraphs(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 1000))
	var graphs, withPM, unique, found, zero int
	for g := 0; g < 1000; g++ {
		n := 3 + rng.IntN(4)
		adj := RandomBipartite(rng, n, 0.6)
		m := CountEdges(adj)
		w := RandomWeights(rng, adj, 2*m)
		graphs++
		nu, _ := MaxMatching(adj)
		minW, count, _, has := MinWeightPMs(adj, w)
		if has != (nu == n) {
			t.Fatalf("graph %d: brute force and augmenting paths disagree", g)
		}
		W, sigma, ok := MVV(adj, w)
		if ok && !has {
			t.Fatalf("graph %d: det B != 0 but no perfect matching", g)
		}
		if !has {
			continue
		}
		withPM++
		if !ok {
			// det B = 0: terms of equal weight cancelled, so the least matching is not unique
			if count == 1 {
				t.Fatalf("graph %d: unique least matching but det B = 0", g)
			}
			zero++
			continue
		}
		valid := true
		usedCol := make([]bool, n)
		sum := 0
		for i, j := range sigma {
			if j < 0 || !adj[i][j] || usedCol[j] {
				valid = false
				break
			}
			usedCol[j] = true
			sum += w[i][j]
		}
		if count == 1 {
			unique++
			if W != minW || !valid || sum != minW {
				t.Fatalf("graph %d: unique least matching but MVV gives W=%d, %v", g, W, sigma)
			}
		}
		if valid && sum == minW {
			found++
		}
	}
	if 2*unique < withPM {
		t.Fatalf("unique in %d of %d", unique, withPM)
	}
	t.Logf("seed PCG(2026,1000): graphs=%d with perfect matching=%d unique least=%d MVV found least=%d det zero=%d", graphs, withPM, unique, found, zero)
}

// TestTutteTwoW checks on random general graphs with 4 and 6 vertices that 2^(2W) exactly divides the determinant
// of the skew-symmetric matrix with entries 2^w(ij), when the least perfect matching, of weight W, is unique.
func TestTutteTwoW(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 6))
	checked := 0
	for g := 0; g < 2000; g++ {
		n := 4 + 2*rng.IntN(2)
		adj := make([][]bool, n)
		w := make([][]int, n)
		for i := range adj {
			adj[i] = make([]bool, n)
			w[i] = make([]int, n)
		}
		m := 0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				if rng.Float64() < 0.6 {
					adj[i][j], adj[j][i] = true, true
					m++
				}
			}
		}
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				if adj[i][j] {
					w[i][j] = 1 + rng.IntN(2*m)
					w[j][i] = w[i][j]
				}
			}
		}
		pms := GeneralPMs(adj, w)
		d := TutteMVV(adj, w)
		if len(pms) == 0 {
			if d.Sign() != 0 {
				t.Fatalf("graph %d: no perfect matching but det %v", g, d)
			}
			continue
		}
		minW, c := 1<<30, 0
		for _, s := range pms {
			if s < minW {
				minW, c = s, 1
			} else if s == minW {
				c++
			}
		}
		if c != 1 {
			continue
		}
		if d.Sign() == 0 || int(new(big.Int).Abs(d).TrailingZeroBits()) != 2*minW {
			t.Fatalf("graph %d: W=%d det=%v", g, minW, d)
		}
		checked++
	}
	t.Logf("unique least matchings checked: %d", checked)
}

// TestRankIsMatchingNumber checks rank E(G) = nu(G) for random values modulo the prime 1000003 on random bipartite
// graphs. A random substitution can lose rank with probability at most n/p, so the test allows no failure.
func TestRankIsMatchingNumber(t *testing.T) {
	const p = 1000003
	rng := rand.New(rand.NewPCG(2026, 7))
	for g := 0; g < 1000; g++ {
		n := 2 + rng.IntN(6)
		adj := RandomBipartite(rng, n, 0.3)
		val := make([][]int64, n)
		for i := range val {
			val[i] = make([]int64, n)
			for j := range val[i] {
				if adj[i][j] {
					val[i][j] = 1 + rng.Int64N(p-1)
				}
			}
		}
		nu, _ := MaxMatching(adj)
		if r := RankMod(val, p); r != nu {
			t.Fatalf("graph %d: rank %d, matching number %d", g, r, nu)
		}
	}
}
