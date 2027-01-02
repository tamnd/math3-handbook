package cyclic

import "math/big"

// QAlg is a finite dimensional algebra over Q, given by structure constants: e_i e_j = sum_k M[i][j][k] e_k.
type QAlg struct {
	Dim int
	M   [][][]*big.Rat
}

// Vec is an element of a QAlg, as its coordinates.
type Vec []*big.Rat

// ToQAlg forgets that A is a crossed product and keeps its structure constants in the basis of Flat.
func (A *Crossed) ToQAlg() *QAlg {
	B := A.Basis()
	d := len(B)
	m := make([][][]*big.Rat, d)
	for i := range m {
		m[i] = make([][]*big.Rat, d)
		for j := range m[i] {
			m[i][j] = A.Flat(A.Mul(B[i], B[j]))
		}
	}
	return &QAlg{Dim: d, M: m}
}

func (Q *QAlg) Zero() Vec {
	v := make(Vec, Q.Dim)
	for i := range v {
		v[i] = new(big.Rat)
	}
	return v
}

func (Q *QAlg) Mul(x, y Vec) Vec {
	z := Q.Zero()
	t := new(big.Rat)
	for i := 0; i < Q.Dim; i++ {
		if x[i].Sign() == 0 {
			continue
		}
		for j := 0; j < Q.Dim; j++ {
			if y[j].Sign() == 0 {
				continue
			}
			c := new(big.Rat).Mul(x[i], y[j])
			for k := 0; k < Q.Dim; k++ {
				if Q.M[i][j][k].Sign() != 0 {
					z[k].Add(z[k], t.Mul(c, Q.M[i][j][k]))
				}
			}
		}
	}
	return z
}

func (Q *QAlg) Add(x, y Vec) Vec {
	z := Q.Zero()
	for i := range z {
		z[i].Add(x[i], y[i])
	}
	return z
}

func (Q *QAlg) Scale(x Vec, q *big.Rat) Vec {
	z := Q.Zero()
	for i := range z {
		z[i].Mul(x[i], q)
	}
	return z
}

func (Q *QAlg) Equal(x, y Vec) bool {
	for i := range x {
		if x[i].Cmp(y[i]) != 0 {
			return false
		}
	}
	return true
}

// Tensor is A tensor B over Q, with the basis e_i tensor f_j at index i * B.Dim + j.
func Tensor(A, B *QAlg) *QAlg {
	d := A.Dim * B.Dim
	m := make([][][]*big.Rat, d)
	for i1 := 0; i1 < A.Dim; i1++ {
		for j1 := 0; j1 < B.Dim; j1++ {
			r := i1*B.Dim + j1
			m[r] = make([][]*big.Rat, d)
			for i2 := 0; i2 < A.Dim; i2++ {
				for j2 := 0; j2 < B.Dim; j2++ {
					s := i2*B.Dim + j2
					v := make([]*big.Rat, d)
					for k := range v {
						v[k] = new(big.Rat)
					}
					for ka, ca := range A.M[i1][i2] {
						if ca.Sign() == 0 {
							continue
						}
						for kb, cb := range B.M[j1][j2] {
							if cb.Sign() != 0 {
								v[ka*B.Dim+kb].Mul(ca, cb)
							}
						}
					}
					m[r][s] = v
				}
			}
		}
	}
	return &QAlg{Dim: d, M: m}
}

// Pure is x tensor y.
func Pure(x, y Vec) Vec {
	v := make(Vec, len(x)*len(y))
	for i := range x {
		for j := range y {
			v[i*len(y)+j] = new(big.Rat).Mul(x[i], y[j])
		}
	}
	return v
}

// CornerDim is the dimension over Q of e R e, spanned by the e b e for the basis vectors b.
func (Q *QAlg) CornerDim(e Vec) int {
	rows := NewMat(Q.Dim, Q.Dim)
	for i := 0; i < Q.Dim; i++ {
		b := Q.Zero()
		b[i].SetInt64(1)
		w := Q.Mul(Q.Mul(e, b), e)
		for k := range w {
			rows[i][k].Set(w[k])
		}
	}
	return Rank(rows)
}

// V2 is the 2-adic value of a nonzero rational number.
func V2(q *big.Rat) int {
	v := 0
	two := big.NewInt(2)
	n := new(big.Int).Abs(q.Num())
	d := new(big.Int).Set(q.Denom())
	m := new(big.Int)
	for {
		n.QuoRem(n, two, m)
		if m.Sign() != 0 {
			break
		}
		v++
	}
	for {
		d.QuoRem(d, two, m)
		if m.Sign() != 0 {
			break
		}
		v--
	}
	return v
}
