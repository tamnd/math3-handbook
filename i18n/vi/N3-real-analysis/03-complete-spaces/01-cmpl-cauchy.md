---
title: Dãy Cauchy trong một không gian mêtric
source: content/N3-real-analysis/03-complete-spaces/01-cmpl-cauchy.md
source_hash: "654e3dd9"
translator: agent
reviewed_by: ""
---

Một dãy hội tụ khi các số hạng của nó tiến sát một điểm. Định nghĩa dãy Cauchy đòi hỏi ít hơn: các số hạng phải tiến sát nhau. Nó không nhắc tới giới hạn nào, nên ta có thể kiểm tra nó bên trong không gian mà không cần biết trước một điểm ứng viên. Trong chương này $(X, d)$ là một không gian mêtric.

::: definition def:cmpl-cauchy (Dãy Cauchy)
Một dãy $(x_n)$ trong $X$ là một **dãy Cauchy** khi với mỗi $\varepsilon > 0$ có một $N$ sao cho
$$ d(x_m, x_n) < \varepsilon \quad \text{với mọi } m, n \ge N . $$
:::

::: lean def:cmpl-cauchy
:::

Với khoảng cách thông thường trên $\mathbb{R}$, đây là định nghĩa của N1 (@def:cauchy-sequence). Nói cách khác, phần đuôi của dãy kể từ $N$ có đường kính không quá $\varepsilon$. Nói riêng, mọi số hạng $x_n$ với $n \ge N$ nằm trong hình cầu bán kính $\varepsilon$ quanh $x_N$, như trong @fig:cmpl-cauchy-tail.

::: figure fig:cmpl-cauchy-tail {fig=n3-cmpl-cauchy-tail width=0.6}
Một dãy Cauchy trong mặt phẳng. Các số hạng xoay quanh một điểm và dồn về điểm đó. Kể từ chỉ số $N$, mọi số hạng nằm trong hình cầu tô màu bán kính $\varepsilon$ quanh $x_N$, và với một $\varepsilon$ nhỏ hơn thì một $N$ muộn hơn thỏa mãn.
:::

Các sự kiện đầu tiên về dãy Cauchy các số thực vẫn đúng trong mỗi không gian mêtric, với cùng các chứng minh.

::: proposition prop:cmpl-cauchy-bounded (Dãy Cauchy và giới hạn)
Cho $(x_n)$ là một dãy trong $X$.

1. Nếu $(x_n)$ hội tụ, thì nó là một dãy Cauchy.
2. Nếu $(x_n)$ là một dãy Cauchy, thì tập các số hạng của nó bị chặn.
3. Nếu $(x_n)$ là một dãy Cauchy và một dãy con của nó hội tụ về $x$, thì $x_n \to x$.
:::

::: proof
Với phần 1, cho $x_n \to x$ và $\varepsilon > 0$. Có một $N$ với $d(x_n, x) < \varepsilon/2$ với $n \ge N$. Với $m, n \ge N$, bất đẳng thức tam giác cho $d(x_m, x_n) \le d(x_m, x) + d(x, x_n) < \varepsilon$.

Với phần 2, lấy $\varepsilon = 1$ và một $N$ thỏa mãn với nó. Khi đó $d(x_n, x_N) < 1$ với $n \ge N$. Cho $r$ lớn hơn $1$ và lớn hơn mỗi số trong hữu hạn số $d(x_n, x_N)$ với $n < N$. Mọi số hạng nằm trong $B(x_N, r)$.

Với phần 3, cho $x_{n_k} \to x$ và $\varepsilon > 0$. Chọn $N$ với $d(x_m, x_n) < \varepsilon/2$ với $m, n \ge N$, rồi chọn $k$ với $n_k \ge N$ và $d(x_{n_k}, x) < \varepsilon/2$. Với $n \ge N$ ta được $d(x_n, x) \le d(x_n, x_{n_k}) + d(x_{n_k}, x) < \varepsilon$.
:::

::: lean prop:cmpl-cauchy-bounded
:::

Chiều ngược lại của phần 1 sai trong nhiều không gian, và sự thất bại này là chủ đề của chương.

