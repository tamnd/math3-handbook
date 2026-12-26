package coding

import (
	"bytes"
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"strings"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

var five = []float64{0.4, 0.2, 0.2, 0.1, 0.1}

func TestRests(t *testing.T) {
	for _, c := range []struct {
		code, rests string
		ok          bool
	}{
		{"0 01 11", "1", true},
		{"0 01 10", "1 0", false},
		{"0 10 110 111", "", true},
		{"00 01 10 110 111", "", true},
		{"0 012 1201", "12 01 1 2 201", true},
	} {
		rests, ok := Rests(strings.Fields(c.code))
		if strings.Join(rests, " ") != c.rests || ok != c.ok {
			t.Errorf("%s: rests %q, %v", c.code, rests, ok)
		}
	}
}

// readings counts the ways to cut the text into code words.
func readings(code []string, text string) int {
	n := make([]int, len(text)+1)
	n[0] = 1
	for i := range text {
		for _, c := range code {
			if n[i] > 0 && strings.HasPrefix(text[i:], c) {
				n[i+len(c)] += n[i]
			}
		}
	}
	return n[len(text)]
}

// All codes with three words of at most three bits: the test agrees with a
// search through all texts of at most 14 bits.
func TestRestsAgainstSearch(t *testing.T) {
	var words, texts []string
	for l, last := 1, []string{""}; l <= 14; l++ {
		var next []string
		for _, w := range last {
			next = append(next, w+"0", w+"1")
		}
		if l <= 3 {
			words = append(words, next...)
		}
		texts, last = append(texts, next...), next
	}
	good := 0
	for i, a := range words {
		for j, b := range words[:i] {
			for _, c := range words[:j] {
				code := []string{a, b, c}
				_, ok := Rests(code)
				two := slices.ContainsFunc(texts, func(s string) bool { return readings(code, s) > 1 })
				if ok == two {
					t.Errorf("code %v: test says %v, search finds a text with two readings: %v", code, ok, two)
				}
				if ok {
					good++
				}
			}
		}
	}
	t.Logf("%d of 364 codes are uniquely decodable", good)
}

func TestWords(t *testing.T) {
	for _, c := range []struct {
		lengths []int
		D       int
		sum     string
		words   string
	}{
		{[]int{1, 2, 3, 3}, 2, "1/1", "0 10 110 111"},
		{[]int{1, 1, 2, 2, 2}, 3, "1/1", "0 1 20 21 22"},
		{[]int{1, 1, 2, 2, 3, 3}, 3, "26/27", "0 1 20 21 220 221"},
		{[]int{2, 2, 2, 3, 3}, 2, "1/1", "00 01 10 110 111"},
		{[]int{1, 2, 2, 3}, 2, "9/8", ""},
		{[]int{2, 3, 3, 3, 4}, 2, "11/16", "00 010 011 100 1010"},
	} {
		if s := KraftSum(c.lengths, int64(c.D)).String(); s != c.sum {
			t.Errorf("sum for %v is %s", c.lengths, s)
		}
		if w := strings.Join(Words(c.lengths, c.D), " "); w != c.words {
			t.Errorf("words for %v: %s", c.lengths, w)
		}
	}
}

func TestHuffman(t *testing.T) {
	near(t, "H of the five letters", Entropy(five), 2.1219, 5e-5)
	for late, want := range map[bool][]int{false: {2, 2, 2, 3, 3}, true: {1, 2, 3, 4, 4}} {
		l, joined := Huffman(five, 2, late)
		if !slices.Equal(l, want) {
			t.Errorf("late %v: lengths %v", late, l)
		}
		near(t, "L", Mean(five, l), 2.2, 1e-12)
		near(t, "sum of the joins", joined, 2.2, 1e-12)
	}
	six := []float64{0.25, 0.25, 0.2, 0.15, 0.1, 0.05}
	l, joined := Huffman(six, 3, false)
	if !slices.Equal(l, []int{1, 1, 2, 2, 3, 3}) {
		t.Errorf("six letters: %v", l)
	}
	near(t, "L, D = 3", Mean(six, l), 1.65, 1e-12)
	near(t, "joins, D = 3", joined, 1.65, 1e-12)
	near(t, "H_3", Entropy(six)/math.Log2(3), 1.5289, 5e-5)
	ten := []float64{0.24, 0.18, 0.14, 0.11, 0.09, 0.08, 0.06, 0.05, 0.03, 0.02}
	l, _ = Huffman(ten, 2, false)
	if !slices.Equal(l, []int{2, 3, 3, 3, 3, 4, 4, 4, 5, 5}) ||
		!slices.Equal(Shannon(ten), []int{3, 3, 3, 4, 4, 4, 5, 5, 6, 6}) {
		t.Errorf("ten letters: %v, %v", l, Shannon(ten))
	}
	near(t, "H, ten letters", Entropy(ten), 3.0153, 5e-5)
	near(t, "L, ten letters", Mean(ten, l), 3.05, 1e-12)
	near(t, "Shannon code, ten letters", Mean(ten, Shannon(ten)), 3.65, 1e-12)
}

func TestBlocks(t *testing.T) {
	coin := []float64{0.9, 0.1}
	for i, want := range []float64{1, 0.645, 0.53267, 0.49255, 0.48019, 0.47016, 0.47434, 0.47580} {
		q := Block(coin, i+1)
		l, _ := Huffman(q, 2, false)
		near(t, "cost for each flip", Mean(q, l)/float64(i+1), want, 5e-6)
	}
}

// The best mean length over all lengths that satisfy Kraft's inequality.
func best(p []float64, D int64, most int) float64 {
	b := math.Inf(1)
	l := make([]int, len(p))
	var try func(i int)
	try = func(i int) {
		if i == len(p) {
			if m := Mean(p, l); m < b-1e-12 && KraftSum(l, D).Cmp(big.NewRat(1, 1)) <= 0 {
				b = m
			}
			return
		}
		for l[i] = 1; l[i] <= most; l[i]++ {
			try(i + 1)
		}
	}
	try(0)
	return b
}

func TestHuffmanAgainstSearch(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 5))
	for k := range 60 {
		m, D := 2+k%4, 2+k%3
		p, s := make([]float64, m), 0.0
		for i := range p {
			p[i] = float64(r.IntN(8)) // equal weights and weights 0 occur
			s += p[i]
		}
		if s == 0 {
			continue
		}
		l, _ := Huffman(p, D, k%2 == 0)
		near(t, "least mean length", Mean(p, l), best(p, int64(D), m), 1e-9)
		if Words(l, D) == nil {
			t.Errorf("no code has the lengths %v", l)
		}
	}
}

