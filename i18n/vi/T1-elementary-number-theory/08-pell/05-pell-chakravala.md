---
title: Phương pháp chakravala
source: content/T1-elementary-number-theory/08-pell/05-pell-chakravala.md
source_hash: "99b5642b"
translator: agent
reviewed_by: ""
---

Bhaskara II giải $x^2 - 61y^2 = 1$ sớm hơn châu Âu năm thế kỷ mà không dùng liên phân số. **Phương pháp chakravala** của ông, tức phương pháp vòng, ở mỗi bước hợp thành bộ ba hiện tại với một bộ ba nhỏ được chọn khéo.

## Một bước

Giả sử $a^2 - d b^2 = k$ với $\gcd(a, b) = 1$. Với mọi số nguyên $m$, bộ ba $(m, 1, m^2 - d)$ cũng là một nghiệm của phương trình tương ứng của nó, và phép hợp thành (@prop:pell-composition) cho
$$
(am + db)^2 - d(a + bm)^2 = k(m^2 - d) .
$$
Nếu $k$ chia hết $a + bm$, thì mọi thứ có thể chia cho $k^2$. Bhaskara chọn một $m > 0$ như vậy với $|m^2 - d|$ nhỏ nhất có thể [@oconnor2002pe].

::: proposition prop:pell-chakravala (Một bước chakravala)
Cho $a^2 - d b^2 = k \neq 0$ với $\gcd(a, b) = 1$, và cho $m$ là một số nguyên với $k \mid a + bm$. Khi đó
$$
a' = \frac{am + db}{|k|}, \qquad b' = \frac{a + bm}{|k|}, \qquad k' = \frac{m^2 - d}{k}
$$
là các số nguyên với $a'^2 - d b'^2 = k'$ và $\gcd(a', b') = 1$.
:::

::: proof
Một số nguyên tố chia hết $b$ và $k = a^2 - db^2$ thì chia hết $a$, nên $\gcd(b, k) = 1$. Vì $a \equiv -bm$ và $a^2 \equiv d b^2 \pmod k$, ta được $b^2 (m^2 - d) \equiv 0 \pmod k$, nên $k \mid m^2 - d$ và $k'$ là số nguyên. Tiếp theo, $am + db = m(a + bm) - b(m^2 - d)$ chia hết cho $k$, nên $a'$ là số nguyên. Chia đẳng thức hợp thành cho $k^2$ ta được $a'^2 - d b'^2 = k'$. Cuối cùng $a b' - b a' = (a^2 - d b^2)/|k| = \pm 1$, nên $\gcd(a', b') = 1$.
:::

Điều kiện $k \mid a + bm$ xác định $m$ theo môđun $|k|$: vì $\gcd(b, k) = 1$, nó nói rằng $m \equiv -a b^{-1} \pmod{|k|}$. Trong lớp đó, số $m$ có $|m^2 - d|$ nhỏ nhất là số lớn nhất nhỏ hơn $\sqrt d$ hoặc số nhỏ nhất lớn hơn nó. Phương pháp bắt đầu từ số nguyên $a$ gần $\sqrt d$ nhất, với $b = 1$, và lặp lại bước này cho đến khi $k = 1$.

::: algorithm alg:pell-chakravala (Phương pháp chakravala)
1. cho $d > 0$, không chính phương
2. đặt $a$ là số nguyên gần $\sqrt d$ nhất, $b = 1$ và $k = a^2 - d$
3. khi $k \neq 1$
4. | tìm $m > 0$ với $m \equiv -a b^{-1} \pmod{|k|}$ và $|m^2 - d|$ nhỏ nhất
5. | thay $(a, b, k)$ bằng $((am + db)/|k|, (a + bm)/|k|, (m^2 - d)/k)$
6. trả về $(a, b)$
:::

## Hai ví dụ

Với $d = 67$, bắt đầu với $a = 8$: $64 - 67 = -3$. Bảng liệt kê mỗi bộ ba và số $m$ dẫn đến nó.

| bước | $m$ | $a$ | $b$ | $k$ |
| --- | --- | --- | --- | --- |
| 0 | | 8 | 1 | $-3$ |
| 1 | 7 | 41 | 5 | 6 |
| 2 | 5 | 90 | 11 | $-7$ |
| 3 | 9 | 221 | 27 | $-2$ |
| 4 | 9 | 1899 | 232 | $-7$ |
| 5 | 5 | 3577 | 437 | 6 |
| 6 | 7 | 9053 | 1106 | $-3$ |
| 7 | 8 | 48842 | 5967 | 1 |

