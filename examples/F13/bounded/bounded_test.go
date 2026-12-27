package bounded

import (
	"fmt"
	"math/big"
	"strings"
	"testing"
)

func n(x int64) N { return big.NewInt(x) }

func want(t *testing.T, name string, got, want any) {
	t.Helper()
	if a, b := fmt.Sprint(got), fmt.Sprint(want); a != b {
		t.Errorf("%s: got %s, want %s", name, a, b)
	}
}

func refuse(t *testing.T, name, part string, f func()) {
	t.Helper()
	defer func() {
		if r := recover(); r == nil || !strings.Contains(fmt.Sprint(r), part) {
			t.Errorf("%s: got %v, want %q", name, r, part)
		}
	}()
	f()
}

// value computes f(x) with a large limit and gives the meter too.
func value(f Fn, x ...N) (N, *Meter) {
	m := NewMeter(1 << 40)
	return f.At(m, x...), m
}

// The lengths in the opening and in the first and the third section.
func TestLengths(t *testing.T) {
	for _, c := range []struct {
		x, bin, dec string
	}{
		{"5", "3 5 10 6", "1 2 3 2"},
		{"99", "7 14 50 100", "2 4 15 30"},
		{"99999", "17 34 290 100000", "5 10 87 30103"},
	} {
		x, _ := new(big.Int).SetString(c.x, 10)
		smash, _ := value(Smash, x, x)
		four := []N{x, new(big.Int).Mul(x, x), smash, new(big.Int).Lsh(n(1), uint(x.Int64()))}
		var bin, dec []int
		for _, v := range four {
			bin, dec = append(bin, v.BitLen()), append(dec, len(v.String()))
		}
		want(t, "binary lengths of "+c.x, strings.Trim(fmt.Sprint(bin), "[]"), c.bin)
		want(t, "decimal lengths of "+c.x, strings.Trim(fmt.Sprint(dec), "[]"), c.dec)
	}
	want(t, "square", new(big.Int).Mul(n(99999), n(99999)), "9999800001")
	v, x := n(99999), n(99999)
	for _, l := range []int{17, 290, 4931, 83828} {
		want(t, "iterated smash", v.BitLen(), l)
		v, _ = value(Smash, x, v)
	}
	// The term ((x+x+1)#(x+x+1))#8 for x = 5, and the polynomial n*n + 3.
	v, _ = value(Smash, n(11), n(11))
	v, _ = value(Smash, v, n(8))
	want(t, "generous term", v.BitLen(), 69)
}

func TestBasic(t *testing.T) {
	for _, c := range []struct {
		name string
		f    Fn
		x    []N
		want string
	}{
		{"S", Succ, []N{n(7)}, "8"},
		{"double", Double, []N{n(7)}, "14"},
		{"half", Half, []N{n(7)}, "3"},
		{"last", Last, []N{n(6)}, "0"},
		{"choice 0", Choice, []N{n(0), n(4), n(5)}, "4"},
		{"choice 2", Choice, []N{n(2), n(4), n(5)}, "5"},
		{"5#9", Smash, []N{n(5), n(9)}, "4096"},
		{"4#15", Smash, []N{n(4), n(15)}, "4096"},
		{"7#7", Smash, []N{n(7), n(7)}, "512"},
		{"12#16", Smash, []N{n(12), n(16)}, "1048576"},
		{"x#0", Smash, []N{n(9), n(0)}, "1"},
		{"5#1", Smash, []N{n(5), n(1)}, "8"},
		{"projection", Proj(1, 3), []N{n(4), n(5), n(6)}, "5"},
		{"zero", Zero(1), []N{n(4)}, "0"},
		{"shift", Shift, []N{n(99), n(5)}, "12"},
	} {
		got, m := value(c.f, c.x...)
		want(t, c.name, got, c.want)
		if m.Steps <= 0 {
			t.Errorf("%s costs nothing", c.name)
		}
	}
}

