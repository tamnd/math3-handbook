---
title: Khi nào -1 và 2 là số chính phương?
source: content/T1-elementary-number-theory/03-quadratic-residues/03-qres-minus-one-two.md
source_hash: "ab76d75d"
translator: agent
reviewed_by: ""
---

Theo @prop:qres-multiplicative, ký hiệu của một $a$ bất kỳ là tích các ký hiệu của $-1$ và của các số nguyên tố. Mục này tìm hai ký hiệu đầu tiên, $\left(\frac{-1}{p}\right)$ và $\left(\frac{2}{p}\right)$, cho mọi $p$ cùng lúc.

## Thặng dư -1

Tiêu chuẩn Euler cho $\left(\frac{-1}{p}\right) \equiv (-1)^{(p-1)/2}$, và cả hai vế đều là $\pm 1$, nên chúng bằng nhau. Số mũ $(p - 1)/2$ chẵn khi và chỉ khi $p \equiv 1 \pmod 4$. Vậy $-1$ là số chính phương modulo 5, 13, 17, 29, và không là số chính phương modulo 3, 7, 11, 19.

Định lý Wilson còn cho một căn bậc hai của $-1$. Ghép mỗi $k$ với $p - k \equiv -k$ trong $(p - 1)! \equiv -1$ (@thm:zn-wilson):
$$
-1 \equiv (p - 1)! = \prod_{k=1}^{(p-1)/2} k (p - k) \equiv (-1)^{(p-1)/2} \Bigl( \bigl(\tfrac{p-1}{2}\bigr)! \Bigr)^2 \pmod p.
$$
Với $p \equiv 1 \pmod 4$, dấu là $+1$, nên $x = \bigl(\frac{p-1}{2}\bigr)!$ thỏa $x^2 \equiv -1$. Với $p = 13$, $6! = 720 \equiv 5$, và $5^2 = 25 \equiv -1$. Với $p$ lớn, căn này tốn $p/2$ phép nhân, và @sec:qres-roots tìm một căn nhanh hơn.

Thặng dư $-1$ cho kết quả mới đầu tiên về số nguyên tố.

::: proposition prop:qres-primes-4k1 (Các số nguyên tố dạng 4k + 1)
Có vô hạn số nguyên tố $p \equiv 1 \pmod 4$.
:::

::: proof
Cho $p_1, \dots, p_r$ là một danh sách hữu hạn bất kỳ các số nguyên tố $\equiv 1 \pmod 4$, và đặt $N = (2 p_1 \cdots p_r)^2 + 1$. Khi đó $N > 1$ lẻ, nên nó có một ước nguyên tố lẻ $q$. Vì $(2 p_1 \cdots p_r)^2 \equiv -1 \pmod q$, $-1$ là một thặng dư modulo $q$, và do đó $q \equiv 1 \pmod 4$. Nếu $q$ là một trong các $p_i$, thì nó chia hết $N - (2 p_1 \cdots p_r)^2 = 1$. Vậy $q$ là một số nguyên tố mới $\equiv 1 \pmod 4$, và không danh sách hữu hạn nào chứa tất cả chúng.
:::

::: lean prop:qres-primes-4k1
:::

Với các số nguyên tố $\equiv 3 \pmod 4$, một lập luận đơn giản hơn dùng được, với số $4 p_1 \cdots p_r - 1$: nó $\equiv 3 \pmod 4$, nên một trong các ước nguyên tố của nó $\equiv 3 \pmod 4$. Với $1 \pmod 4$, cách này không dùng được, vì một tích các số nguyên tố $\equiv 3 \pmod 4$ có thể $\equiv 1$, và ta cần thặng dư $-1$.

## Bổ đề Gauss

Với thặng dư 2, tiêu chuẩn Euler đòi hỏi $2^{(p-1)/2} \bmod p$, và không thấy công thức nào. Gauss tìm ra một cách khác để tính một ký hiệu, bằng cách đếm. Nó được gọi là **bổ đề Gauss**.

::: theorem thm:qres-gauss-lemma (Bổ đề Gauss)
Cho $p$ là một số nguyên tố lẻ, $p \nmid a$, và $h = (p - 1)/2$. Rút gọn các bội $a, 2a, \dots, ha$ modulo $p$ về $0, \dots, p - 1$, và gọi $\mu$ là số các số trong đó lớn hơn $p/2$. Khi đó
$$
\left(\frac{a}{p}\right) = (-1)^{\mu}.
$$
:::

::: proof
Gọi $r_k$ là số dư của $ka$, với $k = 1, \dots, h$. Đặt $s_k = r_k$ nếu $r_k < p/2$ và $s_k = p - r_k$ trong trường hợp còn lại. Khi đó $1 \leq s_k \leq h$ và $ka \equiv \pm s_k$, với dấu $-$ xuất hiện đúng $\mu$ lần. Các $s_k$ khác nhau: nếu $s_j = s_k$, thì $ja \equiv \pm ka$, nên $j \equiv \pm k$, và $j = k$, vì $2 \leq j + k \leq p - 1$. Vậy $s_1, \dots, s_h$ là các số $1, \dots, h$ theo một thứ tự nào đó. Nhân $h$ phương trình đồng dư $ka \equiv \pm s_k$:
$$
a^h \cdot h! \equiv (-1)^{\mu} \cdot h! \pmod p.
$$
Giản ước phần tử khả nghịch $h!$ để được $a^h \equiv (-1)^{\mu}$, và áp dụng tiêu chuẩn Euler.
:::

::: lean thm:qres-gauss-lemma
:::

