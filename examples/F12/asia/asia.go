// Package asia holds the computations of F12, Chapter 5: the fangcheng rule of the Nine Chapters on the
// columns of a counting board, with exact fractions; Liu Hui's areas of the inscribed polygons by doubling;
// the best rational approximations of pi, with bounds of pi that are certified by fractions; the kuttaka of
// Aryabhata as Paramesvara runs it; the composition of Brahmagupta and the cyclic method of Bhaskara II for
// x^2 - N y^2 = 1, in exact integers; and the series for pi/4 with the end corrections that Whish reports.
package asia

import (
	"errors"
	"math"
	"math/big"
)

// region fangcheng

// Board holds the columns of a counting board. Column j holds the coefficients of equation j, top to bottom,
// and its last entry is the number on the right side. The Nine Chapters set the first equation on the right;
// here column 0 is the first equation.
type Board [][]*big.Rat

// NewBoard makes a board from integer columns.
func NewBoard(cols [][]int64) Board {
	b := make(Board, len(cols))
	for j, c := range cols {
		b[j] = make([]*big.Rat, len(c))
		for i, v := range c {
			b[j][i] = new(big.Rat).SetInt64(v)
		}
	}
	return b
}

func (b Board) clone() Board {
	c := make(Board, len(b))
	for j := range b {
		c[j] = make([]*big.Rat, len(b[j]))
		for i := range b[j] {
			c[j][i] = new(big.Rat).Set(b[j][i])
		}
	}
	return c
}

// ErrSingular is returned when a pivot is zero for every remaining column.
var ErrSingular = errors.New("asia: the system is not regular")

// Clear does one move of the rule: every column k > j with a number in row j is multiplied by the entry of
// column j in row j, and column j, times the entry of column k in row j, is taken away. The entry of column k in row j becomes 0.
// It works in place and returns the board.
func (b Board) Clear(j int) Board {
	p := b[j][j]
	for k := j + 1; k < len(b); k++ {
		f := new(big.Rat).Set(b[k][j])
		if f.Sign() == 0 {
			continue // a column with nothing in row j stays as it is
		}
		for i := range b[k] {
			t := new(big.Rat).Mul(p, b[k][i])
			t.Sub(t, new(big.Rat).Mul(f, b[j][i]))
			b[k][i] = t
		}
	}
	return b
}

// Fangcheng solves the system of the board: it clears the columns one by one, by cross multiplication, and
// then finds the unknowns from the last column back to the first. It also returns each board after a move.
func Fangcheng(cols [][]int64) ([]*big.Rat, []Board, error) {
	b := NewBoard(cols)
	n := len(b)
	var steps []Board
	for j := 0; j < n; j++ {
		if b[j][j].Sign() == 0 {
			s := -1
			for k := j + 1; k < n; k++ {
				if b[k][j].Sign() != 0 {
					s = k
					break
				}
			}
			if s < 0 {
				return nil, steps, ErrSingular
			}
			b[j], b[s] = b[s], b[j]
		}
		if j < n-1 {
			b.Clear(j)
			steps = append(steps, b.clone())
		}
	}
	x := make([]*big.Rat, n)
	for j := n - 1; j >= 0; j-- {
		s := new(big.Rat).Set(b[j][n])
		for i := j + 1; i < n; i++ {
			s.Sub(s, new(big.Rat).Mul(b[j][i], x[i]))
		}
		x[j] = s.Quo(s, b[j][j])
	}
	return x, steps, nil
}

// endregion

// region liu hui

// LiuHuiAreas starts from the hexagon in a circle of radius r, with side r, and finds the side of the 2n-gon
// from the side of the n-gon by the right triangle (gougu): with half side h and apothem a = sqrt(r^2 - h^2),
// the new side is sqrt(h^2 + (r - a)^2). The area of the 2n-gon is n times s_n times r over 2, so the area
// needs no second root. It returns the areas S_6, S_12, ..., S_(6*2^steps).
func LiuHuiAreas(r float64, steps int) (n []int, area []float64) {
	s := r
	m := 6
	n = append(n, 6)
	area = append(area, 6*s*math.Sqrt(r*r-s*s/4)/2)
	// region doubling
	for i := 0; i < steps; i++ {
		area = append(area, float64(m)*s*r/2)
		h := s / 2
		a := math.Sqrt(r*r - h*h)
		s = math.Sqrt(h*h + (r-a)*(r-a))
		m *= 2
		n = append(n, m)
	}
	// endregion
	return n, area
}