func TestRefuse(t *testing.T) {
	m := NewMeter(1000)
	refuse(t, "limit", "not positive", func() { NewMeter(0) })
	refuse(t, "arguments", "1 arguments for a function of 2", func() { Smash.At(m, n(1)) })
	refuse(t, "negative", "not a natural number", func() { Succ.At(m, n(-1)) })
	refuse(t, "projection", "no argument", func() { Proj(2, 2) })
	refuse(t, "zero", "arguments", func() { Zero(-1) })
	refuse(t, "composition", "functions for", func() { Comp(Smash, Succ) })
	refuse(t, "composition of nothing", "functions for", func() { Comp(Zero(0)) })
	refuse(t, "mixed composition", "functions of", func() { Comp(Smash, Succ, Smash) })
	refuse(t, "recursion", "wrong number", func() { Rec(Zero(0), Succ, Succ) })
	refuse(t, "long value", "more than 1000 steps", func() { Smash.At(m, Smash.At(m, n(1000), n(255)), n(99999)) })
	refuse(t, "too many steps", "more than 1000 steps", func() { Add.At(NewMeter(1000), n(99), n(99)) })
	refuse(t, "small first number", "less than", func() { GCD(NewMeter(1e6), n(3), n(4)) })
	refuse(t, "few rounds", "too early", func() {
		m := NewMeter(1e6)
		v := Pairs(m, n(252), n(198), n(1))
		must(v[1].Sign() == 0, "too early")
	})
	refuse(t, "pack", "more than 2 digits", func() { m.pack(2, n(4)) })
	refuse(t, "formula", "parts", func() { F(And, "", F(Atom, "x = 0")) })
	refuse(t, "sign", "parts", func() { F(Op(99), "") })
	refuse(t, "no function", "no function", func() { Fn{}.At(m) })
	refuse(t, "no meter", "no meter", func() { Succ.At(nil, n(1)) })
	refuse(t, "no number", "not a natural number", func() { Succ.At(m, nil) })
	a := F(Atom, "x = 0")
	refuse(t, "quantifier without text", "without text", func() { F(Ex, "", a) })
	refuse(t, "missing part", "missing part", func() { F(Not, "", nil) })
	refuse(t, "missing formula", "missing formula", func() { Classify(nil) })
	for _, f := range []*Formula{
		{Op: Op(99), Text: "x"},
		{Op: Op(-1), Text: "x"},
		{Op: Not, P: []*Formula{a, a}},
		{Op: Atom, Text: "x = 0", P: []*Formula{a}},
		{Op: And, P: []*Formula{a}},
	} {
		refuse(t, "formula by hand", "parts", func() { Classify(f) })
		refuse(t, "part by hand", "parts", func() { Classify(F(Not, "", f)) })
	}
	refuse(t, "atom by hand", "without text", func() { Classify(&Formula{}) })
}

func TestAdd(t *testing.T) {
	try := func(x, y int64) {
		got, m := value(Add, n(x), n(y))
		if got.Int64() != x+y || m.Cuts > 0 {
			t.Fatalf("%d + %d = %v with %d cuts", x, y, got, m.Cuts)
		}
		l := max(n(x).BitLen(), n(y).BitLen()) + 2
		if m.Steps > 10*l*l*l*l*l*l {
			t.Fatalf("%d + %d takes %d steps", x, y, m.Steps)
		}
	}
	for x := int64(0); x < 32; x++ {
		for y := int64(0); y < 32; y++ {
			try(x, y)
		}
	}
	for x := int64(63); x < 5000; x = 2*x + 1 {
		try(x, x)
		try(x+1, 1)
	}
	_, m := value(Add, n(4999), n(4999))
	want(t, "steps for 4999 + 4999", m.Steps, 113127300)
	_, m = value(Add, n(5), n(3))
	want(t, "steps for 5 + 3", m.Steps, 48441)
}

