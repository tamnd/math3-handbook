---
title: Không gian hàm và không gian dãy
source: content/N7-functional-analysis/01-banach-spaces/01-bsp-examples.md
source_hash: "e476ef5d"
translator: agent
reviewed_by: ""
---

Một [[normed-space|không gian định chuẩn]] là một không gian vectơ $X$ với một chuẩn $\lVert \cdot \rVert$ (@def:nsp-normed-space). Chuẩn cho khoảng cách $\lVert x - y \rVert$, và cùng với nó là giới hạn, tính liên tục và dãy Cauchy. Mục này liệt kê các không gian định chuẩn của cuốn sách.

## Hàm trên một khoảng

Ví dụ đầu tiên là $C[0, 1]$, các hàm liên tục trên $[0, 1]$ với chuẩn sup $\lVert f \rVert_\infty = \max_{0 \le x \le 1} |f(x)|$. Hội tụ theo chuẩn này là hội tụ đều. G1, Chương 12 đã hứa rằng $C(K)$ với chuẩn này là ví dụ cơ bản của cuốn sách này, với mỗi không gian compact $K$.

Cùng các hàm đó cũng có các chuẩn $\lVert f \rVert_1 = \int_0^1 |f|$ và $\lVert f \rVert_2 = \big( \int_0^1 |f|^2 \big)^{1/2}$ ở phần mở đầu. Chúng đo một độ chênh bằng diện tích, không phải bằng chiều cao. Một gai cao và mảnh có chuẩn sup lớn và chuẩn $\lVert \cdot \rVert_1$ nhỏ, nên các chuẩn này cho các giới hạn khác nhau. N6 bổ sung đầy đủ các hàm liên tục theo $\lVert \cdot \rVert_p$ thành không gian $L^p[0, 1]$, và với mỗi độ đo $\mu$, N6 cho không gian Banach $L^p(\mu)$ với $1 \le p \le \infty$.

## Dãy

Với $1 \le p < \infty$, $\ell^p$ là không gian các dãy thực $x = (x_1, x_2, \ldots)$ với
$$ \lVert x \rVert_p = \Big( \sum_{k = 1}^\infty |x_k|^p \Big)^{1/p} < \infty , $$
và $\ell^\infty$ là không gian các dãy bị chặn với $\lVert x \rVert_\infty = \sup_k |x_k|$. Không gian $\ell^p$ là $L^p$ của độ đo đếm trên $\mathbb{N}$, và bất đẳng thức Minkowski là bất đẳng thức tam giác của nó. Ba không gian con của $\ell^\infty$ có tên riêng:

- $c$, các dãy hội tụ;
- $c_0$, các dãy với $x_k \to 0$, tức **không gian các dãy dần về 0**;
- $c_{00}$, các dãy chỉ có hữu hạn số hạng khác $0$.

Cả ba đều có chuẩn $\lVert \cdot \rVert_\infty$. Vectơ đơn vị $e_n$ có $1$ ở vị trí $n$ và $0$ ở các vị trí khác, và $c_{00}$ là bao tuyến tính của các $e_n$.

::: example ex:bsp-inclusions (Các không gian dãy xếp thành hàng)
Với $1 \le p < r \le \infty$, phần 2 của @prop:lsp-inclusions cho $\lVert x \rVert_r \le \lVert x \rVert_p$, nên $\ell^p \subseteq \ell^r$. Một dãy thuộc $\ell^p$ với $p < \infty$ dần về $0$. Vậy
$$ c_{00} \subseteq \ell^1 \subseteq \ell^p \subseteq \ell^r \subseteq c_0 \subseteq c \subseteq \ell^\infty \qquad (1 < p < r < \infty) . $$
Mỗi bao hàm đều ngặt. Dãy $x_k = k^{-1/2}$ thuộc $\ell^3$, vì $\sum k^{-3/2}$ hội tụ, nhưng không thuộc $\ell^2$, vì $\sum k^{-1}$ phân kỳ. Tương tự, $x_k = k^{-1/p}$ thuộc $\ell^r$ nhưng không thuộc $\ell^p$. Dãy $(1, 1, \ldots)$ thuộc $c$ nhưng không thuộc $c_0$, và $((-1)^k)$ thuộc $\ell^\infty$ nhưng không thuộc $c$.
:::

