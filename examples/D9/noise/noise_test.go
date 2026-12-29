package noise

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func f64(r *big.Rat) float64 { x, _ := r.Float64(); return x }

func want(t *testing.T, name string, got, w *big.Rat) {
	t.Helper()
	if got.Cmp(w) != 0 {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

func near(t *testing.T, name string, got, w, tol float64) {
	t.Helper()
	if math.Abs(got-w) > tol {
		t.Errorf("%s = %.9f, want %.9f", name, got, w)
	}
}

func dictator(n, i int) []int64 {
	return walsh.Values(n, func(x int) int64 { return 1 - 2*int64(x>>i&1) })
}

// Section 4.1: one vote in ten is read wrongly.
func TestOpening(t *testing.T) {
	d := rat(1, 10)
	want(t, "NS dictator", Sensitivity(dictator(9, 0), d), rat(1, 10))
	want(t, "NS Maj9", Sensitivity(walsh.Values(9, walsh.Majority(9)), d), rat(112579111, 640000000))
	want(t, "NS parity9", Sensitivity(walsh.Values(9, walsh.Parity(9)), d), rat(1690981, 3906250))
	near(t, "0.8^9", math.Pow(0.8, 9), 0.13, 0.005)
	near(t, "NS Maj9 decimal", f64(rat(112579111, 640000000)), 0.17590, 5e-6)
	near(t, "NS parity9 decimal", f64(rat(1690981, 3906250)), 0.43289, 5e-6)
	// the questions of the check
	want(t, "NS_{1/4} dictator", Sensitivity(dictator(3, 0), rat(1, 4)), rat(1, 4))
	want(t, "NS parity3", Sensitivity(walsh.Values(3, walsh.Parity(3)), d), rat(244, 1000))
}

// The Fourier formula agrees with the direct sum over pairs.
func TestPairs(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 4))
	fs := [][]int64{walsh.Values(5, walsh.Majority(5)), walsh.Values(4, walsh.Parity(4)), walsh.Values(3, walsh.And(3))}
	for range 5 {
		v := make([]int64, 16)
		for x := range v {
			v[x] = int64(r.IntN(7)) - 3
		}
		fs = append(fs, v)
	}
	for _, v := range fs {
		for _, rho := range []*big.Rat{rat(4, 5), rat(-1, 3), rat(1, 2), rat(-1, 1)} {
			want(t, "Stab by pairs", StabilityByPairs(v, rho), Stability(v, rho))
		}
	}
}

// Example 4.2: the majority of three.
func TestMajorityThree(t *testing.T) {
	m := walsh.Values(3, walsh.Majority(3))
	want(t, "T Maj3 (1,1,1)", NoiseAt(m, rat(4, 5), 0), rat(944, 1000))
	want(t, "Stab_0.8 Maj3", Stability(m, rat(4, 5)), rat(91, 125))
	want(t, "NS_0.1 Maj3", Sensitivity(m, rat(1, 10)), rat(17, 125))
	want(t, "Stab_-1/3 Maj3", Stability(m, rat(-1, 3)), rat(-7, 27))
	p := 3*0.1*0.1*0.9 + 0.001
	near(t, "two flips", p, 0.028, 1e-12)
}

// Section 4.3: the stability of the majority and the weights.
func TestMajorityLimit(t *testing.T) {
	half := map[int]*big.Rat{3: rat(13, 32), 5: rat(769, 2048), 7: rat(11869, 32768), 9: rat(2979769, 8388608)}
	dec := map[int]float64{3: 0.40625, 5: 0.37549, 7: 0.36221, 9: 0.35522}
	for n, w := range half {
		s := Stability(walsh.Values(n, walsh.Majority(n)), rat(1, 2))
		want(t, "Stab_1/2 Maj", s, w)
		near(t, "decimal", f64(s), dec[n], 5e-6)
	}
	near(t, "limit", 2/math.Pi*math.Asin(0.5), 1.0/3, 1e-15)
	w9 := Weights(walsh.Values(9, walsh.Majority(9)))
	ww := []*big.Rat{rat(11025, 16384), rat(525, 4096), rat(567, 8192), rat(225, 4096), rat(1225, 16384)}
	sum := 0.0
	for j, k := range []int{1, 3, 5, 7, 9} {
		want(t, "W^k Maj9", w9[k], ww[j])
		ck := 2 / math.Pi / float64(k) / math.Ldexp(1, k-1) * binom(k-1, (k-1)/2)
		if f64(w9[k]) <= ck {
			t.Errorf("W^%d[Maj9] = %v is not above c_%d = %v", k, f64(w9[k]), k, ck)
		}
		sum += ck
	}
	if sum >= 1 {
		t.Errorf("c_1 + ... + c_9 = %v", sum)
	}
	cs := []float64{2 / math.Pi, 1 / (3 * math.Pi), 3 / (20 * math.Pi), 5 / (56 * math.Pi)}
	for j, k := range []int{1, 3, 5, 7} {
		near(t, "c_k", 2/math.Pi/float64(k)/math.Ldexp(1, k-1)*binom(k-1, (k-1)/2), cs[j], 1e-15)
	}
	near(t, "W1 limit percent", 2/math.Pi, 0.64, 0.005)
}