// PolygonArea is the exact area (n/2) r^2 sin(2 pi/n) of the regular n-gon in a circle of radius r.
func PolygonArea(n int, r float64) float64 {
	return float64(n) / 2 * r * r * math.Sin(2*math.Pi/float64(n))
}

// endregion

// region pi

// PiLow and PiHigh are fractions with PiLow < pi < PiHigh, from the first 30 decimals of pi
// 3.141592653589793238462643383279 5..., so their difference is 10^-30.
var (
	PiLow  = mustRat("3141592653589793238462643383279/1000000000000000000000000000000")
	PiHigh = mustRat("3141592653589793238462643383280/1000000000000000000000000000000")
)

func mustRat(s string) *big.Rat {
	r, ok := new(big.Rat).SetString(s)
	if !ok {
		panic(s)
	}
	return r
}

// ContinuedFraction returns the first k partial quotients of a number in the interval [lo, hi]. It stops
// early, with ok false, when the two ends no longer give the same quotient, so each quotient returned is
// certified for every number of the interval.
func ContinuedFraction(lo, hi *big.Rat, k int) (a []int64, ok bool) {
	x, y := new(big.Rat).Set(lo), new(big.Rat).Set(hi)
	for len(a) < k {
		fx, fy := floor(x), floor(y)
		if fx.Cmp(fy) != 0 {
			return a, false
		}
		a = append(a, fx.Int64())
		x.Sub(x, new(big.Rat).SetInt(fx))
		y.Sub(y, new(big.Rat).SetInt(fy))
		if x.Sign() == 0 || y.Sign() == 0 {
			return a, false
		}
		x, y = new(big.Rat).Inv(y), new(big.Rat).Inv(x)
	}
	return a, true
}

func floor(x *big.Rat) *big.Int {
	q := new(big.Int)
	m := new(big.Int)
	q.DivMod(x.Num(), x.Denom(), m)
	return q
}

// Convergents returns the convergents p/q of the continued fraction a.
func Convergents(a []int64) []*big.Rat {
	p0, q0 := big.NewInt(1), big.NewInt(0)
	p1, q1 := big.NewInt(a[0]), big.NewInt(1)
	out := []*big.Rat{new(big.Rat).SetFrac(p1, q1)}
	for _, ai := range a[1:] {
		A := big.NewInt(ai)
		p := new(big.Int).Add(new(big.Int).Mul(A, p1), p0)
		q := new(big.Int).Add(new(big.Int).Mul(A, q1), q0)
		p0, q0, p1, q1 = p1, q1, p, q
		out = append(out, new(big.Rat).SetFrac(p, q))
	}
	return out
}

// BestUpTo searches every denominator q from 1 to max and returns the fraction p/q closest to pi, with p
// the nearest integer to q pi. A tie, or a pair that the bounds of pi cannot separate, gives ok false. The
// comparisons use the interval [PiLow, PiHigh], so a result with ok true holds for pi itself.
func BestUpTo(max int64) (best *big.Rat, ok bool) {
	var bestLo, bestHi *big.Rat // the interval of |pi - best|
	for q := int64(1); q <= max; q++ {
		Q := new(big.Rat).SetInt64(q)
		mid := new(big.Rat).Mul(Q, new(big.Rat).Add(PiLow, PiHigh))
		mid.Quo(mid, big.NewRat(2, 1))
		p := floor(new(big.Rat).Add(mid, big.NewRat(1, 2)))
		f := new(big.Rat).SetFrac(p, big.NewInt(q))
		lo, hi := distance(f)
		if best == nil || hi.Cmp(bestLo) < 0 {
			best, bestLo, bestHi = f, lo, hi
			continue
		}
		if lo.Cmp(bestHi) <= 0 && f.Cmp(best) != 0 {
			return best, false
		}
	}
	return best, true
}

