package reedmuller

import (
	"math/bits"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/golay"
	"github.com/tamnd/math3-handbook/examples/D5/linear"
)

// sameCode reports whether two binary matrices have the same row space.
func sameCode(g, h []uint64) bool {
	a, b := linear.Reduce(g), linear.Reduce(h)
	return slices.Equal(nonzero(a), nonzero(b))
}

func nonzero(g []uint64) []uint64 {
	return slices.DeleteFunc(slices.Clone(g), func(w uint64) bool { return w == 0 })
}

func randomWord(n int, rng *rand.Rand) []int {
	y := make([]int, n)
	for x := range y {
		y[x] = rng.Intn(2)
	}
	return y
}

func add(c, e []int) []int {
	y := slices.Clone(c)
	for x, b := range e {
		y[x] ^= b
	}
	return y
}

func points(n int, at ...int) []int {
	e := make([]int, n)
	for _, x := range at {
		e[x] = 1
	}
	return e
}

// prop:rmc-polynomials: Encode agrees with the values of the polynomial, and it is its own inverse.
func TestEncode(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for m := 0; m <= 8; m++ {
		a := randomWord(1<<m, rng)
		c := Encode(a)
		for x := range c {
			v := 0
			for S, b := range a {
				if S&x == S {
					v ^= b
				}
			}
			if v != c[x] {
				t.Fatalf("m = %d: value %d at %d, want %d", m, c[x], x, v)
			}
		}
		if !slices.Equal(Encode(c), a) {
			t.Fatalf("m = %d: Encode is not its own inverse", m)
		}
	}
}

// The table of [n, k, d] for m <= 6, by search over the code or over its dual.
func TestParameters(t *testing.T) {
	for m := 0; m <= 6; m++ {
		for r := 0; r <= m; r++ {
			g := Matrix(r, m)
			k := Dimension(r, m)
			if len(g) != k || len(nonzero(linear.Reduce(g))) != k {
				t.Fatalf("RM(%d,%d): dimension %d, want %d", r, m, len(g), k)
			}
			if k <= 22 {
				if d := linear.MinWeight(g); d != 1<<(m-r) {
					t.Errorf("RM(%d,%d): d = %d", r, m, d)
				}
			}
		}
	}
}

// thm:rmc-dual.
func TestDual(t *testing.T) {
	for m := 0; m <= 6; m++ {
		for r := 0; r < m; r++ {
			if !sameCode(linear.BinaryCheck(Matrix(r, m), 1<<m), Matrix(m-r-1, m)) {
				t.Errorf("the dual of RM(%d,%d) is not RM(%d,%d)", r, m, m-r-1, m)
			}
		}
	}
}

// prop:rmc-recursion and thm:rmc-uuv.
func TestPlotkin(t *testing.T) {
	for m := 2; m <= 6; m++ {
		for r := 1; r < m; r++ {
			if !sameCode(Plotkin(Matrix(r, m-1), Matrix(r-1, m-1), 1<<(m-1)), Matrix(r, m)) {
				t.Errorf("the recursion fails for RM(%d,%d)", r, m)
			}
		}
	}
	rng := rand.New(rand.NewSource(1))
	for range 300 {
		n := 2 + rng.Intn(7)
		pick := func() []uint64 {
			var g []uint64
			for range 1 + rng.Intn(4) {
				g = append(g, rng.Uint64()&(1<<n-1))
			}
			return nonzero(linear.Reduce(g))
		}
		g1, g2 := pick(), pick()
		if len(g1) == 0 || len(g2) == 0 {
			continue
		}
		want := min(2*linear.MinWeight(g1), linear.MinWeight(g2))
		if d := linear.MinWeight(Plotkin(g1, g2, n)); d != want {
			t.Fatalf("n = %d: distance %d, want %d", n, d, want)
		}
	}
}

// prop:rmc-extended-hamming: without the point 0, RM(m-2, m) is the null space of the matrix of all nonzero columns.
func TestExtendedHamming(t *testing.T) {
	for m := 2; m <= 6; m++ {
		var h, g []uint64
		for i := range m {
			row := uint64(0)
			for x := 1; x < 1<<m; x++ {
				row |= uint64(x>>i&1) << (x - 1)
			}
			h = append(h, row)
		}
		for _, c := range Matrix(m-2, m) {
			g = append(g, c>>1)
			if bits.OnesCount64(c)%2 != 0 {
				t.Errorf("m = %d: odd word", m)
			}
		}
		if !sameCode(linear.BinaryCheck(h, 1<<m-1), g) {
			t.Errorf("m = %d: not the Hamming code", m)
		}
	}
}

