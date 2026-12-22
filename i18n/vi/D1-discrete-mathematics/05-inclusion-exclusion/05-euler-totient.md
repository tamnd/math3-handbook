---
title: Hàm phi Euler
source: content/D1-discrete-mathematics/05-inclusion-exclusion/05-euler-totient.md
source_hash: "826e0999"
translator: agent
reviewed_by: ""
---

Những phân số $m/12$ nào với $1 \le m \le 12$ đã ở dạng tối giản? Đó là các phân số có $\gcd(m, 12) = 1$: các tử số 1, 5, 7 và 11. Số các $m$ như thế là một hàm cơ bản của lý thuyết số, và nguyên lý bao hàm và loại trừ cho ta một công thức tính nó.

## Hàm phi

F1 Chương 9 định nghĩa [[euler-phi|hàm phi Euler]] (@def:euler-phi): với số nguyên $n \ge 1$, $\varphi(n)$ là số các số nguyên $m$ với $1 \le m \le n$ và $\gcd(m, n) = 1$. Hàm này còn được gọi là hàm totient Euler. Vậy $\varphi(n)$ đếm các số trong $[n]$ [[coprime]] với $n$. Ta có $\varphi(1) = 1$, và $\varphi(p) = p - 1$ với mỗi [[prime]] $p$. Bảng dưới đây cho các giá trị đầu tiên.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\varphi(n)$ | 1 | 1 | 2 | 2 | 4 | 2 | 6 | 4 | 6 | 4 | 10 | 4 |

F1 Chương 9 tính $\varphi$ nhờ định lý phần dư Trung Hoa: $\varphi(mn) = \varphi(m) \varphi(n)$ khi $\gcd(m, n) = 1$ (@prop:pc-phi-multiplicative). Nguyên lý bao hàm và loại trừ cho một công thức trực tiếp từ các ước nguyên tố của $n$.

## Công thức tích

Ta cần một sự kiện: nếu $d \ge 2$ thì có một số nguyên tố chia hết $d$. Thật vậy, ước nhỏ nhất $q \ge 2$ của $d$ là một số nguyên tố, vì một ước của $q$ nằm giữa 2 và $q - 1$ sẽ là một ước nhỏ hơn của $d$.