Chứng minh dùng cùng ý tưởng với định lý Fermat, ở đó các bội $a, 2a, \dots, (p - 1)a$ là các phần tử khả nghịch theo một thứ tự khác. Ở đây chỉ dùng một nửa số bội, và giữ lại các dấu. @fig:qres-gauss-lemma minh họa $p = 13$ và $a = 5$: ba trong sáu số dư nằm trên $13/2$, nên $\left(\frac{5}{13}\right) = -1$.

::: figure fig:qres-gauss-lemma {fig=t1-qres-gauss-lemma width=0.95}
Bổ đề Gauss với $p = 13$ và $a = 5$. Số dư của $1 \cdot 5, \dots, 6 \cdot 5$ modulo 13 là 5, 10, 2, 7, 12, 4. Ba số trong đó (màu cam) nằm trên $p/2$, nên $\mu = 3$ và $\left(\frac{5}{13}\right) = -1$.
:::

## Thặng dư 2

Với $a = 2$, các bội $2, 4, \dots, 2h = p - 1$ đều nhỏ hơn $p$, nên không cần rút gọn, và $\mu$ là số các số chẵn nằm giữa $p/2$ và $p$.

::: theorem thm:qres-supplements (Các luật bổ sung)
Cho $p$ là một số nguyên tố lẻ. Khi đó
$$
\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}, \qquad \left(\frac{2}{p}\right) = (-1)^{(p^2-1)/8}.
$$
Vậy $-1$ là một thặng dư khi và chỉ khi $p \equiv 1 \pmod 4$, và $2$ là một thặng dư khi và chỉ khi $p \equiv \pm 1 \pmod 8$.
:::

::: proof
Công thức thứ nhất đã được chứng minh ở trên. Với công thức thứ hai, $2k > p/2$ khi và chỉ khi $k > p/4$, nên $\mu = h - \lfloor p/4 \rfloor$. Viết $p = 8m + r$ với $r \in \{1, 3, 5, 7\}$:

1. $r = 1$: $\mu = 4m - 2m = 2m$, chẵn;
2. $r = 3$: $\mu = (4m + 1) - 2m$, lẻ;
3. $r = 5$: $\mu = (4m + 2) - (2m + 1)$, lẻ;
4. $r = 7$: $\mu = (4m + 3) - (2m + 1)$, chẵn.

Vậy $\left(\frac{2}{p}\right) = 1$ khi và chỉ khi $p \equiv \pm 1 \pmod 8$. Số mũ $(p^2 - 1)/8$ có cùng tính chẵn lẻ: nó là $8m^2 \pm 2m$ với $p = 8m \pm 1$, là số chẵn, và $8m^2 \pm 6m + 1$ với $p = 8m \pm 3$, là số lẻ.
:::

::: lean thm:qres-supplements
:::

Nhân hai luật với nhau cho $\left(\frac{-2}{p}\right) = 1$ khi và chỉ khi $p \equiv 1$ hoặc $3 \pmod 8$. @fig:qres-two tập hợp ba ký hiệu. Chẳng hạn, 2 là số chính phương modulo 7, 17, 23 và 31: $3^2 \equiv 2 \pmod 7$ và $6^2 = 36 \equiv 2 \pmod{17}$.

::: figure fig:qres-two {fig=t1-qres-two width=0.95}
Các ký hiệu của $-1$, $2$ và $-2$ modulo $p$ chỉ phụ thuộc vào $p \bmod 8$. Dưới mỗi lớp là các số nguyên tố dưới 60 thuộc lớp đó.
:::

Cùng phương pháp như @prop:qres-primes-4k1 giờ cho thêm các cấp số cộng. Gọi $P$ là tích của một danh sách hữu hạn các số nguyên tố trong một lớp.

- Các số nguyên tố $p \equiv 3 \pmod 8$: đặt $N = P^2 + 2$ với $P$ lẻ. Khi đó $N \equiv 3 \pmod 8$. Mỗi số nguyên tố $q \mid N$ có $\left(\frac{-2}{q}\right) = 1$, nên $q \equiv 1$ hoặc $3 \pmod 8$. Chúng không thể đều $\equiv 1$, vì khi đó $N \equiv 1$. Vậy có một $q \equiv 3 \pmod 8$ chia hết $N$, và $q$ không thuộc danh sách.
- Các số nguyên tố $p \equiv 5 \pmod 8$: đặt $N = P^2 + 4 \equiv 5 \pmod 8$. Mỗi số nguyên tố $q \mid N$ có $\left(\frac{-1}{q}\right) = \left(\frac{-4}{q}\right) = 1$, nên $q \equiv 1$ hoặc $5 \pmod 8$, và như trên có một $q \equiv 5 \pmod 8$.
- Các số nguyên tố $p \equiv 1 \pmod 8$: đặt $N = (2P)^4 + 1$. Với một số nguyên tố $q \mid N$, $x = 2P$ có $x^4 \equiv -1$ và $x^8 \equiv 1$, nên $\operatorname{ord}_q(x) = 8$, và $8 \mid q - 1$ theo @prop:ord-divides.

@exr:qres-8k7 xử lý lớp cuối cùng, $7 \pmod 8$. Dirichlet chứng minh rằng mọi cấp số $a, a + n, a + 2n, \dots$ với $\gcd(a, n) = 1$ có vô hạn số nguyên tố, nhưng chứng minh của ông cần giải tích. Chương 10 nói thêm về điều này.

::: check chk:qres-minus-one-two
1. Với những số nguyên tố nào trong 37, 43, 73, 79 thì $-1$ là số chính phương? Với những số nào thì 2 là số chính phương?
2. Hãy dùng bổ đề Gauss để tính $\left(\frac{3}{11}\right)$: rút gọn $3, 6, 9, 12, 15$ modulo 11 và đếm.
3. Hãy tìm một căn bậc hai của $-1$ modulo 17 từ $8!$.
:::
