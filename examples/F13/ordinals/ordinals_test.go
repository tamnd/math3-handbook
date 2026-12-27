package ordinals

import (
	"fmt"
	"math/big"
	"slices"
	"testing"
)

// sum builds a code from terms by the ordinary sum.
func sum(terms ...Code) Code {
	a := Zero
	for _, t := range terms {
		a = Add(a, t)
	}
	return a
}

// w returns w^n times c.
func w(n, c int) Code { return repeat(Nat(n), c) }

func want(t *testing.T, got any, want string) {
	t.Helper()
	if fmt.Sprint(got) != want {
		t.Errorf("got %v, want %s", got, want)
	}
}

// TestGame has the numbers of Section 3.1.
func TestGame(t *testing.T) {
	want(t, Moves(2, 3), "13")
	want(t, Moves(2, 10), "111")
	want(t, Moves(3, 2), "15")
	s := Boxes{0, 0, 1}
	chain := []Code{s.Code()}
	for len(s.Code()) > 0 {
		i := slices.IndexFunc(s, func(c int) bool { return c > 0 }) // a box of the lowest level
		s = s.Move(i, 3)
		chain = append(chain, s.Code())
	}
	want(t, chain, "[w^2 w*3 w*2+3 w*2+2 w*2+1 w*2 w+3 w+2 w+1 w 3 2 1 0]")
}

// TestCompare checks the order on all codes of norm at most 7 and on the example of the text.
func TestCompare(t *testing.T) {
	a := sum(Pow(Add(w(2, 1), One)), w(3, 1))
	b := sum(Pow(Add(w(2, 1), One)), w(2, 5))
	want(t, a, "w^(w^2+1)+w^3")
	want(t, b, "w^(w^2+1)+w^2*5")
	want(t, Compare(a, b), "1")
	want(t, []int{Norm(a), Norm(b), Norm(sum(repeat(w(1, 2), 3), Omega, Nat(4)))}, "[9 20 21]")
	cs := CodesUpTo(7)
	want(t, len(cs), "200")
	for i, x := range cs {
		if !IsCode(x) {
			t.Fatal(x)
		}
		for j, y := range cs { // the list is sorted, so the order is linear on it
			if c := Compare(x, y); (c < 0) != (i < j) || (c == 0) != (i == j) {
				t.Fatal(x, y, c)
			}
		}
	}
}

// TestLaws checks the laws of the sums on all triples of codes of norm at most 4.
func TestLaws(t *testing.T) {
	cs := CodesUpTo(4)
	for _, a := range cs {
		for _, b := range cs {
			s, o := Add(a, b), Oplus(a, b)
			if !IsCode(s) || !IsCode(o) || !IsCode(Mul(a, b)) {
				t.Fatal(a, b)
			}
			if !Equal(o, Oplus(b, a)) || Less(o, s) || Norm(o) != Norm(a)+Norm(b) {
				t.Fatal(a, b)
			}
			// The two sums are equal exactly if no term of a vanishes.
			if Equal(s, o) != (len(a) == 0 || len(b) == 0 || !Less(a[len(a)-1], b[0])) {
				t.Fatal(a, b)
			}
			for _, c := range cs {
				if !Equal(Oplus(o, c), Oplus(a, Oplus(b, c))) || !Equal(Add(s, c), Add(a, Add(b, c))) {
					t.Fatal(a, b, c)
				}
				if Less(a, b) != Less(Oplus(a, c), Oplus(b, c)) || Less(a, b) != Less(Add(c, a), Add(c, b)) {
					t.Fatal(a, b, c)
				}
				if !Equal(Mul(a, Add(b, c)), Add(Mul(a, b), Mul(a, c))) || !Equal(Mul(Mul(a, b), c), Mul(a, Mul(b, c))) {
					t.Fatal(a, b, c)
				}
				if !Equal(Otimes(a, Oplus(b, c)), Oplus(Otimes(a, b), Otimes(a, c))) {
					t.Fatal(a, b, c)
				}
			}
		}
	}
}

