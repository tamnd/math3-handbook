---
title: Tính khả tích đều
source: content/P3-probability-theory/02-expectation-integral/04-pexp-ui.md
source_hash: "48228f7d"
translator: agent
reviewed_by: ""
---

Mục trước đã đo khối lượng nằm trên một mức $K$. Với một biến khả tích, khối lượng này tiến tới $0$ khi $K$ tăng. Với một họ, ta đòi hỏi nó tiến tới $0$ với cùng một tốc độ cho mọi phần tử của họ. Một mô phỏng tính các kỳ vọng đuôi và cho thấy ba khả năng có thể xảy ra.

::: example ex:pexp-ui-three-families (Kỳ vọng đuôi của ba họ)
Xét ba họ có chỉ số $n \ge 1$: các gai $n \, \mathbf{1}\{U < 1/n\}$, các gai nhỏ hơn $\sqrt{n} \, \mathbf{1}\{U < 1/n\}$, và các biến Pareto với $\mathbb{P}(X_n > x) = x^{-a}$ khi $x \ge 1$, trong đó $a = 1 + 1/n$. Với $n = 1, 2, 4, \ldots, 1024$, chương trình rút $200\,000$ giá trị của $X_n$ với các hạt giống $10$, $11$ và $12$, rồi lấy kỳ vọng đuôi lớn nhất $\mathbb{E}[|X_n| \mathbf{1}\{|X_n| > K\}]$ theo $n$. Các giá trị chính xác nằm trong ngoặc.

| $K$ | gai | gai nhỏ hơn | Pareto |
| --- | --- | --- | --- |
| $1$ | $1.019$ ($1$) | $0.706$ ($0.707$) | $16.210$ ($1025.0$) |
| $4$ | $1.019$ ($1$) | $0.176$ ($0.177$) | $14.819$ ($1023.6$) |
| $16$ | $1.019$ ($1$) | $0.045$ ($0.044$) | $13.443$ ($1022.2$) |
| $64$ | $1.019$ ($1$) | $0.000$ ($0$) | $12.072$ ($1020.8$) |

Với các gai, kỳ vọng đuôi của $X_n$ bằng $1$ ngay khi $n > K$, nên giá trị lớn nhất luôn bằng $1$. Với các gai nhỏ hơn, nó bằng $1/\sqrt{n}$ ngay khi $\sqrt{n} > K$, và giá trị lớn nhất giảm như $1/K$. Biến Pareto có kỳ vọng $a/(a - 1) = n + 1$, và kỳ vọng đuôi của nó tại $K \ge 1$ là $(n + 1) K^{-1/n}$, gần $1025$ khi $n = 1024$. Mô phỏng chỉ thấy một phần nhỏ của giá trị này, như @pit:pexp-ui-simulation giải thích.
:::

## Định nghĩa và một phép kiểm tra

