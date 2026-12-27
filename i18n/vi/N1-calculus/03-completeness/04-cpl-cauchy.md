---
title: Dãy Cauchy
source: content/N1-calculus/03-completeness/04-cpl-cauchy.md
source_hash: "e943144d"
translator: agent
reviewed_by: ""
---

Để chứng minh $a_n \to L$ từ định nghĩa, bạn cần biết số $L$. Nhưng thường thì ta không có nó. Các tổng riêng của $\sum 1/k^2$ hội tụ, nhưng giới hạn $\pi^2/6$ của chúng được tìm ra một thế kỷ sau khi người ta biết rằng chúng hội tụ. Ý tưởng của Cauchy là so các số hạng với nhau thay vì so với một giới hạn: một dãy hội tụ có các số hạng tiến lại gần nhau.

::: definition def:cauchy-sequence (Dãy Cauchy)
Dãy $(a_n)$ là một **dãy Cauchy** nếu với mọi $\varepsilon > 0$ có một $N$ sao cho
$$ \lvert a_m - a_n \rvert < \varepsilon \quad \text{với mọi } m, n \ge N . $$
:::

::: lean def:cauchy-sequence
:::

Nói bằng lời: từ một chỉ số nào đó trở đi, hai số hạng bất kỳ cách nhau ít hơn $\varepsilon$. Định nghĩa không nhắc đến giới hạn. Nó chỉ nói về các số hạng, nên bạn kiểm tra được nó từ chính dãy bạn có. @fig:cpl-cauchy-tail minh họa điều kiện này cho các tổng riêng $s_n = 1 - \tfrac12 + \tfrac13 - \dots \pm \tfrac1n$ của chuỗi điều hòa đan dấu.

::: figure fig:cpl-cauchy-tail {fig=n1-cauchy-tail width=1}
Các tổng riêng $s_n$ của $1 - \tfrac12 + \tfrac13 - \tfrac14 + \dots$ với $n = 1, \dots, 30$. Với $\varepsilon = 1/10$ và $N = 10$, mọi số hạng từ $s_{10} \approx 0.6456$ trở đi đều nằm giữa $s_{10}$ và $s_{11} \approx 0.7365$, trong một dải có độ cao $1/11 < \varepsilon$. Vậy hai số hạng bất kỳ của phần đuôi khác nhau ít hơn $\varepsilon$, và hình vẽ không cần đến giới hạn để cho thấy điều đó.
:::

Các tổng trong hình đi lên, đi xuống theo các bước $\tfrac1{11}, \tfrac1{12}, \tfrac1{13}, \dots$, và mỗi bước đi ngược lại một phần của bước trước. Điều đó giữ phần đuôi từ $s_{10}$ trở đi trong dải. Chương 4 chứng minh điều này cho mọi chuỗi đan dấu có các số hạng giảm.

## Dãy Cauchy và dãy hội tụ

::: proposition prop:cpl-convergent-cauchy (Dãy hội tụ là dãy Cauchy)
Mọi dãy hội tụ đều là dãy Cauchy.
:::

::: proof
Giả sử $a_n \to L$ và cho $\varepsilon > 0$. Lấy $N$ sao cho $\lvert a_n - L \rvert < \varepsilon/2$ với mọi $n \ge N$. Với $m, n \ge N$, bất đẳng thức tam giác (@thm:reals-triangle) cho
$$ \lvert a_m - a_n \rvert \le \lvert a_m - L \rvert + \lvert L - a_n \rvert < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$
:::

::: lean prop:cpl-convergent-cauchy
:::

::: proposition prop:cpl-cauchy-bounded (Dãy Cauchy thì bị chặn)
Mọi dãy Cauchy đều bị chặn.
:::

::: proof
Lấy $\varepsilon = 1$ trong định nghĩa. Có một $N$ sao cho $\lvert a_n - a_N \rvert < 1$ với mọi $n \ge N$, nên $\lvert a_n \rvert < \lvert a_N \rvert + 1$ với các $n$ này. Khi đó $\lvert a_n \rvert \le \max\{ \lvert a_1 \rvert, \dots, \lvert a_{N-1} \rvert, \lvert a_N \rvert + 1 \}$ với mọi $n$.
:::

