package classify

import "math"

// Softmax is a fitted multinomial logistic model: row k of B holds the intercept and the weights of class k.
// LogLik holds the penalized log-likelihood l - (lambda/2) sum_k |beta_k|^2 at each iterate, and Grad the length
// of its gradient.
type Softmax struct {
	B      [][]float64
	LogLik []float64
	Grad   []float64
}

// probs returns the softmax of the K scores beta_k^T (1, x).
func (m *Softmax) probs(x []float64) []float64 {
	s := make([]float64, len(m.B))
	for k, b := range m.B {
		s[k] = b[0] + dot(b[1:], x)
	}
	return softmax(s)
}

// Predict returns the class of largest probability for each row of X.
func (m *Softmax) Predict(X [][]float64) []int {
	out := make([]int, len(X))
	for i, x := range X {
		out[i] = argmax(m.probs(x))
	}
	return out
}

// value returns the penalized log-likelihood and its gradient, by blocks of the classes.
func (m *Softmax) value(D [][]float64, y []int, lambda float64) (float64, [][]float64) {
	K, q := len(m.B), len(m.B[0])
	g := make([][]float64, K)
	for k := range g {
		g[k] = make([]float64, q)
	}
	l := 0.0
	for i, x := range D {
		s := make([]float64, K)
		for k, b := range m.B {
			s[k] = dot(b, x)
		}
		big := s[argmax(s)]
		t := 0.0
		for _, v := range s {
			t += math.Exp(v - big)
		}
		l += s[y[i]] - big - math.Log(t)
		p := softmax(s)
		for k := range g {
			r := -p[k]
			if k == y[i] {
				r++
			}
			for a, v := range x {
				g[k][a] += r * v
			}
		}
	}
	for k, b := range m.B {
		for a, v := range b {
			l -= lambda * v * v / 2
			g[k][a] -= lambda * v
		}
	}
	return l, g
}

// FitSoftmax fits the multinomial logistic model with K classes by alg:clf-softmax-newton: Newton's method on the
// log-likelihood minus (lambda/2) times the sum of the squares of all the coefficients, from B = 0, until the
// gradient is shorter than tol or after max steps. The Hessian of the log-likelihood has the block
// -sum_i p_ik (delta_kl - p_il) x_i x_i^T for the classes k and l.
func FitSoftmax(X [][]float64, y []int, K int, lambda, tol float64, max int) (*Softmax, error) {
	D := design(X)
	q := len(D[0])
	m := &Softmax{B: make([][]float64, K)}
	for k := range m.B {
		m.B[k] = make([]float64, q)
	}
	N := K * q
	for step := 0; ; step++ {
		l, g := m.value(D, y, lambda)
		flat := make([]float64, 0, N)
		for _, r := range g {
			flat = append(flat, r...)
		}
		m.LogLik, m.Grad = append(m.LogLik, l), append(m.Grad, norm(flat))
		if norm(flat) < tol || step == max {
			return m, nil
		}
		H := make([][]float64, N)
		for a := range H {
			H[a] = make([]float64, N)
			H[a][a] = lambda
		}
		for _, x := range D {
			p := m.probs(x[1:])
			for k := 0; k < K; k++ {
				for c := k; c < K; c++ {
					w := -p[k] * p[c]
					if k == c {
						w += p[k]
					}
					if w == 0 {
						continue
					}
					for a := 0; a < q; a++ {
						wa := w * x[a]
						if wa == 0 {
							continue
						}
						row := H[k*q+a][c*q:]
						for b := 0; b < q; b++ {
							row[b] += wa * x[b]
						}
					}
				}
			}
		}
		for k := 0; k < K; k++ { // copy the blocks above the diagonal of blocks to those below
			for c := k + 1; c < K; c++ {
				for a := 0; a < q; a++ {
					for b := 0; b < q; b++ {
						H[c*q+b][k*q+a] = H[k*q+a][c*q+b]
					}
				}
			}
		}
		d, err := solve(H, flat)
		if err != nil {
			return m, err
		}
		for k := range m.B {
			for a := range m.B[k] {
				m.B[k][a] += d[k*q+a]
			}
		}
	}
}