func TestWeights(t *testing.T) {
	want := func(n int, pairs ...int) []int {
		w := make([]int, n+1)
		for i := 0; i < len(pairs); i += 2 {
			w[pairs[i]] = pairs[i+1]
		}
		return w
	}
	for _, c := range []struct {
		r, m int
		want []int
	}{
		{1, 5, want(32, 0, 1, 16, 62, 32, 1)},
		{1, 3, want(8, 0, 1, 4, 14, 8, 1)},
		{2, 4, want(16, 0, 1, 4, 140, 6, 448, 8, 870, 10, 448, 12, 140, 16, 1)},
		{2, 5, want(32, 0, 1, 8, 620, 12, 13888, 16, 36518, 20, 13888, 24, 620, 32, 1)},
	} {
		if w := golay.BinaryWeights(Matrix(c.r, c.m), 1<<c.m); !slices.Equal(w, c.want) {
			t.Errorf("RM(%d,%d): weights %v", c.r, c.m, w)
		}
	}
	for m := 1; m <= 6; m++ {
		n := 1 << m
		if w := golay.BinaryWeights(Matrix(1, m), n); w[0] != 1 || w[n/2] != 2*n-2 || w[n] != 1 {
			t.Errorf("RM(1,%d): weights %v", m, w)
		}
	}
}

// exr:rmc-flats: the words of least weight are the translates of the subspaces of dimension m - r.
func TestFlats(t *testing.T) {
	for m := 1; m <= 5; m++ {
		for r := 0; r <= m; r++ {
			if Dimension(r, m) > 20 {
				continue
			}
			num, den := 1, 1 // the number of subspaces of dimension m-r, times 2^r translates
			for i := range m - r {
				num *= 1<<(m-i) - 1
				den *= 1<<(i+1) - 1
			}
			if w := golay.BinaryWeights(Matrix(r, m), 1<<m); w[1<<(m-r)] != num/den<<r {
				t.Errorf("RM(%d,%d): %d words of least weight, want %d", r, m, w[1<<(m-r)], num/den<<r)
			}
		}
	}
}

// prop:rmc-zeros-q and prop:rmc-grm: d = (q-b) q^(m-a-1) for r = a(q-1) + b.
func TestDistanceQ(t *testing.T) {
	for _, c := range []struct{ q, m, top int }{{2, 3, 2}, {3, 1, 1}, {3, 2, 3}, {3, 3, 2}, {4, 1, 2}, {4, 2, 3}, {5, 1, 3}, {5, 2, 2}} {
		f := gf.Of(c.q)
		for r := 0; r <= c.top; r++ {
			a, b := r/(c.q-1), r%(c.q-1)
			want := c.q - b
			for range c.m - a - 1 {
				want *= c.q
			}
			if d := Distance(f, c.q, r, c.m); d != want {
				t.Errorf("q = %d, m = %d, r = %d: d = %d, want %d", c.q, c.m, r, d, want)
			}
		}
	}
	if n, k := len(Exponents(3, 2, 2)), len(Exponents(3, 3, 2)); n != 6 || k != 8 {
		t.Errorf("dimensions %d and %d", n, k)
	}
}

// thm:rmc-majority for all patterns of 3 errors in RM(2, 5) and all patterns of 7 errors or fewer in small cases.
func TestMajority(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	count := 0
	for e := range linear.WordsOfWeight(32, 3) {
		a := make([]int, 32)
		for _, S := range Monomials(2, 5) {
			a[S] = rng.Intn(2)
		}
		if !slices.Equal(Majority(add(Encode(a), Unpack(e, 32)), 2), a) {
			t.Fatalf("pattern %032b", e)
		}
		count++
	}
	if count != 4960 {
		t.Errorf("%d patterns", count)
	}
	for m := 1; m <= 4; m++ {
		for r := 0; r < m; r++ {
			for w := 0; w <= 1<<(m-r-1)-1; w++ {
				for e := range linear.WordsOfWeight(1<<m, w) {
					a := make([]int, 1<<m)
					for _, S := range Monomials(r, m) {
						a[S] = rng.Intn(2)
					}
					if !slices.Equal(Majority(add(Encode(a), Unpack(e, 1<<m)), r), a) {
						t.Fatalf("RM(%d,%d), pattern %b", r, m, e)
					}
				}
			}
		}
	}
}

