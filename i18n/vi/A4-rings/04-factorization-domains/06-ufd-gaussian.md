---
title: Các số nguyên Gauss
source: content/A4-rings/04-factorization-domains/06-ufd-gaussian.md
source_hash: "c76b764b"
translator: agent
reviewed_by: ""
---

Vành $\mathbb{Z}[i]$ các số nguyên Gauss là một miền Euclid (@prop:ufd-gaussian-euclidean), nên nó là một PID (@thm:ufd-euclidean-pid) và một UFD (@thm:ufd-pid-ufd). Các phần tử bất khả quy của nó là nguyên tố, và chúng là các số nguyên tố Gauss của T1. Mục này tìm tất cả các số đó. Câu trả lời phụ thuộc vào các số nguyên tố của $\mathbb{Z}$ modulo 4, và nó cho định lý Fermat về tổng của hai bình phương.

## Số nguyên tố nằm dưới một số nguyên tố Gauss

Cho $\pi$ là một số nguyên tố Gauss. Tập $(\pi) \cap \mathbb{Z}$ là một iđêan nguyên tố của $\mathbb{Z}$: nó là nghịch ảnh của iđêan nguyên tố $(\pi)$ qua phép nhúng $\mathbb{Z}$ vào $\mathbb{Z}[i]$ (@prop:rquo-image-preimage). Nó chứa $N(\pi) = \pi \bar\pi \neq 0$, nên nó bằng $p\mathbb{Z}$ với một số nguyên tố $p$. Khi đó $\pi \mid p$, nên $N(\pi) \mid N(p) = p^2$, và $N(\pi)$ bằng $p$ hoặc $p^2$. Vậy mỗi số nguyên tố Gauss chia hết đúng một số nguyên tố $p$ của $\mathbb{Z}$, và để tìm các số nguyên tố Gauss, ta phân tích mỗi $p$ trong $\mathbb{Z}[i]$.

::: proposition prop:ufd-gaussian-mod-p (Các số nguyên Gauss modulo p)
Với một số nguyên tố $p$ của $\mathbb{Z}$,
$$ \mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1) . $$
:::

::: proof
Đây là lập luận của @ex:rquo-two-steps với $p$ thay cho $3$. Đặt $J = (p, x^2 + 1)$ trong $\mathbb{Z}[x]$. Vì $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$ (@ex:rquo-integer-adjoin), định lý đẳng cấu thứ ba cho $\mathbb{Z}[x]/J \cong \mathbb{Z}[i]/(p)$. Rút gọn các hệ số modulo $p$ cho $\mathbb{Z}[x]/J \cong \mathbb{F}_p[x]/(x^2 + 1)$ theo cùng cách.
:::

::: lean prop:ufd-gaussian-mod-p
:::

Vậy $p$ là một số nguyên tố Gauss khi và chỉ khi $\mathbb{F}_p[x]/(x^2 + 1)$ là một miền nguyên (@prop:ufd-prime-ideal). Một đa thức bậc 2 trên một trường là bất khả quy khi và chỉ khi nó không có nghiệm. Nếu $x^2 + 1$ không có nghiệm trong $\mathbb{F}_p$, thương là một trường (@prop:rquo-irreducible-maximal). Nếu nó có một nghiệm $c$, thì $(x - c)(x + c) = 0$ trong thương với cả hai nhân tử khác không. Vậy $p$ vẫn nguyên tố trong $\mathbb{Z}[i]$ khi và chỉ khi $-1$ không phải là một số chính phương modulo $p$.

::: lemma lem:ufd-minus-one-square (Khi nào âm một là số chính phương)
Cho $p$ là một số nguyên tố lẻ. Khi đó $-1$ là một số chính phương modulo $p$ khi và chỉ khi $p \equiv 1 \pmod 4$.
:::

::: proof
Nếu $a^2 \equiv -1$, thì $a^4 \equiv 1$ và $a^2 \not\equiv 1$, nên $a$ có cấp 4 trong nhóm $\mathbb{F}_p^\times$ có cấp $p - 1$. Theo định lý Lagrange, $4 \mid p - 1$.

Ngược lại, cho $p = 4m + 1$. Ghép mỗi $k$ trong $1, \dots, 2m$ với $p - k \equiv -k$. Định lý Wilson (@exr:pc-wilson) cho
$$ -1 \equiv (p - 1)! = \prod_{k=1}^{2m} k (p - k) \equiv \prod_{k=1}^{2m} (-k^2) = (-1)^{2m} \bigl( (2m)! \bigr)^2 . $$
Vậy $a = (2m)!$ thỏa mãn $a^2 \equiv -1 \pmod p$.
:::

::: lean lem:ufd-minus-one-square
:::

Với $p = 13$, $m = 3$ và $6! = 720 \equiv 5 \pmod{13}$, và đúng là $5^2 = 25 \equiv -1$.

## Định lý

::: theorem thm:ufd-gaussian-primes (Các số nguyên tố Gauss)
Cho $p$ là một số nguyên tố của $\mathbb{Z}$.

