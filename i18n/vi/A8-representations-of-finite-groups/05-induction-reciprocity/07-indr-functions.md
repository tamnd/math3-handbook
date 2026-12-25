---
title: "Phép cảm sinh bằng hàm"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/07-indr-functions.md
source_hash: "dee87575"
translator: agent
reviewed_by: ""
---

Tích tensor $\mathbb{C}[G] \otimes_{\mathbb{C}[H]} W$ là một mô hình của biểu diễn cảm sinh. Một mô hình thứ hai dùng các hàm trên $G$, và nó không cần chọn các phần tử đại diện của lớp kề.

::: proposition prop:indr-function-model (Biểu diễn cảm sinh dưới dạng hàm)
Cho $\sigma: H \to \mathrm{GL}(W)$ là một biểu diễn. Gọi $F$ là không gian các hàm $f: G \to W$ với $f(hx) = \sigma(h)f(x)$ với mọi $h \in H$ và $x \in G$, cùng với $(g \cdot f)(x) = f(xg)$. Khi đó $F$ là một biểu diễn của $G$, và
$$ \Psi(f) = \frac{1}{|H|}\sum_{x \in G} x \otimes f(x^{-1}) $$
là một đẳng cấu $\Psi: F \to \operatorname{Ind}_H^G W$.
:::

::: proof
Nếu $f \in F$, thì $(g \cdot f)(hx) = f(hxg) = \sigma(h)f(xg)$, nên $g \cdot f \in F$. Ngoài ra $(g' \cdot (g \cdot f))(x) = f(xg'g)$, nên đây là một tác động. Với $h \in H$, $xh \otimes f(h^{-1}x^{-1}) = xh \otimes \sigma(h)^{-1}f(x^{-1}) = x \otimes f(x^{-1})$. Vậy các số hạng không đổi trên mỗi lớp kề $xH$, và $\Psi(f) = \sum_i g_i \otimes f(g_i^{-1})$. Phép thế $x = gy$ cho $\Psi(g \cdot f) = g\Psi(f)$.

Các lớp kề phải $Hg_i^{-1}$ phủ $G$, và $f(hg_i^{-1}) = \sigma(h)f(g_i^{-1})$. Vậy $f \mapsto (f(g_i^{-1}))_i$ là một song ánh $F \to W^t$, và $\dim F = [G : H]\dim W$. Nếu $\Psi(f) = 0$, thì mỗi $f(g_i^{-1})$ bằng $0$, vì tổng $\bigoplus_i g_i \otimes W$ là tổng trực tiếp. Vậy $f = 0$, và $\Psi$ là một ánh xạ đơn ánh giữa hai không gian có cùng số chiều.
:::

::: lean prop:indr-function-model
:::

Với $H = 1$ và $W = \mathbb{C}$, $F$ là không gian mọi hàm trên $G$, và $g \cdot \delta_y = \delta_{yg^{-1}}$ với hàm chỉ thị $\delta_y$ của $y$. Ánh xạ $\Psi$ biến $\delta_y$ thành vectơ cơ sở $e_{y^{-1}}$ của $\mathbb{C}[G]$. Vậy $\operatorname{Ind}_1^G 1$ là biểu diễn chính quy, trong cả hai mô hình.

Mô hình hàm cho cặp liên hợp thứ hai. Với một biểu diễn $V$ của $G$, ánh xạ $\phi \mapsto (v \mapsto \phi(v)(1))$ là một đẳng cấu $\operatorname{Hom}_G(V, F) \cong \operatorname{Hom}_H(\operatorname{Res}V, W)$. Nghịch đảo của nó biến $\alpha$ thành $v \mapsto (x \mapsto \alpha(xv))$. Vậy $\operatorname{Ind}$ vừa là liên hợp phải vừa là liên hợp trái của $\operatorname{Res}$. Với một nhóm vô hạn và một nhóm con có chỉ số vô hạn, hai mô hình khác nhau.

::: check chk:indr-functions
1. Cho $H = G$. Chứng minh rằng $f \mapsto f(1)$ là một đẳng cấu $F \to W$.
2. Cho $H = \{1, (1\ 2)\}$ trong $S_3$ và $W = \mathbb{C}$ với tác động tầm thường. $\dim F$ bằng bao nhiêu?
3. Trong cùng trường hợp đó, tìm các hàm trong $F$ mà $G$ giữ cố định.
:::
