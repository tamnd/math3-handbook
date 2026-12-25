---
title: A thousand biased coins
---

Take the coin with the chance $0.1$ for $1$ and $0.9$ for $0$, and toss it $1000$ times. Which word do we expect?

The most likely word is $00 \ldots 0$. Each $1$ in place of a $0$ divides the probability by $9$, so no other word is as likely. Its probability is $0.9^{1000} = 1.7 \cdot 10^{-46}$, which is $2^{-152.0}$. But nobody expects to see it. If a friend reports $1000$ tosses without a single $1$, we think that the coin is not the one that we were promised.

A word with $k$ ones has the probability $0.1^k \cdot 0.9^{1000 - k}$. For $k = 100$ this is $2^{-469.0}$. So the word of zeros is $9^{100} = 2^{317}$ times more likely than any one word with $100$ ones. Nevertheless the number of ones is much more often $100$ than $0$. The reason is that there are so many words with $100$ ones: $\binom{1000}{100}$, which is about $2^{464.4}$.

The table shows both effects. All logarithms are to the base $2$.

| Ones | $\log$ of the number of words | $\log$ of the probability of one word | Probability of all these words |
| --- | --- | --- | --- |
| $0$ | $0$ | $-152.0$ | $1.7 \cdot 10^{-46}$ |
| $50$ | $282.3$ | $-310.5$ | $3.2 \cdot 10^{-9}$ |
| $85$ | $415.1$ | $-421.4$ | $0.0122$ |
| $100$ | $464.4$ | $-469.0$ | $0.0420$ |
| $115$ | $510.2$ | $-516.5$ | $0.0119$ |
| $150$ | $605.0$ | $-627.5$ | $1.7 \cdot 10^{-7}$ |

From row to row the number of words grows and the probability of each word falls. Near $100$ ones the two effects balance. The exponents $464.4$ and $469.0$ differ by less than $5$, although both are large.

## A short list

Now we want a list of words that contains the result with a good chance. The list of all words has $2^{1000}$ entries, and a number of $1000$ bits is needed to point at one of them. Take only the words with $85$ to $115$ ones. Their number and their probability are
$$ \sum_{k=85}^{115} \binom{1000}{k} \approx 2^{510.4} , \qquad \sum_{k=85}^{115} \binom{1000}{k} \, 0.1^k \, 0.9^{1000 - k} \approx 0.898 . $$ {#eq:aepr-band}
So a number of $511$ bits is enough in $898$ of $1000$ cases. We save nearly half of the bits. The list contains only the part $2^{-489.6}$ of all words.

The program computes both sums with exact integers, so no rounding can spoil the result. The chance of a $1$ is the fraction `a/b`, and all words get the common denominator $b^n$.

```go file=examples/P5/typical/typical.go region=band
// Band returns the logarithm of the number of words of n bits with lo to hi
// ones, and their probability if a bit is 1 with the chance a/b.
func Band(n, lo, hi, a, b int64) (logSize, prob float64) {
    size, weight := new(big.Int), new(big.Int)
    for k := lo; k <= hi; k++ {
        c := new(big.Int).Binomial(n, k)
        size.Add(size, c)
        weight.Add(weight, c.Mul(c, wordWeight(n, k, a, b)))
    }
    prob, _ = new(big.Rat).SetFrac(weight, power(b, n)).Float64()
    return Log2(size), prob
}
```

The number $469.0$ is $1000 \cdot h(0.1)$, where $h$ is the binary entropy function of Chapter 1. So the entropy appears here as an exponent. A word with $100$ ones has the probability $2^{-1000 \, h(0.1)}$, and words that really occur have nearly this exponent. The rest of the chapter explains three things about this picture:

1. why the exponent of the word that occurs is near $nH$, for each law and not only for coins;
2. how many words we need for a given probability, such as $0.99$;
3. what replaces $H$ if the letters depend on each other.

::: check chk:aepr-opening
1. Which is more likely in $1000$ tosses of this coin: the word $00 \ldots 0$, or one fixed word with a $1$ at the places $1, \ldots, 100$ and $0$ elsewhere? Which number of ones is more likely, $0$ or $100$?
2. What does the picture look like for a fair coin? How many words are needed there for the probability $0.898$?
3. The exponents in the table have the sum $464.4 - 469.0 = -4.6$ for $100$ ones. What does $2^{-4.6}$ mean?
:::
