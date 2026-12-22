package rsdecode

import (
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/rs"
)

func seed1() *rand.Rand { return rand.New(rand.NewPCG(1, 0)) }

func powers(c *Code) []int {
	a := make([]int, c.N)
	for i := range a {
		a[i] = c.F.Pow(c.Alpha, i)
	}
	return a
}

// spoil changes w letters of c to other letters, at random positions.
func spoil(r *rand.Rand, c []int, w, q int) []int {
	y := slices.Clone(c)
	for _, i := range r.Perm(len(c))[:w] {
		y[i] = (y[i] + 1 + r.IntN(q-1)) % q
	}
	return y
}

func random(r *rand.Rand, n, q int) []int {
	m := make([]int, n)
	for i := range m {
		m[i] = r.IntN(q)
	}
	return m
}

type decoder struct {
	name string
	run  func(y []int) ([]int, bool)
}

func decoders(c *Code) []decoder {
	a := powers(c)
	return []decoder{
		{"Welch", func(y []int) ([]int, bool) { _, w, ok := c.Welch(a, c.N-c.R, y); return w, ok }},
		{"PGZ", c.PGZ}, {"Sugiyama", c.Sugiyama}, {"Massey", c.Massey},
	}
}

// region agree
// trial sends random codewords of the code c with w errors each to the four decoders. It returns how many words come
// back as sent, how many come back as another codeword and how many are reported as failures.
func trial(t *testing.T, c *Code, r *rand.Rand, w, trials int) (sent, other, failed int) {
	ds, a := decoders(c), powers(c)
	for range trials {
		word := rs.Encode(c.F, a, rs.Ones(c.N), random(r, c.N-c.R, c.F.Q))
		y := spoil(r, word, w, c.F.Q)
		first, ok := ds[0].run(y)
		for _, d := range ds[1:] {
			if x, ok2 := d.run(y); ok != ok2 || ok && !slices.Equal(first, x) {
				t.Fatal("the decoders disagree", d.name, w)
			}
		}
		switch {
		case !ok:
			failed++
		case slices.Equal(first, word):
			sent++
		default:
			other++
		}
	}
	return sent, other, failed
}

// endregion

func TestDecoders(t *testing.T) {
	trials := 1000
	if testing.Short() {
		trials = 5
	}
	c, r := NewRS(gf.Of(256), 223), seed1()
	sent, other, failed := trial(t, c, r, 16, trials)
	t.Log("16 errors:", sent, other, failed)
	if sent != trials {
		t.Error("16 errors")
	}
	sent, other, failed = trial(t, c, r, 17, trials)
	t.Log("17 errors:", sent, other, failed)
	for w := range 16 {
		if s, _, _ := trial(t, c, r, w, 2); s != 2 {
			t.Error(w, "errors")
		}
	}
}

// TestSmallCodes tests every k and every number of errors for small fields, with n-k even and odd.
func TestSmallCodes(t *testing.T) {
	r := seed1()
	for _, q := range []int{4, 5, 7, 8, 9, 11, 16} {
		f := gf.Of(q)
		for k := 1; k < q-1; k++ {
			c := NewRS(f, k)
			for w := 0; w <= c.N; w++ {
				if s, _, _ := trial(t, c, r, w, 60); w <= c.T() && s != 60 {
					t.Error(q, k, w)
				}
			}
		}
	}
	for w := 3; w <= 6; w++ {
		s, o, f := trial(t, NewRS(gf.Of(16), 11), r, w, 1000)
		t.Log("RS_16[15,11]", w, "errors:", s, o, f)
	}
}

// TestOpening checks the word of the opening picture over F_13.
func TestOpening(t *testing.T) {
	c := &Counter{F: gf.Prime(13)}
	a := []int{0, 1, 2, 3, 4, 5, 6, 7, 8}
	f := []int{3, 5, 1}
	word := rs.Encode(c.F, a, rs.Ones(9), f)
	y := slices.Clone(word)
	y[1], y[4], y[6] = 2, 7, 11
	e, n, _ := c.WelchPair(a, 3, 3, y)
	g, w, ok := c.Welch(a, 3, y)
	t.Log(word, y, "E", e, "N", n)
	if !ok || !slices.Equal(g, f) || !slices.Equal(w, word) || !slices.Equal(e, []int(c.F.FromRoots([]int{1, 4, 6}))) {
		t.Error(g, w, ok)
	}
}