// TestExamples has the sums, products and powers of the text and of the solutions.
func TestExamples(t *testing.T) {
	a, b := sum(w(2, 1), w(1, 3), One), sum(Pow(Omega), w(1, 2))
	want(t, a, "w^2+w*3+1")
	want(t, b, "w^w+w*2")
	want(t, Oplus(a, b), "w^w+w^2+w*5+1")
	want(t, Add(a, b), "w^w+w*2")
	want(t, Add(b, a), "w^w+w^2+w*3+1")
	want(t, Mul(a, b), "w^w+w^3*2")
	want(t, Otimes(a, b), "w^(w+2)+w^(w+1)*3+w^w+w^3*2+w^2*6+w*2")
	want(t, Exp2(Add(Omega, Nat(5))), "w*32")
	want(t, Exp2(w(1, 32)), "w^32")
	want(t, Exp2(a), "w^(w+3)*2")
	want(t, Exp2(b), "w^(w^w+2)")
	want(t, Tower(2), "w^(w^w)")
	want(t, Norm(Add(Tower(2), w(2, 1))), "7")
	for _, a := range CodesUpTo(6) {
		if p := Exp2(a); !IsCode(p) || !Equal(Oplus(p, p), Exp2(Add(a, One))) || Less(p, a) {
			t.Fatal(a)
		}
		for _, b := range CodesUpTo(4) {
			if !Equal(Exp2(Add(a, b)), Mul(Exp2(a), Exp2(b))) || Less(a, b) != Less(Exp2(a), Exp2(b)) {
				t.Fatal(a, b)
			}
		}
	}
}

// TestSolutions has the numbers of the answers and solutions.
func TestSolutions(t *testing.T) {
	want(t, []int{Moves(2, 2), Moves(3, 2)}, "[7 15]")
	want(t, Walk(w(3, 1), 1, 100)[:10], "[w^3 w^2*2 w^2+w*2 w^2+w+2 w^2+w+1 w^2+w w^2+2 w^2+1 w^2 w*2]")
	p := Pow(Add(Omega, One))
	a, b := sum(p, w(2, 2), Nat(3)), sum(p, p, w(3, 1), Omega)
	want(t, Oplus(a, b), "w^(w+1)*3+w^3+w^2*2+w+3")
	want(t, Add(a, b), "w^(w+1)*3+w^3+w")
	want(t, Add(b, a), "w^(w+1)*3+w^2*2+3")
	c := []Code{Pow(Omega), sum(w(5, 9), w(4, 1)), sum(Pow(Omega), w(5, 1)), Pow(w(1, 2)),
		repeat(Add(Omega, Nat(3)), 2), repeat(Omega, 2)}
	slices.SortFunc(c, Compare)
	want(t, c, "[w^5*9+w^4 w^w w^w+w^5 w^w*2 w^(w+3)*2 w^(w*2)]")
	o := Add(Omega, One)
	want(t, []Code{Otimes(o, o), Mul(o, o), Mul(o, Add(Omega, Nat(2)))}, "[w^2+w*2+1 w^2+w+1 w^2+w*2+1]")
	a, b = Add(w(3, 1), Omega), Add(w(3, 1), Nat(2))
	want(t, []Code{Oplus(a, b), Add(a, b), Add(b, a)}, "[w^3*2+w+2 w^3*2+2 w^3*2+w]")
	want(t, []Code{Oplus(o, o), Add(o, o)}, "[w*2+2 w*2+1]")
	n := 0 // the ways to write w^2+w*3+1 as a natural sum
	target := sum(w(2, 1), w(1, 3), One)
	for _, x := range CodesUpTo(Norm(target)) {
		for _, y := range Codes(Norm(target) - Norm(x)) {
			if Equal(Oplus(x, y), target) {
				n++
			}
		}
	}
	want(t, n, "16")
	want(t, slices.DeleteFunc(CodesUpTo(3), func(a Code) bool { return !Less(a, w(2, 1)) }), "[0 1 2 3 w w+1]")
	want(t, Codes(3), "[3 w+1 w^2 w^w]")
}

