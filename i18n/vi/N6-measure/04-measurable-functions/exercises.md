---
title: Bài tập
source: content/N6-measure/04-measurable-functions/exercises.md
source_hash: "89740684"
translator: agent
reviewed_by: ""
---

::: exercise exr:mfn-three-values {level=1}
Cho $f = 2 \cdot \mathbf{1}_{[0, 1)} - \mathbf{1}_{[1, 2)}$ trên $\mathbb{R}$, nên $f$ nhận ba giá trị $2$, $-1$ và $0$.

1. Tìm $\{f > t\}$ với mỗi $t$ thực.
2. Tìm tất cả các tập $f^{-1}(B)$ với $B$ là tập Borel. Có bao nhiêu tập như vậy?
:::

::: exercise exr:mfn-cantor-indicator {level=1}
Cho $C$ là tập Cantor. Chứng minh rằng $\mathbf{1}_C$ đo được Borel, và nó bằng $0$ hầu khắp nơi. Tìm tập các điểm mà tại đó $\mathbf{1}_C$ liên tục.
:::

::: exercise exr:mfn-standard-form {level=1}
Viết $\varphi = \mathbf{1}_{[0, 3]} - \mathbf{1}_{[1, 2]} + 2 \cdot \mathbf{1}_{[2, 4]}$ trên $\mathbb{R}$ ở dạng chuẩn.
:::

::: exercise exr:mfn-rational-test {level=2}
Cho $f : X \to \overline{\mathbb{R}}$ trên một không gian đo được $(X, \mathcal{A})$.

1. Chứng minh rằng $f$ đo được nếu $\{f > q\} \in \mathcal{A}$ với mỗi số hữu tỉ $q$.
2. Chứng minh rằng $f$ đo được nếu $\{f \ge t\} \in \mathcal{A}$ với mỗi số thực $t$.
:::

::: exercise exr:mfn-abs-not-enough {level=2}
Cho $A \subseteq \mathbb{R}$ là một tập không đo được Lebesgue, chẳng hạn một tập Vitali, và cho $f = \mathbf{1}_A - \mathbf{1}_{\mathbb{R} \setminus A}$. Chứng minh rằng $|f|$ và $f^2$ đo được Borel, nhưng $f$ không đo được Lebesgue.
:::

::: exercise exr:mfn-convergence-set {level=2}
Cho $f_1, f_2, \dots : X \to \mathbb{R}$ đo được.

1. Chứng minh rằng tập $\{x : \lim_n f_n(x) \text{ tồn tại trong } \mathbb{R}\}$ đo được. Viết nó qua $\limsup_n f_n$ và $\liminf_n f_n$.
2. Chứng minh rằng cùng tập đó bằng $\bigcap_{k} \bigcup_{N} \bigcap_{m, n \ge N} \{|f_m - f_n| \le \frac1k\}$, với $k, N, m, n \ge 1$.
:::

::: exercise exr:mfn-exp-image {level=2}
Cho $T(x) = e^x$ trên $[0, 1]$ với độ đo Lebesgue $m$. Tìm $T_*m([1, t])$ với $1 \le t \le e$, và tìm một mật độ $h$ với $T_*m([a, b]) = \int_a^b h(y) \, dy$ với $1 \le a < b \le e$.
:::

::: exercise exr:mfn-distribution-jumps {level=2}
Cho $\mu$ là một độ đo hữu hạn và $f$ đo được. Chứng minh rằng $\lambda_f(t-) - \lambda_f(t) = \mu\{|f| = t\}$ với $t > 0$, trong đó $\lambda_f(t-)$ là giới hạn bên trái. Chứng minh rằng $\lambda_f$ có nhiều nhất đếm được bước nhảy.
:::

::: exercise exr:mfn-egorov-sharp {level=2}
1. Cho $f_n(x) = x^n$ trên $[0, 1]$. Chứng minh rằng không có tập không $Z$ nào với $f_n \to \mathbf{1}_{\{1\}}$ đều trên $[0, 1] \setminus Z$. Vậy tập nhỏ trong định lý Egorov không thể có độ đo $0$.
2. Cho $f_n = \mathbf{1}_{[n, \infty)}$ trên $\mathbb{R}$. Chứng minh rằng $f_n \to 0$ tại mỗi điểm, và $f_n \to 0$ không đều trên bất kỳ tập $E$ nào với $m(\mathbb{R} \setminus E) < \infty$.
:::