1. Nếu $p = 2$, thì $2 = -i(1 + i)^2$, và $1 + i$ là một số nguyên tố Gauss.
2. Nếu $p \equiv 3 \pmod 4$, thì $p$ là một số nguyên tố Gauss.
3. Nếu $p \equiv 1 \pmod 4$, thì $p = \pi \bar\pi$ với một số nguyên tố Gauss $\pi$ có $N(\pi) = p$, và $\pi$ và $\bar\pi$ không liên kết.

Mọi số nguyên tố Gauss liên kết với đúng một số nguyên tố trong danh sách này.
:::

::: proof
Một phần tử có chuẩn nguyên tố là bất khả quy: nếu $\pi = \alpha \beta$, thì $N(\alpha) N(\beta)$ là số nguyên tố, nên $N(\alpha) = 1$ hoặc $N(\beta) = 1$, và một nhân tử khả nghịch (@prop:idom-units-norm). Điều này chứng minh phần 1, vì $N(1 + i) = 2$ và $(1 + i)^2 = 2i$.

Phần 2 suy ra từ @lem:ufd-minus-one-square và nhận xét trước nó.

Với phần 3, theo bổ đề, chọn $c$ với $p \mid c^2 + 1 = (c + i)(c - i)$. Số nguyên tố $p$ không chia hết nhân tử nào, vì $(c \pm i)/p$ có phần ảo $\pm 1/p$. Vậy $p$ không nguyên tố, và trong PID $\mathbb{Z}[i]$ nó cũng không bất khả quy. Viết $p = \alpha \beta$ với các phần tử không khả nghịch. Khi đó $N(\alpha) N(\beta) = p^2$ với cả hai chuẩn lớn hơn 1, nên $N(\alpha) = p$. Đặt $\pi = \alpha$. Khi đó $\pi$ bất khả quy, $\pi \bar\pi = N(\pi) = p$, và do đó $\beta = \bar\pi$. Nếu $\bar\pi = u \pi$ với $\pi = a + bi$, thì kiểm tra bốn phần tử khả nghịch cho $a = 0$, $b = 0$ hoặc $a = \pm b$. Khi đó $p = a^2 + b^2$ là một số chính phương hoặc là số chẵn, điều này sai.

Cuối cùng, cho $\pi$ là một số nguyên tố Gauss bất kỳ, và cho $p$ là số nguyên tố nằm dưới nó. Khi đó $\pi$ chia hết phân tích của $p$ trong danh sách, nên nó liên kết với một trong các nhân tử của phân tích đó, vì các nhân tử này là nguyên tố. Hai số nguyên tố trong danh sách có cùng $p$ và $N(\pi) = p$ là $\pi$ và $\bar\pi$, và chúng không liên kết.
:::

::: lean thm:ufd-gaussian-primes
:::

Theo ngôn ngữ của lý thuyết số đại số, $2$ *phân nhánh* trong $\mathbb{Z}[i]$, một số nguyên tố $p \equiv 3 \pmod 4$ là *trơ*, và một số nguyên tố $p \equiv 1 \pmod 4$ *tách*. @fig:ufd-split-inert cho thấy ba loại với $p < 50$, và @fig:ufd-gaussian-primes cho thấy mọi số nguyên tố Gauss có chuẩn không quá 400.

::: figure fig:ufd-split-inert {fig=a4-ufd-split-inert width=0.95}
Các số nguyên tố $p < 50$ trên ba hàng. Hàng trên: $p = 2$, phân nhánh thành $-i(1 + i)^2$. Hàng giữa: các số nguyên tố $p \equiv 1 \pmod 4$, mỗi số nằm trên hai nhân tử $a + bi$ và $a - bi$ của nó với $a > b > 0$. Hàng dưới: các số nguyên tố $p \equiv 3 \pmod 4$, vẫn là nguyên tố.
:::

::: figure fig:ufd-gaussian-primes {fig=a4-ufd-gaussian-primes width=0.8}
316 số nguyên tố Gauss có chuẩn không quá 400, vẽ thành các chấm tại các điểm $(a, b)$ ứng với $a + bi$. Các chấm trên các trục là các phần tử liên kết của các số nguyên tố $3, 7, 11, 19$ của $\mathbb{Z}$. Hình đối xứng qua phép quay một phần tư vòng (phép nhân với $i$) và qua phép phản xạ qua trục thực (phép liên hợp). Đường tròn có bán kính $20$.
:::

## Tổng của hai bình phương

::: theorem thm:ufd-two-squares (Định lý Fermat về tổng của hai bình phương)
Một số nguyên tố lẻ $p$ là tổng của hai bình phương $a^2 + b^2$ khi và chỉ khi $p \equiv 1 \pmod 4$. Khi đó cặp $\{a^2, b^2\}$ là duy nhất.
:::

::: proof
Một số chính phương bằng $0$ hoặc $1$ modulo 4, nên $a^2 + b^2 \not\equiv 3 \pmod 4$. Nếu $p \equiv 1 \pmod 4$, viết $p = \pi \bar\pi$ như trong @thm:ufd-gaussian-primes, và $\pi = a + bi$. Khi đó $p = N(\pi) = a^2 + b^2$.