// TestCounts checks the number of codes of each norm against a second count, of rooted trees by the number of vertices.
func TestCounts(t *testing.T) {
	const top = 12
	r := make([]int, top+2) // r[n] is the number of rooted trees with n vertices
	r[1] = 1
	for n := 1; n <= top; n++ {
		s := 0
		for k := 1; k <= n; k++ {
			d := 0
			for m := 1; m <= k; m++ {
				if k%m == 0 {
					d += m * r[m]
				}
			}
			s += d * r[n-k+1]
		}
		r[n+1] = s / n
	}
	want(t, r[1:], "[1 1 2 4 9 20 48 115 286 719 1842 4766 12486]")
	for n := range top + 1 {
		if c := len(Codes(n)); c != r[n+1] {
			t.Errorf("norm %d: %d codes, %d trees", n, c, r[n+1])
		}
	}
	c := Count(100)
	want(t, c[:top+1], fmt.Sprint(r[1:]))
	want(t, []int{len(c[50].String()), len(c[100].String())}, "[22 45]")
	want(t, Codes(4), "[4 w+2 w*2 w^2+1 w^3 w^w+1 w^(w+1) w^(w^2) w^(w^w)]")
	want(t, len(CodesUpTo(5)), "37")
	want(t, len(CodesUpTo(8)), "486")
}

// TestNumbers checks the numbers of codes of Section 3.6.
func TestNumbers(t *testing.T) {
	var got []string
	for z := range 12 {
		a := List(z)
		if Number(a).Int64() != int64(z) {
			t.Fatal(z)
		}
		s := "-"
		if IsCode(a) {
			s = a.String()
		}
		got = append(got, s)
	}
	want(t, got, "[0 1 w 2 w^w w+1 - w^2 w^w+1 w*2 3 w^(w^w)]")
	want(t, Number(Add(w(2, 1), One)), "12")
}

// TestNormStep checks lem:onot-norm-step for all codes of norm at most 5. For each limit a and each b < a the number b is
// below a[n] for each n from N(b) on, and with n one smaller it is still not above a[n]. So a walk never jumps over b. All
// walks with at most 200 steps are carried out too.
func TestNormStep(t *testing.T) {
	const limit = 200
	cs := CodesUpTo(5)
	all, pairs, walks, short := 0, 0, 0, 0
	for _, a := range cs {
		for _, b := range cs {
			if !Less(b, a) {
				continue
			}
			all++
			if IsLimit(a) {
				pairs++
				for n := Norm(b); n <= 8; n++ {
					if !Less(b, At(a, n)) {
						t.Fatal(a, b, n)
					}
				}
				if n := Norm(b) - 1; n >= 0 && Less(At(a, n), b) {
					t.Fatal(a, b, n)
				}
			}
			for n := max(Norm(b)-1, 0); n <= Norm(b)+1; n++ {
				walks++
				if meets, done := Reaches(a, b, n, limit); done && !meets {
					t.Fatal(a, b, n)
				} else if done {
					short++
				}
			}
		}
	}
	want(t, []int{all, pairs}, "[666 447]")
	want(t, []int{walks, short}, "[1962 583]")
	meets, _ := Reaches(Omega, Nat(3), 1, limit)
	want(t, meets, "false")
}

// value reads w as the number n+2 in the code a. This is the measure of Section 3.6 for a walk with the fixed number n.
func value(a Code, n int) *big.Int {
	v := new(big.Int)
	for _, x := range a {
		v.Add(v, new(big.Int).Exp(big.NewInt(int64(n+2)), value(x, n), nil))
	}
	return v
}

// TestFixedNumber checks that each step with the number n makes the value smaller, on the first steps of each walk.
func TestFixedNumber(t *testing.T) {
	for _, a := range CodesUpTo(4) {
		for n := range 3 {
			k := Walk(a, n, 200)
			for i := 1; i < len(k); i++ {
				if value(k[i], n).Cmp(value(k[i-1], n)) >= 0 {
					t.Fatal(a, n, k[i-1], k[i])
				}
			}
		}
	}
}