func rats(d int64, c ...int64) []*big.Rat {
	var p []*big.Rat
	for _, x := range c {
		p = append(p, big.NewRat(x, d))
	}
	return p
}

func TestInterval(t *testing.T) {
	left, width := Interval(rats(10, 6, 3, 1), []int{0, 1, 0, 2})
	if left.FloatString(4) != "0.4572" || width.FloatString(4) != "0.0108" {
		t.Errorf("abac: %v, %v", left, width)
	}
	if w := Dyadic(left, width); w != "01110110" {
		t.Errorf("code word of abac: %s", w)
	}
}

// digits turns a code word into a string.
func digits(b []byte) string {
	s := make([]byte, len(b))
	for i, x := range b {
		s[i] = '0' + x
	}
	return string(s)
}

// bound returns the bound of the theorem for a text with fixed counts.
func bound(w uint, counts []uint64, text []int) float64 {
	s := Sums(counts)
	T := float64(s[len(counts)])
	b := 2 - float64(len(text))*math.Log2(1-T*math.Pow(2, 1-float64(w)))
	for _, a := range text {
		b += math.Log2(T / float64(counts[a]))
	}
	return b
}

// longest returns the longest run of ones in the digits before the register
// that a carry ends, over all letters of the text.
func longest(w uint, counts []uint64, text []int) int {
	e, s, most := NewEncoder(w), Sums(counts), 0
	for _, a := range text {
		run := 0
		for i := len(e.out) - 1; i >= 0 && e.out[i] == 1; i-- {
			run++
		}
		if e.low+e.width*s[a]/s[len(counts)] >= 1<<w {
			most = max(most, run)
		}
		e.Add(s[a], counts[a], s[len(counts)])
	}
	return most
}

func TestRoundTrip(t *testing.T) {
	r := rand.New(rand.NewPCG(17, 5))
	carry := 0
	for k := range 10000 {
		w := []uint{32, 16, 8}[k%3]
		m, n := 1+r.IntN(6), r.IntN(200)
		counts := make([]uint64, m)
		for i := range counts {
			counts[i] = 1 + r.Uint64N(1<<(w-2)/uint64(m))
		}
		text := make([]int, n)
		for i := range text {
			text[i] = r.IntN(m)
		}
		if k%5 == 0 { // follow the number 0.0111...1, then take the last letter
			ones := bytes.Repeat([]byte{1}, 400)
			ones[0] = 0
			text = append(Decode(w, counts, ones, n), m-1)
		}
		out := Encode(w, counts, text)
		if !slices.Equal(Decode(w, counts, out, len(text)), text) {
			t.Fatalf("text %d comes back with an error", k)
		}
		if float64(len(out)) > bound(w, counts, text) {
			t.Errorf("text %d: %d digits, bound %v", k, len(out), bound(w, counts, text))
		}
		carry = max(carry, longest(w, counts, text))
	}
	if carry < 200 {
		t.Errorf("the longest run of ones before a carry is only %d", carry)
	}
	t.Logf("longest run of ones that a carry met: %d", carry)
}

// With a register that never rounds, the coder gives the word of Dyadic.
func TestAgainstExact(t *testing.T) {
	for k := range 81 {
		text := []int{k % 3, k / 3 % 3, k / 9 % 3, k / 27}
		left, width := Interval(rats(16, 9, 5, 2), text)
		if a, b := digits(Encode(32, []uint64{9, 5, 2}, text)), Dyadic(left, width); a != b {
			t.Errorf("%v: %s and %s", text, a, b)
		}
	}
}

func TestRegister(t *testing.T) {
	e := &Encoder{w: 5, width: 23, out: []byte{0}}
	e.Add(5, 2, 8)
	if e.width != 24 || len(e.out) != 3 || 23*5/8 != 14 || 23*7/8 != 20 {
		t.Errorf("register %d after %d doublings", e.width, len(e.out)-1)
	}
	near(t, "loss, w = 32", -1e6*math.Log2(1-math.Pow(2, -15)), 44.03, 5e-3)
	near(t, "loss, w = 16", -math.Log2(1-math.Pow(2, -7)), 0.011315, 5e-7)
}

func TestCompress(t *testing.T) {
	text := []byte(strings.Repeat("the cat sat on the mat and the rat ran to the cat. ", 60))
	last := len(text) * 8
	for k := range 3 {
		out := Compress(text, k, 32)
		if string(Expand(out, len(text), k, 32)) != string(text) {
			t.Errorf("order %d: the text comes back with an error", k)
		}
		if len(out) >= last {
			t.Errorf("order %d: %d bits, not fewer than %d", k, len(out), last)
		}
		last = len(out)
	}
	h, n := ContextEntropy([]byte("abababab"), 1)
	near(t, "entropy with one letter of context", h, 0, 0)
	if n != 2 {
		t.Errorf("%d contexts", n)
	}
}