func binom(n, k int) float64 {
	b, _ := new(big.Float).SetInt(new(big.Int).Binomial(int64(n), int64(k))).Float64()
	return b
}

// Section 4.4: Condorcet's circle.
func TestCondorcet(t *testing.T) {
	m3 := walsh.Values(3, walsh.Majority(3))
	r, tot := Rational(m3, m3, m3)
	if tot-r != 12 || tot != 216 {
		t.Errorf("circles of Maj3: %d of %d, want 12 of 216", tot-r, tot)
	}
	tab := map[int]*big.Rat{3: rat(17, 18), 5: rat(67, 72), 7: rat(10789, 11664), 9: rat(774323, 839808)}
	dec := map[int]float64{3: 0.94444, 5: 0.93056, 7: 0.92498, 9: 0.92202}
	for n, w := range tab {
		k := Kalai(walsh.Values(n, walsh.Majority(n)))
		want(t, "Kalai Maj", k, w)
		near(t, "decimal", f64(k), dec[n], 5e-6)
	}
	for _, n := range []int{1, 3, 5} {
		v := walsh.Values(n, walsh.Majority(n))
		r, tot := Rational(v, v, v)
		want(t, "count = Kalai", rat(r, tot), Kalai(v))
	}
	g := 0.75 + 3/(2*math.Pi)*math.Asin(1.0/3)
	near(t, "Guilbaud", g, 0.91226, 5e-6)
	near(t, "Guilbaud circles", 1-g, 0.09, 0.005)
	m9 := walsh.Values(9, walsh.Majority(9))
	near(t, "sample Maj9", RationalSample(m9, 200000, 7), f64(tab[9]), 0.003)
	want(t, "Kalai dictator", Kalai(dictator(3, 0)), rat(1, 1))
	want(t, "Kalai parity3", Kalai(walsh.Values(3, walsh.Parity(3))), rat(7, 9))
	// three different dictators, and two constants against one
	r, tot = Rational(dictator(3, 0), dictator(3, 1), dictator(3, 2))
	want(t, "three dictators", rat(r, tot), rat(3, 4))
	one := walsh.Values(3, func(int) int64 { return 1 })
	minus := walsh.Values(3, func(int) int64 { return -1 })
	r, tot = Rational(one, one, minus)
	want(t, "constants", rat(r, tot), rat(1, 1))
}

// Section 4.5: Arrow's theorem for n = 2, by a search over all 16^3 triples of rules.
func TestArrowTwo(t *testing.T) {
	fn := func(mask int) []int64 {
		v := make([]int64, 4)
		for x := range v {
			v[x] = 1 - 2*int64(mask>>x&1)
		}
		return v
	}
	always, unan := 0, 0
	for a := range 16 {
		for b := range 16 {
			for c := range 16 {
				f, g, h := fn(a), fn(b), fn(c)
				r, tot := Rational(f, g, h)
				if r != tot {
					continue
				}
				always++
				if Unanimous(f) && Unanimous(g) && Unanimous(h) {
					unan++
					if !(a == b && b == c && (a == 0b1010 || a == 0b1100)) {
						t.Errorf("unanimous rational rules %04b %04b %04b are not one dictator", a, b, c)
					}
				}
			}
		}
	}
	if always != 94 || unan != 2 {
		t.Errorf("always rational %d, unanimous %d; want 94 and 2", always, unan)
	}
}