// TestHand prints the running example of the text, RS_7[6, 2] with two errors, and the word of the first exercise.
func TestHand(t *testing.T) {
	c := NewRS(gf.Prime(7), 2)
	a := powers(c)
	word := rs.Encode(c.F, a, rs.Ones(6), []int{2, 1})
	for _, errs := range []map[int]int{{1: 1, 4: 3}, {2: 4}} {
		y := slices.Clone(word)
		for i, e := range errs {
			y[i] = c.F.Add(y[i], e)
		}
		s := c.Syndromes(y, 4)
		t.Log("alpha", c.Alpha, "points", a, "word", word, "received", y, "syndromes", s)
		e, n, ok := c.WelchPair(a, 2, 2, y)
		t.Log("E", e, "N", n, ok)
		l := c.PGZLocator(s)
		t.Log("locator", l, "evaluator", c.omega(l, s))
		l, o := c.SugiyamaPair(s)
		t.Log("Sugiyama", l, o, c.F.Euclid(gf.Poly{0, 0, 0, 0, 1}, s))
		for i := 1; i <= 4; i++ {
			L, conn := c.Shortest(s[:i])
			t.Log("Massey", i, L, conn)
		}
		for _, d := range decoders(c) {
			if w, ok := d.run(y); !ok || !slices.Equal(w, word) {
				t.Error(d.name, w, ok)
			}
		}
	}
}

// TestPairs checks N = fE and E(a_i) = 0 at the errors for every number of errors up to t.
func TestPairs(t *testing.T) {
	r := seed1()
	c := &Counter{F: gf.Of(16)}
	a := powers(NewRS(c.F, 5))
	extra := 0
	for w := 0; w <= 5; w++ {
		for range 200 {
			f := trim(random(r, 5, 16))
			word := rs.Encode(c.F, a, rs.Ones(15), f)
			y := spoil(r, word, w, 16)
			e, n, ok := c.WelchPair(a, 5, 5, y)
			if !ok || !slices.Equal(n, trim(c.F.PolyMul(f, e))) {
				t.Fatal("N is not fE")
			}
			for i, x := range a {
				z := c.eval(e, x)
				if y[i] != word[i] && z != 0 {
					t.Fatal("E at an error")
				}
				if y[i] == word[i] && z == 0 {
					extra++
				}
			}
		}
	}
	t.Log("zeros of E at correct positions:", extra)
}

// shortest finds the linear complexity of s by trying all registers.
func shortest(f *gf.Field, s []int) (length, count int) {
	for l := 0; ; l++ {
		conn := make([]int, l)
		for {
			good := true
			for j := l; j < len(s) && good; j++ {
				v := s[j]
				for i, c := range conn {
					v = f.Add(v, f.Mul(c, s[j-1-i]))
				}
				good = v == 0
			}
			if good {
				count++
			}
			i := 0
			for ; i < l; i++ {
				if conn[i]++; conn[i] < f.Q {
					break
				}
				conn[i] = 0
			}
			if i == l {
				break
			}
		}
		if count > 0 {
			return l, count
		}
	}
}

// TestMassey compares the algorithm with a search over all registers, for all short sequences over F_2, F_3 and F_4.
func TestMassey(t *testing.T) {
	for _, z := range []struct{ q, n int }{{2, 9}, {3, 6}, {4, 5}} {
		c := &Counter{F: gf.Of(z.q)}
		total := 1
		for range z.n {
			total *= z.q
		}
		for v := range total {
			s := make([]int, z.n)
			for i, x := 0, v; i < z.n; i, x = i+1, x/z.q {
				s[i] = x % z.q
			}
			l, conn := c.Shortest(s)
			want, count := shortest(c.F, s)
			registers := 1 // q^(2l-n) for 2l > n
			for range 2*l - z.n {
				registers *= z.q
			}
			if l != want || count != registers || len(conn)-1 > l {
				t.Fatal(s, l, want, count)
			}
			for j := l; j < z.n; j++ {
				d := 0
				for i, x := range conn {
					d = c.F.Add(d, c.F.Mul(x, s[j-i]))
				}
				if d != 0 {
					t.Fatal(s, conn)
				}
			}
		}
	}
}

// TestSequences prints the sequences of the text.
func TestSequences(t *testing.T) {
	c := &Counter{F: gf.Prime(2)}
	m := []int{1, 0, 0, 0} // u_(t+4) = u_(t+1) + u_t, for x^4 + x + 1
	for len(m) < 30 {
		m = append(m, m[len(m)-3]^m[len(m)-4])
	}
	for _, n := range []int{8, 15, 30} {
		if l, conn := c.Shortest(m[:n]); l != 4 || !slices.Equal(conn, []int{1, 0, 0, 1, 1}) {
			t.Error(l, conn)
		}
	}
	t.Log("m-sequence", m, c.Profile(m))
	s := []int{0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0} // digits of pi - 3
	t.Log("pi", s, c.Profile(s))
	if l, conn := c.Shortest([]int{0, 0, 0, 1}); l != 4 {
		t.Error(l, conn)
	}
	for n := range 7 {
		l, conn := c.Shortest([]int{1, 1, 0, 1, 0, 0, 1}[:n+1])
		t.Log(n+1, l, conn)
	}
}

