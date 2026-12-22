---
title: Hệ số nhị thức theo môđun một số nguyên tố
source: content/D1-discrete-mathematics/03-binomial/06-binomial-mod-p.md
source_hash: "f33e279d"
translator: agent
reviewed_by: ""
---

Tô đậm các số lẻ của tam giác Pascal và tô nhạt các số chẵn. Kết quả, @fig:sierpinski-pascal, là một hình mẫu gồm các tam giác lồng trong các tam giác. Các hàng 0 đến 3 tạo thành một tam giác nhỏ, các hàng 0 đến 7 chứa ba bản sao của nó quanh một phần giữa trống, các hàng 0 đến 15 chứa ba bản sao của hình đó, và cứ thế tiếp tục. Mục này giải thích hình mẫu đó, và phát biểu quy tắc của E. Lucas cho mỗi số theo môđun một số nguyên tố bất kỳ.

::: figure fig:sierpinski-pascal {fig=d1-sierpinski-pascal width=0.8}
Các hàng 0 đến 63 của tam giác Pascal theo môđun 2. Một số lẻ là một ô tô đậm, còn một số chẵn được để trống. Các hàng $2^j$ đến $2^{j+1} - 1$ chứa hai bản sao của các hàng 0 đến $2^j - 1$, mỗi bên một bản, với các số chẵn ở giữa. Hàng 63 toàn số lẻ, còn hàng 64, nếu vẽ thêm, sẽ chỉ có số lẻ ở hai đầu.
:::

## Hàng của một số nguyên tố

Ta dùng đồng dư theo môđun một số nguyên tố $p$ của F1 Chương 9. Hai đa thức có hệ số nguyên được gọi là đồng dư theo môđun $p$, viết $f(x) \equiv g(x) \pmod{p}$, nếu với mọi $k$, các hệ số của $x^k$ trong chúng đồng dư theo môđun $p$. Phép cộng và phép nhân bảo toàn quan hệ này, vì mỗi hệ số của $f g$ là một tổng các tích của một hệ số của $f$ với một hệ số của $g$.

::: proposition prop:bin-prime-row (Hàng của một số nguyên tố)
Cho $p$ là một số nguyên tố. Khi đó $p$ chia hết $\binom{p}{k}$ với $0 < k < p$, và do đó
$$ (1 + x)^p \equiv 1 + x^p \pmod{p} . $$
Tổng quát hơn, $(1 + x)^{p^j} \equiv 1 + x^{p^j} \pmod{p}$ với mọi $j \ge 0$.
:::

::: proof
Cho $0 < k < p$. Theo @eq:bin-factorial-formula, $\binom{p}{k}\,k!\,(p-k)! = p!$, và $p$ chia hết $p!$. Mọi thừa số của $k!$ và của $(p-k)!$ đều nhỏ hơn $p$, nên theo bổ đề Euclid, $p$ không chia hết thừa số nào trong số đó, và do đó $p$ không chia hết $k!\,(p-k)!$. Lại theo bổ đề Euclid, $p$ chia hết $\binom{p}{k}$. Khi đó @prop:bin-expansion cho $(1 + x)^p \equiv 1 + x^p$, vì mọi hệ số ở giữa đều bằng $0$ theo môđun $p$.

Với trường hợp tổng quát, ta quy nạp theo $j$; trường hợp $j = 0$ là $1 + x \equiv 1 + x$. Nếu $(1 + x)^{p^j} \equiv 1 + x^{p^j}$ thì nâng cả hai vế lên lũy thừa $p$ vẫn giữ đồng dư, và trường hợp $j = 1$ đã chứng minh ở trên, với $x^{p^j}$ thay cho $x$, cho
$$ (1 + x)^{p^{j+1}} = \bigl((1 + x)^{p^j}\bigr)^p \equiv \bigl(1 + x^{p^j}\bigr)^p \equiv 1 + x^{p^{j+1}} \pmod{p} . $$
:::

::: lean prop:bin-prime-row
:::

Hàng 7 là $1, 7, 21, 35, 35, 21, 7, 1$, và mọi số bên trong của nó đều là bội của 7. Khi chỉ số $n$ của hàng không phải là số nguyên tố, điều này không nhất thiết đúng: hàng 4 có số 6, mà 6 không chia hết cho 4.

