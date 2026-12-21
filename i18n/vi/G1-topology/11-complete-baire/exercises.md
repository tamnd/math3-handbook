---
title: Bài tập
source: content/G1-topology/11-complete-baire/exercises.md
source_hash: "b1de3df1"
translator: agent
reviewed_by: ""
---

::: exercise exr:cplt-which-gdelta {level=1}
Tập con nào sau đây của $\mathbb{R}$ là tập $G_\delta$? Tập nào là khả mêtric đầy đủ?

1. $[0, 1)$.
2. $\mathbb{Z}$.
3. $\{ 1/n : n \ge 1 \}$.
4. $\mathbb{Q} \cap [0, 1]$.
:::

::: exercise exr:cplt-sqrt2 {level=1}
Tìm ba thương riêng đầu tiên của $\sqrt{2} - 1$, và điểm $x \in \mathcal{N}$ với $\Phi(x) = \sqrt{2} - 1$ trong @thm:cplt-nn-irrationals.
:::

::: exercise exr:cplt-discrete-uniformity {level=1}
Cho $X$ là một tập với cấu trúc đều gồm mọi tập chứa $\Delta_X$. Những bộ lọc nào trên $X$ là bộ lọc Cauchy? $X$ có đầy đủ không?
:::

::: exercise exr:cplt-interval-metric {level=2}
Cho $U = (0, 1)$ trong $\mathbb{R}$. Viết ra mêtric $\rho$ của @thm:cplt-open-subset, và tính $\rho(2^{-n}, 2^{-n - 1})$. Chứng minh rằng dãy $2^{-n}$ không phải là một dãy Cauchy đối với $\rho$.
:::

::: exercise exr:cplt-closed-polish {level=2}
Chứng minh rằng một tập con đóng và một tập con mở của một không gian Ba Lan là không gian Ba Lan. Chứng minh rằng một không gian Ba Lan khác rỗng không có điểm cô lập là không đếm được.
:::

::: exercise exr:cplt-product-polish {level=2}
Cho $X_1, X_2, \dots$ là các không gian Ba Lan. Chứng minh rằng mêtric $D$ của @thm:metz-countable-product là đầy đủ khi mỗi $d_n$ đầy đủ, và $\prod_n X_n$ là không gian Ba Lan.
:::

::: exercise exr:cplt-open-baire {level=2}
Chứng minh rằng một không gian con mở của một không gian Baire là một không gian Baire. Một không gian con đóng của một không gian Baire có luôn là một không gian Baire không? Xét $\mathbb{Q} \times \{ 0 \}$ trong không gian $(\mathbb{Q} \times \{ 0 \}) \cup (\mathbb{R} \times (0, 1))$, một không gian con của $\mathbb{R}^2$.
:::

::: exercise exr:cplt-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng trong một không gian Baire, giao đếm được của các tập mở trù mật là trù mật, và một tập con $G_\delta$ của một không gian Ba Lan là không gian Ba Lan. In ra các tiên đề mà các chứng minh sử dụng.
:::

::: lean exr:cplt-lean
:::

::: exercise exr:cplt-uniform-topology {level=3}
Cho $X$ là một không gian đều. Gọi $N$ là một lân cận của $x$ khi $U[x] \subseteq N$ với một lân cận đều $U$.

1. Chứng minh rằng các tập $O$ là lân cận của mỗi điểm của chúng tạo thành một tôpô.
2. Chứng minh rằng với mỗi lân cận đều $U$, điểm $x$ nằm trong phần trong của $U[x]$. (Lấy $V$ với $V \circ V \subseteq U$.)
3. Suy ra rằng các lân cận của $x$ trong tôpô này chính là các tập được định nghĩa ở trên.
:::

::: exercise exr:cplt-nn-sigma-compact {level=3}
1. Chứng minh rằng một tập $K \subseteq \mathcal{N}$ là compact khi và chỉ khi nó đóng và có một $b \in \mathcal{N}$ với $x_n \le b_n$ với mọi $x \in K$ và mọi $n$.
2. Chứng minh rằng $\mathcal{N}$ không phải là hợp đếm được của các tập compact. (Chứng minh rằng một tập compact có phần trong rỗng, và dùng @cor:cplt-baire.)
:::

::: exercise exr:cplt-irrationals-nn {level=3}
Chứng minh rằng $\mathbb{P}$ đồng phôi với $\mathbb{Z} \times (\mathbb{P} \cap (0, 1))$ và với $\mathcal{N}$. Gợi ý: $x \mapsto (\lfloor x \rfloor, x - \lfloor x \rfloor)$.
:::

::: exercise exr:cplt-cantor-nn {level=3}
Cho $C = \{ 0, 1 \}^{\mathbb{N}}$, và cho $C_\infty$ là tập con của nó gồm các dãy có vô hạn số hạng bằng $1$. Chứng minh rằng $C_\infty$ là một tập $G_\delta$ của $C$, và ánh xạ gửi $x \in \mathcal{N}$ tới dãy $0^{x_0} 1 \, 0^{x_1} 1 \, 0^{x_2} 1 \dots$ là một phép đồng phôi từ $\mathcal{N}$ lên $C_\infty$. Ở đây $0^k$ là một khối gồm $k$ số không.
:::

::: exercise exr:cplt-alexandroff-paper {level=4 source=alexandroff1924cr}
Ghi chú năm 1924 của Alexandroff chứng minh @thm:cplt-alexandrov cho các không gian khả li, và bài báo cùng năm của Hausdorff bỏ đi điều kiện này [@hausdorff1924]. Hãy phát biểu kết quả của ghi chú đó bằng ngôn ngữ của chương này. Chứng minh của @thm:cplt-alexandrov có dùng tính khả li không? Chứng minh rằng kết quả không còn đúng cho các tập $F_\sigma$: hãy chỉ ra một tập con $F_\sigma$ của một không gian Ba Lan mà không khả mêtric đầy đủ.
:::

::: exercise exr:cplt-weil-paper {level=4 source=weil1937}
Cuốn sách của Weil chứng minh cho các không gian đều những kết quả mà các tác giả trước đó chỉ chứng minh được khi có một mêtric. Hãy chứng minh hai trong số đó. Một tập con đóng của một không gian đều đầy đủ là đầy đủ. Một tập con đầy đủ của một không gian đều có tôpô Hausdorff là đóng.
:::

::: exercise exr:cplt-baire-thesis {level=4 source=baire1899}
Luận án của Baire chỉ ra rằng giới hạn theo từng điểm của các hàm liên tục trên một khoảng là liên tục tại các điểm của một tập trù mật. Hãy chứng minh điều này cho một không gian Baire $X$. Cho $f_n \colon X \to \mathbb{R}$ liên tục với $f_n(x) \to f(x)$ với mỗi $x$.

1. Với $\varepsilon > 0$ và $N$, chứng minh rằng $F_N = \{ x : |f_m(x) - f_n(x)| \le \varepsilon \text{ với mọi } m, n \ge N \}$ là đóng, và các tập $F_N$ phủ $X$.
2. Chứng minh rằng hợp $O_\varepsilon$ của các phần trong của các tập $F_N$ là mở và trù mật, và mỗi điểm của $O_\varepsilon$ có một lân cận mà trên đó $f$ biến thiên không quá $3 \varepsilon$.
3. Suy ra rằng $f$ liên tục tại mỗi điểm của $\bigcap_k O_{1/k}$.
:::