::: example ex:cmpl-cauchy-examples (Dãy Cauchy có và không có giới hạn)
1. Trong $\mathbb{Q}$ với khoảng cách thông thường, cho $a_n$ là xấp xỉ thập phân dưới của $\sqrt 2$ với $n - 1$ chữ số sau dấu chấm, như trong @fig:cmpl-opening. Khi đó $a_n \le a_m < a_n + 10^{1 - n}$ với $m \ge n$, nên $|a_m - a_n| < 10^{1-n}$, và $(a_n)$ là một dãy Cauchy của $\mathbb{Q}$. Trong $\mathbb{R}$ nó hội tụ về $\sqrt 2$. Nếu nó có một giới hạn $q$ trong $\mathbb{Q}$, thì $q$ cũng là giới hạn của nó trong $\mathbb{R}$, và theo tính duy nhất của giới hạn, $q = \sqrt 2$. Điều này mâu thuẫn với @thm:no-rational-square-two. Vậy $(a_n)$ không có giới hạn trong $\mathbb{Q}$.
2. Trong một không gian rời rạc, lấy $\varepsilon = 1$. Khi đó một dãy Cauchy có $d(x_m, x_n) < 1$, tức là $x_m = x_n$, với $m, n \ge N$. Vậy các dãy Cauchy là các dãy hằng kể từ một chỗ nào đó trở đi, và mỗi dãy như vậy đều hội tụ.
3. Trong $\mathbb{Q}$ với khoảng cách 2-adic, các tổng riêng $s_n = 2^n - 1$ của @ex:ms-2-adic-series có $|s_m - s_n|_2 = |2^n (2^{m - n} - 1)|_2 = 2^{-n}$ với $m > n$. Vậy $(s_n)$ là một dãy Cauchy, và nó hội tụ về $-1$.
4. Trên $\mathbb{R}$, lấy mêtric $d(x, y) = |\arctan x - \arctan y|$. Dãy $x_n = n$ có $d(x_m, x_n) \le \tfrac{\pi}{2} - \arctan N$ với $m, n \ge N$, nên nó là một dãy Cauchy đối với $d$. Nó không có giới hạn: một giới hạn $x$ sẽ cần $\arctan n \to \arctan x$, trong khi $\arctan n \to \tfrac{\pi}{2}$ và $\arctan x < \tfrac{\pi}{2}$.
:::

Phần 4 cho thấy các dãy Cauchy phụ thuộc vào mêtric chứ không chỉ vào các tập mở của nó. Mêtric $d$ ở đó tương đương với mêtric thông thường (@exr:mtop-arctan-metric), nên hai mêtric có cùng các dãy hội tụ, nhưng $x_n = n$ chỉ là một dãy Cauchy đối với $d$. Các mêtric so sánh được có hành xử tốt hơn. Nếu $c\, d \le d' \le C\, d$ như trong @eq:ms-comparable, thì $d'(x_m, x_n) < \varepsilon$ suy ra từ $d(x_m, x_n) < \varepsilon / C$. Vậy mỗi dãy Cauchy đối với $d$ là một dãy Cauchy đối với $d'$, và chiều ngược lại đúng theo cùng cách đó. Nói riêng, các mêtric $d_1$, $d_2$ và $d_\infty$ trên $\mathbb{R}^m$ có cùng các dãy Cauchy.

Một dãy có các bước co lại như một cấp số nhân là một dãy Cauchy. Phép thử này thường là cách nhanh nhất để chứng minh tính chất đó, và nó quay lại trong các số 5-adic của @sec:cmpl-reals-padics và trong các ánh xạ co của Chương 8.

::: proposition prop:cmpl-geometric-steps (Các bước theo cấp số nhân)
Cho $C \ge 0$ và $0 \le r < 1$, và cho $d(x_n, x_{n+1}) \le C r^n$ với mỗi $n$. Khi đó $(x_n)$ là một dãy Cauchy, và $d(x_n, x_m) \le C r^n / (1 - r)$ với $m > n$.
:::

::: proof
Với $m > n$, bất đẳng thức tam giác, áp dụng $m - n - 1$ lần, và tổng của một chuỗi cấp số nhân cho
$$ d(x_n, x_m) \le \sum_{k=n}^{m-1} d(x_k, x_{k+1}) \le C \sum_{k=n}^{m-1} r^k \le \frac{C r^n}{1 - r} . $$
Vế phải dần tới $0$ khi $n \to \infty$, nên với mỗi $\varepsilon > 0$ có một $N$ với $C r^N / (1 - r) < \varepsilon$, và khi đó $d(x_n, x_m) < \varepsilon$ với $m > n \ge N$.
:::

::: lean prop:cmpl-geometric-steps
:::

Phép thử cần một cận cho các bước có tổng hữu hạn. Các bước nhỏ là chưa đủ: các tổng riêng $1 + \tfrac12 + \dots + \tfrac1n$ của chuỗi điều hòa có các bước $\tfrac{1}{n+1} \to 0$, và chúng không phải là một dãy Cauchy của $\mathbb{R}$.

::: check chk:cmpl-cauchy
1. $x_n = \sqrt n$ có phải là một dãy Cauchy của $\mathbb{R}$ không? Các bước $\sqrt{n+1} - \sqrt n$ của nó dần tới $0$.
2. Trong $\mathbb{Q}$ với khoảng cách 3-adic, $x_n = 3^n$ có phải là một dãy Cauchy không? Còn $y_n = 3^{-n}$ thì sao?
3. Trong $C[0, 1]$ với khoảng cách đều, chứng minh rằng $f_n(x) = \sum_{k=1}^n x^k / k!$ là một dãy Cauchy, bằng @prop:cmpl-geometric-steps hoặc bằng một cận trực tiếp.
:::