Ở bước 1, $3 \mid 8 + m$ cho $m \equiv 1 \pmod 3$, và $m = 7$ làm cho $|m^2 - 67| = 18$ nhỏ nhất. Khi đó $a' = (56 + 67)/3 = 41$, $b' = (8 + 7)/3 = 5$ và $k' = -18/(-3) = 6$. Dòng cuối là nghiệm cơ bản $48842^2 - 67 \cdot 5967^2 = 1$.

Bhaskara dừng sớm hơn. Khi $k = -2$ ở bước 3, quy tắc của Brahmagupta hoàn tất chỉ trong một bước: hợp thành $(221, 27)$ với chính nó cho chuẩn $4$, và chia cho 2 cho một nghiệm có chuẩn 1 (@exr:pell-brahmagupta-two). Với $d = 61$, phương pháp cần 13 bước qua $k = 3, -4, -5, 5, 4, -3, -1, -3, 4, 5, -5, -4, 3, 1$ để đến $(1766319049, 226153980)$.

## Liên hệ với liên phân số

Mỗi cặp $(a, b)$ của chakravala với $d = 61$ là một phân số hội tụ của $\sqrt{61}$: các cặp đầu tiên là $8/1$, $39/5$, $164/21$, $453/58$, $1523/195$, $5639/722$, $29718/3805$. Một số phân số hội tụ bị bỏ qua, như $7/1$, $125/16$ và $1070/137$. Vậy chakravala đi dọc theo các phân số hội tụ với những bước dài hơn. @fig:pell-chakravala so sánh hai số bước với $d \leq 200$.

::: figure fig:pell-chakravala {fig=t1-pell-chakravala width=0.75}
Với mỗi số không chính phương $d \leq 200$, số phân số hội tụ cho đến nghiệm cơ bản so với số bước chakravala. Không có điểm nào nằm trên đường chéo nét đứt, nên chakravala không bao giờ cần nhiều bước hơn; với $d = 61$ nó cần 13 bước so với 22.
:::

Hàm Go `Chakravala` làm theo @alg:pell-chakravala với các số nguyên lớn. Nó giữ lại mọi bộ ba để các phép kiểm thử có thể xem xét chúng.

```go file=examples/T1/pell/pell.go region=chakravala
// Chakravala runs Bhaskara's cyclic method for d > 0 not a square. It starts
// from the integer a nearest to the square root of d, with b = 1 and
// k = a^2 - d. Each step picks m > 0 with k | a + bm and |m^2 - d| least,
// and replaces (a, b, k) by ((am + db)/|k|, (a + bm)/|k|, (m^2 - d)/k).
// It stops at k = 1 and returns all the triples.
func Chakravala(d int64) []Step {
    r, _ := contfrac.Sqrt(d)
    a := r
    if (r+1)*(r+1)-d < d-r*r {
        a = r + 1
    }
    steps := []Step{{big.NewInt(a), big.NewInt(1), a*a - d}}
    D := big.NewInt(d)
    for steps[len(steps)-1].K != 1 {
        s := steps[len(steps)-1]
        k := s.K
        ak := abs(k)
        K := big.NewInt(ak)
        // m = -a b^(-1) mod |k|; b and k are coprime
        res := big.NewInt(0)
        if ak > 1 {
            inv := new(big.Int).ModInverse(new(big.Int).Mod(s.B, K), K)
            res.Mul(inv, s.A).Neg(res).Mod(res, K)
        }
        rm := res.Int64()
        m := r - ((r-rm)%ak+ak)%ak // largest m <= r in the class of rm
        if m <= 0 || abs(m*m-d) > abs((m+ak)*(m+ak)-d) {
            m += ak
        }
        M := big.NewInt(m)
        na := new(big.Int).Mul(s.A, M)
        na.Add(na, new(big.Int).Mul(D, s.B)).Quo(na, K)
        nb := new(big.Int).Mul(s.B, M)
        nb.Add(nb, s.A).Quo(nb, K)
        steps = append(steps, Step{na, nb, (m*m - d) / k})
    }
    return steps
}
```

Các phép kiểm thử kiểm tra với mọi $d \leq 2000$ rằng phương pháp dừng, rằng nó đến được nghiệm cơ bản, rằng mọi bộ ba thỏa mãn $a^2 - d b^2 = k$, và rằng mọi cặp $(a, b)$ là một phân số hội tụ của $\sqrt d$. Ở đây ta không chứng minh rằng phương pháp luôn dừng. Bhaskara biết điều đó từ kinh nghiệm, và các phép kiểm thử xác nhận nó với $d \leq 2000$.

::: check chk:pell-chakravala
1. Chạy chakravala với $d = 13$, bắt đầu từ $a = 4$. Nó cần bao nhiêu bước?
2. Ở bước 2 với $d = 67$, kiểm tra rằng $m = 5$ là lựa chọn đúng.
3. Vì sao $k$ và $b$ phải nguyên tố cùng nhau thì bước này mới có nghĩa?
:::