// TestMonotone checks that the walk from a[n+1] with the number n+1 meets a[n], so that a walk with the number n is a part
// of the walk with the number n+1.
func TestMonotone(t *testing.T) {
	got := 0
	for _, a := range CodesUpTo(6) {
		for n := 0; IsLimit(a) && n < 4; n++ {
			if meets, done := Reaches(At(a, n+1), At(a, n), n+1, 500); done && !meets {
				t.Fatal(a, n)
			} else if done {
				got++
			}
		}
	}
	want(t, got, "82")
}

// TestWalk has the walk of Section 3.5.
func TestWalk(t *testing.T) {
	want(t, At(Pow(Omega), 2), "w^3")
	want(t, At(w(1, 1), 4), "5")
	want(t, At(Tower(2), 2), "w^(w^3)")
	want(t, At(sum(Pow(Omega), w(2, 2)), 1), "w^w+w^2+w*2")
	want(t, At(sum(Pow(w(2, 1)), Pow(Omega)), 3), "w^(w^2)+w^4")
	want(t, At(Pow(w(2, 2)), 1), "w^(w^2+w*2)")
	k := Walk(Pow(Omega), 2, 1000)
	want(t, k[:9], "[w^w w^3 w^2*3 w^2*2+w*3 w^2*2+w*2+3 w^2*2+w*2+2 w^2*2+w*2+1 w^2*2+w*2 w^2*2+w+3]")
	want(t, len(k)-1, "41")
	want(t, slices.IndexFunc(k, func(c Code) bool { return Equal(c, Add(w(2, 1), One)) }), "27")
	var lens []int
	for n := range 4 {
		lens = append(lens, len(Walk(Pow(Omega), n, 100000))-1)
		want(t, WalkLength(Pow(Omega), n), fmt.Sprint(lens[n]))
	}
	want(t, lens, "[3 8 41 342]")
	want(t, WalkLength(Tower(2), 1), fmt.Sprint(len(Walk(Tower(2), 1, 100000))-1))
	want(t, WalkLength(Tower(2), 2), "11732075878616")
	find := func(w []Code, b Code) int { return slices.IndexFunc(w, func(c Code) bool { return Equal(c, b) }) }
	want(t, find(k, w(2, 1)), "28")
	want(t, find(k, Add(w(1, 3), One)), "-1")
	var short []Code
	for _, c := range k {
		if Norm(c) <= 2 {
			short = append(short, c)
		}
	}
	want(t, short, "[w 2 1 0]")
	k = Walk(w(2, 1), 2, 100)
	want(t, []int{find(k, Add(w(1, 2), Nat(7))), find(k, Add(Omega, Nat(3)))}, "[-1 6]")
	k = Walk(w(2, 1), 3, 100)
	want(t, k[len(k)-8:], "[w+2 w+1 w 4 3 2 1 0]")
	for _, a := range CodesUpTo(7) {
		if IsLimit(a) {
			for n := range 4 {
				if x, y := At(a, n), At(a, n+1); !IsCode(x) || !Less(x, y) || !Less(y, a) {
					t.Fatal(a, n)
				}
			}
		}
	}
}

// TestAckermann follows the program for the function of Ackermann and checks that the ordinal of the stack falls.
func TestAckermann(t *testing.T) {
	run := func(m, n int) (out []Code, value int) {
		s := []int{m, n}
		for out = append(out, StackCode(s)); len(s) > 1; out = append(out, StackCode(s)) {
			s = AckStep(s)
		}
		return out, s[0]
	}
	o, v := run(1, 1)
	want(t, o, "[w^(w+1) w^w*2 w^w+w w^2 0]")
	want(t, v, "3")
	o, v = run(2, 1)
	want(t, []int{len(o) - 1, v}, "[14 5]")
	for m := range 4 {
		for n := range 4 {
			o, _ := run(m, n)
			for i := range len(o) - 1 {
				if !Less(o[i+1], o[i]) {
					t.Fatal(m, n, o[i], o[i+1])
				}
			}
		}
	}
}