// distance returns bounds lo <= |pi - f| <= hi from the interval [PiLow, PiHigh]. It needs f outside the
// interval, which holds for every fraction with a denominator below 10^15.
func distance(f *big.Rat) (lo, hi *big.Rat) {
	a := new(big.Rat).Sub(f, PiLow)
	b := new(big.Rat).Sub(f, PiHigh)
	a.Abs(a)
	b.Abs(b)
	if a.Cmp(b) < 0 {
		return a, b
	}
	return b, a
}

// Distance returns |pi - f| as a float64, from the midpoint of the bounds.
func Distance(f *big.Rat) float64 {
	lo, hi := distance(f)
	m := new(big.Rat).Add(lo, hi)
	v, _ := m.Float64()
	return v / 2
}

// endregion

// region kuttaka

// KuttakaTrace is one run of the kuttaka on a x - b y = c, as Paramesvara writes it.
type KuttakaTrace struct {
	Quotients []int64 // q_1, ..., q_k of the mutual division of b by a
	Mati      int64   // the assumed number u_k at the foot of the chain
	Chain     []int64 // u_0, u_1, ..., u_(k+1), with u_i = q_(i+1) u_(i+1) + u_(i+2)
	X, Y      int64   // the least solution with 0 <= X < b/g
}

// Kuttaka solves a x - b y = c for a, b > 0. It divides b by a, the divisor by the remainder, and so on,
// until the remainder is r_k = gcd(a, b). At the foot it takes the least mati u_k >= 1 with
// u_(k+1) = (r_k u_k - (-1)^k c) / r_(k-1) an integer, and runs the chain upwards. With mati > 0 it takes
// that number instead, as Paramesvara does. The second value is false when gcd(a, b) does not divide c, or
// when the given mati does not fit.
func Kuttaka(a, b, c, mati int64) (KuttakaTrace, bool) {
	g := gcd(a, b)
	if c%g != 0 {
		return KuttakaTrace{}, false
	}
	// r[0] = r_(-1) = b, r[1] = r_0 = a, and r_(i-1) = q_(i+1) r_i + r_(i+1)
	r := []int64{b, a}
	var qs []int64
	for r[len(r)-1] != g {
		prev, last := r[len(r)-2], r[len(r)-1]
		qs = append(qs, prev/last)
		r = append(r, prev%last)
	}
	k := len(qs)
	rk, rk1 := r[k+1], r[k]
	sc := c
	if k%2 == 1 {
		sc = -c
	}
	u := make([]int64, k+2)
	if mati <= 0 {
		for mati = 1; (rk*mati-sc)%rk1 != 0; mati++ {
		}
	} else if (rk*mati-sc)%rk1 != 0 {
		return KuttakaTrace{}, false
	}
	u[k], u[k+1] = mati, (rk*mati-sc)/rk1
	for i := k - 1; i >= 0; i-- {
		u[i] = qs[i]*u[i+1] + u[i+2]
	}
	B, A := b/g, a/g
	X := ((u[0] % B) + B) % B
	t := (u[0] - X) / B
	return KuttakaTrace{qs, mati, u, X, u[1] - A*t}, true
}

