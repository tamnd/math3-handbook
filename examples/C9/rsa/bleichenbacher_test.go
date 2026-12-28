package rsa

import (
	"fmt"
	"math/big"
	"math/rand"
	"testing"
)

// toy returns a key with a modulus of 256 bits, the block of the message
// "2024" and its ciphertext. The fixed seed gives the same numbers in each run.
func toy() (Key, *big.Int, *big.Int, *rand.Rand) {
	rng := rand.New(rand.NewSource(1998))
	e := b(65537)
	// prime returns a prime of 128 bits with the two top bits set and with
	// p - 1 prime to e.
	prime := func() *big.Int {
		lo := new(big.Int).Lsh(b(3), 126)
		for {
			p := new(big.Int).Rand(rng, new(big.Int).Lsh(one, 126))
			p.Add(p, lo).SetBit(p, 0, 1)
			if p.ProbablyPrime(30) && new(big.Int).Mod(new(big.Int).Sub(p, one), e).Sign() != 0 {
				return p
			}
		}
	}
	p, q := prime(), prime()
	phi := new(big.Int).Mul(new(big.Int).Sub(p, one), new(big.Int).Sub(q, one))
	k := Key{N: new(big.Int).Mul(p, q), E: e, D: new(big.Int).ModInverse(e, phi)}
	m := PadPKCS1([]byte("2024"), 32, rng)
	return k, m, k.Encrypt(m), rng
}

// ExampleBleichenbacher runs the attack on the toy key and prints the width of
// the set M_i, the data of the figure c9-rsac-bleichenbacher.
func ExampleBleichenbacher() {
	k, m, c, rng := toy()
	queries := 0
	oracle := func(y *big.Int) bool {
		queries++
		return k.Conforming(y)
	}
	fmt.Printf("N = %v\n", k.N)
	fmt.Println("  i      s_i  queries  intervals  width in bits")
	fmt.Printf("%3d %8s %8d %10d %14.1f\n", 0, "", 0, 1, 240.0)
	got := Bleichenbacher(k.N, k.E, c, oracle, rng, func(i int, s *big.Int, M []Interval) {
		width := Log2Size(M)
		if i <= 3 || i%10 == 0 || width == 0 {
			sv := s.String()
			if len(sv) > 8 {
				sv = "..." // the factors grow to the size of N
			}
			fmt.Printf("%3d %8s %8d %10d %14.1f\n", i, sv, queries, len(M), width)
		}
	})
	fmt.Println("found the block:", got.Cmp(m) == 0)
	fmt.Printf("message: %s\n", got.FillBytes(make([]byte, 32))[28:])
	// Output:
	// N = 93932340652132429149730530174982319478687786544650598955327814529455959421883
	//   i      s_i  queries  intervals  width in bits
	//   0                 0          1          240.0
	//   1    78768    61048          2          224.7
	//   2   216610   198890          1          222.0
	//   3  1122430   198942          1          219.9
	//  10      ...   199367          1          212.1
	//  20      ...   199629          1          202.0
	//  30      ...   199843          1          191.7
	//  40      ...   200047          1          181.6
	//  50      ...   200208          1          171.1
	//  60      ...   200505          1          162.0
	//  70      ...   200723          1          150.9
	//  80      ...   200937          1          141.0
	//  90      ...   201386          1          130.4
	// 100      ...   201539          1          121.4
	// 110      ...   201778          1          110.9
	// 120      ...   202139          1          101.4
	// 130      ...   202377          1           92.1
	// 140      ...   202632          1           81.6
	// 150      ...   202938          1           72.1
	// 160      ...   203386          1           62.1
	// 170      ...   203597          1           51.2
	// 180      ...   203972          1           41.3
	// 190      ...   204618          1           31.4
	// 200      ...   204889          1           21.1
	// 210      ...   205178          1           12.0
	// 220      ...   205447          1            2.0
	// 222      ...   205503          1            0.0
	// found the block: true
	// message: 2024
}

func TestConforming(t *testing.T) {
	k, _, c, rng := toy()
	if k.N.BitLen() != 256 {
		t.Fatalf("N has %d bits", k.N.BitLen())
	}
	if !k.Conforming(c) {
		t.Error("an honest ciphertext is not conforming")
	}
	B := new(big.Int).Lsh(one, 240)
	for _, x := range []*big.Int{
		big.NewInt(2024),       // no 00 02
		new(big.Int).Lsh(B, 1), // PS is empty
		new(big.Int).Lsh(B, 2), // above 3B
	} {
		if k.Conforming(k.Encrypt(x)) {
			t.Errorf("%v is conforming", x)
		}
	}
	if m := PadPKCS1([]byte("hello"), 32, rng); !k.Conforming(k.Encrypt(m)) {
		t.Error("a padded block is not conforming")
	}
}
