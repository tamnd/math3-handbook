---
title: "Các môđun Verma của sl2"
source: content/A9-lie-algebras/11-highest-weight-modules/05-hwm-sl2.md
source_hash: "586bba71"
translator: agent
reviewed_by: ""
---

Với $\mathfrak{g} = \mathfrak{sl}_2$ ta có $H = \mathbb{C}h$, và một trọng $\lambda$ được biết qua số $\lambda(h)$. Trong mục này ta viết $\lambda$ cho số đó. Nghiệm dương là $\alpha = 2$, và $\mathfrak{n}^+ = \mathbb{C}e$, $\mathfrak{n}^- = \mathbb{C}f$. Có một nghiệm dương, nên $p(i\alpha) = 1$ với mọi số nguyên $i \geq 0$. Các trọng của $M(\lambda)$ là $\lambda, \lambda - 2, \lambda - 4, \dots$, tất cả đều có bội $1$.

## Mọi môđun con

::: proposition prop:hwm-sl2-verma (Các môđun Verma của $\mathfrak{sl}_2$) {lean="none: Mathlib has no Verma modules"}
Cho $\lambda \in \mathbb{C}$. Đặt $v_i = f^iv_\lambda/i!$ với $i \geq 0$ và $v_{-1} = 0$.

1. Các vectơ $v_0, v_1, v_2, \dots$ là một cơ sở của $M(\lambda)$, và
$$ hv_i = (\lambda - 2i)v_i, \qquad fv_i = (i + 1)v_{i+1}, \qquad ev_i = (\lambda - i + 1)v_{i-1} . $$ {#eq:hwm-sl2-action}
2. Nếu $\lambda$ không phải là một số nguyên $\geq 0$, thì $M(\lambda)$ bất khả quy, và $L(\lambda) = M(\lambda)$.
3. Cho $\lambda = m$ là một số nguyên $\geq 0$. Không gian $N$ sinh bởi $v_{m+1}, v_{m+2}, \dots$ là một môđun con đẳng cấu với $M(-m - 2)$. Thương $M(m)/N = L(m)$ đẳng cấu với $V(m)$. Các môđun con của $M(m)$ là $0$, $N$ và $M(m)$.
:::

::: proof
1. Theo @prop:hwm-verma-free các vectơ $f^iv_\lambda$ là một cơ sở, và các $v_i$ cũng vậy. Vectơ $v_0 = v_\lambda$ nguyên thủy có trọng $\lambda$. Vậy các công thức là @eq:sltw-action của @thm:sltw-classification.

2. Theo phần 1, $M(\lambda)$ là môđun của @prop:sltw-infinite, và nó bất khả quy với các $\lambda$ này.

3. Trong công thức cho $ev_i$ thừa số $m - i + 1$ bằng $0$ khi và chỉ khi $i = m + 1$. Vậy $ev_{m+1} = 0$, và $v_{m+1}$ có trọng $m - 2(m + 1) = -m - 2$. Theo @prop:hwm-verma-universal có một đồng cấu
$$ \varphi : M(-m - 2) \to M(m), \qquad v_{-m-2} \mapsto v_{m+1} . $$
Nó đưa $f^iv_{-m-2}$ đến $f^iv_{m+1}$, là một bội khác không của $v_{m+1+i}$. Vậy $\varphi$ đưa một cơ sở đến các bội khác không của các vectơ cơ sở khác nhau. Nó là đơn ánh, và ảnh của nó là $N$.

Thương $M(m)/N$ có số chiều $m + 1$. Cơ sở của nó là tập các lớp của $v_0, \dots, v_m$, và lớp của $v_0$ nguyên thủy có trọng $m$. Theo @thm:sltw-classification thương này bất khả quy, và nó đẳng cấu với $V(m)$. Vậy $N$ là một môđun con tối đại, và theo @thm:hwm-structure nó chứa mọi môđun con $W \neq M(m)$. Số $-m - 2$ là âm, nên $N \cong M(-m - 2)$ bất khả quy theo phần 2. Vậy $W$ là $0$ hoặc $N$.
:::

Môđun con $N$ sinh bởi $v_{m+1}$, một vectơ trọng cao nhất của $M(m)$ không sinh ra toàn bộ môđun này. @fig:hwm-verma-sl2 cho thấy trường hợp $m = 3$.

::: figure fig:hwm-verma-sl2 {fig=a9-hwm-verma-sl2 width=0.95}
Môđun Verma $M(3)$ của $\mathfrak{sl}_2$, với các trọng ở dưới các vectơ cơ sở. Toán tử $e$ đưa $v_4$ đến $0$, nên không có mũi tên nào dẫn từ phần được tô màu sang bên trái. Phần được tô màu là môđun con $M(-3 - 2) = M(-5)$, và thương là $V(3)$.
:::

::: example ex:hwm-sl2-zero (Trọng 0)
Môđun $M(0)$ có môđun con $N \cong M(-2)$, và $M(0)/N$ là môđun tầm thường $V(0)$. Đây là môđun của @ex:ssla-infinite. Môđun con $N$ không có phần bù, vì mệnh đề liệt kê mọi môđun con. Vậy định lý Weyl không đúng cho $M(0)$.
:::

## Các trọng có chung một vô hướng

Toán tử $c = ef + fe + \tfrac12h^2$ giao hoán với tác động (@prop:sltw-c-scalar cho giá trị của nó trên $V(m)$). Trên $M(\lambda)$ nó đưa $v_0$ đến $(h + 2fe + \tfrac12h^2)v_0 = \tfrac12\lambda(\lambda + 2)v_0$. Vậy nó là số này trên toàn bộ $M(\lambda)$. Các số $\tfrac12\lambda(\lambda + 2)$ và $\tfrac12\mu(\mu + 2)$ bằng nhau khi và chỉ khi $(\lambda - \mu)(\lambda + \mu + 2) = 0$. Vậy một đồng cấu khác không $M(\mu) \to M(\lambda)$ chỉ có thể tồn tại khi $\mu = \lambda$ hoặc $\mu = -\lambda - 2$. Ánh xạ $\lambda \mapsto -\lambda - 2$ là phép phản xạ của đường thẳng qua điểm $-1$.

## Một nghiệm đơn của một đại số lớn hơn

Bước từ $v_0$ đến $v_{m+1}$ cũng dùng được bên trong một môđun Verma của $\mathfrak{g}$.

::: lemma lem:hwm-simple-step (Vectơ trọng cao nhất từ một nghiệm đơn) {lean="none: needs Verma modules and the triangular decomposition, which Mathlib does not have"}
Cho $V$ là một $\mathfrak{g}$-môđun với một vectơ trọng cao nhất $v$ có trọng $\lambda$. Cho $\alpha$ là một nghiệm đơn với bộ ba $e_\alpha, h_\alpha, f_\alpha$ của @eq:rtsp-triple. Giả sử $m = \lambda(h_\alpha)$ là một số nguyên $\geq 0$. Khi đó $f_\alpha^{m+1}v$ bằng $0$ hoặc là một vectơ trọng cao nhất có trọng $\lambda - (m + 1)\alpha$. Trong $M(\lambda)$ vectơ $f_\alpha^{m+1}v_\lambda$ khác $0$.
:::

::: proof
Cho $w = f_\alpha^{m+1}v$. Nó có trọng $\lambda - (m + 1)\alpha$. Theo @eq:sltw-commutation, $e_\alpha w = (m + 1)f_\alpha^m(h_\alpha - m)v + f_\alpha^{m+1}e_\alpha v = 0$.

Cho $\beta \neq \alpha$ là một nghiệm dương khác và $x \in L_\beta$. Vì $\beta$ không phải là một bội của $\alpha$ (@thm:rtsp-dim-one), nó có một hệ số dương tại một nghiệm đơn nào đó khác $\alpha$. Vectơ $xw$ thuộc môđun $U(\mathfrak{g})v$ và có trọng $\mu = \lambda - (m + 1)\alpha + \beta$. Trọng này không $\leq \lambda$, vì hệ số của $\lambda - \mu$ tại nghiệm đơn đó là âm. Theo @thm:hwm-structure, $xw = 0$. Vậy $\mathfrak{n}^+w = 0$.

Trong $M(\lambda)$ chọn $f_\alpha$ làm một trong các $y_j$. Khi đó $f_\alpha^{m+1}v_\lambda$ là một vectơ của cơ sở trong @prop:hwm-verma-free.
:::

Vậy nếu $\lambda(h_\alpha)$ là một số nguyên $\geq 0$ với một nghiệm đơn $\alpha$ nào đó, thì $M(\lambda)$ không bất khả quy.

::: check chk:hwm-sl2
1. Với những $\lambda$ nào thì $M(\lambda)$ là một môđun con của một môđun Verma lớn hơn của $\mathfrak{sl}_2$?
2. Tìm số chiều của hạt nhân của $e$ trên $M(\lambda)$ với mỗi $\lambda$.
3. Cho $\mathfrak{g} = \mathfrak{sl}_3$ và $\lambda = 2\varepsilon_1$. Tìm hai vectơ trọng cao nhất của $M(\lambda)$ mà @lem:hwm-simple-step cho, và các trọng của chúng.
:::
