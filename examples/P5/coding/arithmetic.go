package coding

import "math/big"

// Interval returns the left end and the width of the interval of a word, for
// independent letters 0, 1, ... with the law p.
func Interval(p []*big.Rat, word []int) (left, width *big.Rat) {
	left, width = new(big.Rat), big.NewRat(1, 1)
	for _, x := range word {
		below := new(big.Rat)
		for _, q := range p[:x] {
			below.Add(below, q)
		}
		left.Add(left, below.Mul(below, width))
		width.Mul(width, p[x])
	}
	return left, width
}

// Dyadic returns the code word of the interval with the given left end and
// width: the first interval of length 2^(-l) that starts at left or later,
// where l is the least whole number at or above log(1/width), plus 1.
func Dyadic(left, width *big.Rat) string {
	l, half := 1, big.NewRat(1, 2)
	for d := big.NewRat(1, 1); d.Cmp(width) > 0; d.Mul(d, half) {
		l++
	}
	scale := new(big.Int).Lsh(big.NewInt(1), uint(l))
	x := new(big.Rat).Mul(left, new(big.Rat).SetInt(scale))
	z := new(big.Int).Add(x.Num(), x.Denom())
	z.Sub(z, big.NewInt(1)).Div(z, x.Denom()) // round up
	s := z.Text(2)
	for len(s) < l {
		s = "0" + s
	}
	return s
}

// region encode

// Encoder keeps the interval of the letters so far in registers of w bits.
type Encoder struct {
	w          uint
	low, width uint64 // the last w digits of the left end, and A
	out        []byte // the digits before them; out[0] is the 0 before the point
}

// NewEncoder starts with the whole unit interval, for 2 <= w <= 32.
func NewEncoder(w uint) *Encoder {
	return &Encoder{w: w, width: 1 << (w - 1)}
}

// Add codes a letter with the count c. The counts of the letters before it in
// the alphabet have the sum s, and all counts have the sum t <= 2^(w-2).
func (e *Encoder) Add(s, c, t uint64) {
	from, to := e.width*s/t, e.width*(s+c)/t
	e.raise(from)
	for e.width = to - from; e.width < 1<<(e.w-1); e.width *= 2 {
		e.shift()
	}
}

// raise adds x to the left end and moves the carry through the ones.
func (e *Encoder) raise(x uint64) {
	e.low += x
	if e.low>>e.w == 0 {
		return
	}
	e.low -= 1 << e.w
	i := len(e.out) - 1
	for ; e.out[i] == 1; i-- {
		e.out[i] = 0
	}
	e.out[i] = 1
}

// shift moves the first digit of the register to the output.
func (e *Encoder) shift() {
	e.out = append(e.out, byte(e.low>>(e.w-1)))
	e.low = e.low << 1 & (1<<e.w - 1)
}

// Finish rounds the left end up and returns the digits of the code word.
func (e *Encoder) Finish() []byte {
	e.raise(1<<(e.w-2) - 1)
	e.shift()
	e.shift()
	return e.out[1:]
}

// endregion

// region decode

// Decoder reads the digits of a code word.
type Decoder struct {
	w            uint
	value, width uint64 // the distance to the left end, and A
	in           []byte // the digits that are not yet read
}

func NewDecoder(w uint, digits []byte) *Decoder {
	d := &Decoder{w: w, width: 1 << (w - 1), in: digits}
	for range w - 1 {
		d.read()
	}
	return d
}

func (d *Decoder) read() {
	d.value *= 2
	if len(d.in) > 0 { // after the end the digits are 0
		d.value += uint64(d.in[0])
		d.in = d.in[1:]
	}
}

// Next returns the next letter. The number sums[a] is the sum of the counts
// of the letters before a, and the last entry is the sum of all counts.
func (d *Decoder) Next(sums []uint64) int {
	a, t := 0, sums[len(sums)-1]
	for d.width*sums[a+1]/t <= d.value {
		a++
	}
	from, to := d.width*sums[a]/t, d.width*sums[a+1]/t
	d.value -= from
	for d.width = to - from; d.width < 1<<(d.w-1); d.width *= 2 {
		d.read()
	}
	return a
}

// endregion

// Sums returns the sums that Encoder and Decoder need, for the counts c.
func Sums(c []uint64) []uint64 {
	s := []uint64{0}
	for i, x := range c {
		s = append(s, s[i]+x)
	}
	return s
}

// Encode returns the code word of a text with fixed counts.
func Encode(w uint, counts []uint64, text []int) []byte {
	e, s := NewEncoder(w), Sums(counts)
	for _, a := range text {
		e.Add(s[a], counts[a], s[len(counts)])
	}
	return e.Finish()
}

// Decode returns the first n letters of the text of a code word.
func Decode(w uint, counts []uint64, digits []byte, n int) []int {
	d, s := NewDecoder(w, digits), Sums(counts)
	text := make([]int, n)
	for i := range text {
		text[i] = d.Next(s)
	}
	return text
}