Một họ $(X_i)_{i \in I}$ các biến ngẫu nhiên là khả tích đều khi
$$ \lim_{K \to \infty} \, \sup_{i \in I} \, \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] = 0 . $$ {#eq:pexp-ui}
Đây là định nghĩa của N6 (@def:mct-uniformly-integrable) trên một không gian xác suất. Họ thứ nhất của @ex:pexp-ui-three-families không khả tích đều, họ thứ hai khả tích đều, còn họ thứ ba thì không. @fig:pexp-ui vẽ kỳ vọng đuôi lớn nhất theo $K$.

::: figure fig:pexp-ui {fig=p3-pexp-ui width=0.8}
Kỳ vọng đuôi lớn nhất $\sup_n \mathbb{E}[|X_n| \mathbf{1}\{|X_n| > K\}]$ theo mức $K$. Với các gai $n \, \mathbf{1}\{U < 1/n\}$, nó luôn bằng $1$. Với các gai nhỏ hơn $\sqrt{n} \, \mathbf{1}\{U < 1/n\}$, nó giảm như $1/K$. Với một biến mũ, nó bằng $(K + 1) e^{-K}$. Các chấm là các giá trị mô phỏng của @ex:pexp-ui-three-families.
:::

::: algorithm alg:pexp-ui-tail (Kỳ vọng đuôi thực nghiệm)
Đầu vào: một mẫu $x_1, \ldots, x_m$ của một biến ngẫu nhiên $X$ và một mức $K \ge 0$.

1. Đặt $s = 0$.
2. Với mỗi $j$ từ $1$ đến $m$: nếu $|x_j| > K$, cộng $|x_j|$ vào $s$.
3. Trả về $s / m$, ước lượng của $\mathbb{E}[|X| \mathbf{1}\{|X| > K\}]$.

Để kiểm tra một họ, chạy thuật toán cho mỗi phần tử và mỗi mức, rồi lấy giá trị lớn nhất theo các phần tử.
:::

```go file=examples/P3/integrability/integrability.go region=uitail
s := 0.0
for _, x := range xs {
    if a := math.Abs(x); a > k {
        s += a
    }
}
return s / float64(len(xs))
```

Gói chương trình tính mọi mức trong một lượt duyệt qua các giá trị tuyệt đối đã sắp xếp, bằng các tổng của những giá trị lớn nhất. Cách này cho cùng các con số như thuật toán.

::: pitfall pit:pexp-ui-simulation (Một mô phỏng không thấy được đuôi nặng)
Biến Pareto với $n = 1024$ có kỳ vọng $1025$, nhưng một nửa kỳ vọng này đến từ các giá trị lớn hơn $2^{1024}$, khoảng $10^{308}$, và xác suất để gặp các giá trị đó là $2^{-1025}$. Không có mẫu nào với cỡ dùng được trong thực tế chứa một giá trị như vậy, nên trung bình mẫu nhỏ hơn rất nhiều so với kỳ vọng. Kỳ vọng đuôi thực nghiệm là một phép kiểm tra tốt cho một họ mà lý thuyết đã cho ta lý do để tin, nhưng nó không phải là một chứng minh. Một kết quả về tính khả tích đều phải đến từ một đánh giá chặn, như trong các mệnh đề dưới đây.
:::

## Hai dạng tương đương

Định nghĩa @eq:pexp-ui dùng các giá trị lớn của mỗi $X_i$. Một dạng tương đương dùng các biến cố nhỏ thay cho chúng, và dạng này thường dễ kiểm tra hơn.

::: proposition prop:pexp-ui-forms (Hai dạng của tính khả tích đều)
Một họ $(X_i)_{i \in I}$ khả tích đều khi và chỉ khi cả hai điều sau đều đúng:

1. họ bị chặn trong $L^1$: $\sup_i \mathbb{E}|X_i| < \infty$;
2. họ liên tục tuyệt đối đều: với mỗi $\varepsilon > 0$ có $\delta > 0$ sao cho $\mathbb{P}(A) < \delta$ kéo theo $\mathbb{E}\big[|X_i| \mathbf{1}_A\big] < \varepsilon$ với mọi $i$.
:::

::: proof
Giả sử họ khả tích đều. Với mỗi biến cố $A$, mỗi $i$ và mỗi $K$,
$$ \mathbb{E}\big[|X_i| \mathbf{1}_A\big] \le K \, \mathbb{P}(A) + \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] . $$
Với $A = \Omega$ và một $K$ mà tại đó cận trên đúng của các kỳ vọng đuôi không vượt quá $1$, bất đẳng thức này cho phần 1. Với phần 2, chọn $K$ sao cho mọi kỳ vọng đuôi đều nhỏ hơn $\varepsilon / 2$, và đặt $\delta = \varepsilon / (2K)$.

Ngược lại, giả sử có 1 và 2, và đặt $C = \sup_i \mathbb{E}|X_i|$. Cố định $\varepsilon > 0$ và lấy $\delta$ từ phần 2. Theo bất đẳng thức Markov, $\mathbb{P}(|X_i| > K) \le C / K < \delta$ với mọi $i$ khi $K > C / \delta$. Khi đó phần 2 với $A = \{|X_i| > K\}$ cho một kỳ vọng đuôi nhỏ hơn $\varepsilon$ với mọi $i$.
:::

Phần 1 không đủ nếu thiếu phần 2: các gai có $\mathbb{E}|X_n| = 1$ với mọi $n$. Phần 2 không đúng với chúng, vì $A = \{U < 1/n\}$ có xác suất $1/n$ và $\mathbb{E}[X_n \mathbf{1}_A] = 1$.

## Các điều kiện đủ

Ba điều kiện đơn giản bảo đảm tính khả tích đều. Hai điều kiện đầu giải thích vì sao các gai nhỏ hơn vượt qua phép kiểm tra còn các gai thì không.

::: proposition prop:pexp-bounded-lp-ui (Các điều kiện đủ cho tính khả tích đều)
1. Một họ hữu hạn các biến ngẫu nhiên khả tích là khả tích đều.
2. Nếu $|X_i| \le Y$ với mọi $i$ và $\mathbb{E}[Y] < \infty$ thì $(X_i)$ khả tích đều.
3. Nếu $\sup_i \mathbb{E}|X_i|^p < \infty$ với một $p > 1$ nào đó thì $(X_i)$ khả tích đều.
:::

