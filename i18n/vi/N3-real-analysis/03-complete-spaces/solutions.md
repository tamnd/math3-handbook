---
title: Lời giải
source: content/N3-real-analysis/03-complete-spaces/solutions.md
source_hash: "97b05d50"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmpl-cauchy
1. Không. Với $m = 4n$ ta có $\sqrt{4n} - \sqrt n = \sqrt n$, đại lượng này không nhỏ. Các bước nhỏ không làm nên một dãy Cauchy.
2. Dãy $3^n$ là một dãy Cauchy, vì $|3^m - 3^n|_3 = 3^{-n}$ với $m > n$, và nó tiến tới $0$. Dãy $3^{-n}$ thì không, vì $|3^{-n-1} - 3^{-n}|_3 = |2 \cdot 3^{-n-1}|_3 = 3^{n+1}$ tăng lên.
3. Các bước là $d_\infty(f_n, f_{n+1}) = \sup_{[0, 1]} x^{n+1}/(n+1)! = 1/(n+1)!$. Vì $(n+1)! \ge 2^n$, các bước không vượt quá $(\tfrac12)^n$, và @prop:cmpl-geometric-steps áp dụng được với $C = 1$ và $r = \tfrac12$.
:::

::: answer chk:cmpl-complete
1. Các tập $[1, \infty)$ và $\mathbb{N}$ đóng trong $\mathbb{R}$, nên chúng đầy đủ. Tập $\{ 1 + 1/n \}$ thiếu điểm giới hạn $1$ của nó, và $\mathbb{Q} \cap [0, 1]$ thiếu $\tfrac{1}{\sqrt 2}$, nên không tập nào trong hai tập này đóng hay đầy đủ.
2. Hyperbol $xy = 1$ là tập đóng, vì đó là tập mà tại đó hàm liên tục $xy$ nhận giá trị $1$, nên nó đầy đủ. Hình tròn mở không đóng, nên nó không đầy đủ: các điểm $(1 - 1/n, 0)$ tạo thành một dãy Cauchy không có giới hạn trong nó.
3. Một tập hữu hạn là tập đóng trong mọi không gian mêtric, nên nó đầy đủ khi không gian đầy đủ. Không dùng điều đó: một dãy Cauchy trong một tập hữu hạn $Y$ có $d(y_m, y_n) < \delta$ kể từ một chỉ số nào đó trở đi, trong đó $\delta$ là khoảng cách nhỏ nhất giữa hai điểm khác nhau của $Y$. Vậy nó là dãy hằng kể từ một chỉ số nào đó trở đi, và nó hội tụ.
:::

::: answer chk:cmpl-function-spaces
1. Có. Với $m > n$, $d_2(x^{(n)}, x^{(m)})^2 = \sum_{k=n+1}^m 1/k^2 < 1/n$. Giới hạn là dãy $(1/k)$, dãy này thuộc $\ell^2$.
2. $d_1(f_n, 0) = \tfrac{1}{n+1}$ và $d_\infty(f_n, 0) = 1$. Vậy $(f_n)$ tiến tới $0$ đối với $d_1$ và là một dãy Cauchy đối với mêtric này. Đối với $d_\infty$ thì không: $d_\infty(f_n, f_{2n}) = \max_x (x^n - x^{2n}) = \tfrac14$.
3. Một hàm bị chặn trên một tập có một điểm là một số thực, và $d_\infty$ là khoảng cách giữa hai số. Vậy $B(X)$ là một bản sao của $\mathbb{R}$.
:::

