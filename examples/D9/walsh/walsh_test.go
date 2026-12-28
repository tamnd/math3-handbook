package walsh

import (
	"math/big"
	"math/bits"
	"math/rand/v2"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func TestMajorityFive(t *testing.T) {
	c := Coefficients(Values(5, Majority(5)))
	for s, want := range map[int]*big.Rat{1: rat(3, 8), 7: rat(-1, 8), 31: rat(3, 8), 3: rat(0, 1)} {
		if c[s].Cmp(want) != 0 {
			t.Errorf("hat Maj5(%b) = %v, want %v", s, c[s], want)
		}
	}
	w := Weights(c)
	for k, want := range []*big.Rat{rat(0, 1), rat(45, 64), rat(0, 1), rat(10, 64), rat(0, 1), rat(9, 64)} {
		if w[k].Cmp(want) != 0 {
			t.Errorf("W^%d[Maj5] = %v, want %v", k, w[k], want)
		}
	}
}

func TestMajorityFormula(t *testing.T) {
	for n := 1; n <= 13; n += 2 {
		c := Coefficients(Values(n, Majority(n)))
		for s := range c {
			if want := MajorityCoefficient(n, bits.OnesCount(uint(s))); c[s].Cmp(want) != 0 {
				t.Fatalf("n=%d S=%b: %v, formula %v", n, s, c[s], want)
			}
		}
	}
}

func TestMajorityNine(t *testing.T) {
	w := Weights(Coefficients(Values(9, Majority(9))))
	want := []*big.Rat{rat(0, 1), rat(11025, 16384), rat(0, 1), rat(525, 4096), rat(0, 1), rat(567, 8192), rat(0, 1),
		rat(225, 4096), rat(0, 1), rat(1225, 16384)}
	for k := range want {
		if w[k].Cmp(want[k]) != 0 {
			t.Errorf("W^%d[Maj9] = %v, want %v", k, w[k], want[k])
		}
	}
}

func TestAnd(t *testing.T) {
	c := Coefficients(Values(2, And(2)))
	for s, want := range []*big.Rat{rat(1, 2), rat(1, 2), rat(1, 2), rat(-1, 2)} {
		if c[s].Cmp(want) != 0 {
			t.Errorf("hat AND2(%b) = %v, want %v", s, c[s], want)
		}
	}
	for n := 1; n <= 8; n++ {
		c := Coefficients(Values(n, And(n)))
		for s := range c {
			want := rat(1, 1<<(n-1))
			if bits.OnesCount(uint(s))%2 == 0 {
				want.Neg(want)
			}
			if s == 0 {
				want.Add(want, rat(1, 1))
			}
			if c[s].Cmp(want) != 0 {
				t.Fatalf("n=%d S=%b: %v, want %v", n, s, c[s], want)
			}
		}
	}
}

func TestInnerProduct(t *testing.T) {
	for k := 1; k <= 5; k++ {
		for s, a := range Coefficients(Values(2*k, InnerProduct(k))) {
			if new(big.Rat).Abs(a).Cmp(rat(1, 1<<k)) != 0 {
				t.Fatalf("k=%d S=%b: %v", k, s, a)
			}
		}
	}
}

func TestAddress(t *testing.T) {
	nonzero := 0
	for s, a := range Coefficients(Values(6, Address(2))) {
		if a.Sign() != 0 {
			nonzero++
			if new(big.Rat).Abs(a).Cmp(rat(1, 4)) != 0 {
				t.Errorf("S=%b: %v", s, a)
			}
		}
	}
	if nonzero != 16 {
		t.Errorf("%d nonzero coefficients, want 16", nonzero)
	}
}

func TestBentFourBits(t *testing.T) {
	// region bentcount
	count := 0
	v := make([]int64, 16)
	for m := range 1 << 16 {
		for x := range v {
			v[x] = 1 - 2*int64(m>>x&1)
		}
		Transform(v)
		bent := true
		for _, a := range v {
			bent = bent && a*a == 16
		}
		if bent {
			count++
		}
	}
	// endregion
	if count != 896 {
		t.Errorf("%d bent functions on 4 bits, want 896", count)
	}
}

func TestTransformTwice(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for n := 0; n <= 10; n++ {
		v := make([]int64, 1<<n)
		for i := range v {
			v[i] = r.Int64N(21) - 10
		}
		w := append([]int64(nil), v...)
		Transform(w)
		Transform(w)
		for i := range v {
			if w[i] != v[i]<<n {
				t.Fatalf("n=%d: the transform twice is not 2^n times the identity", n)
			}
		}
	}
}

func TestParseval(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for n := 1; n <= 8; n++ {
		f, g := make([]int64, 1<<n), make([]int64, 1<<n)
		var inner int64
		for i := range f {
			f[i], g[i] = r.Int64N(11)-5, r.Int64N(11)-5
			inner += f[i] * g[i]
		}
		cf, cg := Coefficients(f), Coefficients(g)
		sum := new(big.Rat)
		for s := range cf {
			sum.Add(sum, new(big.Rat).Mul(cf[s], cg[s]))
		}
		if sum.Cmp(rat(inner, 1<<n)) != 0 {
			t.Fatalf("n=%d: Plancherel fails", n)
		}
	}
}

func TestRestrictSelect(t *testing.T) {
	// x1 selects x2 (when x1 = 1) or x3 (when x1 = -1).
	sel := Values(3, func(x int) int64 {
		if x&1 == 0 {
			return Chi(2, x)
		}
		return Chi(4, x)
	})
	for z, want := range [][]int64{{1, -1, 1, -1}, {1, 1, -1, -1}} {
		got := Restrict(sel, 1, z)
		for i := range want {
			if got[i] != want[i] {
				t.Fatalf("x1 fixed by z=%d: %v, want %v", z, got, want)
			}
		}
	}
}

func TestRestrictFormula(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	n := 6
	v := make([]int64, 1<<n)
	for i := range v {
		v[i] = r.Int64N(9) - 4
	}
	c := Coefficients(v)
	for fixed := range 1 << n {
		free := (1<<n - 1) &^ fixed
		mean := make(map[int]*big.Rat)
		for z := range 1 << n {
			if z&^fixed != 0 {
				continue
			}
			cz := Coefficients(Restrict(v, fixed, z))
			for s := range 1 << n {
				if s&^free != 0 {
					continue
				}
				// The formula: sum over T inside the fixed set of hat f(S u T) chi_T(z).
				want := new(big.Rat)
				for u := range 1 << n {
					if u&free == s {
						want.Add(want, new(big.Rat).Mul(c[u], rat(Chi(u&fixed, z), 1)))
					}
				}
				if got := cz[pext(s, free)]; got.Cmp(want) != 0 {
					t.Fatalf("fixed=%b z=%b S=%b: %v, want %v", fixed, z, s, got, want)
				}
				if mean[s] == nil {
					mean[s] = new(big.Rat)
				}
				mean[s].Add(mean[s], new(big.Rat).Mul(want, want))
			}
		}
		for s, m := range mean {
			m.Quo(m, rat(1<<bits.OnesCount(uint(fixed)), 1))
			want := new(big.Rat)
			for u := range 1 << n {
				if u&free == s {
					want.Add(want, new(big.Rat).Mul(c[u], c[u]))
				}
			}
			if m.Cmp(want) != 0 {
				t.Fatalf("fixed=%b S=%b: mean square %v, want %v", fixed, s, m, want)
			}
		}
	}
}

// pext packs the bits of s that lie in mask into the low bits, in order.
func pext(s, mask int) int {
	r, i := 0, 0
	for j := 0; mask>>j != 0; j++ {
		if mask&(1<<j) != 0 {
			if s&(1<<j) != 0 {
				r |= 1 << i
			}
			i++
		}
	}
	return r
}

func TestUncertainty(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	for n := 1; n <= 7; n++ {
		for range 2000 {
			v := make([]int64, 1<<n)
			for i := range v {
				if r.IntN(3) == 0 {
					v[i] = r.Int64N(5) - 2
				}
			}
			p, s := Support(v)
			if p > 0 && p*s < 1<<n {
				t.Fatalf("n=%d: |supp f| |supp hat f| = %d*%d < 2^n", n, p, s)
			}
		}
		// A subcube: the bits in the set fixed are 1 (x_i = -1), the others are free.
		for fixed := range 1 << n {
			v := Values(n, func(x int) int64 {
				if x&fixed == fixed {
					return 1
				}
				return 0
			})
			if p, s := Support(v); p*s != 1<<n {
				t.Fatalf("n=%d fixed=%b: subcube gives %d*%d", n, fixed, p, s)
			}
		}
	}
}

func TestPoisson(t *testing.T) {
	// H = {000, 110}: the points 0 and 3. H^perp is the sets with an even number of elements in {1, 2}.
	maj := Values(3, Majority(3))
	c := Coefficients(maj)
	mean := rat(maj[0]+maj[3], 2)
	sum := new(big.Rat)
	for _, s := range []int{0, 4, 3, 7} {
		sum.Add(sum, c[s])
	}
	if mean.Cmp(sum) != 0 || mean.Sign() != 0 {
		t.Errorf("mean on H %v, sum over H^perp %v", mean, sum)
	}
}

func TestMajorityThreeSteps(t *testing.T) {
	v := Values(3, Majority(3))
	Transform(v)
	for s, want := range []int64{0, 4, 4, 0, 4, 0, 0, -4} {
		if v[s] != want {
			t.Fatalf("8 hat Maj3 = %v", v)
		}
	}
}