// Section 4.6: the bound 7/9 + (2/9) W^1 for all Boolean functions on 3 bits.
func TestRobust(t *testing.T) {
	for mask := range 256 {
		v := make([]int64, 8)
		for x := range v {
			v[x] = 1 - 2*int64(mask>>x&1)
		}
		w1 := Weights(v)[1]
		b := new(big.Rat).Add(rat(7, 9), new(big.Rat).Mul(rat(2, 9), w1))
		if Kalai(v).Cmp(b) > 0 {
			t.Errorf("f = %08b: Kalai %v above %v", mask, Kalai(v), b)
		}
	}
	m3 := walsh.Values(3, walsh.Majority(3))
	want(t, "bound Maj3", new(big.Rat).Add(rat(7, 9), new(big.Rat).Mul(rat(2, 9), Weights(m3)[1])), rat(17, 18))
	alike := 7.0/9 + 4/(9*math.Pi)
	near(t, "alike", alike, 0.91925, 5e-6)
	near(t, "gap", alike-(0.75+3/(2*math.Pi)*math.Asin(1.0/3)), 0.007, 0.0005)
	near(t, "W1 for eps 1/100", 1-4.5*0.01, 0.955, 1e-12)
}

// Section 4.7: Peres's bound on random halfspaces, and the weighted vote.
func TestPeres(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 7))
	deltas := []*big.Rat{rat(1, 2), rat(2, 5), rat(1, 3), rat(1, 4), rat(1, 5), rat(1, 7), rat(1, 10), rat(1, 20)}
	worst := 0.0
	for range 300 {
		n := 1 + r.IntN(8)
		a := make([]int64, n)
		for i := range a {
			a[i] = int64(r.IntN(21)) - 10
		}
		a0 := 2*int64(r.IntN(11)) - 9 // odd, and the a_i are moved to even values below
		for i := range a {
			a[i] *= 2
		}
		v := walsh.Values(n, Halfspace(a0, a))
		for _, d := range deltas {
			df := f64(d)
			m := math.Floor(1 / df)
			ns := f64(Sensitivity(v, d))
			if ns > 1/math.Sqrt(m)+1e-12 || 1/math.Sqrt(m) > math.Sqrt(1.5*df)+1e-12 {
				t.Errorf("Peres fails: a0 %d a %v delta %v NS %v", a0, a, d, ns)
			}
			worst = math.Max(worst, ns*math.Sqrt(m))
		}
	}
	if worst > 0.75 {
		t.Errorf("worst ratio %v", worst)
	}
	v := walsh.Values(5, Halfspace(0, []int64{3, 2, 2, 1, 1}))
	w := Weights(v)
	ws := []*big.Rat{rat(0, 1), rat(45, 64), rat(0, 1), rat(9, 32), rat(0, 1), rat(1, 64)}
	for k := range ws {
		want(t, "W^k weighted", w[k], ws[k])
	}
	inf := []*big.Rat{rat(5, 8), rat(3, 8), rat(3, 8), rat(1, 8), rat(1, 8)}
	for i, x := range Influences(v) {
		want(t, "Inf weighted", x, inf[i])
	}
	want(t, "NS weighted", Sensitivity(v, rat(1, 10)), rat(14419, 100000))
	m5 := walsh.Values(5, walsh.Majority(5))
	want(t, "NS Maj5", Sensitivity(m5, rat(1, 10)), rat(15571, 100000))
	want(t, "W1 Maj5", Weights(m5)[1], rat(45, 64))
	want(t, "Kalai weighted", Kalai(v), rat(605, 648))
	want(t, "Kalai Maj5", Kalai(m5), rat(603, 648))
	near(t, "bound at 1/10", 1/math.Sqrt(10), 0.31623, 5e-6)
	want(t, "NS_1/4 weighted", Sensitivity(v, rat(1, 4)), rat(1255, 4096))
	near(t, "2/pi", 2/math.Pi, 0.64, 0.005)
	near(t, "sqrt 3/2", math.Sqrt(1.5), 1.22, 0.005)
}

