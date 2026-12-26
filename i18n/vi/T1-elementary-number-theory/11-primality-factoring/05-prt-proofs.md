---
title: Chứng minh tính nguyên tố
source: content/T1-elementary-number-theory/11-primality-factoring/05-prt-proofs.md
source_hash: "41adc8c9"
translator: agent
reviewed_by: ""
---

Các phép thử cho đến giờ chứng minh rằng một số là hợp số. Để chứng minh $n$ là số nguyên tố, chỉ cần tìm một phần tử khả nghịch có cấp $n - 1$, vì khi đó mọi số $1, \dots, n - 1$ đều khả nghịch. Các cấp của Chương 2 kiểm tra được điều này khi biết các ước của $n - 1$.

## Lucas và Pocklington

::: theorem thm:prt-lucas (Phép thử Lucas)
Cho $n \geq 2$ và cho $a$ là một số nguyên với $a^{n-1} \equiv 1 \pmod n$ và $a^{(n-1)/q} \not\equiv 1 \pmod n$ với mỗi số nguyên tố $q \mid n - 1$. Khi đó $n$ là số nguyên tố.
:::

::: proof
Đồng dư thức đầu tiên làm $a$ khả nghịch. Theo @prop:ord-divides, cấp của nó chia hết $n - 1$ nhưng không chia hết số nào trong các $(n - 1)/q$, nên nó bằng $n - 1$, như trong @prop:ord-test. Cấp đó cũng chia hết $\varphi(n)$ theo @prop:euler-theorem, nên $n - 1 \leq \varphi(n)$. Khi đó mọi $k$ với $1 \leq k \leq n - 1$ đều nguyên tố cùng nhau với $n$, và $n$ là số nguyên tố.
:::

::: lean thm:prt-lucas
:::

Đây là **phép thử Lucas**, mà Lucas đưa ra năm 1876 [@lucas1878]. Nó cần các ước nguyên tố của $n - 1$, và ta biết các ước này với những số được dựng ra để có chúng, chẳng hạn $k \cdot 2^m + 1$. Một phân tích một phần là đủ.

::: theorem thm:prt-pocklington (Phép thử Pocklington)
Cho $n - 1 = FR$ với $F \geq \sqrt n$, trong đó đã biết các ước nguyên tố của $F$. Giả sử với mỗi số nguyên tố $q \mid F$ có $a_q$ với $a_q^{n-1} \equiv 1 \pmod n$ và $\gcd(a_q^{(n-1)/q} - 1, n) = 1$. Khi đó $n$ là số nguyên tố.
:::

::: proof
Cho $p$ là một ước nguyên tố của $n$, và cho $q^e$ chia hết đúng $F$. Cấp của $a_q$ modulo $p$ chia hết $n - 1$ nhưng không chia hết $(n - 1)/q$, vì $p \nmid a_q^{(n-1)/q} - 1$. Vậy $q^e$ chia hết cấp đó, mà cấp đó chia hết $p - 1$. Do đó $F \mid p - 1$, và $p > F \geq \sqrt n$. Một hợp số $n$ có một ước nguyên tố $p \leq \sqrt n$ theo @prop:pc-trial-division, nên $n$ là số nguyên tố.
:::

Pocklington công bố phép thử năm 1914 [@pocklington1914]. Nó chứng minh tính nguyên tố của một số nguyên tố $p$ khi đã biết các ước chiếm khoảng một nửa số chữ số của $p - 1$.

Với các số Fermat $F_n = 2^{2^n} + 1$ của @sec:rcp-applications, $F_n - 1$ là một lũy thừa của 2, và một cơ sở là đủ.

::: proposition prop:prt-pepin (Phép thử Pépin)
Cho $n \geq 1$. Khi đó $F_n$ là số nguyên tố khi và chỉ khi $3^{(F_n - 1)/2} \equiv -1 \pmod{F_n}$.
:::