::: answer chk:cmpl-nested
1. $F_n = (0, \tfrac1n]$. Các tập này đóng trong $(0, 1)$, vì phần bù $(\tfrac1n, 1)$ của chúng mở trong đó. Đường kính của chúng là $\tfrac1n$, và giao của chúng là rỗng.
2. Mỗi $F_n$ là tập đóng, vì là giao của các tập đóng $\{ |x_k| \le 1 \}$ và $\{ x_k = 1 \}$, và $F_{n+1} \subseteq F_n$. Giao là một điểm duy nhất $(1, 1, 1, \dots)$. Mỗi đường kính bằng $2$, như khoảng cách từ $(1, \dots, 1, 1, 1, \dots)$ đến $(1, \dots, 1, -1, -1, \dots)$ cho thấy. Vậy một dãy lồng nhau có thể có điểm chung ngay cả khi các đường kính không co lại.
3. Chứng minh dùng tính chất $x_m \in F_n$ với $m \ge n$. Điều này cho cận $d(x_m, x_n) \le \operatorname{diam} F_n$ và đặt giới hạn vào mỗi $F_n$.
:::

::: answer chk:cmpl-completion
1. Khoảng $[0, 1]$, bao đóng của $\mathbb{Q} \cap [0, 1]$ trong $\mathbb{R}$. Tập $\{ 2^{-n} \} \cup \{0\}$.
2. $\widehat{d}(\iota(x), \iota(y)) = d(x, y)$, khoảng cách này bằng $0$ chỉ khi $x = y$.
3. Cho $\varepsilon > 0$ và chọn $N$ với $d(x_m, x_n) < \varepsilon$ với $m, n \ge N$. Với $k \ge N$ ta có $n_k \ge k \ge N$, nên $d(x_{n_k}, x_k) < \varepsilon$. Vậy $d(x_{n_k}, x_k) \to 0$, và hai dãy tương đương.
:::