// ex:rmc-vote: x_1 x_2 + x_1 x_4 + x_3 with an error at the point 0110.
func TestVoteExample(t *testing.T) {
	a := points(16, 0b0011, 0b1001, 0b0100)
	c := Encode(a)
	y := add(c, points(16, 6))
	if s := linear.Format(Pack(c), 16); s != "0001111001001011" {
		t.Error("sent", s)
	}
	for S, want := range map[int][]int{3: {1, 0, 1, 1}, 5: {0, 1, 0, 0}, 6: {1, 0, 0, 0}, 9: {1, 1, 1, 0}, 10: {0, 0, 1, 0}, 12: {0, 0, 1, 0}} {
		if v := Votes(y, S); !slices.Equal(v, want) {
			t.Errorf("S = %04b: votes %v", S, v)
		}
	}
	z := add(y, Encode(points(16, 0b0011, 0b1001)))
	for i, want := range []int{1, 1, 7, 1} { // the votes for 1 of x_1, x_2, x_3, x_4
		ones := 0
		for _, v := range Votes(z, 1<<i) {
			ones += v
		}
		if ones != want {
			t.Errorf("x_%d: %d of 8 votes", i+1, ones)
		}
	}
	if !slices.Equal(Majority(y, 2), a) {
		t.Error("wrong answer")
	}
}

// For 4 errors in RM(2, 5) some vote of Reed's algorithm is always tied or lost.
func TestFourErrors(t *testing.T) {
	sets := Monomials(2, 5)
	slices.Reverse(sets)
	for e := range linear.WordsOfWeight(32, 4) {
		y := Unpack(e, 32)
		if !slices.ContainsFunc(sets, func(S int) bool {
			ones := 0
			for _, v := range Votes(y, S) {
				ones += v
			}
			return 2*ones >= 1<<(5-bits.OnesCount(uint(S)))
		}) {
			t.Fatalf("pattern %032b wins every vote", e)
		}
	}
}

// thm:rmc-fht: the fast transform is the direct sum, with m 2^m additions and subtractions.
func TestTransform(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for m := 0; m <= 10; m++ {
		F := make([]int, 1<<m)
		sum, square := 0, 0
		for x := range F {
			F[x] = rng.Intn(21) - 10
			sum += F[x] * F[x]
		}
		G := slices.Clone(F)
		if n := Transform(G); n != m<<m {
			t.Errorf("m = %d: %d operations", m, n)
		}
		if !slices.Equal(G, DirectTransform(F)) {
			t.Errorf("m = %d: the transforms differ", m)
		}
		for _, v := range G {
			square += v * v
		}
		if square != sum<<m {
			t.Errorf("m = %d: the sum of the squares is %d, want %d", m, square, sum<<m)
		}
		Transform(G)
		for x := range G {
			if G[x] != F[x]<<m {
				t.Fatalf("m = %d: the inverse fails", m)
			}
		}
	}
	if G := DirectTransform([]int{1, 1, 1, -1}); !slices.Equal(G, []int{2, 2, 2, -2}) {
		t.Error("transform of 1, 1, 1, -1:", G)
	}
}

// prop:rmc-nearest-affine: the transform finds the same distance as the search over RM(1, m).
func TestNearest(t *testing.T) {
	for m := 1; m <= 4; m++ {
		words := linear.Codewords(Matrix(1, m))
		for w := range uint64(1) << (1 << m) {
			y := Unpack(w, 1<<m)
			a, b, ties := Nearest(y)
			near := linear.Nearest(words, w)
			if len(near) != ties || !slices.Contains(near, Pack(Affine(a, b, 1<<m))) {
				t.Fatalf("m = %d, y = %b", m, w)
			}
		}
	}
	y := Encode(points(16, 0b0011, 0b1100)) // x_1 x_2 + x_3 x_4
	F := Signs(y)
	Transform(F)
	for _, v := range F {
		if abs(v) != 4 {
			t.Error("x_1 x_2 + x_3 x_4:", F)
		}
	}
}