::: proof
@sec:rcp-applications đã chứng minh đồng dư thức khi $F_n$ là số nguyên tố. Ngược lại, nếu nó đúng, thì $3^{F_n - 1} \equiv 1$. Ước nguyên tố duy nhất của $F_n - 1 = 2^{2^n}$ là 2, và $3^{(F_n - 1)/2} \equiv -1 \not\equiv 1$. Vậy $F_n$ là số nguyên tố theo @thm:prt-lucas.
:::

::: lean prop:prt-pepin
:::

Pépin đưa ra phép thử năm 1877 [@pepin1877]. Nó cần $2^n - 1$ phép bình phương modulo $F_n$. Các **số Fermat** $F_0, \dots, F_4$ là số nguyên tố, và chưa biết số nguyên tố Fermat nào khác.

## Số Mersenne

Theo @prop:arf-mersenne-prime-exponent, $M_p = 2^p - 1$ chỉ có thể là số nguyên tố khi $p$ là số nguyên tố. Ở đây $M_p + 1$ là một lũy thừa của 2, và một phép thử của Lucas, được Lehmer đưa về dạng cuối cùng năm 1930, dùng điều này [@lucas1878; @lehmer1930].

::: theorem thm:prt-lucas-lehmer (Phép thử Lucas-Lehmer)
Cho $p$ là một số nguyên tố lẻ. Đặt $s_0 = 4$ và $s_{k+1} = s_k^2 - 2$ với $k \geq 0$. Khi đó $M_p$ là số nguyên tố khi và chỉ khi $M_p \mid s_{p-2}$.
:::

::: proof
Ta chứng minh rằng $M_p \mid s_{p-2}$ làm $M = M_p$ là số nguyên tố. @exr:prt-ll-converse chứng minh chiều đảo. Đặt $\omega = 2 + \sqrt 3$ và $\bar\omega = 2 - \sqrt 3$, nên $\omega \bar\omega = 1$. Bằng quy nạp, $s_k = \omega^{2^k} + \bar\omega^{2^k}$, vì
$$
\big(\omega^{2^k} + \bar\omega^{2^k}\big)^2 - 2 = \omega^{2^{k+1}} + \bar\omega^{2^{k+1}} + 2(\omega \bar\omega)^{2^k} - 2 .
$$
Giả sử $M$ là hợp số, và cho $q$ là ước nguyên tố nhỏ nhất của nó, nên $q^2 \leq M$ và $q$ lẻ. Cho $X$ là tập các $a + b\sqrt 3$ với $a, b \in \mathbb{Z}_q$, nhân theo quy tắc $(\sqrt 3)^2 = 3$. Nó là một vành có $q^2$ phần tử, nên nhiều nhất $q^2 - 1$ phần tử trong đó là khả nghịch. Vì $q \mid s_{p-2}$, trong $X$
$$
\omega^{2^{p-2}} = -\bar\omega^{2^{p-2}}, \qquad \text{so} \qquad \omega^{2^{p-1}} = -(\omega \bar\omega)^{2^{p-2}} = -1 .
$$
Vậy $\omega$ là một phần tử khả nghịch của $X$ với $\omega^{2^p} = 1$ và $\omega^{2^{p-1}} \neq 1$, và cấp của nó là $2^p$ theo lập luận của @prop:ord-divides. Các lũy thừa $\omega, \omega^2, \dots, \omega^{2^p}$ của nó là các phần tử khả nghịch phân biệt, nên $2^p \leq q^2 - 1 < M = 2^p - 1$, một mâu thuẫn.
:::

::: lean thm:prt-lucas-lehmer
:::

::: algorithm alg:prt-lucas-lehmer (Phép thử Lucas-Lehmer)
1. cho một số nguyên tố lẻ $p$, đặt $M = 2^p - 1$ và $s = 4$
2. lặp lại $p - 2$ lần: thay $s$ bằng $(s^2 - 2) \bmod M$
3. trả về “nguyên tố” nếu $s = 0$, nếu không thì trả về “hợp số”
:::