Nếu đồng thời $p = c^2 + d^2$, thì $p = (c + di)(c - di)$ là một phân tích thứ hai thành các phần tử có chuẩn $p$, và các phần tử này là nguyên tố. Theo tính duy nhất của phân tích, $c + di$ liên kết với $\pi$ hoặc với $\bar\pi$. Tám phần tử liên kết $\pm a \pm bi$ và $\pm b \pm ai$ đều cho $\{c^2, d^2\} = \{a^2, b^2\}$.
:::

::: lean thm:ufd-two-squares
:::

Chứng minh cho một thuật toán. Tìm $c$ với $c^2 \equiv -1 \pmod p$. Khi đó $\gcd(p, c + i)$ là một nhân tử của $p$ có chuẩn $p$, vì một nhân tử $\pi$ của $p$ chia hết $c + i$ hoặc $c - i$, và trong trường hợp thứ hai $\bar\pi$ chia hết $c + i$. Với $p = 13$ và $c = 5$, thuật toán Euclid cho $13 = 3(5 + i) + (-2 - 3i)$ và $5 + i = (-1 + i)(-2 - 3i)$, nên $\gcd(13, 5 + i) = 2 + 3i$ sai khác một phần tử khả nghịch, và $13 = 2^2 + 3^2$. @fig:ufd-two-squares cho thấy kết quả với mọi số nguyên tố nhỏ hơn 100.

```go file=examples/A4/gaussint/primes.go region=split
x := SqrtMinusOne(p)                     // p divides x^2 + 1 = (x + i)(x - i)
pi := GCD(Int{p, 0}, Int{x, 1}).Normal() // a proper factor of p, of norm p
```

Trong mã, `x` đóng vai $c$, và `SqrtMinusOne` tìm nó dưới dạng một lũy thừa $g^{(p-1)/4}$ của một số $g$ không phải số chính phương modulo $p$.

::: figure fig:ufd-two-squares {fig=a4-ufd-two-squares width=0.95}
Các số nguyên tố $p < 100$ với $p = 2$ hoặc $p \equiv 1 \pmod 4$. Mỗi số được vẽ thành một hình vuông diện tích $p$ dựng trên cạnh huyền của một tam giác vuông có các cạnh góc vuông $a$ và $b$, trong đó $p = a^2 + b^2$, như trong định lý Pythagore.
:::

## Phân tích một số nguyên Gauss

Để phân tích $z \neq 0$, hãy phân tích chuẩn của nó trong $\mathbb{Z}$. Mỗi số nguyên tố Gauss $\pi \mid z$ chia hết $N(z)$, nên nó nằm trên một số nguyên tố $p \mid N(z)$. Với mỗi $p$ như vậy, định lý liệt kê các số nguyên tố Gauss nằm trên $p$, và ta chia $z$ cho mỗi số đó nhiều lần nhất có thể. Phần còn lại là một phần tử khả nghịch.

::: algorithm alg:ufd-gaussian-factor (Phân tích trong Z[i])
1. phân tích $N(z)$ trong $\mathbb{Z}$
2. với mỗi số nguyên tố $p$ chia hết $N(z)$
3. | liệt kê các số nguyên tố Gauss nằm trên $p$ theo @thm:ufd-gaussian-primes
4. | với mỗi $\pi$ trong danh sách, chia $z$ cho $\pi$ chừng nào $\pi \mid z$, và ghi lại số mũ
5. trả về phần tử khả nghịch $z$ và các số nguyên tố đã ghi cùng số mũ của chúng
:::

```go file=examples/A4/gaussint/primes.go region=above
switch {
case p == 2:
    return []Int{{1, 1}} // 2 = -i (1 + i)^2: 2 ramifies
case p%4 == 3:
    return []Int{{p, 0}} // p stays prime, and N(p) = p^2
}
pi := SplitPrime(p) // p = 1 mod 4 splits: p = pi times its conjugate
return []Int{pi, pi.Conj().Normal()}
```

Chẳng hạn, $N(11 + 3i) = 130 = 2 \cdot 5 \cdot 13$, và
$$ 11 + 3i = -i \, (1 + i)(2 + i)(3 + 2i) . $$
Nhân tử nằm trên $5$ là $2 + i$, không phải $2 - i$, và nhân tử nằm trên $13$ là $3 + 2i$, không phải $2 + 3i$: phép chia cho biết đó là nhân tử nào. Các phép thử của gói kiểm tra rằng tích các nhân tử cho lại $z$ với mọi $z = a + bi$ với $|a|, |b| \leq 60$, và rằng mỗi nhân tử là nguyên tố theo định nghĩa với các chuẩn nhỏ.

::: check chk:ufd-gaussian
1. Phân tích $5$, $7$ và $13$ trong $\mathbb{Z}[i]$.
2. $4 + i$ có phải là một số nguyên tố Gauss không? $6$ thì sao?
3. Phân tích $3 + 4i$ trong $\mathbb{Z}[i]$.
4. Viết $29$ thành tổng của hai bình phương, và tìm hai số nguyên tố Gauss nằm trên nó.
:::