// fig:rmc-decode: 1 + x_1 + x_3 with 7 errors.
func TestDecodeExample(t *testing.T) {
	c := Affine(5, 1, 32)
	y := add(c, points(32, 1, 6, 11, 14, 19, 24, 30))
	F := Signs(y)
	Transform(F)
	if s := linear.Format(Pack(y), 32); s != "11100111101101111011010100100111" {
		t.Error("received", s)
	}
	for i, v := range F {
		if i != 5 && abs(v) > 10 {
			t.Errorf("value %d at %d", v, i)
		}
	}
	if a, b, ties := Nearest(y); a != 5 || b != 1 || ties != 1 || F[5] != -18 {
		t.Errorf("a = %d, b = %d, ties = %d", a, b, ties)
	}
}

// exr:rmc-compute: random errors in RM(1, 5), seed 1, 10^4 trials for each number of errors.
func TestRandomErrors(t *testing.T) {
	for e := 7; e <= 10; e++ {
		rng := rand.New(rand.NewSource(1))
		wrong, tied := 0, 0
		for range 10000 {
			a, b := rng.Intn(32), rng.Intn(2)
			y := add(Affine(a, b, 32), points(32, rng.Perm(32)[:e]...))
			a2, b2, ties := Nearest(y)
			if ties > 1 {
				tied++
			}
			if a2 != a || b2 != b {
				wrong++
			}
		}
		if want := [][2]int{{0, 0}, {375, 737}, {2435, 4207}, {6603, 7778}}[e-7]; wrong != want[0] || tied != want[1] {
			t.Errorf("%d errors: %d wrong words, %d ties, want %v", e, wrong, tied, want)
		}
	}
}

// The matrices of Sylvester and Paley, and the codes with equality in the Plotkin bound.
func TestHadamard(t *testing.T) {
	var list [][][]int
	for m := 0; m <= 5; m++ {
		list = append(list, Sylvester(m))
	}
	for _, p := range []int{3, 7, 11, 19, 23} {
		list = append(list, Paley(p))
	}
	for _, h := range list {
		n := len(h)
		if !IsHadamard(h) {
			t.Fatalf("order %d: not a Hadamard matrix", n)
		}
		if n == 1 {
			continue
		}
		var words []uint64
		for _, row := range h {
			w := uint64(0)
			for j, v := range row {
				if v < 0 {
					w |= 1 << j
				}
			}
			words = append(words, w, ^w&(1<<n-1))
		}
		for i, u := range words {
			for _, v := range words[:i] {
				if d := bits.OnesCount64(u ^ v); d != n/2 && d != n {
					t.Fatalf("order %d: distance %d", n, d)
				}
			}
		}
	}
}

// prop:rmc-local: the exact chance of a wrong bit is the share of the pairs {x, x + e_i} with one wrong letter.
func TestLocal(t *testing.T) {
	const m = 10
	rng := rand.New(rand.NewSource(1))
	a := 0b1011001101
	c := Affine(a, 0, 1<<m)
	y := add(c, points(1<<m, rng.Perm(1 << m)[:102]...))
	for i := range m {
		wrong := 0
		for x := range y {
			if y[x]^y[x^1<<i] != a>>i&1 {
				wrong++
			}
		}
		if wrong > 2*102 {
			t.Errorf("bit %d: %d wrong pairs", i+1, wrong)
		}
		if s := float64(wrong) / (1 << m); s < 0.16 || s > 0.2 {
			t.Errorf("bit %d: chance of an error %.3f", i+1, s)
		}
	}
	wrong := 0
	for range 10000 {
		if LocalBit(y, 1, rng) != a&1 {
			wrong++
		}
	}
	if wrong != 1762 {
		t.Errorf("%d wrong answers in 10000 for bit 1", wrong)
	}
}

// exr:rmc-cyclic: with the nonzero points in the order of the powers of a generator, the punctured code is cyclic.
func TestCyclic(t *testing.T) {
	for m := 2; m <= 5; m++ {
		f := gf.Of(1 << m)
		n := 1<<m - 1
		for r := 0; r <= m; r++ {
			var g, s []uint64
			for _, S := range Monomials(r, m) {
				a := make([]int, 1<<m)
				a[S] = 1
				c := Encode(a)
				u, v := uint64(0), uint64(0)
				for i := range n {
					u |= uint64(c[f.Exp(i)]) << i
					v |= uint64(c[f.Exp(i+1)]) << i
				}
				g, s = append(g, u), append(s, v)
			}
			if !sameCode(g, s) {
				t.Errorf("RM(%d,%d) without the point 0 is not cyclic", r, m)
			}
		}
	}
}