// The recursion of ex:barm-base-three with a large bound and with 2z.
func TestBaseThree(t *testing.T) {
	z := Proj(0, 1)
	good, small := BaseThree(Comp(Smash, z, z)), BaseThree(Double)
	for i := int64(0); i < 64; i++ {
		three, _ := new(big.Int).SetString(fmt.Sprintf("%b", i), 3)
		got, m := value(good, n(i))
		want(t, fmt.Sprintf("base three %d", i), got, three)
		want(t, "cuts", m.Cuts, 0)
	}
	table := []string{"1", "3", "4", "8*", "10", "12", "13", "16*", "18*", "20*", "22*", "24*", "26*", "28*", "30*"}
	for i, w := range table {
		z := int64(i + 1)
		got, m := value(small, n(z))
		_, before := value(small, n(z/2))
		s := got.String()
		if m.Cuts > before.Cuts {
			s += "*"
		}
		want(t, fmt.Sprintf("bound 2z at %d", z), s, w)
	}
}

// f(z) = 2 f(z/2)^2 has short recursions and long values.
func TestUnbounded(t *testing.T) {
	v := n(1)
	var first []string
	for i := 1; i <= 17; i++ {
		v = new(big.Int).Mul(v, v)
		v.Lsh(v, 1)
		if i <= 4 {
			first = append(first, v.String())
		}
		want(t, "digits", v.BitLen(), 1<<i)
	}
	want(t, "first values", first, "[2 8 128 32768]")
	want(t, "digits for 99999", v.BitLen(), 131072)
}

// The numbers on the way to z.
func TestChains(t *testing.T) {
	for z, w := range map[int64]string{
		37:   "[0 1 2 4 9 18 37]",
		99:   "[0 1 3 6 12 24 49 99]",
		100:  "[0 1 3 6 12 25 50 100]",
		1000: "[0 1 3 7 15 31 62 125 250 500 1000]",
	} {
		chain := []int64{0}
		for j := n(z).BitLen() - 1; j >= 0; j-- {
			chain = append(chain, z>>j)
		}
		want(t, "chain", chain, w)
	}
}

// The laws that the section on the theories takes as axioms, on small numbers.
func TestAxioms(t *testing.T) {
	get := func(f Fn, x ...int64) int64 {
		var y []N
		for _, a := range x {
			y = append(y, n(a))
		}
		v, _ := value(f, y...)
		return v.Int64()
	}
	length := func(x int64) int64 { return int64(n(x).BitLen()) }
	top := func(x, u int64) int64 { return x >> max(0, length(x)-u) }
	minus := func(y, x int64) int64 { return max(0, y-x) }
	pair := func(y, z int64) int64 { return (y+z)*(y+z) + y }
	left := func(p int64) int64 {
		s := new(big.Int).Sqrt(n(p)).Int64()
		return p - s*s
	}
	right := func(p int64) int64 { return new(big.Int).Sqrt(n(p)).Int64() - left(p) }
	law := func(ok bool, name string, x ...int64) {
		if !ok {
			t.Fatalf("%s is false for %v", name, x)
		}
	}
	smash := func(x, y int64) int64 { return get(Smash, x, y) }
	law(length(0) == 0 && smash(0, 1) == 1, "zero")
	for x := int64(0); x < 130; x++ {
		half, last := get(Half, x), get(Last, x)
		law(x == 2*half+last && last <= 1, "half", x)
		law(get(Double, x) == x+x && get(Succ, x) == x+1, "double", x)
		if x > 0 {
			law(length(x) == length(half)+1, "length", x)
			law(smash(x, 1) == 2*smash(half, 1), "x#1", x)
		}
		law(x < smash(x, 1) && smash(x, 0) == 1, "x < x#1", x)
		law(get(Shift, x, x) == 0 && get(Shift, x, 0) == x && top(x, 0) == 0, "cut", x)
		for y := int64(0); y < 130; y++ {
			law((x < y+1) == (x <= y), "order", x, y)
			law(length(x) <= length(x+y), "|x| grows", x, y)
			if x <= y {
				law(x+minus(y, x) == y, "difference", x, y)
			}
			if y <= x {
				law(minus(y, x) == 0, "no difference", x, y)
			}
			if y > 0 {
				law(x == x/y*y+x%y && x%y < y, "remainder", x, y)
				law(get(Shift, x, y) == get(Shift, x, y/2)/2, "shift", x, y)
			}
			if y < length(x) {
				law(top(x, y+1)/2 == top(x, y), "top", x, y)
			} else {
				law(top(x, y) == x, "all digits", x, y)
			}
			p := pair(x, y)
			law(left(p) == x && right(p) == y && p <= pair(x+1, y) && p <= pair(x, y+1), "pair", x, y)
			a, b := n(x), n(y)
			v, _ := value(Smash, a, b)
			w, _ := value(Smash, a, n(y+1))
			law(v.Cmp(w) <= 0, "x#y grows", x, y)
			if y > 0 {
				u, _ := value(Smash, a, n(y/2))
				law(v.Cmp(u.Mul(u, n(smash(x, 1)))) == 0, "x#y", x, y)
			}
			w, _ = value(Smash, b, a)
			law(v.Cmp(w) == 0, "both sides", x, y)
		}
	}
	// The codes in the exercise on one quantifier.
	want(t, "codes", []int64{pair(6, 3), pair(36, 27), pair(0, 3), pair(35, 27), pair(3, 2), pair(35, 35)}, "[87 4005 9 3879 28 4935]")
}