```go file=examples/T1/primality/primality.go region=lucas-lehmer
// LucasLehmer reports whether the Mersenne number M = 2^p - 1 is prime, for
// an odd prime p. It computes s_0 = 4 and s_(k+1) = s_k^2 - 2 modulo M, and
// M is prime exactly when s_(p-2) ≡ 0 (mod M).
func LucasLehmer(p uint) bool {
    two := big.NewInt(2)
    m := new(big.Int).Lsh(big.NewInt(1), p)
    m.Sub(m, big.NewInt(1))
    s := big.NewInt(4)
    for range p - 2 {
        s.Mul(s, s).Sub(s, two).Mod(s, m)
    }
    return s.Sign() == 0
}
```

Đây là **phép thử Lucas-Lehmer**. @fig:prt-lucas-lehmer chạy nó với $p = 7$ và $p = 11$. Phép thử tốn $p - 2$ phép bình phương các số $p$ bit, và phép rút gọn modulo $2^p - 1$ là một phép dịch bit và một phép cộng.

::: figure fig:prt-lucas-lehmer {fig=t1-prt-lucas-lehmer width=0.9}
Phép thử Lucas-Lehmer. Trái: các số hạng $s_0, \dots, s_5 = 4, 14, 67, 42, 111, 0$ modulo $M_7 = 127$, vẽ trên một vòng tròn gồm 127 số dư; $s_5 = 0$, nên 127 là số nguyên tố. Phải: các số hạng $s_0, \dots, s_9$ modulo $M_{11} = 2047 = 23 \cdot 89$, kết thúc ở $1736 \neq 0$.
:::

Từ năm 1952, khi Robinson tìm ra $M_{521}$ bằng máy tính, phần lớn các số nguyên tố kỷ lục là các số nguyên tố Mersenne được tìm bằng phép thử này, như @fig:prt-record-primes cho thấy. Dự án Great Internet Mersenne Prime Search (GIMPS) đã chạy nó từ năm 1996. Tháng 10 năm 2024, Luke Durant tìm ra $M_{136279841}$, có 41.024.320 chữ số [@gimps].

::: figure fig:prt-record-primes {fig=t1-prt-record-primes width=0.85}
Số chữ số của số nguyên tố lớn nhất đã biết, từ 1952 đến 2024, trên một thang lôgarit. Mọi kỷ lục trừ một đều là số nguyên tố Mersenne; ngoại lệ là $391581 \cdot 2^{216193} - 1$ năm 1989. Các kỷ lục do GIMPS tìm ra, từ $M_{1398269}$ vào tháng 11 năm 1996 trở đi, có màu thứ hai.
:::

## Tính nguyên tố trong thời gian đa thức

Năm 2002, Agrawal, Kayal và Saxena tìm ra một phép thử quyết định tính nguyên tố mà không dùng tính ngẫu nhiên và không dùng giả thuyết chưa được chứng minh nào [@agrawal2004]. Số phép toán chữ số của nó nhiều nhất là một lũy thừa của số chữ số. Nó dựa trên đồng nhất thức $(x + a)^n \equiv x^n + a$ modulo $n$, đúng với $n$ nguyên tố, được kiểm tra modulo $x^r - 1$ với một $r$ nhỏ. Phép thử của họ là một cột mốc của lý thuyết, nhưng trong thực tế nó chậm hơn rất nhiều so với các phép thử ở trên.

::: check chk:prt-proofs
1. Chứng minh rằng 97 là số nguyên tố bằng @thm:prt-lucas với $a = 5$, biết $5^{48} \equiv 96$ và $5^{32} \equiv 35 \pmod{97}$. Vì sao $a = 3$ thất bại, biết $3^{48} \equiv 1$?
2. Tính $s_0, \dots, s_3$ modulo $M_5 = 31$, và kết luận.
3. Phép thử Pépin cần bao nhiêu phép bình phương cho $F_{20}$?
:::
