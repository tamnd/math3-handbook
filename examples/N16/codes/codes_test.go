package codes

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// text returns n fair brackets with fair bits. The seed is always 1: it was
// fixed before the first run.
func text(n int) []Bracket {
	r := rand.New(rand.NewPCG(1, 1))
	x := make([]Bracket, n)
	for i := range x {
		a := r.IntN(4)
		x[i] = Bracket{Open: a < 2, Bit: a % 2}
	}
	return x
}

// arctan returns the arctangent of 1/d times 2^bits, up to a few units.
func arctan(d int64, bits uint) *big.Int {
	term := new(big.Int).Lsh(big.NewInt(1), bits)
	term.Quo(term, big.NewInt(d))
	sum := new(big.Int)
	for k := int64(0); term.Sign() > 0; k++ {
		part := new(big.Int).Quo(term, big.NewInt(2*k+1))
		if k%2 == 0 {
			sum.Add(sum, part)
		} else {
			sum.Sub(sum, part)
		}
		term.Quo(term, big.NewInt(d*d))
	}
	return sum
}

// piDigits returns the first n digits of pi - 3 in base 4, by the formula of
// Machin.
func piDigits(n int) []int {
	const bits = 400
	pi := new(big.Int).Mul(big.NewInt(16), arctan(5, bits))
	pi.Sub(pi, new(big.Int).Mul(big.NewInt(4), arctan(239, bits)))
	pi.Sub(pi, new(big.Int).Lsh(big.NewInt(3), bits))
	d := make([]int, n)
	for i := range d {
		pi.Lsh(pi, 2)
		q := new(big.Int).Rsh(pi, bits)
		d[i] = int(q.Int64())
		pi.Sub(pi, q.Lsh(q, bits))
	}
	return d
}

func piText(n int) []Bracket {
	x := make([]Bracket, n)
	for i, a := range piDigits(n) {
		x[i] = Bracket{Open: a < 2, Bit: a % 2}
	}
	return x
}

func show(y []Pair) string {
	s := ""
	for i, p := range y {
		if i > 0 {
			s += " "
		}
		if p.Open {
			s += "o"
			continue
		}
		if p.First == Unknown {
			s += "?"
		} else {
			s += string(rune('0' + p.First))
		}
		s += string(rune('0' + p.Second))
	}
	return s
}

func TestTwentySymbols(t *testing.T) {
	want := []int{0, 2, 1, 0, 0, 3, 3, 3, 1, 2, 2, 2, 2, 0, 2, 0, 2, 0, 1, 1}
	for i, a := range piDigits(20) {
		if a != want[i] {
			t.Fatalf("digit %d of pi is %d, want %d", i+1, a, want[i])
		}
	}
	y, open := Encode(piText(20))
	if got := show(y); got != "o 00 o o o 01 01 11 o 10 ?0 ?0 ?0 o 00 o 00 o o o" {
		t.Errorf("image of the text: %s", got)
	}
	if open != 3 {
		t.Errorf("open brackets: %d, want 3", open)
	}
}

// TestInverse checks that Decode gives each bit back except those of the open
// brackets without a partner in the text.
func TestInverse(t *testing.T) {
	x := text(1_000_000)
	y, open := Encode(x)
	back, _ := Decode(y)
	lost := 0
	for i := range x {
		if back[i].Open != x[i].Open {
			t.Fatalf("type at %d is wrong", i)
		}
		if back[i].Bit == Unknown {
			lost++
		} else if back[i].Bit != x[i].Bit {
			t.Fatalf("bit at %d is wrong", i)
		}
	}
	if lost != open {
		t.Errorf("%d bits are lost, but %d brackets are open", lost, open)
	}
}

func index(p Pair) int {
	if p.Open {
		return 0
	}
	return 1 + 2*p.First + p.Second
}

func weight(a int) float64 {
	if a == 0 {
		return 0.5
	}
	return 0.125
}

// TestFrequencies counts the symbols and the words of length 3 in the image
// of a million symbols, without the symbols with an unknown bit.
func TestFrequencies(t *testing.T) {
	y, _ := Encode(text(1_000_000))
	var one [5]float64
	var three [125]float64
	n1, n3 := 0.0, 0.0
	for i := range y {
		if y[i].First == Unknown {
			continue
		}
		one[index(y[i])]++
		n1++
		if i+2 < len(y) && y[i+1].First != Unknown && y[i+2].First != Unknown {
			three[25*index(y[i])+5*index(y[i+1])+index(y[i+2])]++
			n3++
		}
	}
	for a, c := range one {
		near(t, "frequency of a symbol", c/n1, weight(a), 0.005)
	}
	worst, chi := 0.0, 0.0
	for w, c := range three {
		p := weight(w/25) * weight(w/5%5) * weight(w%5)
		worst = max(worst, math.Abs(c/n3-p))
		chi += (c - n3*p) * (c - n3*p) / (n3 * p)
	}
	near(t, "largest difference for the words of length 3", worst, 0.00036, 0.000005)
	near(t, "sum of the squares", chi, 104, 0.5)
}

// u is the probability that a bracket has no partner within n places.
func u(n int) float64 {
	b := new(big.Rat).SetFrac(new(big.Int).Binomial(int64(n), int64(n/2)), new(big.Int).Lsh(big.NewInt(1), uint(n)))
	f, _ := b.Float64()
	return f
}