func TestRoots(t *testing.T) {
	pair := func(x int64) string {
		a, b := Root(NewMeter(1<<30), n(x))
		return fmt.Sprintf("(%v,%v)", a, b)
	}
	list := func(x int64) (s string) {
		for j := n(x).BitLen(); j >= 0; j-- {
			s += pair(x >> j)
		}
		return s
	}
	want(t, "pairs of 99", list(99), "(0,0)(1,0)(1,1)(2,1)(3,2)(4,3)(7,4)(9,7)")
	want(t, "pairs of 37", list(37), "(0,0)(1,0)(1,1)(2,1)(3,2)(4,3)(6,4)")
	check := func(x N) *Meter {
		m, l := NewMeter(1<<50), x.BitLen()
		a, b := Root(m, x)
		if a.Cmp(new(big.Int).Sqrt(x)) != 0 || b.Cmp(new(big.Int).Sqrt(new(big.Int).Rsh(x, 1))) != 0 {
			t.Fatalf("the root of %v is not %v", x, a)
		}
		if m.Cuts > 0 || m.Rounds != l || m.Steps > (l+3)*(l+3)*(l+3) {
			t.Fatalf("root of %v: %+v", x, m)
		}
		return m
	}
	for x := int64(0); x < 5000; x++ {
		check(n(x))
	}
	m := check(n(99999))
	a, _ := Root(m, n(99999))
	want(t, "root of 99999", a, 316)
	want(t, "steps for 99999", check(n(99999)).Steps, 3772)
	want(t, "rounds for 99999", check(n(99999)).Rounds, 17)
	for l, steps := range map[uint]int{100: 179871, 200: 1044746, 400: 6829492} {
		x := new(big.Int).Lsh(n(1), l)
		x.Sub(x, n(1))
		want(t, "steps for a long root", check(x).Steps, steps)
	}
	tests := 0
	for y := int64(0); ; y++ {
		tests++
		if (y+1)*(y+1) > 99999 {
			break
		}
	}
	want(t, "tests of the search", tests, 317)
}

