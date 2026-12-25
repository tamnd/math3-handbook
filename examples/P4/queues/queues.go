// Package queues has the code of P4 Chapter 6: chains in continuous time on a countable set, given by rules for their
// rates, Erlang's formula, and Jackson's networks of queues.
package queues

import (
	"math"
	"math/rand/v2"
)

// region gillespie

// Rates lists the states that a chain can jump to from x, and the rate of each jump.
type Rates[S any] func(x S) (to []S, rate []float64)

// Run follows the minimal chain from x. It calls visit with each state, the time of entry and the time of the next
// jump. It stops at the horizon, in a state of rate 0, or when visit returns false.
func Run[S any](rates Rates[S], x S, horizon float64, rng *rand.Rand, visit func(x S, in, out float64) bool) {
	for t := 0.0; t < horizon; {
		to, rate := rates(x)
		q := 0.0
		for _, r := range rate {
			q += r
		}
		out := horizon
		if q > 0 {
			out = min(t+rng.ExpFloat64()/q, horizon)
		}
		if !visit(x, t, out) || out == horizon {
			return
		}
		u := rng.Float64() * q
		i := 0
		for ; i < len(rate)-1 && u >= rate[i]; i++ {
			u -= rate[i]
		}
		t, x = out, to[i]
	}
}

// endregion

// region erlang

// ErlangC is the probability of waiting with c agents and the offered load a < c.
func ErlangC(c int, a float64) float64 {
	b := 1.0
	for k := 1; k <= c; k++ {
		b = a * b / (float64(k) + a*b)
	}
	rho := a / float64(c)
	return b / (1 - rho*(1-b))
}

// Agents is the smallest number of agents for which a caller waits with a probability below p.
func Agents(a, p float64) int {
	c := int(a) + 1
	for ErlangC(c, a) >= p {
		c++
	}
	return c
}

// endregion

// region jackson

// Traffic solves the traffic equations l[j] = alpha[j] + sum over i of l[i] r[i][j] of an open network by iteration.
func Traffic(alpha []float64, r [][]float64) []float64 {
	l := append([]float64(nil), alpha...)
	for change := 1.0; change > 1e-14; {
		change = 0
		for j := range l {
			v := alpha[j]
			for i := range l {
				v += l[i] * r[i][j]
			}
			change = max(change, math.Abs(v-l[j])/(1+v))
			l[j] = v
		}
	}
	return l
}

// ProductForm is the stationary probability of the state x of the network with the rates l, mu and c servers.
func ProductForm(l, mu []float64, c, x []int) float64 {
	p := 1.0
	for i := range x {
		p *= MMC(c[i], l[i]/mu[i], x[i])
	}
	return p
}

// endregion

// MMC is the stationary probability of k customers at a station with c servers and the offered load a < c.
func MMC(c int, a float64, k int) float64 {
	sum, term := 0.0, 1.0
	for i := 0; i < c; i++ {
		sum += term
		term *= a / float64(i+1)
	}
	p := 1 / (sum + term/(1-a/float64(c)))
	for i := 1; i <= k; i++ {
		p *= a / float64(min(i, c))
	}
	return p
}

// QueueRates are the rates of the M/M/c queue.
func QueueRates(lambda, mu float64, c int) Rates[int] {
	return func(x int) ([]int, []float64) {
		if x == 0 {
			return []int{1}, []float64{lambda}
		}
		return []int{x + 1, x - 1}, []float64{lambda, mu * float64(min(x, c))}
	}
}

// BirthRates are the rates of a pure birth chain with the rate b(n) from n to n + 1.
func BirthRates(b func(n int) float64) Rates[int] {
	return func(n int) ([]int, []float64) { return []int{n + 1}, []float64{b(n)} }
}

// NetworkRates are the rates of a Jackson network with the external rates alpha, service rates mu, numbers of servers c
// and the routing matrix r.
func NetworkRates(alpha, mu []float64, c []int, r [][]float64) Rates[[3]int] {
	return func(x [3]int) (to [][3]int, rate []float64) {
		for i := range alpha {
			if alpha[i] > 0 {
				y := x
				y[i]++
				to, rate = append(to, y), append(rate, alpha[i])
			}
			if x[i] == 0 {
				continue
			}
			s := mu[i] * float64(min(x[i], c[i]))
			leave := 1.0
			for j, p := range r[i] {
				leave -= p
				if p > 0 {
					y := x
					y[i]--
					y[j]++
					to, rate = append(to, y), append(rate, s*p)
				}
			}
			if leave > 1e-12 {
				y := x
				y[i]--
				to, rate = append(to, y), append(rate, s*leave)
			}
		}
		return to, rate
	}
}

// CallCentre simulates calls at the rate lambda for the given time, answered in order by c agents with exponential
// service times of rate mu. It returns the wait of each caller.
func CallCentre(lambda, mu float64, c int, horizon float64, rng *rand.Rand) []float64 {
	free := make([]float64, c)
	var waits []float64
	for t := rng.ExpFloat64() / lambda; t < horizon; t += rng.ExpFloat64() / lambda {
		first := 0
		for i := range free {
			if free[i] < free[first] {
				first = i
			}
		}
		start := max(t, free[first])
		waits = append(waits, start-t)
		free[first] = start + rng.ExpFloat64()/mu
	}
	return waits
}

// Uniformized returns the law at time t of the M/M/c queue cut at top, from the state x, as a Poisson mixture of the
// powers of I + Q/theta with theta = lambda + c mu.
func Uniformized(lambda, mu float64, c, top, x int, t float64) []float64 {
	theta := lambda + float64(c)*mu
	v := make([]float64, top+1)
	v[x] = 1
	out := make([]float64, top+1)
	w := math.Exp(-theta * t)
	for n, total := 0, 0.0; total < 1-1e-13 && n < 100000; n++ {
		for k := range v {
			out[k] += w * v[k]
		}
		total += w
		w *= theta * t / float64(n+1)
		next := make([]float64, top+1)
		for k, p := range v {
			up, down := lambda/theta, mu*float64(min(k, c))/theta
			if k == top {
				up = 0
			} else {
				next[k+1] += p * up
			}
			if k > 0 {
				next[k-1] += p * down
			}
			next[k] += p * (1 - up - down)
		}
		v = next
	}
	return out
}