@fig:bsp-unit-balls cho thấy các hình cầu đơn vị $\{\lVert x \rVert_p \le 1\}$ trong mặt phẳng $\mathbb{R}^2$. Chúng lớn dần theo $p$, như bất đẳng thức $\lVert x \rVert_r \le \lVert x \rVert_p$ nói. Tất cả đều lồi, vì một chuẩn thỏa mãn bất đẳng thức tam giác. Hình dạng của chúng khác nhau: các hình cầu với $p = 1$ và $p = \infty$ có góc và cạnh phẳng, còn các hình cầu với $1 < p < \infty$ không có góc cũng không có cạnh phẳng. @sec:bsp-convexity chứng tỏ rằng các cạnh phẳng quyết định các câu hỏi về điểm gần nhất.

::: figure fig:bsp-unit-balls {fig=n7-bsp-unit-balls width=0.55}
Các mặt cầu đơn vị $|x_1|^p + |x_2|^p = 1$ trong mặt phẳng với $p = 1, 1.5, 2, 4$ và hình vuông $\max(|x_1|, |x_2|) = 1$ với $p = \infty$. Các chấm là các điểm $(t, t)$ với $t = 2^{-1/p}$, chúng dịch ra ngoài khi $p$ tăng.
:::

Với $p$ lớn, các lũy thừa $|x_k|^p$ trong định nghĩa của $\lVert x \rVert_p$ bị tràn số trên máy tính, mặc dù bản thân chuẩn thì nhỏ. Cách khắc phục là chia cho phần tử lớn nhất trước.

::: algorithm alg:bsp-pnorm (Chuẩn trong $\ell^p$ của một dãy hữu hạn)
1. cho $x_1, \dots, x_n$ và $1 \le p \le \infty$
2. đặt $m = \max_k |x_k|$
3. nếu $m = 0$ hoặc $p = \infty$, trả về $m$
4. đặt $s = \sum_k (|x_k|/m)^p$
5. trả về $m \, s^{1/p}$
:::

Mỗi $|x_k|/m$ nằm trong $[0, 1]$, và một trong số chúng bằng $1$, nên $1 \le s \le n$ và không bước nào bị tràn số.

```go file=examples/N7/normspace/normspace.go region=pnorm
m := 0.0
for _, v := range x {
    m = math.Max(m, math.Abs(v))
}
if m == 0 || math.IsInf(p, 1) {
    return m
}
s := 0.0
for _, v := range x {
    s += math.Pow(math.Abs(v)/m, p)
}
return m * math.Pow(s, 1/p)
```

Các phép thử kiểm tra $\lVert (3, 4) \rVert_1 = 7$ và $\lVert (3, 4) \rVert_2 = 5$, và kiểm tra rằng $p = 1000$ cho một số gần $4$ mà không bị tràn số.

## Bốn toán tử và kế hoạch

Cuốn sách có bốn toán tử được dùng xuyên suốt: toán tử Volterra $V$, phép dịch phải $S$, toán tử nhân $M$ và toán tử $K$ của dây. Chúng tác động trên $L^2[0, 1]$ và trên $\ell^2$, hai không gian của mục này. Chương 3 tính chuẩn của chúng.

Kế hoạch của chương như sau. @sec:bsp-complete chứng minh rằng các không gian ở trên là đầy đủ. @sec:bsp-finite-dim nhắc lại những gì số chiều hữu hạn cho ta. @sec:bsp-quotient dựng thương và phần bù, @sec:bsp-convexity nghiên cứu hình dạng của hình cầu đơn vị, @sec:bsp-bases nghiên cứu cơ sở, và @sec:bsp-isomorphism so sánh các không gian bằng đẳng cấu.

::: check chk:bsp-examples
1. Hãy tìm $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$ với $x = (2^{-k})_{k \ge 1}$.
2. Hãy cho một dãy thuộc $\ell^2$ nhưng không thuộc $\ell^1$.
3. Hãy tìm $\lVert f \rVert_\infty$ và $\lVert f \rVert_1$ với $f(x) = \max(0, 1 - nx)$ trên $[0, 1]$. Điều gì xảy ra khi $n \to \infty$?
:::