// ChainUp runs the chain of the kuttaka upwards from the two numbers at its foot: u_i = q_(i+1) u_(i+1) +
// u_(i+2). It returns u_0, ..., u_(k+1).
func ChainUp(qs []int64, mati, below int64) []int64 {
	k := len(qs)
	u := make([]int64, k+2)
	u[k], u[k+1] = mati, below
	for i := k - 1; i >= 0; i-- {
		u[i] = qs[i]*u[i+1] + u[i+2]
	}
	return u
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

// TwoRemainders returns the least N >= 0 with N = r1 mod a1 and N = r2 mod a2, and the modulus lcm(a1, a2).
// It writes N = a1 x + r1 = a2 y + r2 and solves a1 x - a2 y = r2 - r1 by the kuttaka.
func TwoRemainders(a1, r1, a2, r2 int64) (n, mod int64, ok bool) {
	tr, ok := Kuttaka(a1, a2, r2-r1, 0)
	if !ok {
		return 0, 0, false
	}
	mod = a1 / gcd(a1, a2) * a2
	n = a1*tr.X + r1
	return ((n % mod) + mod) % mod, mod, true
}

// endregion

// region pell

// Triple is a solution of x^2 - N y^2 = k, with rational x and y.
type Triple struct{ X, Y, K *big.Rat }

// T makes a triple from integers.
func T(x, y, k int64) Triple {
	return Triple{big.NewRat(x, 1), big.NewRat(y, 1), big.NewRat(k, 1)}
}

// Check returns x^2 - N y^2 - k, which is 0 for a true triple.
func (t Triple) Check(N int64) *big.Rat {
	v := new(big.Rat).Mul(t.X, t.X)
	w := new(big.Rat).Mul(t.Y, t.Y)
	w.Mul(w, big.NewRat(N, 1))
	v.Sub(v, w)
	return v.Sub(v, t.K)
}

// Compose is the bhavana: from x1^2 - N y1^2 = k1 and x2^2 - N y2^2 = k2 it gives the "last" root x1 x2 +
// N y1 y2, the "first" root x1 y2 + x2 y1 and the additive k1 k2.
func Compose(N int64, a, b Triple) Triple {
	n := big.NewRat(N, 1)
	x := new(big.Rat).Mul(a.X, b.X)
	x.Add(x, new(big.Rat).Mul(n, new(big.Rat).Mul(a.Y, b.Y)))
	y := new(big.Rat).Mul(a.X, b.Y)
	y.Add(y, new(big.Rat).Mul(b.X, a.Y))
	return Triple{x, y, new(big.Rat).Mul(a.K, b.K)}
}

// Scale divides the roots by d and the additive by d^2.
func (t Triple) Scale(d int64) Triple {
	D := big.NewRat(d, 1)
	return Triple{new(big.Rat).Quo(t.X, D), new(big.Rat).Quo(t.Y, D), new(big.Rat).Quo(t.K, new(big.Rat).Mul(D, D))}
}

// IsInt says whether both roots and the additive are integers.
func (t Triple) IsInt() bool { return t.X.IsInt() && t.Y.IsInt() && t.K.IsInt() }

// CyclicStep is one step of the chakravala for integers with k | x + y m: x' = (x m + N y)/|k|,
// y' = (x + y m)/|k|, k' = (m^2 - N)/k. It chooses m > 0 with k | x + y m and |m^2 - N| least.
func CyclicStep(N int64, x, y, k *big.Int) (m int64, x2, y2, k2 *big.Int, ok bool) {
	K := new(big.Int).Abs(k)
	best := int64(-1)
	var bestDev *big.Int
	lim := 2*int64(math.Sqrt(float64(N))) + K.Int64() + 2
	for mm := int64(1); mm <= lim; mm++ {
		s := new(big.Int).Add(x, new(big.Int).Mul(y, big.NewInt(mm)))
		if new(big.Int).Mod(s, K).Sign() != 0 {
			continue
		}
		dev := new(big.Int).Abs(big.NewInt(mm*mm - N))
		if best < 0 || dev.Cmp(bestDev) < 0 {
			best, bestDev = mm, dev
		}
	}
	if best < 0 {
		return 0, nil, nil, nil, false
	}
	M := big.NewInt(best)
	nx := new(big.Int).Add(new(big.Int).Mul(x, M), new(big.Int).Mul(big.NewInt(N), y))
	ny := new(big.Int).Add(x, new(big.Int).Mul(y, M))
	nk := big.NewInt(best*best - N)
	r1, r2, r3 := new(big.Int), new(big.Int), new(big.Int)
	nx.QuoRem(nx, K, r1)
	ny.QuoRem(ny, K, r2)
	nk.QuoRem(nk, k, r3)
	return best, nx, ny, nk, r1.Sign() == 0 && r2.Sign() == 0 && r3.Sign() == 0
}

// CyclicRow is one line of the cyclic method: the triple and the m chosen from it.
type CyclicRow struct {
	X, Y, K *big.Int
	M       int64
}

// Cyclic runs steps of the chakravala from x^2 - N y^2 = k until k is 1, -1, 2, -2, 4 or -4, where the
// lemmas of Brahmagupta finish. It returns the rows and the last triple.
func Cyclic(N, x, y, k int64) ([]CyclicRow, *big.Int, *big.Int, *big.Int) {
	X, Y, K := big.NewInt(x), big.NewInt(y), big.NewInt(k)
	var rows []CyclicRow
	for i := 0; i < 100; i++ {
		ak := new(big.Int).Abs(K).Int64()
		if ak == 1 || ak == 2 || ak == 4 {
			break
		}
		m, x2, y2, k2, ok := CyclicStep(N, X, Y, K)
		if !ok {
			break
		}
		rows = append(rows, CyclicRow{X, Y, K, m})
		X, Y, K = x2, y2, k2
	}
	return rows, X, Y, K
}

// Finish applies the lemmas of Brahmagupta to an integer triple with k in {1, -1, 2, -2, 4, -4} and returns
// a solution of x^2 - N y^2 = 1.
func Finish(N int64, t Triple) Triple {
	k, _ := t.K.Float64()
	switch k {
	case 1:
		return t
	case -1:
		return Compose(N, t, t)
	case 2, -2:
		return Compose(N, t, t).Scale(2)
	case 4, -4:
		if t.X.IsInt() && t.X.Num().Bit(0) == 1 {
			c := Cube(N, t) // x odd: k becomes 1 or -1
			if c.K.Sign() < 0 {
				return Compose(N, c, c)
			}
			return c
		}
		s := t.Scale(2) // x even: compose the half roots
		return Compose(N, s, s)
	}
	return t
}

// Cube is (x + y sqrt N)^3 / 8 for a triple with k = 4 or k = -4: the roots x (x^2 - 3k/4)/2 and
// y (x^2 - k/4)/2, with the additive (k/4)^3. For odd x they are integers.
func Cube(N int64, t Triple) Triple {
	x2 := new(big.Rat).Mul(t.X, t.X)
	k4 := new(big.Rat).Quo(t.K, big.NewRat(4, 1))
	a := new(big.Rat).Sub(x2, new(big.Rat).Mul(big.NewRat(3, 1), k4))
	b := new(big.Rat).Sub(x2, k4)
	X := new(big.Rat).Quo(new(big.Rat).Mul(t.X, a), big.NewRat(2, 1))
	Y := new(big.Rat).Quo(new(big.Rat).Mul(t.Y, b), big.NewRat(2, 1))
	K := new(big.Rat).Mul(k4, new(big.Rat).Mul(k4, k4))
	return Triple{X, Y, K}
}

// endregion

// region madhava

// PartialSum is S_n = 1 - 1/3 + 1/5 - ... + (-1)^(n-1)/(2n - 1).
func PartialSum(n int) float64 {
	s := 0.0
	for k := n; k >= 1; k-- { // from the small terms up
		t := 1 / float64(2*k-1)
		if k%2 == 0 {
			t = -t
		}
		s += t
	}
	return s
}

// Correction1 is n/(4n^2 + 1), Whish's (p/2)/(p^2 + 1) with p = 2n.
func Correction1(n int) float64 { m := float64(n); return m / (4*m*m + 1) }

// Correction2 is (n^2 + 1)/(4n^3 + 5n), Whish's ((p^2/4) + 1)/((p^2 + 4 + 1) p/2) with p = 2n.
func Correction2(n int) float64 { m := float64(n); return (m*m + 1) / (4*m*m*m + 5*m) }

// Madhava returns 4(S_n + (-1)^n c) - pi for the correction c(n), the error of the value of pi.
func Madhava(n int, c func(int) float64) float64 {
	s := PartialSum(n)
	sign := 1.0
	if n%2 == 1 {
		sign = -1
	}
	if c != nil {
		s += sign * c(n)
	}
	return 4*s - math.Pi
}

// Remainder is I_n = integral of x^(2n)/(1 + x^2) from 0 to 1, by the composite Simpson rule on m panels.
func Remainder(n, m int) float64 {
	f := func(x float64) float64 { return math.Pow(x, float64(2*n)) / (1 + x*x) }
	h := 1 / float64(m)
	s := f(0) + f(1)
	for i := 1; i < m; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(float64(i)*h)
	}
	return s * h / 3
}

// MadhavaValue is the circumference 2827433388233 of a circle of diameter 9 * 10^11, as Dani reports it.
var MadhavaValue = big.NewRat(2827433388233, 900000000000)

// endregion