::: theorem thm:totient-formula (Công thức tích)
Cho $n \ge 1$, và gọi $p_1, \dots, p_r$ là các số nguyên tố phân biệt chia hết $n$. Khi đó
$$ \varphi(n) = n \prod_{i=1}^{r} \left( 1 - \frac{1}{p_i} \right) . $$ {#eq:ie-totient}
:::

::: proof
Đặt $U = [n]$, và gọi $A_i$ là tập các bội của $p_i$ trong $[n]$. Trước hết, $m \in [n]$ nguyên tố cùng nhau với $n$ khi và chỉ khi nó không thuộc tập $A_i$ nào. Nếu $p_i \mid m$ thì $p_i$ là một ước chung lớn hơn 1 của $m$ và $n$, nên $\gcd(m, n) \ne 1$. Nếu $\gcd(m, n) = d \ge 2$ thì có một số nguyên tố $p$ chia hết $d$, nên $p$ chia hết $n$, là một trong các $p_i$, và nó chia hết $m$.

Tiếp theo, với $J \subseteq [r]$, đặt $d_J = \prod_{i \in J} p_i$, với $d_\varnothing = 1$. Một số nguyên chia hết cho mọi $p_i$ với $i \in J$ thì chia hết cho $d_J$, theo @cor:div-coprime-product áp dụng nhiều lần, vì các số nguyên tố phân biệt thì nguyên tố cùng nhau. Vậy $A_J$ là tập các bội của $d_J$ trong $[n]$. Vì $d_J$ chia hết $n$ nên có đúng $n / d_J$ bội như thế. Theo @thm:inclusion-exclusion,
$$ \varphi(n) = \sum_{J \subseteq [r]} (-1)^{\lvert J \rvert} \frac{n}{d_J} = n \sum_{J \subseteq [r]} \prod_{i \in J} \left( -\frac{1}{p_i} \right) = n \prod_{i=1}^{r} \left( 1 - \frac{1}{p_i} \right) . $$
Bước cuối cùng là khai triển tích: mỗi số hạng của khai triển chọn, từ mỗi thừa số $1 - 1/p_i$, hoặc số 1 hoặc $-1/p_i$, và tập $J$ ghi lại các thừa số mà tại đó ta chọn $-1/p_i$.
:::

::: lean thm:totient-formula
:::

Với $n = 30 = 2 \cdot 3 \cdot 5$, công thức cho $\varphi(30) = 30 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 8$. @fig:ie-totient-sieve trình bày cùng phép đếm đó dưới dạng một cái sàng: gạch bỏ các bội của từng ước nguyên tố, rồi đếm những số còn lại.

::: figure fig:ie-totient-sieve {fig=d1-totient-sieve width=0.85}
Các số từ 1 đến 30, với các bội của 2, 3 và 5 bị gạch bỏ, mỗi số nguyên tố một kiểu nét gạch riêng. Tám số còn lại, được tô màu, là các số nguyên tố cùng nhau với 30, nên $\varphi(30) = 8$. Một số có hai hoặc ba nét gạch bị gạch bỏ nhiều hơn một lần, và đó là lý do cần đến nguyên lý bao hàm và loại trừ để đếm các số bị gạch bỏ.
:::

::: example ex:ie-totient-values (Lũy thừa của số nguyên tố và các số khác)
Nếu $n = p^a$ với $p$ nguyên tố và $a \ge 1$ thì ước nguyên tố duy nhất là $p$, và $\varphi(p^a) = p^a (1 - 1/p) = p^a - p^{a-1}$, đúng như phép đếm trực tiếp ở F1 Chương 9. Vậy $\varphi(8) = 4$ và $\varphi(81) = 54$. Với $n = 100 = 2^2 \cdot 5^2$, $\varphi(100) = 100 \cdot \frac12 \cdot \frac45 = 40$.
:::

Công thức chỉ phụ thuộc vào tập các ước nguyên tố và vào $n$, không phụ thuộc vào các số mũ. Nó cho một chứng minh thứ hai của @prop:pc-phi-multiplicative: khi $\gcd(m, n) = 1$, các ước nguyên tố của $mn$ gồm các ước nguyên tố của $m$ cùng với các ước nguyên tố của $n$, và hai nhóm không có số nào chung. @exr:ie-totient-product yêu cầu bạn điền các chi tiết.

## Phương pháp sàng

Sàng Eratosthenes ở F1 Chương 9 (@alg:sieve) liệt kê các số nguyên tố không vượt quá $n$: giữ lại mỗi số chưa bị gạch, và gạch bỏ các bội lớn hơn của nó. Cùng ý tưởng đó tính được $\varphi(m)$ cho mọi $m \le n$ cùng một lúc, mà không phải phân tích từng $m$ ra thừa số. Bắt đầu với $\varphi(m) = m$, rồi nhân với $1 - 1/p$ một lần cho mỗi số nguyên tố $p$ chia hết $m$.

::: algorithm alg:totient-sieve (Sàng tính hàm phi)
Đầu vào: một số nguyên $n \ge 1$. Đầu ra: $\varphi(m)$ với $1 \le m \le n$.

1. Với mỗi $m \le n$, đặt $t(m) = m$.
2. Với $p = 2, 3, \dots, n$: nếu $t(p) = p$ thì với mỗi bội $m$ của $p$ mà $m \le n$, thay $t(m)$ bởi $t(m) - t(m)/p$.
3. Trả về $t$.
:::

::: lean alg:totient-sieve
:::

Vì sao thuật toán này đúng? Ngay trước khi xử lý $p$, ta có $t(m) = m \prod (1 - 1/q)$, với tích lấy trên các số nguyên tố $q < p$ chia hết $m$, nên $t(p) = p$ khi và chỉ khi không có số nguyên tố nào nhỏ hơn $p$ chia hết $p$, tức là khi $p$ là số nguyên tố. Khi một số nguyên tố $p$ chia hết $m$, số $t(m)$ vẫn chia hết cho $p$: nó bằng $(m / \prod q) \prod (q - 1)$, và $p$ chia hết $m / \prod q$. Vậy $t(m) - t(m)/p = t(m) (1 - 1/p)$ là một số nguyên, và các bước tính luôn chính xác. Đến cuối, mỗi ước nguyên tố của $m$ đã được dùng đúng một lần, và $t(m) = \varphi(m)$ theo @eq:ie-totient.

```go file=examples/D1/sieve/sieve.go region=totient
phi := make([]int, n+1)
for m := range phi {
    phi[m] = m
}
for p := 2; p <= n; p++ {
    if phi[p] != p {
        continue // p is not prime: a prime below p has already changed phi[p]
    }
    for m := p; m <= n; m += p {
        phi[m] -= phi[m] / p // multiply phi[m] by (1 - 1/p), exactly
    }
}
return phi
```

Các phép kiểm thử so sánh kết quả của sàng với phép đếm các $m$ có $\gcd(m, n) = 1$, với mỗi $n \le 2000$. Ví dụ của gói in ra các giá trị với $n \le 12$, như trong bảng ở trên:

```text
[1 1 2 2 4 2 6 4 6 4 10 4]
```

::: check chk:ie-totient
1. Tính $\varphi(36)$, $\varphi(49)$ và $\varphi(210)$.
2. Chứng minh rằng $\varphi(n) \le n - 2$ khi $n \ge 3$ không phải là số nguyên tố.
3. Có bao nhiêu phân số $m/60$ với $1 \le m \le 60$ ở dạng tối giản?
:::