// Section 4.8: tribes, the recursive majority and the selector.
func TestSequences(t *testing.T) {
	for w := 1; w <= 12; w++ {
		s := TribesS(w)
		q := new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(1), uint(w)), big.NewInt(1))
		lhs := func(s int) *big.Int { // 2 (2^w - 1)^s
			return new(big.Int).Lsh(new(big.Int).Exp(q, big.NewInt(int64(s)), nil), 1)
		}
		pw := func(s int) *big.Int { return new(big.Int).Lsh(big.NewInt(1), uint(w*s)) }
		if lhs(s).Cmp(pw(s)) < 0 || lhs(s+1).Cmp(pw(s+1)) >= 0 {
			t.Errorf("TribesS(%d) = %d is not s_w", w, s)
		}
	}
	tr := walsh.Values(15, influence3x5)
	want(t, "Stab_1/2 tribes by transform", Stability(tr, rat(1, 2)), rat(2477313229291, 8796093022208))
	want(t, "Stab_1/2 tribes by formula", TribesStabilityExact(3, 5, rat(1, 2)), rat(2477313229291, 8796093022208))
	want(t, "Stab_-1/3 tribes", Stability(tr, rat(-1, 3)), rat(-4276108381, 58773123072))
	want(t, "mean tribes", Weights(tr)[0], new(big.Rat).Mul(rat(423, 16384), rat(423, 16384)))
	cov := map[int]float64{2: 0.376, 6: 0.122, 10: 0.039, 14: 0.0124, 18: 0.0039}
	tol := map[int]float64{2: 5e-4, 6: 5e-4, 10: 5e-4, 14: 5e-5, 18: 5e-5}
	prev := 0.0
	for _, w := range []int{2, 6, 10, 14, 18} {
		_, c := TribesStability(w, TribesS(w), 0.5)
		near(t, "Cov tribes", c, cov[w], tol[w])
		if c < 0 || c > 4*math.Ln2*math.Pow(0.75, float64(w)) {
			t.Errorf("Cov tribes w=%d is %v, outside the bound", w, c)
		}
		if prev > 0 && (prev/c < 2.9 || prev/c > 3.3) {
			t.Errorf("ratio at w=%d is %v", w, prev/c)
		}
		prev = c
	}
	near(t, "(4/3)^4", math.Pow(4.0/3, 4), 3.16, 0.005)
	r2 := RecursiveMajority(2)
	want(t, "Stab R2 by transform", Stability(r2, rat(4, 5)), RecursiveStability(2, rat(4, 5)))
	want(t, "Stab R2", RecursiveStability(2, rat(4, 5)), rat(1254799, 1953125))
	want(t, "NS R2", Sensitivity(r2, rat(1, 10)), rat(349163, 1953125))
	want(t, "Stab R1", RecursiveStability(1, rat(4, 5)), rat(728, 1000))
	stab := []float64{0.728, 0.64246, 0.54814, 0.45227}
	ns := []float64{0.136, 0.17877, 0.22593, 0.27386}
	for h := 1; h <= 4; h++ {
		s := f64(RecursiveStability(h, rat(4, 5)))
		near(t, "Stab R_h", s, stab[h-1], 5e-6)
		near(t, "NS R_h", (1-s)/2, ns[h-1], 5e-6)
	}
	for m := 1; m <= 4; m++ {
		w := Weights(walsh.Values(m+2, Selector(m)))
		w1 := rat(1, 4)
		if m == 1 {
			w1 = rat(1, 2)
		}
		want(t, "W^1 selector", w[1], w1)
		hi := new(big.Rat).Add(w[m], w[m+1])
		if m >= 3 {
			want(t, "W^m + W^m+1 selector", hi, rat(1, 2))
		}
	}
}

func influence3x5(x int) int64 {
	for c := range 5 {
		if (x>>(3*c))&7 == 7 {
			return -1
		}
	}
	return 1
}

// circles counts the profiles of n voters, each with a ranking from the list rs (as in Rankings), whose result
// under f = g = h is a circle.
func circles(f []int64, rs []int) (circle, total int) {
	n := Dim(f)
	pw := 1
	for i := 0; i < n; i++ {
		pw *= len(rs)
	}
	for p := 0; p < pw; p++ {
		x, y, z, q := 0, 0, 0, p
		for i := 0; i < n; i++ {
			r := rs[q%len(rs)]
			q /= len(rs)
			x |= (r & 1) << i
			y |= (r >> 1 & 1) << i
			z |= (r >> 2 & 1) << i
		}
		if f[x] == f[y] && f[y] == f[z] {
			circle++
		}
		total++
	}
	return circle, total
}

