---
title: "Các trung bình trên những hình chữ nhật mỏng"
source: content/N13-harmonic-analysis/12-kakeya/04-hkk-rectangles.md
source_hash: "f05a5db0"
translator: agent
reviewed_by: ""
---

## Mọi hướng cùng một lúc

Hàm cực đại $M_a f(x)$ của Mục 1.7 là cận trên đúng của các trung bình của $|f|$ trên mọi hình chữ nhật mở trong mặt phẳng chứa $x$, với các cạnh theo hướng bất kỳ. Theo @prop:hmx-all-directions nó không bị chặn trên $L^p$ với $p \le 2$. Lý do ở đó là độ lớn của $M_a f$ ở xa. Cây cho một lý do địa phương, dùng được với mọi $p < \infty$.

::: theorem thm:hkk-rectangles (Các hình chữ nhật theo mọi hướng) {lean="none: new; Mathlib has no maximal function over rectangles"}
Với $1 \le p < \infty$ không có hằng số $C$ nào sao cho $\lVert M_a f \rVert_p \le C \lVert f \rVert_p$ với mọi $f \in L^p(\mathbb{R}^2)$. Cũng không có hằng số như vậy ngay cả khi ta chỉ cho phép các hàm chỉ thị của các tập con compact của một hình tròn cố định.
:::

Cho $f$ là hàm chỉ thị của một cây. Một hình chữ nhật mỏng quanh $T_j$ và hình phản xạ $R_j$ của nó có một phần lớn nằm trong $T_j$. Vậy $M_a f$ lớn trên $R_j$, và các tập $R_j$ rời nhau.

::: proof
Cho $T$ có các đỉnh $(-\frac12, 0)$, $(\frac12, 0)$ và $(0, 1)$. Với $\varepsilon > 0$ cho $T_1, \dots, T_N$ với $N = 2^k$ là một cây của $T$ có hợp $E$ với diện tích nhỏ hơn $\varepsilon$. Đáy của $T_j$ có độ dài $w = \frac1N \le \frac12$. Cho $u$ là vectơ từ trung điểm của đáy của $T_j$ đến đỉnh $V_j$, và cho $h = (1, 0)$. Khi đó $|u| \le \frac{\sqrt5}{2}$, và
$$ T_j \cup R_j \subset \big\{ V_j + \tau u + s h : |\tau| \le 1 , \ |s| \le \tfrac w2 \big\} . $$ {#eq:hkk-parallelogram}
Hình bình hành này nằm trong một hình chữ nhật có một cạnh song song với $u$. Cạnh kia của hình chữ nhật không quá $w$, và cạnh song song với $u$ không quá $\sqrt5 + w < 2.8$. Vậy hình bình hành nằm trong một hình chữ nhật mở có diện tích không quá $3w$. Với $x \in R_j$ hình chữ nhật này chứa $x$ và $T_j$, và $|T_j| = \frac w2$. Vậy
$$ M_a 1_E(x) \ge \frac{w/2}{3w} = \frac16 \qquad \Big( x \in \bigcup_j R_j \Big) . $$ {#eq:hkk-one-sixth}
Theo @lem:hkk-reach các $R_j$ rời nhau, nên hợp của chúng có diện tích $|T| = \frac12$. Do đó $\lVert M_a 1_E \rVert_p^p \ge \frac12 \, 6^{-p}$, trong khi $\lVert 1_E \rVert_p^p < \varepsilon$. Mọi tập này nằm trong một hình tròn, và $\varepsilon$ là tùy ý.
:::

::: example ex:hkk-growth (Chuẩn tăng nhanh đến mức nào)
Lấy cây với các tỉ số của @exr:hkk-best-ratio. Diện tích của nó không quá $\frac{2}{k+2} |T|$, và các $R_j$ cùng nhau có diện tích $|T|$. Vậy @eq:hkk-one-sixth cho
$$ \frac{\lVert M_a 1_E \rVert_p}{\lVert 1_E \rVert_p} \ge \frac16 \Big( \frac{k+2}{2} \Big)^{1/p} . $$ {#eq:hkk-growth}
Với $p = 2$ và $k = 10$ vế phải là $\frac{\sqrt6}{6} = 0.408$. Điều này không nói lên gì, vì $M_a 1_E = 1$ trên phần trong của $E$, nên dù sao tỉ số cũng ít nhất là $1$. Vế phải chỉ lớn hơn $1$ khi $k > 70$, tức là khi có nhiều hơn $2^{70}$ tam giác mỏng. Vậy một thí nghiệm nhỏ trên máy tính không cho thấy rằng $M_a$ không bị chặn. Tính theo số phương $N = 2^k$, cận này có cấp $(\log N)^{1/p}$.
:::

Hàm cực đại mạnh của @thm:hmx-strong bị chặn với $p > 1$. Sự khác nhau nằm ở số phương. Với một cây có $N$ tam giác mỏng ta chỉ dùng $N$ phương, và cận phải tăng theo $N$. Mục sau chặn một hàm cực đại có liên quan trong mặt phẳng, và ở đó với $p = 2$ sự tăng chỉ là một lũy thừa của một lôgarit.

## Các tập Nikodym

Với phép lấy đạo hàm cũng có một tập tương tự.

::: definition def:hkk-nikodym (Tập Nikodym) {lean="none: Mathlib has no Nikodym sets"}
Một **tập Nikodym** là một tập $N \subseteq [0, 1]^2$ có diện tích $1$ với tính chất sau. Với mỗi $x \in N$ có một đường thẳng $\ell_x$ với $\ell_x \cap N = \{x\}$.
:::

Nikodym chứng minh năm 1927 rằng các tập như vậy tồn tại [@nikodym1927]. Ta phát biểu điều này mà không chứng minh. Nó có một hệ quả lạ. Lấy một tập compact $F \subset N$ có diện tích lớn hơn $\frac12$, và cho $x \in F$. Một đoạn thẳng của $\ell_x$ quanh $x$ có độ dài $r$ chỉ gặp $F$ tại $x$. Xét các hình chữ nhật quanh đoạn thẳng này có bề rộng dần tới $0$. Chúng chứa ngày càng ít phần của $F$: với mỗi $\eta > 0$, các hình đủ mỏng chỉ gặp $F$ ở những điểm cách $x$ không quá $\eta$. Vậy các trung bình của $1_F$ trên chúng dần tới $0$, mặc dù $1_F(x) = 1$. Định lý Lebesgue sai tại mọi điểm của $F$ đối với các hình chữ nhật mỏng theo mọi hướng. Theo @cor:hmx-strong-differentiation điều này không thể xảy ra khi chỉ có hai phương.

::: check chk:hkk-rectangles
1. Chuẩn của $M_a$ trên $L^\infty(\mathbb{R}^2)$ là bao nhiêu?
2. Hãy chứng minh rằng cũng không có cận $|\{M_a f > \beta\}| \le C \beta^{-p} \lVert f \rVert_p^p$ nào, với $p < \infty$.
3. Chứng minh dùng ở đâu việc các tam giác $T_j$ mỏng?
:::