## Tam giác theo môđun 2

::: proposition prop:pascal-mod-2 (Tam giác Pascal theo môđun 2)
Cho $j \ge 0$.

1. Các số $\binom{2^j}{k}$ với $0 < k < 2^j$ đều chẵn.
2. Mọi số $\binom{2^j - 1}{k}$ với $0 \le k \le 2^j - 1$ đều lẻ.
3. Với $0 \le r < 2^j$ và mọi $k$, $\binom{2^j + r}{k} \equiv \binom{r}{k} + \binom{r}{k - 2^j} \pmod{2}$.
:::

::: proof
Phần 1 là @prop:bin-prime-row với $p = 2$: đa thức $(1 + x)^{2^j}$ đồng dư với $1 + x^{2^j}$, nên các hệ số ở giữa của nó đều chẵn.

Với phần 2, quy tắc Pascal cho $\binom{2^j}{k} = \binom{2^j - 1}{k - 1} + \binom{2^j - 1}{k}$. Với $0 < k < 2^j$, vế trái chẵn theo phần 1, nên hai số $\binom{2^j - 1}{k-1}$ và $\binom{2^j - 1}{k}$ cùng lẻ hoặc cùng chẵn. Vậy mọi số của hàng $2^j - 1$ có cùng tính chẵn lẻ với số đầu tiên, tức là với 1.

Với phần 3, viết $(1 + x)^{2^j + r} = (1 + x)^{2^j}(1 + x)^r$. Theo phần 1, biểu thức này đồng dư theo môđun 2 với
$$ (1 + x^{2^j})(1 + x)^r = \sum_k \binom{r}{k} x^k + \sum_k \binom{r}{k} x^{k + 2^j} . $$
Hệ số của $x^k$ ở vế phải là $\binom{r}{k} + \binom{r}{k - 2^j}$, còn ở vế trái là $\binom{2^j + r}{k}$.
:::

::: lean prop:pascal-mod-2
:::

Phần 3 chính là hình mẫu của @fig:sierpinski-pascal. Vì $r < 2^j$ nên số hạng $\binom{r}{k}$ bằng 0 khi $k > r$, và số hạng $\binom{r}{k - 2^j}$ bằng 0 khi $k < 2^j$. Vậy hàng $2^j + r$ gồm hàng $r$ ở đầu trái, một bản sao của hàng $r$ ở đầu phải, và các số chẵn ở giữa. Do đó các hàng $2^j$ đến $2^{j+1} - 1$ lặp lại $2^j$ hàng đầu tiên hai lần, cạnh nhau, quanh một tam giác gồm các số chẵn.

::: corollary cor:bin-odd-entries (Các số lẻ của một hàng)
Ký hiệu $s(n)$ là số chữ số 1 trong biểu diễn nhị phân của $n$. Hàng $n$ của tam giác Pascal có đúng $2^{s(n)}$ số lẻ.
:::

::: proof
Ta dùng quy nạp mạnh theo $n$. Hàng 0 có một số, là 1, và $s(0) = 0$. Với $n \ge 1$, cho $2^j$ là lũy thừa lớn nhất của 2 thỏa mãn $2^j \le n$, và viết $n = 2^j + r$ với $0 \le r < 2^j$. Biểu diễn nhị phân của $n$ là một chữ số 1 theo sau là biểu diễn nhị phân của $r$, nên $s(n) = s(r) + 1$. Theo phần 3 của @prop:pascal-mod-2 và nhận xét sau nó, các số lẻ của hàng $n$ là các số lẻ của hàng $r$ cùng với bản sao của chúng, dịch đi $2^j$ vị trí, và hai tập này không giao nhau. Vậy hàng $n$ có số số lẻ gấp đôi hàng $r$, tức là $2 \cdot 2^{s(r)} = 2^{s(n)}$.
:::

::: lean cor:bin-odd-entries
:::

Chẳng hạn, trong hệ nhị phân $10 = 1010$, nên hàng 10 có $2^2 = 4$ số lẻ: $\binom{10}{0} = 1$, $\binom{10}{2} = 45$, $\binom{10}{8} = 45$ và $\binom{10}{10} = 1$.