func TestOpenBrackets(t *testing.T) {
	near(t, "u_10", u(10), 0.246, 0.0005)
	near(t, "u_100", u(100), 0.0796, 0.00005)
	near(t, "u_1000", u(1000), 0.0252, 0.00005)
	near(t, "u_10/4", u(10)/4, 0.0615, 0.00005)
	near(t, "u_100/4", u(100)/4, 0.0199, 0.00005)
	near(t, "u_1000/4", u(1000)/4, 0.0063, 0.00005)
	// The share of the open brackets that have no partner within 1000 places.
	x := text(1_000_000)
	opens, wait := 0.0, 0.0
	at := []int{}
	for j, s := range x {
		if s.Open {
			at = append(at, j)
		} else if n := len(at); n > 0 {
			if at[n-1] < len(x)-1000 && j-at[n-1] > 1000 {
				wait++
			}
			at = at[:n-1]
		}
		if s.Open && j < len(x)-1000 {
			opens++
		}
	}
	for _, i := range at {
		if i < len(x)-1000 {
			wait++
		}
	}
	near(t, "share after 1000 places", wait/opens, u(1000), 0.002)
	for _, c := range []struct {
		n, open int
		mean    float64
	}{{100, 8, 7.5}, {10_000, 129, 79.3}, {1_000_000, 24, 797.4}} {
		n := c.n
		_, open := Encode(x[:n])
		if open != c.open {
			t.Errorf("open brackets in %d symbols: %d, want %d", n, open, c.open)
		}
		mean, v := 0.0, 1.0 // v is u_i
		for i := range n {
			mean += v / 2
			if i%2 == 0 { // from u_(2m) to u_(2m+1)
				v *= float64(i+1) / float64(i+2)
			}
		}
		near(t, "mean number of open brackets", mean, c.mean, 0.05)
		near(t, "square root rule", mean/math.Sqrt(2*float64(n)/math.Pi), 1, 0.07)
	}
}

func iid(p []int64, n int) []int64 {
	law := []int64{1}
	for range n {
		next := make([]int64, 0, len(law)*len(p))
		for _, w := range p { // the new symbol is the highest digit
			for _, v := range law {
				next = append(next, v*w)
			}
		}
		law = next
	}
	return law
}

// markov is the law of n symbols 0 and 1 that change with probability 1/4,
// with the sum 2 * 4^(n-1).
func markov(n int) []int64 {
	law := make([]int64, 1<<n)
	for a := range law {
		law[a] = 1
		for i := 1; i < n; i++ {
			if a>>i&1 == a>>(i-1)&1 {
				law[a] *= 3
			}
		}
	}
	return law
}

func scale(p []int64, c int64) []int64 {
	q := make([]int64, len(p))
	for i, w := range p {
		q[i] = c * w
	}
	return q
}

func TestBlockDistance(t *testing.T) {
	for n := 1; n <= 3; n++ {
		d := BlockDistance(iid([]int64{5, 5}, n), iid([]int64{6, 4}, n), n, 2)
		if d.Cmp(big.NewRat(1, 10)) != 0 {
			t.Errorf("distance of the coins in blocks of %d: %v", n, d)
		}
	}
	d := BlockDistance([]int64{2, 1, 1}, []int64{1, 1, 2}, 1, 3)
	if d.Cmp(big.NewRat(1, 4)) != 0 {
		t.Errorf("distance of the laws with three symbols: %v", d)
	}
	for i, want := range []*big.Rat{big.NewRat(0, 1), big.NewRat(1, 8), big.NewRat(5, 48),
		big.NewRat(1, 8), big.NewRat(153, 1280), big.NewRat(389, 3072)} {
		n := i + 1
		d := BlockDistance(markov(n), scale(iid([]int64{1, 1}, n), 1<<(n-1)), n, 2)
		if d.Cmp(want) != 0 {
			t.Errorf("distance of the sticky coin in blocks of %d: %v, want %v", n, d, want)
		}
	}
}

func entropy(p ...float64) float64 {
	h := 0.0
	for _, x := range p {
		h -= x * math.Log2(x)
	}
	return h
}

func TestEntropies(t *testing.T) {
	near(t, "first source", entropy(.25, .25, .25, .25), 2, 1e-12)
	near(t, "second source", entropy(.5, .125, .125, .125, .125), 2, 1e-12)
	near(t, "coin 0.1", entropy(.1, .9), 0.469, 0.0005)
	near(t, "difference of the coins", 1-entropy(.6, .4), 0.029, 0.0005)
	near(t, "sticky coin", entropy(.25, .75), 0.811, 0.0005)
	near(t, "bound for the sticky coin", entropy(.0288, .9712), 1-entropy(.25, .75), 0.0005)
	near(t, "cat map", math.Log2((3+math.Sqrt(5))/2), 1.388, 0.0005)
	// The law (s, (1-s)/2, (1-s)/2) with one bit.
	lo, hi := 0.5, 0.999
	for range 100 {
		s := (lo + hi) / 2
		if entropy(s, (1-s)/2, (1-s)/2) > 1 {
			lo = s
		} else {
			hi = s
		}
	}
	near(t, "s", lo, 0.77290780, 5e-9)
}