func TestGCD(t *testing.T) {
	check := func(a, b N) (Divisor, *Meter) {
		m := NewMeter(1 << 50)
		d := GCD(m, a, b)
		l := a.BitLen() + b.BitLen() + 5
		if d.G.Cmp(new(big.Int).GCD(nil, nil, a, b)) != 0 {
			t.Fatalf("gcd of %v and %v is not %v", a, b, d.G)
		}
		mul := func(x, y N) N { return new(big.Int).Mul(x, y) }
		diff := new(big.Int).Sub(mul(d.Q1, a), mul(d.Q, b))
		if mul(d.P, d.G).Cmp(a) != 0 || mul(d.P1, d.G).Cmp(b) != 0 || diff.CmpAbs(d.G) != 0 {
			t.Fatalf("wrong witness %v for %v and %v", d, a, b)
		}
		if m.Cuts > 0 || m.Rounds > a.BitLen()+b.BitLen() || m.Steps > l*l*l {
			t.Fatalf("gcd of %v and %v: %+v", a, b, m)
		}
		return d, m
	}
	for a := int64(0); a < 200; a++ {
		for b := int64(0); b <= a; b++ {
			check(n(a), n(b))
		}
	}
	for a := int64(200); a < 5000; a++ {
		for _, b := range []int64{a * 618 / 1000, a/2 + 1, a % 97, a - 1} {
			check(n(a), n(b))
		}
	}
	d, m := check(n(252), n(198))
	want(t, "witness", d, "{18 14 5 11 4}")
	want(t, "rounds", m.Rounds, 16)
	want(t, "steps", m.Steps, 5463)
	last, w, s := "", 0, ""
	for j := uint(0); j <= 16; j++ { // w = 0, 1, 3, 7, ... has j digits
		v := Pairs(NewMeter(1e9), n(252), n(198), n(1<<j-1))
		if p := fmt.Sprintf("(%v,%v)", v[0], v[1]); p != last {
			last, w, s = p, int(j), s+p
		}
	}
	want(t, "pairs", s, "(252,198)(198,54)(54,36)(36,18)(18,0)")
	want(t, "divisions", w, 4)
	x, y := n(1), n(1) // Fibonacci numbers need the most divisions
	for x.BitLen() < 300 {
		x, y = new(big.Int).Add(x, y), x
		if x.BitLen()%60 == 0 {
			check(x, y)
		}
	}
}

func TestClassify(t *testing.T) {
	b := F(Atom, "x <= y")
	one := func(op Op) func(p *Formula) *Formula {
		return func(p *Formula) *Formula { return F(op, "y <= t", p) }
	}
	ex, all, sEx, sAll, not := one(Ex), one(All), one(ShortEx), one(ShortAll), one(Not)
	two := func(op Op, p, q *Formula) *Formula { return F(op, "", p, q) }
	for i, c := range []struct {
		f    *Formula
		want string
	}{
		{b, "open"},
		{two(Or, not(b), b), "open"},
		{sAll(sEx(b)), "open"},
		{ex(two(And, b, b)), "Sigma_1"}, // composite numbers
		{ex(all(b)), "Sigma_2"},         // the first question of 9.5
		{not(ex(all(b))), "Pi_2"},
		{all(not(b)), "Pi_1"}, // prime numbers
		{ex(ex(sAll(b))), "Sigma_1"},
		{two(And, ex(b), ex(b)), "Sigma_1"}, // B in the proof for the root
		{two(And, ex(b), all(b)), "Sigma_2 and Pi_2"},
		{two(Imp, ex(b), ex(b)), "Sigma_2 and Pi_2"},
		{all(two(Imp, two(And, b, ex(b)), ex(b))), "Pi_2"}, // the jumps, i = 1
		{sAll(ex(b)), "Pi_2"},
		{sEx(ex(b)), "Sigma_1"},
		{sEx(all(b)), "Sigma_2"},
		{all(ex(all(b))), "Pi_3"},
	} {
		got := Classify(c.f)
		want(t, fmt.Sprintf("formula %d", i+1), got, c.want)
		want(t, "negation", Classify(not(c.f)), Class{got.P, got.S})
	}
}

// The numbers of the exercise with the divisor.
func TestExercise(t *testing.T) {
	for _, c := range []struct {
		a, b                int64
		d                   string
		divs, rounds, steps int
	}{
		{99, 37, "{1 99 8 37 3}", 4, 12, 3693},
		{4181, 2584, "{1 4181 1597 2584 987}", 17, 24, 13484},
	} {
		m := NewMeter(1e6)
		d := GCD(m, n(c.a), n(c.b))
		divs := 0
		for r, s := c.a, c.b; s > 0; r, s = s, r%s {
			divs++
		}
		want(t, "witness", d, c.d)
		want(t, "divisions", divs, c.divs)
		want(t, "rounds", m.Rounds, c.rounds)
		want(t, "steps", m.Steps, c.steps)
	}
}
