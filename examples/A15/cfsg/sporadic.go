package cfsg

import (
	"math/big"
	"strconv"
	"strings"
)

// The 26 sporadic groups with the factorizations of their orders, as in the
// table of thm:cfsg-sporadic-table. The last column tells how the group sits
// in the Monster: M for a quotient of a subgroup, - for a pariah.
const sporadicTable = `
M_11   2^4.3^2.5.11                                M
M_12   2^6.3^3.5.11                                M
M_22   2^7.3^2.5.7.11                              M
M_23   2^7.3^2.5.7.11.23                           M
M_24   2^10.3^3.5.7.11.23                          M
J_1    2^3.3.5.7.11.19                             -
J_2    2^7.3^3.5^2.7                               M
J_3    2^7.3^5.5.17.19                             -
J_4    2^21.3^3.5.7.11^3.23.29.31.37.43            -
HS     2^9.3^2.5^3.7.11                            M
McL    2^7.3^6.5^3.7.11                            M
He     2^10.3^3.5^2.7^3.17                         M
Suz    2^13.3^7.5^2.7.11.13                        M
Co_3   2^10.3^7.5^3.7.11.23                        M
Co_2   2^18.3^6.5^3.7.11.23                        M
Co_1   2^21.3^9.5^4.7^2.11.13.23                   M
Fi_22  2^17.3^9.5^2.7.11.13                        M
Fi_23  2^18.3^13.5^2.7.11.13.17.23                 M
Fi_24' 2^21.3^16.5^2.7^3.11.13.17.23.29            M
Ly     2^8.3^7.5^6.7.11.31.37.67                   -
Ru     2^14.3^3.5^3.7.13.29                        -
O'N    2^9.3^4.5.7^3.11.19.31                      -
HN     2^14.3^6.5^6.7.11.19                        M
Th     2^15.3^10.5^3.7^2.13.19.31                  M
B      2^41.3^13.5^6.7^2.11.13.17.19.23.31.47      M
M      2^46.3^20.5^9.7^6.11^2.13^3.17.19.23.29.31.41.47.59.71 M
`

// Primes returns the prime factors p of a text such as 2^4.3^2.5.11, with
// their exponents.
func Primes(text string) (ps, es []int) {
	for _, s := range strings.Split(text, ".") {
		base, exponent, found := strings.Cut(s, "^")
		p, _ := strconv.Atoi(base)
		e := 1
		if found {
			e, _ = strconv.Atoi(exponent)
		}
		ps, es = append(ps, p), append(es, e)
	}
	return ps, es
}

func rows() (rows [][]string) {
	for _, line := range strings.Split(strings.TrimSpace(sporadicTable), "\n") {
		rows = append(rows, strings.Fields(line))
	}
	return rows
}

// Sporadic returns the 26 sporadic groups.
func Sporadic() (list []Simple) {
	for _, row := range rows() {
		n := big.NewInt(1)
		ps, es := Primes(row[1])
		for i, p := range ps {
			n.Mul(n, new(big.Int).Exp(big.NewInt(int64(p)), big.NewInt(int64(es[i])), nil))
		}
		list = append(list, Simple{row[0], n})
	}
	return list
}

// Pariahs returns the names of the six sporadic groups that are not quotients
// of subgroups of the Monster.
func Pariahs() (names []string) {
	for _, row := range rows() {
		if row[2] == "-" {
			names = append(names, row[0])
		}
	}
	return names
}