// The exercises of the chapter.
func TestExercises(t *testing.T) {
	and2 := walsh.Values(2, walsh.And(2))
	half := rat(1, 2)
	want(t, "Stab_1/2 AND2", Stability(and2, half), rat(9, 16))
	want(t, "T_1/2 AND2 at (-1,-1)", NoiseAt(and2, half, 3), rat(-1, 8))
	want(t, "NS_1/10 AND2", Sensitivity(and2, rat(1, 10)), rat(19, 200))
	want(t, "Stab_1/2 parity3", Stability(walsh.Values(3, walsh.Parity(3)), half), rat(1, 8))
	// Five rankings: a>b>c, b>a>c, c>b>a, a>c>b, b>c>a.
	five := []int{3, 2, 4, 1, 6}
	x, y, z := 0, 0, 0
	for i, r := range five {
		x |= (r & 1) << i
		y |= (r >> 1 & 1) << i
		z |= (r >> 2 & 1) << i
	}
	m5 := walsh.Values(5, walsh.Majority(5))
	if x != 0b01001 || y != 0b10011 || z != 0b10100 || m5[x] != 1 || m5[y] != -1 || m5[z] != 1 {
		t.Errorf("five rankings: x=%b y=%b z=%b, results %d %d %d", x, y, z, m5[x], m5[y], m5[z])
	}
	tr := walsh.Values(15, influence3x5)
	s := Stability(tr, half)
	cov := new(big.Rat).Sub(s, Weights(tr)[0])
	near(t, "Stab_1/2 tribes", f64(s), 0.28164, 5e-6)
	near(t, "Cov tribes 3x5", f64(cov), 0.28097, 5e-6)
	near(t, "mean tribes", 423.0/16384, 0.02582, 5e-6)
	bound := new(big.Rat).Mul(rat(20, 1), new(big.Rat).Sub(rat(27, 512), rat(1, 64)))
	want(t, "tribes bound 4s(q-p^2)", bound, rat(95, 128))
	near(t, "tribes bound", f64(bound), 0.74219, 5e-6)
	near(t, "Maj9 bound", 0.1*315/128, 0.24609, 5e-6)
	near(t, "sqrt(3/8)", math.Sqrt(3.0/8), 0.612, 5e-4)
	r, tot := Rational(and2, and2, and2)
	if r*3 != tot*2 || tot != 36 {
		t.Errorf("AND2 rational %d of %d", r, tot)
	}
	want(t, "Kalai AND2", Kalai(and2), rat(2, 3))
	c, all := circles(walsh.Values(3, walsh.Majority(3)), []int{3, 6, 5})
	if c != 6 || all != 27 {
		t.Errorf("cyclic culture: %d circles of %d", c, all)
	}
	for f := 0; f < 1<<8; f++ { // the odd functions on 3 bits under the law on a>b>c and c>b>a
		v := make([]int64, 8)
		for p := range v {
			v[p] = 1 - 2*int64(f>>p&1)
		}
		odd := true
		for p := range v {
			if v[p] != -v[7^p] {
				odd = false
			}
		}
		if c, _ := circles(v, []int{3, 4}); odd && c != 0 {
			t.Errorf("odd rule %08b gives %d circles", f, c)
		}
	}
	r, tot = Rational(dictator(2, 0), dictator(2, 0), dictator(2, 1))
	if r*6 != tot*5 {
		t.Errorf("x1, y1, z2: %d of %d", r, tot)
	}
	ns := []float64{0.39078, 0.41678}
	for h := 7; h <= 8; h++ {
		s := f64(RecursiveStability(h, rat(4, 5)))
		near(t, "NS R_h", (1-s)/2, ns[h-7], 5e-6)
	}
	if s := f64(RecursiveStability(7, rat(4, 5))); (1-s)/2 > 0.4 {
		t.Errorf("NS R_7 above 0.4")
	}
	m9 := walsh.Values(9, walsh.Majority(9))
	total := new(big.Rat)
	for _, v := range Influences(m9) {
		total.Add(total, v)
	}
	want(t, "I[Maj9]", total, rat(315, 128))
}