::: proof
Với một biến khả tích $Y$, ta có $Y \mathbf{1}\{Y > K\} \to 0$ hầu chắc chắn khi $K \to \infty$, và biến này bị chặn bởi $Y$, nên $\mathbb{E}[Y \mathbf{1}\{Y > K\}] \to 0$ theo định lý hội tụ bị chặn. Lấy giá trị lớn nhất trên họ hữu hạn, ta được phần 1. Với phần 2, $|X_i| \mathbf{1}\{|X_i| > K\} \le Y \mathbf{1}\{Y > K\}$, nên mỗi kỳ vọng đuôi không vượt quá kỳ vọng đuôi của $Y$. Với phần 3, trên biến cố $\{|X_i| > K\}$ ta có $|X_i| \le |X_i|^p / K^{p - 1}$, nên
$$ \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] \le \frac{\sup_j \mathbb{E}|X_j|^p}{K^{p - 1}} \to 0 . $$
:::

Các gai nhỏ hơn có $\mathbb{E}[X_n^2] = n \cdot \frac1n = 1$, nên phần 3 áp dụng được với $p = 2$, và chặn nhận được là $1/K$, đúng tốc độ trong @fig:pexp-ui. Các gai chỉ bị chặn trong $L^1$, và $p = 1$ là không đủ.

## Tiêu chuẩn de la Vallée Poussin

Phần 3 thay $|x|^p$ bằng một hàm tăng nhanh hơn $|x|$. Mọi hàm như vậy đều dùng được, và với một họ khả tích đều thì luôn có một hàm như vậy. Đó là **tiêu chuẩn de la Vallée Poussin**.

::: theorem thm:pexp-vallee-poussin (Tiêu chuẩn de la Vallée Poussin)
Một họ $(X_i)_{i \in I}$ khả tích đều khi và chỉ khi có một hàm $G : [0, \infty) \to [0, \infty)$ với $G(x)/x \to \infty$ khi $x \to \infty$ và
$$ \sup_{i \in I} \mathbb{E}\big[G(|X_i|)\big] < \infty . $$
Có thể chọn hàm $G$ lồi và không giảm.
:::

::: proof
Ta chứng minh chiều “nếu”. Chiều “chỉ nếu”, với một $G$ lồi, là @exr:pexp-vallee-poussin-converse. Đặt $C = \sup_i \mathbb{E}[G(|X_i|)]$ và cố định $M > 0$. Chọn $K$ sao cho $G(x) \ge M x$ với mọi $x > K$. Trên biến cố $\{|X_i| > K\}$ ta có $|X_i| \le G(|X_i|)/M$, nên
$$ \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] \le \frac{\mathbb{E}[G(|X_i|)]}{M} \le \frac{C}{M} $$
với mọi $i$. Vì $M$ tùy ý, các kỳ vọng đuôi tiến tới $0$ một cách đều.
:::

@fig:pexp-vallee-poussin minh họa phép kiểm tra này cho hai họ gai. Với $G(x) = x \log(1 + x)$, các gai $n \, \mathbf{1}\{U < 1/n\}$ cho $\mathbb{E}[G(X_n)] = \log(1 + n)$, không bị chặn. Tiêu chuẩn còn nói nhiều hơn thế: không có hàm $G$ nào với $G(x)/x \to \infty$ cho các trung bình bị chặn trên họ này. Các gai nhỏ hơn vượt qua phép kiểm tra với $G(x) = x^2$.

::: figure fig:pexp-vallee-poussin {fig=p3-pexp-vallee-poussin width=1.0 panels=2}
Tiêu chuẩn de la Vallée Poussin. (a) Hai hàm thử $G(x) = x \log(1 + x)$ và $G(x) = x^2$ nằm trên đường thẳng $y = x$, với $G(x)/x \to \infty$. (b) Các trung bình $\mathbb{E}[G(X_n)]$ theo $n$: $\log(1 + n)$ với các gai $n \, \mathbf{1}\{U < 1/n\}$ và $G(x) = x \log(1 + x)$, đại lượng này tăng dần, và $1$ với các gai nhỏ hơn $\sqrt{n} \, \mathbf{1}\{U < 1/n\}$ và $G(x) = x^2$.
:::

Tiêu chuẩn cho thấy tính khả tích đều đòi hỏi nhiều hơn một chút so với một chặn của kỳ vọng, và ít hơn một chút so với một chặn của một mômen bậc cao hơn. Một họ với $\sup_n \mathbb{E}[|X_n| \log(1 + |X_n|)] < \infty$ là khả tích đều, nhưng vẫn có thể có $\sup_n \mathbb{E}|X_n|^p = \infty$ với mọi $p > 1$.

::: check chk:pexp-ui
1. Họ $X_n = \log(n) \, \mathbf{1}\{U < 1/n\}$, $n \ge 2$, có khả tích đều không? Bạn dùng mệnh đề nào?
2. Cho $X_n$ có phân phối chuẩn với kỳ vọng $0$ và phương sai $\sigma_n^2 \le 4$. Hãy chứng minh rằng $(X_n)$ khả tích đều.
3. Hãy tìm $\delta$ trong phần 2 của @prop:pexp-ui-forms cho một biến $X$ với $|X| \le 3$.
:::
