---
title: Integers of 32 bits
---

A processor works with numbers of 32 or 64 bits. We cannot keep the exact width of the interval, but we can round it down to $w$ bits after each letter. The rounded intervals of the letters must have no common points, so that the text can be read back. The left end must be exact, and we shall see that this needs nearly no memory.

## The two registers

The interval of the text so far is $[S, S + A \, 2^{-s})$. The width register $A$ is a whole number with
$$ 2^{w-1} \le A < 2^w , $$ {#eq:srcd-register}
and $S$ is a multiple of $2^{-s}$. We start with $S = 0$, $s = w - 1$ and $A = 2^{w-1}$. This is the whole unit interval.

The model gives counts in place of chances. Before each letter it gives each letter $a$ of the alphabet a whole number $c_a \ge 1$, with the sum $T \le 2^{w-2}$. The counts can depend on the letters before. Let $C_a$ be the sum of the counts of the letters before $a$. The next letter $a$ then gets a piece with
$$ \text{left end } \; S + \Big\lfloor \frac{A \, C_a}T \Big\rfloor 2^{-s} , \qquad \text{width } \; A_a \, 2^{-s} , \qquad A_a = \Big\lfloor \frac{A (C_a + c_a)}T \Big\rfloor - \Big\lfloor \frac{A \, C_a}T \Big\rfloor . $$ {#eq:srcd-integer-piece}
The end of each piece is the start of the next one. The first piece starts at $S$, and the last one ends at $\lfloor AT/T \rfloor = A$. So the pieces have no gaps and no common points.

After the letter, $A_a$ is the new value of $A$. While $A < 2^{w-1}$, replace $A$ by $2A$ and $s$ by $s + 1$. This doubling changes only the way in which we write the interval. At the end of the step @eq:srcd-register holds again.

::: example ex:srcd-register (Five bits)
Let $w = 5$, so $16 \le A < 32$. Let the counts of $a, b, c$ be 5, 2, 1, with $T = 8 = 2^{w-2}$, and let $A = 23$. The exact widths would be 14.375, 5.75 and 2.875. The ends of the pieces are $\lfloor \frac{23 \cdot 5}8 \rfloor = 14$, $\lfloor \frac{23 \cdot 7}8 \rfloor = 20$ and 23. So the widths are 14, 6 and 3. If the letter is $b$, then $A$ becomes 6. Two doublings give 12 and 24. @fig:srcd-register shows this step.
:::

::: figure fig:srcd-register {fig=p5-srcd-register width=1.0}
The register for $w = 5$. First row: $A = 23$ and the pieces of $a$, $b$ and $c$. Second row: the letter $b$ leaves $A = 6$. Third and fourth rows: two doublings give 12 and 24, and each of them moves one digit of the left end out. The allowed values are 16 to 31, right of the dashed line.
:::

## What the rounding costs

::: theorem thm:srcd-finite-precision (Integer arithmetic code) {lean="none: not in Mathlib"}
Let $w \ge 2$, and let the counts satisfy $c_a \ge 1$ and $T \le T_0 \le 2^{w-2}$ before each letter. Let $p(x^n)$ be the product of the quotients $c_{x_i}/T$ of the letters, that is, the law of the counts. For each text $x^n$ the registers give a word of
$$ \ell(x^n) \le \log \frac1{p(x^n)} + 2 + n \log \frac1{1 - T_0 \, 2^{1-w}} $$
bits. For fixed $n$ these words form a prefix-free code. The number of bits is the number of the doublings plus 1.
:::

::: proof
*One letter.* Since $\lfloor u \rfloor - \lfloor v \rfloor > u - v - 1$, we have $A_a > \frac{A c_a}T - 1$. Now $A c_a \ge 2^{w-1}$, so
$$ A_a > \frac{A c_a}T \Big( 1 - \frac T{A c_a} \Big) \ge \frac{A c_a}T \big( 1 - T \, 2^{1-w} \big) . $$ {#eq:srcd-one-letter}
Also $\frac{A c_a}T \ge \frac{2^{w-1}}{2^{w-2}} = 2$, so $A_a > 1$. Each piece has a positive width, and the doublings end.

*The whole text.* Let $\delta$ be the width of the interval of $x^n$. The width is 1 at the start, and each letter multiplies it by $A_a/A$. By @eq:srcd-one-letter,
$$ \delta \ge \prod_{i=1}^{n} \frac{c_{x_i}}T \big( 1 - T \, 2^{1-w} \big) \ge p(x^n) \big( 1 - T_0 \, 2^{1-w} \big)^n , $$
where $T$ is the sum before the letter $i$. The code word is the word of @lem:srcd-dyadic for the interval, so it has fewer than $\log \frac1\delta + 2$ bits. This is the claim. The intervals of different texts of length $n$ have no common points, so the code is prefix-free as in @thm:srcd-arithmetic.

*The doublings.* After $d$ doublings $s = w - 1 + d$ and $\delta = A \, 2^{-(w-1)-d}$. By @eq:srcd-register, $2^{-d} \le \delta < 2 \cdot 2^{-d}$. So $\lceil \log \frac1\delta \rceil = d$, and the word has $d + 1$ bits.
:::

::: example ex:srcd-loss (Two registers)
For $w = 32$ and $T_0 = 2^{16}$ the loss for each letter is at most $\log \frac1{1 - 2^{-15}} = 0.0000440$ bits. For a million letters this is at most 44.03 bits, less than 6 bytes. For $w = 16$ and $T_0 = 2^8$ it is $\log \frac1{1 - 2^{-7}} = 0.0113$ bits for each letter, so 11,315 bits for a million letters.
:::

Two costs add up, and only one is in the theorem. The law $p$ is the law of the counts. If the letters are independent with the law $q$ and the counts are fixed, then the mean of $\log(1/p(X^n))$ is $n H(q) + n D(q \,\Vert\, p)$. So counts that fit the source badly cost $D(q \,\Vert\, p)$ bits for each letter, for each size of the registers.

## The carry

The number $S$ has as many digits as the output. But only its last digits can change much. Look at $S$ in units of $2^{-s}$. A letter adds the number $\lfloor A C_a/T \rfloor < 2^w$. So the last $w$ digits of $S$ go into a second register, and all digits before them are written to the output. A sum of two numbers below $2^w$ is less than $2^{w+1}$. So at most a carry of 1 goes from the register to the digits before it.

A carry changes the digits before it from the end: each 1 becomes 0, until a 0 becomes 1. For example, the output 0110111 becomes 0111000. So a carry can go through a long run of ones. It always ends: at each time $S + A \, 2^{-s} \le 1$, since each new interval lies in the old one. After the carry $S$ is still less than 1. So the digit 0 before the point never changes, and there is a digit 0 where the carry can stop.

```go file=examples/P5/coding/arithmetic.go region=encode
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
```

The method `raise` adds and carries, and `shift` makes room when $s$ grows. The register starts with the 0 before the point. For the last step we need the word of @lem:srcd-dyadic. There $\ell = d + 1 = s - (w - 2)$, so we must round $S$ up to a multiple of $2^{w-2}$ units. The method `Finish` adds $2^{w-2} - 1$ and keeps two more digits. The rounded number is less than 1 by the lemma, so this carry ends too.

For each letter there are two multiplications and two divisions of numbers below $2^{2w}$, and some additions. If $T$ is a power of 2, a shift replaces the division. The number of doublings in the whole text is one less than the number of bits. The carries are cheap too. Each step of a carry turns a 1 of the output into 0, except the last step. Each digit 1 comes from one call of `shift` or from the end of one carry. So the steps of all carries are at most the number of written digits plus twice the number of carries. So the number of operations on registers grows at most like the sum of $n$ and the number of bits.

The digits before a carry can still change, so the output waits in the memory. A real program keeps only the last 0 and the number of ones after it. This number is all that a carry needs.

## The reader

The reader keeps the same $A$ and $s$. Let $t$ be the number whose digits are the code word and then zeros. In place of $S$ the reader keeps $V = \lfloor (t - S) \, 2^s \rfloor$, the distance from the left end in units of $2^{-s}$. At the start $V$ is made of the first $w - 1$ digits.

By @lem:srcd-dyadic $t$ lies in the interval of the text, so also in the interval of each start of the text. So $0 \le V < A$ at each time. The ends of the pieces are whole numbers of units. So $t$ lies in the piece of the letter $a$ exactly if
$$ \Big\lfloor \frac{A \, C_a}T \Big\rfloor \le V < \Big\lfloor \frac{A (C_a + c_a)}T \Big\rfloor . $$ {#eq:srcd-find}
The reader finds this $a$, writes it, and subtracts the left side from $V$. A doubling replaces $V$ by $2V$ plus the next digit of $t$: since $S \, 2^s$ is a whole number, $t \, 2^s$ and $(t - S) \, 2^s$ have the same digits after the point. So the registers of the reader follow those of the writer, and the text comes back without an error. If the counts depend on the letters before, the reader knows these letters already and computes the same counts.

```go file=examples/P5/coding/arithmetic.go region=decode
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
```

The tests of the package code 10,000 random texts with registers of 8, 16 and 32 bits and read them back. In one fifth of them the text follows the number $0.0111\ldots1$, and the longest run of ones that a carry meets has 397 digits.

::: check chk:srcd-precision
1. In @ex:srcd-register let the letter be $c$. What are the new values of $A$ and of the number of doublings?
2. Where does the proof fail if a count is 0? Where is it used that $T \le 2^{w-2}$?
3. The output is 0101111 and the register sends a carry. What is the new output?
:::