::: lean prop:cpl-cauchy-bounded
:::

Chiều ngược lại của @prop:cpl-convergent-cauchy là kết quả chính của mục này. Nó cần đến tính đầy đủ.

::: theorem thm:cauchy-criterion (Tiêu chuẩn Cauchy)
Một dãy số thực hội tụ khi và chỉ khi nó là dãy Cauchy.
:::

::: proof
Một chiều là @prop:cpl-convergent-cauchy. Với chiều còn lại, cho $(a_n)$ là một dãy Cauchy. Theo @prop:cpl-cauchy-bounded nó bị chặn, nên theo @thm:bolzano-weierstrass nó có một dãy con với $a_{n_k} \to x$ với một $x$ nào đó. Ta chứng minh cả dãy dần tới $x$.

Cho $\varepsilon > 0$. Lấy $N$ sao cho $\lvert a_m - a_n \rvert < \varepsilon/2$ với mọi $m, n \ge N$, và lấy $K$ sao cho $\lvert a_{n_k} - x \rvert < \varepsilon/2$ với mọi $k \ge K$. Chọn một $k \ge \max\{K, N\}$; khi đó $n_k \ge k \ge N$ theo @eq:cpl-nk-ge-k. Với mọi $n \ge N$,
$$ \lvert a_n - x \rvert \le \lvert a_n - a_{n_k} \rvert + \lvert a_{n_k} - x \rvert < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$
:::

::: lean thm:cauchy-criterion
:::

Chứng minh này cho thấy một khuôn mẫu sẽ còn gặp lại nhiều lần: một dãy Cauchy có một dãy con hội tụ thì hội tụ, và hội tụ về cùng giới hạn đó. Các số hạng của dãy gần các số hạng của dãy con, và các số hạng này gần $x$.

## Dùng tiêu chuẩn

::: example ex:cpl-squares-cauchy (Các tổng của 1/k² lập thành một dãy Cauchy)
Cho $s_n = \sum_{k=1}^{n} 1/k^2$. Với $k \ge 2$, ta có $1/k^2 < 1/(k(k-1)) = 1/(k-1) - 1/k$. Vậy với $m > n$, tổng rút gọn được:
$$ 0 < s_m - s_n = \sum_{k=n+1}^{m} \frac{1}{k^2} < \sum_{k=n+1}^{m} \Bigl( \frac{1}{k-1} - \frac{1}{k} \Bigr) = \frac{1}{n} - \frac{1}{m} < \frac{1}{n} . $$
Cho trước $\varepsilon > 0$, lấy $N > 1/\varepsilon$. Khi đó $\lvert s_m - s_n \rvert < 1/N < \varepsilon$ với $m > n \ge N$. Vậy $(s_n)$ là một dãy Cauchy và hội tụ theo @thm:cauchy-criterion. Chứng minh này cho biết $s_n$ xấp xỉ giới hạn với sai số không quá $1/n$, mà không cần biết giới hạn đó.
:::

::: example ex:cpl-harmonic-not-cauchy (Các tổng điều hòa không phải là dãy Cauchy)
Cho $h_n = 1 + \tfrac12 + \dots + \tfrac1n$. Tổng $h_{2n} - h_n$ có $n$ số hạng, mỗi số hạng ít nhất bằng $1/(2n)$, nên
$$ h_{2n} - h_n = \frac{1}{n+1} + \frac{1}{n+2} + \dots + \frac{1}{2n} \ge n \cdot \frac{1}{2n} = \frac12 . $$
Với $\varepsilon = \tfrac12$, không có $N$ nào thỏa, vì $m = 2N$ và $n = N$ cho $\lvert h_m - h_n \rvert \ge \tfrac12$. Vậy $(h_n)$ không phải là dãy Cauchy, và nó phân kỳ. Dãy này tăng, nên nó dần tới $\infty$ theo @cor:cpl-monotone-infinity.
:::