## Định lý Lucas

Cùng một ý tưởng đúng với mọi số nguyên tố, và nó cho mỗi số theo môđun $p$ từ các chữ số của $n$ và $k$ trong cơ số $p$.

::: theorem thm:lucas (Định lý Lucas)
Cho $p$ là một số nguyên tố, và viết $n$ và $k$ trong cơ số $p$:
$$ n = n_0 + n_1 p + \dots + n_r p^r , \qquad k = k_0 + k_1 p + \dots + k_r p^r , $$
với mọi chữ số $n_i, k_i$ thuộc $\{0, 1, \dots, p - 1\}$. Khi đó
$$ \binom{n}{k} \equiv \binom{n_0}{k_0} \binom{n_1}{k_1} \cdots \binom{n_r}{k_r} \pmod{p} . $$
:::

::: lean thm:lucas
:::

Ta chứng minh định lý trong @exr:bin-lucas, từ @prop:bin-prime-row, như cách ta đã chứng minh phần 3 của @prop:pascal-mod-2. Một thừa số $\binom{n_i}{k_i}$ bằng 0 khi $k_i > n_i$. Vậy $p$ chia hết $\binom{n}{k}$ khi và chỉ khi có một chữ số của $k$ lớn hơn chữ số của $n$ ở cùng vị trí. Với $p = 2$, các chữ số là 0 và 1, và mỗi thừa số bằng 1 trừ khi $k_i = 1$ và $n_i = 0$. Vậy $\binom{n}{k}$ lẻ khi và chỉ khi các chữ số 1 của $k$ nằm ở những vị trí mà $n$ có chữ số 1, và có $2^{s(n)}$ số $k$ như thế; đây lại chính là @cor:bin-odd-entries.

::: example ex:bin-lucas (Hai số theo môđun 3 và 5)
Trong cơ số 3, $10 = 101_3$ và $4 = 011_3$. Chữ số ở giữa của 4 là 1, còn của 10 là 0, nên 3 chia hết $\binom{10}{4}$; thật vậy, $\binom{10}{4} = 210 = 3 \cdot 70$. Trong cơ số 5, $47 = 142_5$ và $12 = 022_5$, nên
$$ \binom{47}{12} \equiv \binom{1}{0}\binom{4}{2}\binom{2}{2} = 6 \equiv 1 \pmod{5} , $$
mà không cần tính $\binom{47}{12} = 52\,251\,400\,851$.
:::

Một chương trình áp dụng định lý theo từng chữ số. Nó cần các hệ số nhỏ $\binom{a}{b}$ theo môđun $p$ với $a, b < p$, và lấy chúng từ $p$ hàng đầu tiên của tam giác theo môđun $p$:

```go file=examples/D1/binomial/binomial.go region=lucas
small := PascalMod(p-1, p) // C(a, b) mod p for digits a, b < p
r := 1
for n > 0 || k > 0 {
    a, b := n%p, k%p
    if b > a {
        return 0 // a digit of k exceeds the digit of n
    }
    r = r * small[a][b] % p
    n, k = n/p, k/p
}
return r
```

Vòng lặp chạy một lần cho mỗi chữ số của $n$ trong cơ số $p$, nên nó cần khoảng $\log_p n$ bước, trong khi tam giác cần khoảng $n^2/2$ phép cộng để tới hàng $n$. Các phép kiểm thử so sánh hai cách tính với $p = 2, 3, 5, 7$ và mọi hàng đến 80, và kiểm tra @cor:bin-odd-entries cho mọi hàng đến 255. Gói này cũng vẽ tam giác theo môđun $p$ dưới dạng văn bản, đó là chương trình của @exr:bin-pascal-image.

::: check chk:bin-mod-p
1. $\binom{100}{37}$ là số lẻ hay số chẵn? (Trong hệ nhị phân, $100 = 1100100$ và $37 = 100101$.)
2. Hàng 31 có bao nhiêu số lẻ? Hàng 32 thì sao?
3. Dùng định lý Lucas để tìm $\binom{14}{5}$ theo môđun 3.
:::
