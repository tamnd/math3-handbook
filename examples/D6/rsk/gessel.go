package rsk

import "math/big"

// Partitions returns the partitions of n, each with its parts in weakly
// decreasing order, the largest part first.
func Partitions(n int) []Partition {
	var out []Partition
	var rec func(rest, maxPart int, cur Partition)
	rec = func(rest, maxPart int, cur Partition) {
		if rest == 0 {
			out = append(out, append(Partition(nil), cur...))
			return
		}
		for p := min(rest, maxPart); p >= 1; p-- {
			rec(rest-p, p, append(cur, p))
		}
	}
	rec(n, n, nil)
	return out
}

// NumSYT returns f^λ, the number of standard tableaux of shape λ, by the hook
// length formula.
func NumSYT(lam Partition) *big.Int {
	n := lam.Size()
	num := new(big.Int).MulRange(1, int64(n)) // 1 for n = 0
	conj := lam.Conjugate()
	den := big.NewInt(1)
	for i, row := range lam {
		for j := range row {
			hook := row - j + conj[j] - i - 1
			den.Mul(den, big.NewInt(int64(hook)))
		}
	}
	return num.Quo(num, den)
}

// UByShapes returns u_k(n), the sum of (f^λ)^2 over the partitions λ of n
// with λ_1 ≤ k.
func UByShapes(k, n int) *big.Int {
	s := new(big.Int)
	for _, lam := range Partitions(n) {
		if n > 0 && lam[0] > k {
			continue
		}
		f := NumSYT(lam)
		s.Add(s, new(big.Int).Mul(f, f))
	}
	return s
}

// A Series is a power series in t, cut after the term t^(len-1).
type Series []*big.Rat

func newSeries(n int) Series {
	s := make(Series, n)
	for i := range s {
		s[i] = new(big.Rat)
	}
	return s
}

func (s Series) mul(u Series) Series {
	r := newSeries(len(s))
	tmp := new(big.Rat)
	for i := range s {
		if s[i].Sign() == 0 {
			continue
		}
		for j := 0; i+j < len(s); j++ {
			r[i+j].Add(r[i+j], tmp.Mul(s[i], u[j]))
		}
	}
	return r
}

// Bessel returns I_r(2t) = sum over m ≥ 0 of t^(2m+|r|) / (m! (m+|r|)!),
// cut after t^(terms-1).
func Bessel(r, terms int) Series {
	r = max(r, -r)
	s := newSeries(terms)
	for m := 0; 2*m+r < terms; m++ {
		d := new(big.Int).MulRange(1, int64(m))
		d.Mul(d, new(big.Int).MulRange(1, int64(m+r))) // MulRange(1, 0) = 1
		s[2*m+r].SetFrac(big.NewInt(1), d)
	}
	return s
}

// UByDeterminant returns u_k(0), ..., u_k(nmax) from Gessel's determinant:
// u_k(n) is (n!)^2 times the coefficient of t^(2n) in det(I_{i-j}(2t)), a
// k × k determinant. The determinant is expanded over the permutations of
// the k columns.
func UByDeterminant(k, nmax int) []*big.Int {
	terms := 2*nmax + 1
	// region gessel-det
	det := newSeries(terms)
	perm := make([]int, k)
	for i := range perm {
		perm[i] = i
	}
	var rec func(pos, sign int)
	rec = func(pos, sign int) {
		if pos == k {
			prod := newSeries(terms)
			prod[0].SetInt64(1)
			for i := range k {
				prod = prod.mul(Bessel(i-perm[i], terms))
			}
			for d := range prod {
				if sign > 0 {
					det[d].Add(det[d], prod[d])
				} else {
					det[d].Sub(det[d], prod[d])
				}
			}
			return
		}
		for j := pos; j < k; j++ {
			perm[pos], perm[j] = perm[j], perm[pos]
			s := sign
			if j != pos {
				s = -sign
			}
			rec(pos+1, s)
			perm[pos], perm[j] = perm[j], perm[pos]
		}
	}
	rec(0, 1)
	// endregion
	out := make([]*big.Int, nmax+1)
	for n := 0; n <= nmax; n++ {
		f := new(big.Int).MulRange(1, int64(n))
		c := new(big.Rat).Mul(det[2*n], new(big.Rat).SetInt(new(big.Int).Mul(f, f)))
		if !c.IsInt() {
			panic("rsk: u_k(n) is not an integer")
		}
		out[n] = new(big.Int).Set(c.Num())
	}
	return out
}

// MeanLongest returns the exact mean of the length of a longest increasing
// subsequence of a uniform random permutation of n letters: the sum of
// λ_1 (f^λ)^2 over the partitions λ of n, divided by n!.
func MeanLongest(n int) *big.Rat {
	s := new(big.Int)
	for _, lam := range Partitions(n) {
		f := NumSYT(lam)
		f.Mul(f, f)
		if n > 0 {
			f.Mul(f, big.NewInt(int64(lam[0])))
		} else {
			f.SetInt64(0)
		}
		s.Add(s, f)
	}
	fact := new(big.Int).MulRange(1, int64(n))
	return new(big.Rat).SetFrac(s, fact)
}