::: pitfall pit:cpl-steps-to-zero (Bước nhỏ thôi chưa đủ)
Định nghĩa so sánh mọi cặp $m, n \ge N$, không chỉ các số hạng liền kề. Trong @ex:cpl-harmonic-not-cauchy, các bước $h_{n+1} - h_n = 1/(n+1)$ dần tới 0, nhưng dãy phân kỳ. Điều tương tự xảy ra với $a_n = \sqrt{n}$, trong đó $a_{n+1} - a_n = 1/(\sqrt{n+1} + \sqrt{n}) \to 0$.
:::

Các bước nhỏ là đủ khi chúng giảm nhanh. Tiêu chuẩn sau áp dụng cho nhiều dãy cho bởi hệ thức truy hồi.

::: proposition prop:cpl-geometric-steps (Bước giảm theo cấp số nhân cho một dãy Cauchy)
Nếu $C \ge 0$, $0 \le r < 1$ và $\lvert a_{n+1} - a_n \rvert \le C r^n$ với mọi $n$, thì $(a_n)$ là một dãy Cauchy. Giới hạn $L$ của nó thỏa $\lvert a_n - L \rvert \le C r^n / (1 - r)$.
:::

::: proof
Với $m > n$, bất đẳng thức tam giác và công thức tổng của cấp số nhân cho
$$ \lvert a_m - a_n \rvert \le \sum_{k=n}^{m-1} \lvert a_{k+1} - a_k \rvert \le C (r^n + r^{n+1} + \dots + r^{m-1}) < \frac{C r^n}{1 - r} . $$
Vì $r^n \to 0$ (@prop:geometric-sequence-limit), vế phải nhỏ hơn $\varepsilon$ với mọi $n \ge N$, với một $N$ thích hợp. Cho $m \to \infty$ trong $\lvert a_m - a_n \rvert \le C r^n / (1 - r)$ và dùng @prop:limit-preserves-le, ta được đánh giá cho $L$.
:::

::: lean prop:cpl-geometric-steps
:::

## Tiêu chuẩn không đúng trong tập số hữu tỉ

Định nghĩa dãy Cauchy có nghĩa trong $\mathbb{Q}$, vì nó chỉ dùng hiệu và giá trị tuyệt đối. Dãy Heron $2, \tfrac32, \tfrac{17}{12}, \tfrac{577}{408}, \dots$ của @sec:cpl-monotone là một dãy số hữu tỉ. Nó hội tụ trong $\mathbb{R}$, nên theo @prop:cpl-convergent-cauchy nó là một dãy Cauchy. Nhưng giới hạn $\sqrt{2}$ của nó không phải là số hữu tỉ, nên trong $\mathbb{Q}$ nó là một dãy Cauchy không hội tụ. Tiêu chuẩn Cauchy là thêm một dạng nữa của tính đầy đủ. @exr:cpl-cauchy-implies-complete chỉ ra rằng, khi có tính chất Archimedes, nó kéo theo tiên đề đầy đủ.

Chương 1 đã gặp ý tưởng này ở @sec:constructions-of-r: Cantor và Méray xây dựng $\mathbb{R}$ từ các dãy Cauchy số hữu tỉ, và ở đó tính đầy đủ trở thành định lý nói rằng mọi dãy Cauchy của các số mới đều có giới hạn. Cùng ý tưởng đó làm đầy đủ những không gian khác có khoảng cách, và các tập sau sẽ dùng nó.

::: check chk:cpl-cauchy
1. Viết ra điều kiện để $(a_n)$ không phải là dãy Cauchy.
2. Với $a_n = 1/n$, tìm một $N$ sao cho $\lvert a_m - a_n \rvert < 0.01$ với mọi $m, n \ge N$.
3. Cho $a_1 = 0$ và $a_{n+1} = a_n + (-1)^n / 3^n$. Dùng @prop:cpl-geometric-steps để chứng minh $(a_n)$ hội tụ, và đánh giá $\lvert a_5 - L \rvert$.
:::