::: answer chk:cmpl-extension
1. Không. Một thác triển liên tục lên $\mathbb{R}$ phải là $x^2$, vì $\mathbb{Q}$ trù mật và giới hạn là duy nhất. Hàm $x^2$ không liên tục đều trên $\mathbb{R}$, vì $(x + \delta)^2 - x^2 = 2x\delta + \delta^2$ lớn khi $x$ lớn. Trên $\mathbb{Q} \cap [0, 1]$ ta có $|q^2 - r^2| \le 2|q - r|$, nên hàm này liên tục đều và thác triển thành $x^2$ trên $[0, 1]$.
2. Các điểm $a_n = 1/(2\pi n + \pi/2)$ và $b_n = 1/(2\pi n)$ tiến tới $0$, trong khi $\sin(1/a_n) = 1$ và $\sin(1/b_n) = 0$. Một thác triển liên tục sẽ cần cả hai giới hạn đều bằng giá trị của nó tại $0$.
3. Cho $x, x' \in X$ với $a_n \to x$ và $a'_n \to x'$ trong $A$. Khi đó $d_Y(g(x), g(x')) = \lim d_Y(f(a_n), f(a'_n)) = \lim d(a_n, a'_n) = d(x, x')$, vì khoảng cách là giới hạn của khoảng cách giữa các số hạng.
:::

::: answer chk:cmpl-reals-padics
1. $|182 - 57|_5 = |125|_5 = 5^{-3}$. Nghiệm $\xi$ trùng với $57$ ở ba chữ số đầu tiên $2, 1, 2$, và chữ số tiếp theo của nó là $1$, nên $\xi - 57 = 5^3 + \cdots$ và $|\xi - 57|_5 = 5^{-3}$.
2. Các chữ số $2, 2, 2, \dots$ cho $s_n = 3^n - 1 \to -1$. Các chữ số $1, 0, 1, 0, \dots$ cho $\sum_k 9^k$, một chuỗi cấp số nhân với $|9|_3 < 1$ có tổng là $1/(1 - 9) = -\tfrac18$.
3. $x_1 = 3$: $c = 2$ và $2x \equiv 1$, nên $t = -2 \equiv 3$ và $x_2 = 18$. Khi đó $18^2 + 1 = 325 = 25 \cdot 13$, $2 \cdot 18 \equiv 1$, $t = -13 \equiv 2$ và $x_3 = 68$. Thật vậy $68 = 125 - 57$.
:::

## Bài tập

::: solution exr:cmpl-cauchy-practice
1. Trong $\mathbb{R}$ nó là một dãy Cauchy với giới hạn $0$. Trong $(0, 1]$ nó là một dãy Cauchy không có giới hạn. Với mêtric rời rạc nó không phải là một dãy Cauchy, vì các số hạng của nó đôi một khác nhau.
2. Trong $\mathbb{R}$ nó hội tụ về $e$, nên nó là một dãy Cauchy trong đó, và do đó cũng là dãy Cauchy trong $\mathbb{Q}$, vì các khoảng cách là như nhau. Nó không có giới hạn trong $\mathbb{Q}$, vì $e$ là số vô tỉ.
3. Các bước là $1/(n+1)^2$ và $x_m - x_n < \sum_{k > n} 1/k^2 < 1/n$. Đây là một dãy Cauchy, với giới hạn $\pi^2/6$.
4. Dãy $(-1)^n$ không phải là một dãy Cauchy, vì các số hạng liên tiếp cách nhau một khoảng $2$. Dãy $3^n$ là một dãy Cauchy với giới hạn 3-adic là $0$.
:::

::: solution exr:cmpl-complete-subsets
Theo @thm:cmpl-closed-subspace, một tập con của $\mathbb{R}$ đầy đủ khi và chỉ khi nó đóng. Các tập $[0, \infty)$, $\{0\} \cup \{1/n\}$ và $\mathbb{Z}$ là tập đóng. Tập $\{ \sqrt n \}$ cũng đóng: một khoảng bị chặn chỉ chứa hữu hạn điểm của nó, nên nó không có điểm giới hạn. Các tập $\mathbb{Q} \cap [0, 1]$, $\{1/n\}$ và $(0, 1)$ không đóng, nên chúng không đầy đủ.
:::

::: solution exr:cmpl-ramps-distance
1. $d_1(f_n, f_m) = \tfrac12 (\tfrac1n - \tfrac1m)$, là diện tích của tam giác. Khoảng cách lớn nhất giữa hai đồ thị đạt tại $x = \tfrac12 + \tfrac1m$, nơi $f_m = 1$ và $f_n = \tfrac{n}{m}$. Vậy $d_\infty(f_n, f_m) = 1 - \tfrac nm$.
2. Với $m = 2n$, $d_\infty(f_n, f_{2n}) = \tfrac12$ với mọi $n$.
3. $d_1(f_n, h)$ là diện tích của tam giác nằm giữa hàm dốc và hàm bậc thang, bằng $\tfrac{1}{2n}$. Vậy $f_n \to h$ theo khoảng cách $L^1$ trên các hàm khả tích bị chặn, nhưng $h$ không liên tục.
:::

::: solution exr:cmpl-open-interval
1. Dãy $1/n$ là một dãy Cauchy của $(0, 1)$ không có giới hạn trong đó, vì giới hạn $0$ của nó trong $\mathbb{R}$ nằm ngoài khoảng này.
2. Hàm $\varphi$ tăng, nên nó là đơn ánh, và $d'$ là một mêtric như trong @ex:ms-metric-from-injection. Hàm này là một song ánh lên $\mathbb{R}$, và $\varphi$ là một phép đẳng cự từ $((0, 1), d')$ lên $\mathbb{R}$. Nếu $(x_n)$ là một dãy Cauchy đối với $d'$, thì $(\varphi(x_n))$ là một dãy Cauchy của $\mathbb{R}$ với một giới hạn $y$, và $x_n \to \varphi^{-1}(y)$ đối với $d'$.
3. Cho $x_n \to x$ trong $(0, 1)$ đối với mêtric thông thường. Khi đó $\varphi(x_n) \to \varphi(x)$ vì $\varphi$ liên tục, nên $x_n \to x$ đối với $d'$. Ngược lại, nếu $\varphi(x_n) \to \varphi(x)$, thì $x_n = \varphi^{-1}(\varphi(x_n)) \to x$ vì hàm ngược $\varphi^{-1}(y) = \tfrac12 + \tfrac1\pi \arctan y$ liên tục. Hai mêtric có cùng các dãy hội tụ, nên chúng tương đương theo @prop:mtop-equivalent-same-open.
:::

::: solution exr:cmpl-l1-complete
Cho $(x^{(n)})$ là một dãy Cauchy của $\ell^1$. Vì $|x^{(n)}_k - x^{(m)}_k| \le d_1(x^{(n)}, x^{(m)})$, mỗi tọa độ hội tụ về một $y_k$ nào đó. Cho trước $\varepsilon > 0$, chọn $N$ với $d_1(x^{(n)}, x^{(m)}) < \varepsilon$ với $m, n \ge N$. Với $n \ge N$ và mỗi $K$, $\sum_{k \le K} |x^{(n)}_k - x^{(m)}_k| < \varepsilon$, và cho $m \to \infty$ ta được $\sum_{k \le K} |x^{(n)}_k - y_k| \le \varepsilon$. Cho $K \to \infty$: chuỗi $\sum_k |x^{(n)}_k - y_k|$ hội tụ với tổng không vượt quá $\varepsilon$. Vậy $x^{(n)} - y \in \ell^1$, và $y = x^{(n)} - (x^{(n)} - y) \in \ell^1$ theo bất đẳng thức tam giác cho giá trị tuyệt đối. Cuối cùng $d_1(x^{(n)}, y) \le \varepsilon$ với $n \ge N$.
:::

::: solution exr:cmpl-nested-intervals
1. Các khoảng này khác rỗng và đóng trong không gian đầy đủ $\mathbb{R}$, và $\operatorname{diam}\, [a_n, b_n] = b_n - a_n \to 0$. Vậy @thm:cmpl-cantor-intersection cho một điểm chung.
2. Chọn một điểm $x$ của $A$, đặt $a_0 = x - 1$, và gọi $b_0$ là một cận trên của $A$. Cho trước $[a_n, b_n]$ với $a_n$ không phải là cận trên và $b_n$ là một cận trên, gọi $c$ là trung điểm. Nếu $c$ là một cận trên, đặt $[a_{n+1}, b_{n+1}] = [a_n, c]$, và nếu không thì đặt bằng $[c, b_n]$. Khi đó $b_n - a_n = (b_0 - a_0)/2^n$, đại lượng này tiến tới $0$ theo tính chất Archimedes, vì $2^n \ge n$. Với $m \ge n$ cả $a_m$ và $b_m$ đều nằm trong $[a_n, b_n]$, nên $(a_n)$ và $(b_n)$ là các dãy Cauchy, và chúng có một giới hạn chung $s$. Mỗi $x \in A$ có $x \le b_n$, nên $x \le s$, và $s$ là một cận trên. Nếu $u < s$, thì $u < a_n$ với một $n$ nào đó, và $a_n$ không phải là cận trên, nên $u$ cũng không. Vậy $s$ là cận trên đúng của $A$.
:::

::: solution exr:cmpl-c0-closed
1. Cho $x^{(n)} \in c_0$ với $x^{(n)} \to x$ trong $\ell^\infty$, và cho $\varepsilon > 0$. Chọn $n$ với $d_\infty(x^{(n)}, x) < \varepsilon/2$, rồi chọn $K$ với $|x^{(n)}_k| < \varepsilon/2$ với $k \ge K$. Khi đó $|x_k| < \varepsilon$ với $k \ge K$, nên $x \in c_0$. Vậy $c_0$ đóng trong không gian đầy đủ $\ell^\infty$, và nó đầy đủ.
2. Với $x \in c_0$, cắt nó sau $n$ số hạng để được $x^{(n)} \in c_{00}$. Khi đó $d_\infty(x^{(n)}, x) = \sup_{k > n} |x_k| \to 0$. Vậy $c_{00}$ trù mật trong $c_0$, và $c_0$ cùng với ánh xạ bao hàm là một bổ sung đầy đủ của $c_{00}$. Dãy $(1, \tfrac12, \tfrac13, \dots)$ thuộc $c_0$ và không thuộc $c_{00}$, nên $c_{00}$ không đóng trong $\ell^\infty$ và không đầy đủ.
:::

::: solution exr:cmpl-cauchy-metric-dependence
1. Ánh xạ $n \mapsto 1/n$ là đơn ánh, nên $d$ là một mêtric. Hình cầu quanh $n$ bán kính $\tfrac1n - \tfrac{1}{n+1}$ là $\{n\}$. Vậy mỗi tập là một hợp của các hình cầu mở, và mỗi tập đều mở.
2. $d(m, n) = |1/m - 1/n| < 1/N$ với $m, n \ge N$, nên $(n)$ là một dãy Cauchy. Một giới hạn $k$ sẽ cần $|1/n - 1/k| \to 0$, nhưng đại lượng này tiến tới $1/k > 0$. Mêtric rời rạc làm cho $\mathbb{N}$ đầy đủ theo phần 2 của @ex:cmpl-cauchy-examples.
3. Ánh xạ $n \mapsto 1/n$ là một phép nhúng đẳng cự của $(\mathbb{N}, d)$ lên tập $\{ 1/n \}$, tập này trù mật trong không gian đầy đủ $\{0\} \cup \{ 1/n \}$. Vậy không gian này là một bổ sung đầy đủ, với một điểm mới $0$.
:::

::: solution exr:cmpl-closed-lean
Hai sự kiện đầu tiên là hai bổ đề của Mathlib, và sự kiện thứ ba áp dụng bổ đề thứ hai cho khoảng đóng:

```lean
example {X : Type*} [MetricSpace X] [CompleteSpace X] {s : Set X}
    (hs : IsClosed s) : IsComplete s :=
  hs.isComplete

example {X : Type*} [MetricSpace X] [CompleteSpace X] {s : Set X}
    (hs : IsClosed s) : CompleteSpace s :=
  hs.completeSpace_coe

example : CompleteSpace (Set.Icc (0 : ℝ) 1) :=
  isClosed_Icc.completeSpace_coe
```
:::

::: solution exr:cmpl-hensel-compute
1. Nghiệm bắt đầu bằng $2$ có các chữ số $2, 1, 2, 1, 3, 4, 2, 3, 0, 3, 2, 2, 0, 4, 1, 3, 2, 4, 0, 4$, chữ số thấp nhất trước. Nghiệm còn lại có các chữ số $3, 3, 2, 3, 1, 0, 2, 1, 4, 1, 2, 2, 4, 0, 3, 1, 2, 0, 4, 0$.
2. Hai chữ số đầu tiên cộng lại bằng $5$, viết $0$ và nhớ $1$. Tại mỗi vị trí sau đó, hai chữ số và số nhớ cộng lại bằng $5$, như $1 + 3 + 1$ và $2 + 2 + 1$ cho thấy. Vậy tổng bằng $0$ modulo $5^{20}$, như phải có đối với $\xi + (-\xi)$.
3. Từ $x_1 = 3$, các chữ số trong cơ số 7 là $3, 1, 2, 6, 1, 2, 1, 2, 4, 6, 6, 2, 1, 1, 0$. Từ $x_1 = 4$, các chữ số là $4, 5, 4, 0, 5, 4, 5, 4, 2, 0, 0, 4, 5, 5, 6$.
:::

::: solution exr:cmpl-completion-details
1. Nếu $d(x_n, y_n) \to 0$ và $d(y_n, z_n) \to 0$, thì $d(x_n, z_n) \le d(x_n, y_n) + d(y_n, z_n) \to 0$. Với bất đẳng thức tam giác, $d(x_n, z_n) \le d(x_n, y_n) + d(y_n, z_n)$ đúng với mọi $n$, và việc qua giới hạn giữ nguyên bất đẳng thức.
2. $\widehat{d}([x_n], [y_n]) = \lim d(x_n, y_n) = 0$ chính là định nghĩa của $(x_n) \sim (y_n)$.
3. Nếu $X$ đầy đủ và $\xi = [x_n]$, thì $x_n \to x$ với một $x \in X$ nào đó, nên $d(x_n, x) \to 0$ và $\xi = \iota(x)$. Ngược lại, nếu $\iota$ là toàn ánh và $(x_n)$ là một dãy Cauchy, thì $[x_n] = \iota(x)$ với một $x$ nào đó, nên $d(x_n, x) \to 0$ và $x_n \to x$.
4. Không gian $\widehat{X}$ đầy đủ, nên nó đóng trong chính nó và trù mật trong chính nó, và ánh xạ đồng nhất là một phép đẳng cự. Vậy $\widehat{X}$ cùng với ánh xạ đồng nhất là một bổ sung đầy đủ của chính nó.
:::

::: solution exr:cmpl-nested-converse
Cho $(x_n)$ là một dãy Cauchy, và gọi $F_n$ là bao đóng của $T_n = \{ x_m : m \ge n \}$. Các tập $F_n$ khác rỗng, đóng và lồng nhau. Đường kính của một bao đóng bằng đường kính của tập ban đầu, theo @thm:mtop-closure-limits và tính liên tục của khoảng cách, nên $\operatorname{diam} F_n = \operatorname{diam} T_n$, đại lượng này tiến tới $0$ vì dãy là một dãy Cauchy. Theo giả thiết, có một điểm $x$ nằm trong mọi $F_n$. Với mỗi $n$, điểm $x$ nằm trong bao đóng của $T_n$, nên $d(x, x_m) < 1/n$ với một $m \ge n$ nào đó. Chọn các chỉ số $m = m_n$ như vậy tăng dần, ta được một dãy con hội tụ về $x$. Theo phần 3 của @prop:cmpl-cauchy-bounded, cả dãy hội tụ về $x$.
:::

::: solution exr:cmpl-squares-qp
1. Giả sử $\xi^2 = -1$ trong $\mathbb{Q}_3$. Khi đó $|\xi|_3^2 = 1$, nên $|\xi|_3 = 1$. Chọn một số hữu tỉ $q$ với $|q - \xi|_3 < \tfrac13$. Khi đó $|q|_3 = 1$, nên $q = a/b$ với $3 \nmid a$ và $3 \nmid b$, và $|q^2 + 1|_3 = |(q - \xi)(q + \xi)|_3 < \tfrac13$. Gọi $x$ là một số nguyên với $xb \equiv a \pmod 3$. Khi đó $3$ chia hết $a^2 + b^2$ và do đó chia hết $x^2 + 1$. Nhưng $x^2 \equiv 0$ hoặc $1$ modulo $3$, nên $x^2 + 1 \equiv 1$ hoặc $2$, mâu thuẫn.
2. $6 \equiv 1 = 1^2 \pmod 5$ và $5 \nmid 2$, nên phép nâng của @prop:cmpl-hensel-five thực hiện được. Từ $x_1 = 1$ phép nâng cho $x_2 = 16$ và $x_3 = 16$, nên các chữ số đầu tiên là $1, 3, 0$.
3. Giả sử $\eta^2 = -1$. Khi đó $(\eta - \xi)(\eta + \xi) = \eta^2 - \xi^2 = 0$, và $\mathbb{Q}_5$ là một trường, nên $\eta = \xi$ hoặc $\eta = -\xi$. Hai nghiệm này khác nhau, vì $\xi \ne 0$ và $2 \xi \ne 0$.
4. $1 - p \equiv 1 = 1^2 \pmod p$, và $p \nmid 2$. Nâng như trong @prop:cmpl-hensel-five, với $t$ được chọn từ $c + 2x t \equiv 0 \pmod p$, ta được một nghiệm $\eta$ của $x^2 = 1 - p$ trong $\mathbb{Q}_p$. Trong một trường sắp thứ tự, mỗi bình phương đều lớn hơn hoặc bằng $0$. Ngoài ra $1 > 0$, nên mỗi số nguyên dương đều dương, và $1 - p = -(p - 1) < 0$. Vậy không có thứ tự nào trên $\mathbb{Q}_p$ làm cho nó thành một trường sắp thứ tự.
:::

::: solution exr:cmpl-qp-field
1. Cho $(x_n)$ và $(y_n)$ là các dãy Cauchy, bị chặn bởi $M$ theo $|\cdot|_p$. Khi đó $|x_n y_n - x_m y_m|_p \le \max\big(|x_n|_p |y_n - y_m|_p, |y_m|_p |x_n - x_m|_p\big) \le M \max(|y_n - y_m|_p, |x_n - x_m|_p)$, và với tổng thì dễ hơn. Nếu $(x'_n) \sim (x_n)$, cùng cận đó với $y_n$ thay cho $y_m$ cho thấy $x'_n y_n - x_n y_n \to 0$.
2. $|\xi|_p = \widehat{d}(\xi, 0) = \lim |x_n - 0|_p$. Nếu $\xi \ne 0$, giới hạn $c$ này dương, và với $m$ và $n$ lớn ta có $|x_n - x_m|_p < c/2 < |x_m|_p$. Khi đó trường hợp đẳng thức trong quy tắc siêu mêtric cho $|x_n|_p = |x_m|_p$.
3. Theo phần 2, $|x_n|_p = c > 0$ với $n \ge N$. Với các $m$ và $n$ như vậy, $|1/x_n - 1/x_m|_p = |x_m - x_n|_p / c^2$, nên $(1/x_n)$ là một dãy Cauchy. Lớp của nó nhân với $\xi$ là lớp của dãy hằng $1$.
4. Các quy tắc của một trường đúng với các số hạng hữu tỉ, nên chúng đúng với các lớp. Quy tắc $|x_n y_n|_p = |x_n|_p |y_n|_p$ được bảo toàn khi qua giới hạn.
:::

::: solution exr:cmpl-completion-examples
1. Tập $\mathbb{Z}_2$ đóng trong $\mathbb{Q}_2$ vì là một hình cầu đóng, nên nó đầy đủ. Mỗi phần tử $\xi$ của nó là giới hạn của các số hữu tỉ $q$ với $|q|_2 \le 1$, tức là các số hữu tỉ có mẫu số lẻ $b$. Với $q = a/b$ như vậy và mỗi $k$, có một số nguyên $x$ với $xb \equiv a \pmod{2^k}$, và $|q - x|_2 \le 2^{-k}$. Vậy $\mathbb{Z}$ trù mật trong $\mathbb{Z}_2$, và $\mathbb{Z}_2$ là bổ sung đầy đủ của $\mathbb{Z}$. Về các chữ số, các số nguyên xấp xỉ $\xi$ với sai số không quá $2^{-k}$ tạo thành một lớp modulo $2^k$, và các chữ số $c_0, \dots, c_{k-1}$ là các chữ số nhị phân của phần tử không âm nhỏ nhất của lớp đó. Các chữ số này khớp nhau với các giá trị khác nhau của $k$, nên chúng xác định một chuỗi với tổng $\xi$. Hai chuỗi chữ số khác nhau thì khác nhau lần đầu tại một vị trí $k$ nào đó, nên tổng của chúng sai khác nhau một phần tử có giá trị tuyệt đối $2^{-k}$.
2. $3 \cdot 11 = 33 \equiv 1 \pmod{32}$ và $3 \cdot 43 = 129 \equiv 1 \pmod{128}$. Các chữ số là $1, 1, 0, 1, 0, 1, 0, 1, \dots$, và thật vậy $1 + 2 + 2^3 + 2^5 + \cdots = 1 + 2/(1 - 4) = \tfrac13$. Mẫu số $3$ lẻ, nên $|\tfrac13|_2 = 1$.
3. $\mathbb{Q} \cap [0, 1]$ trù mật trong không gian đầy đủ $[0, 1]$. Một đa thức với hệ số thực là giới hạn đều trên $[0, 1]$ của các đa thức với hệ số hữu tỉ, vì $|\sum (a_k - q_k) x^k| \le \sum |a_k - q_k|$. Kết hợp với @thm:weierstrass-approximation, các đa thức với hệ số hữu tỉ trù mật trong không gian đầy đủ $C[0, 1]$.
:::

::: solution exr:cmpl-kuratowski-embedding
1. Theo bất đẳng thức tam giác đảo, $|f_x(y)| = |d(x, y) - d(a, y)| \le d(x, a)$, nên $f_x$ bị chặn. Ngoài ra $|f_x(y) - f_{x'}(y)| = |d(x, y) - d(x', y)| \le d(x, x')$, với dấu bằng tại $y = x'$. Vậy $d_\infty(f_x, f_{x'}) = d(x, x')$.
2. Phần 1 nói rằng ánh xạ này bảo toàn khoảng cách.
3. Không gian $B(X)$ đầy đủ theo @thm:cmpl-bounded-functions. Bao đóng của ảnh là một tập con đóng của không gian này, nên bao đóng đó đầy đủ, và ảnh trù mật trong bao đóng đó. Cùng với ánh xạ $x \mapsto f_x$, bao đóng này là một bổ sung đầy đủ của $X$.
:::

::: solution exr:cmpl-hensel-lemma
1. Theo khai triển của một đa thức tại $x$, $P(x + h) = P(x) + h P'(x) + h^2 Q(x, h)$ với một đa thức $Q$ có hệ số nguyên. Với $h = t p^k$, số hạng cuối chia hết cho $p^{2k}$, và $2k \ge k + 1$.
2. Giả sử $P(x_k) = p^k c$ và $x_k \equiv x_1 \pmod p$, khi đó $P'(x_k) \equiv P'(x_1) \not\equiv 0 \pmod p$. Chọn $t$ với $c + t P'(x_k) \equiv 0 \pmod p$ và đặt $x_{k+1} = x_k + t p^k$. Theo phần 1, $P(x_{k+1}) \equiv p^k (c + t P'(x_k)) \equiv 0 \pmod{p^{k+1}}$. Dãy này là một dãy Cauchy theo @prop:cmpl-geometric-steps, và $P(\xi)$ là giới hạn của $P(x_k)$, dãy này tiến tới $0$.
3. Giả sử $\eta \equiv x_1 \pmod p$ là một nghiệm khác trong $\mathbb{Z}_p$, và giả sử $\eta \ne \xi$. Viết $P(\eta) - P(\xi) = (\eta - \xi)\big(P'(\xi) + (\eta - \xi) R\big)$ với $|R|_p \le 1$. Vế trái bằng $0$. Thừa số thứ hai có giá trị tuyệt đối $1$, vì $|P'(\xi)|_p = 1$ và $|\eta - \xi|_p < 1$. Vậy $\eta - \xi = 0$, mâu thuẫn.
4. Theo định lý nhỏ Fermat, mỗi $x_1 \in \{1, \dots, p - 1\}$ là một nghiệm của $x^{p-1} - 1$ modulo $p$, và $P'(x_1) = (p - 1) x_1^{p-2} \not\equiv 0$. Vậy mỗi nghiệm đó nâng lên được thành một nghiệm trong $\mathbb{Z}_p$, và $p - 1$ nghiệm này khác nhau, vì chữ số đầu tiên của chúng khác nhau.
:::