// TestErasures decodes RS_32[31, 15], with n-k = 16, for all pairs with 2e+s <= 16.
func TestErasures(t *testing.T) {
	f, r := gf.Of(32), seed1()
	c := &Counter{F: f}
	a := powers(NewRS(f, 15))
	for s := 0; s <= 16; s++ {
		for e := 0; 2*e+s <= 16; e++ {
			for range 5 {
				word := rs.Encode(f, a, rs.Ones(31), random(r, 15, 32))
				p, y := r.Perm(31), slices.Clone(word)
				for _, i := range p[:s] {
					y[i] = r.IntN(32)
				}
				for _, i := range p[s : s+e] {
					y[i] = (y[i] + 1 + r.IntN(31)) % 32
				}
				if _, w, ok := c.Erasures(a, 15, y, p[:s]); !ok || !slices.Equal(w, word) {
					t.Fatal(e, s, ok)
				}
			}
		}
	}
}

// TestBCH decodes all error patterns for the BCH codes of length 15 and compares with the words of the code.
func TestBCH(t *testing.T) {
	f := gf.Of(16)
	alpha := f.Root(15)
	for _, delta := range []int{3, 5, 7} {
		c := NewBCH(f, alpha, 2, delta)
		_, g := rs.BCH(f, alpha, 2, 1, delta)
		word := make([]int, 15)
		copy(word, g)
		result := map[int][3]int{}
		for p := range 1 << 15 {
			y, w := slices.Clone(word), 0
			for i := range y {
				b := p >> i & 1
				y[i] ^= b
				w += b
			}
			z, ok := c.Massey(y)
			for _, d := range []func([]int) ([]int, bool){c.PGZ, c.Sugiyama} {
				if z2, ok2 := d(y); ok != ok2 || ok && !slices.Equal(z, z2) {
					t.Fatal("disagree", y)
				}
			}
			n := result[w]
			switch {
			case !ok:
				n[2]++
			case slices.Equal(z, word):
				n[0]++
			default:
				n[1]++
			}
			result[w] = n
		}
		for w := range 6 {
			t.Log("delta", delta, "errors", w, "sent, other, failed", result[w])
			if n := result[w]; w <= c.T() && n[1]+n[2] > 0 {
				t.Error(delta, w)
			}
		}
	}
	c := NewBCH(f, alpha, 2, 7)
	y := make([]int, 15)
	y[2], y[5], y[11] = 1, 1, 1
	s := c.Syndromes(y, 6)
	l, conn := c.Shortest(s)
	logs := func(p []int) (o []int) {
		for _, x := range p {
			if x == 0 {
				o = append(o, -1)
				continue
			}
			o = append(o, f.Log(x))
		}
		return o
	}
	t.Log("BCH example, exponents of S", logs(s), l, "Lambda", logs(conn), "Omega", logs(c.omega(conn, s)))
}

// TestCounts counts multiplications and inversions for codes of rate near 7/8 with t errors.
func TestCounts(t *testing.T) {
	r := seed1()
	for _, q := range []int{16, 32, 64, 128, 256} {
		n := q - 1
		tt := q / 16
		c := NewRS(gf.Of(q), n-2*tt)
		a := powers(c)
		word := rs.Encode(c.F, a, rs.Ones(n), random(r, n-2*tt, q))
		y := spoil(r, word, tt, q)
		var ops []int
		for _, d := range decoders(c) {
			c.Ops = 0
			if w, ok := d.run(y); !ok || !slices.Equal(w, word) {
				t.Error(q, d.name)
			}
			ops = append(ops, c.Ops)
		}
		s := c.Syndromes(y, 2*tt)
		c.Ops = 0
		l := c.PGZLocator(s)
		pgz := c.Ops
		c.Ops = 0
		c.SugiyamaPair(s)
		su := c.Ops
		c.Ops = 0
		c.Shortest(s)
		t.Log("n", n, "t", tt, "Welch, PGZ, Sugiyama, Massey", ops, "locator only", pgz, su, c.Ops, len(l)-1)
	}
}