::: exercise exr:mfn-staircase-compute {level=2 compute=true}
Chạy chương trình bậc thang của @alg:mfn-staircase cho $f(x) = 1/x$ trên $(0, 1]$, trên một lưới gồm $10^5$ trung điểm.

1. Kiểm tra rằng $\varphi_n \le \varphi_{n+1} \le f$ tại mỗi điểm lưới với $n \le 12$, và $f - \varphi_n \le 2^{-n}$ tại những chỗ $f < n$.
2. Ước lượng $m\{f - \varphi_n > 2^{-n}\}$ với $n = 2, 4, 8$, và chứng minh rằng giá trị chính xác là $1/(n + 2^{-n})$.
:::

::: exercise exr:mfn-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng ánh xạ `fun x : ℝ => x ^ 2 + Real.sin x` là `Measurable` theo hai cách: bằng `Measurable.add`, `measurable_id.pow_const` và `Real.measurable_sin`, và bằng tactic `fun_prop`.
:::

::: exercise exr:mfn-composition-lebesgue {level=3}
Cho $\varphi$, $W$ và $A = \varphi^{-1}(W)$ như trong @exr:omeas-non-borel, và cho $\psi = \varphi^{-1} : [0, 2] \to [0, 1]$. Chứng minh rằng $\mathbf{1}_A$ đo được Lebesgue, $\psi$ liên tục, và $\mathbf{1}_A \circ \psi = \mathbf{1}_W$ không đo được Lebesgue.
:::

::: exercise exr:mfn-incomplete-limit {level=3}
Cho $m$ là độ đo Lebesgue thu hẹp lên các tập Borel của $\mathbb{R}$. Tìm các hàm đo được Borel $f_n$ và một hàm $f$ không đo được Borel với $f_n \to f$ $m$-hầu khắp nơi. Vậy phần 2 của @prop:mfn-ae-change cần một độ đo đầy đủ.
:::

::: exercise exr:mfn-lusin-converse {level=3}
Cho $f : \mathbb{R} \to \mathbb{R}$. Giả sử với mỗi $\varepsilon > 0$ có một tập đóng $F$ với $m(\mathbb{R} \setminus F) < \varepsilon$ sao cho thu hẹp của $f$ lên $F$ liên tục. Chứng minh rằng $f$ đo được Lebesgue.
:::

::: exercise exr:mfn-egoroff-1911 {level=4 source=egoroff1911}
Egoroff đã chứng minh định lý của mình trong một ghi chú dài ba trang [@egoroff1911]. Hãy chứng minh dạng sau của nó cho độ đo Lebesgue: nếu $f_n \to f$ hầu khắp nơi trên $[a, b]$ với các $f_n$ đo được Lebesgue và $\varepsilon > 0$ thì có một tập đóng $F \subseteq [a, b]$ với $m([a, b] \setminus F) < \varepsilon$ mà trên đó $f_n \to f$ đều. So sánh phát biểu của bạn với phát biểu trong ghi chú.
:::

::: exercise exr:mfn-lusin-1912 {level=4 source=lusin1912}
Ghi chú của Lusin [@lusin1912] chứng minh rằng một hàm đo được liên tục trên một tập đóng có độ đo gần như đầy đủ. Hãy đưa ra một chứng minh thứ hai của @thm:mfn-lusin cho $f$ trên $[0, 1]$, dùng định lý Egorov, theo các bước sau.

1. Với một tập đo được Lebesgue $A \subseteq [0, 1]$, tìm các hàm liên tục $g_n$ với $g_n \to \mathbf{1}_A$ hầu khắp nơi. Dùng các tập đóng $F_n \subseteq A$ và các tập mở $U_n \supseteq A$ với $m(U_n \setminus F_n) < 2^{-n}$.
2. Suy ra rằng mọi hàm đo được Lebesgue $f$ trên $[0, 1]$ là một giới hạn hầu khắp nơi của các hàm liên tục.
3. Áp dụng @exr:mfn-egoroff-1911 và hoàn tất chứng minh.
:::
