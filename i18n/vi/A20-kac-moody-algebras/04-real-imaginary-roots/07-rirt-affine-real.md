---
title: "Các nghiệm thực của một đại số afin"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/07-rirt-affine-real.md
source_hash: "44940c3f"
translator: agent
reviewed_by: ""
---

Với một ma trận afin không phân tích được, mỗi nghiệm thực là một nghiệm của một hệ nghiệm hữu hạn cộng với một bội của $\delta$. Ta chứng minh danh sách này cho các ma trận không xoắn và cho $A_2^{(2)}$, và chỉ phát biểu các danh sách còn lại.

Trong mục này, $A$ là một ma trận afin không phân tích được với các chỉ số $0, \dots, \ell$, nghiệm ảo cơ sở $\delta$ và dạng bất biến chuẩn hóa (@def:ivbf-normalized).

::: definition def:rirt-affine-root-system (Hệ nghiệm afin) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
**Hệ nghiệm afin** của $A$ là tập $\Delta^{\mathrm{re}}$ các nghiệm thực của nó.
:::

## Chỉ có hữu hạn lớp

Theo @thm:gcmx-form, dạng trên bao tuyến tính thực của $\Pi$ là nửa xác định dương, và các vectơ đẳng hướng của nó là các bội của $\delta$. Các nhãn có ước chung lớn nhất là $1$, nên $Q/\mathbb{Z}\delta$ là một dàn trong không gian thương theo $\mathbb{R}\delta$, và dạng trên không gian thương này xác định dương. Bình phương độ dài của một nghiệm thực là một trong các số $(\alpha_i \mid \alpha_i)$ theo @prop:rirt-real. Chỉ có hữu hạn điểm dàn có bình phương độ dài bị chặn bởi một số cho trước. Vậy có một tập hữu hạn $F \subseteq Q$ sao cho
$$ \Delta^{\mathrm{re}} \subseteq \bigcup_{\gamma \in F} (\gamma + \mathbb{Z}\delta) . $$ {#eq:rirt-classes}

::: corollary cor:rirt-affine-tits (Nón Tits afin) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Nón Tits của $A$ là $X = \{h \in \mathfrak{h}_{\mathbb{R}} : \langle \delta, h \rangle > 0\} \cup \mathbb{R}K$.
:::

::: proof
@eq:rirt-affine-tits cho một bao hàm thức, và $\mathbb{R}K \subseteq C$. Cho $\langle \delta, h \rangle > 0$ và $\gamma \in F$. Nếu $\gamma + n\delta \in M^{\mathrm{re}}(h)$, thì $\gamma + n\delta \in Q_+$, nên $n \ge -\gamma_i/a_i$ với mỗi $i$, và $\langle \gamma, h \rangle + n\langle \delta, h \rangle < 0$ chặn trên $n$. Vậy $M^{\mathrm{re}}(h)$ hữu hạn, và $h \in X$ theo @prop:rirt-tits.
:::

## Trường hợp không xoắn

Cho $A$ thuộc kiểu $X_\ell^{(1)}$. Theo @prop:gcmx-highest-root, $A$ đến từ ma trận $\dot A$ kiểu $X_\ell$ trên các chỉ số $1, \dots, \ell$, và $a_0 = 1$. Cho $\dot Q$ là dàn sinh bởi $\alpha_1, \dots, \alpha_\ell$, cho $\dot W$ là nhóm con của $W$ sinh bởi $r_1, \dots, r_\ell$, và đặt $\dot\Delta = \dot W\{\alpha_1, \dots, \alpha_\ell\}$.

Lấy hệ nghiệm $\Phi$ kiểu $X_\ell$ của A9, với cơ sở $\alpha_1, \dots, \alpha_\ell$. Các phép phản xạ đơn của nó là $s_j(\alpha_k) = \alpha_k - a_{jk}\alpha_j$, cùng công thức với $r_j$ trên $\dot Q$. Vậy ánh xạ tuyến tính đồng nhất trên các $\alpha_j$ đưa $\Phi = \dot W_\Phi\{\alpha_j\}$ (@thm:wgrp-generated) lên $\dot\Delta$. Nói riêng, nghiệm cao nhất $\theta = \sum_{j \ge 1} a_j\alpha_j = \delta - \alpha_0$ nằm trong $\dot\Delta$, và $\theta - \beta \in \dot Q_+$ với mỗi $\beta \in \dot\Delta$ (@prop:dynk-highest). Ngoài ra $\dot\Delta \subseteq \Delta^{\mathrm{re}}$, và $(\theta \mid \theta) = (\alpha_0 \mid \alpha_0)$, vì $(\delta \mid \alpha_i) = 0$.

::: proposition prop:rirt-affine-real (Các hệ nghiệm afin) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
1. Nếu $A$ thuộc kiểu $X_\ell^{(1)}$, thì $\Delta^{\mathrm{re}} = \{\beta + n\delta : \beta \in \dot\Delta, n \in \mathbb{Z}\}$.
2. Nếu $A = (2, -4; -1, 2)$ thuộc kiểu $A_2^{(2)}$, với $\delta = 2\alpha_0 + \alpha_1$, thì
$$ \Delta^{\mathrm{re}} = \{\pm\alpha_1 + 2n\delta : n \in \mathbb{Z}\} \cup \{\tfrac12(\pm\alpha_1 + (2n - 1)\delta) : n \in \mathbb{Z}\} . $$
Trong cả hai trường hợp, $\Delta = \Delta^{\mathrm{re}} \cup \{n\delta : n \neq 0\}$.
:::

::: proof
Câu cuối suy ra từ @cor:rirt-affine-imaginary. Trong cả hai phần, ta kiểm tra các điều kiện của @lem:rirt-real-test cho tập $S$ ở vế phải.

*Phần 1.* $S$ chứa $\alpha_j = \alpha_j + 0\delta$ với $j \ge 1$, và chứa $\alpha_0 = -\theta + \delta$. Với $j \ge 1$, $r_j(\beta + n\delta) = r_j\beta + n\delta$. Cho $\beta \in \dot\Delta$ và $k = \langle \beta, \alpha_0^\vee \rangle$. Theo @eq:ivbf-coroot, $k = 2(\beta \mid \delta - \theta)/(\alpha_0 \mid \alpha_0) = -2(\beta \mid \theta)/(\theta \mid \theta)$. Vậy
$$ r_0(\beta + n\delta) = \beta + n\delta - k(\delta - \theta) = r_\theta(\beta) + (n - k)\delta , $$
trong đó $r_\theta \in \dot W$ là phép phản xạ của @prop:rirt-real ứng với nghiệm thực $\theta \in \dot\Delta$. Vì $r_\theta\beta \in \dot\Delta$, phần tử này nằm trong $S$. Hệ số của $\alpha_0$ trong $\beta + n\delta$ là $n$. Với $n \ge 1$, mọi hệ số đều $\ge 0$, vì $\beta + \theta \in \dot Q_+$; với $n \le -1$, chúng đều $\le 0$; và $\dot\Delta \subseteq \dot Q_+ \cup (-\dot Q_+)$. Tiếp theo, $(\beta + n\delta \mid \beta + n\delta) = (\beta \mid \beta) > 0$. Cuối cùng, $\beta + n\delta = m\alpha_j$ với $j \ge 1$ buộc $n = 0$ và $m = \pm 1$. Còn $\beta + n\delta = m\alpha_0$ buộc $n = m$ và $\beta = -m\theta$, nên $m = \pm 1$ theo @prop:rirt-real.

*Phần 2.* Viết $x\alpha_0 + y\alpha_1 = (x, y)$. Theo @prop:ivbf-normalized, $(\alpha_0 \mid \alpha_0) = 1$, $(\alpha_0 \mid \alpha_1) = -2$ và $(\alpha_1 \mid \alpha_1) = 4$, nên bình phương độ dài của $(x, y)$ là $(x - 2y)^2$. Các phép phản xạ là $r_0(x, y) = (4y - x, y)$ và $r_1(x, y) = (x, x - y)$. Trong các tọa độ này, $S$ là tập các $(x, y) \in \mathbb{Z}^2$ có $x - 2y = \pm 1$, hoặc có $x - 2y = \pm 2$ và $x \equiv 0 \pmod 4$. Nó chứa $\alpha_0 = (1, 0)$ và $\alpha_1 = (0, 1)$. Các phép phản xạ giữ nguyên $(x - 2y)^2$ và giữ nguyên điều kiện $x \equiv 0 \pmod 4$, nên chúng đưa $S$ vào chính nó. Nếu $x - 2y = \pm 1$ và $x \ge 1$, thì $y = (x \mp 1)/2 \ge 0$; nếu $x - 2y = \pm 2$ và $x \ge 4$, thì $y \ge 1$; trường hợp $x \le 0$ là đối xứng, và $x = 0$ chỉ để lại $\pm\alpha_1$. Các bình phương độ dài là $1$ và $4$. Các bội của $\alpha_0$ trong $S$ là $\pm\alpha_0$, vì $(\pm 2, 0)$ không thỏa $x \equiv 0 \pmod 4$; các bội của $\alpha_1$ là $\pm\alpha_1$.
:::

Với $A_1^{(1)}$, phần 1 cho $\dot\Delta = \{\pm\alpha_1\}$ và cho lại @ex:rirt-real-a11. Trong $A_2^{(2)}$, phần tử $(2, 2) = \alpha_1 + \delta$ không phải là nghiệm, vì $x = 2$ không chia hết cho $4$. Chương trình của Chương 2 tìm được $\dim \mathfrak{g}_{(2,2)} = 0$, và phép kiểm thử `TestTwisted` kiểm tra danh sách này cho tới chiều cao $30$.

::: example ex:rirt-affine-real-c2 (Kiểu $C_2^{(1)}$)
Ở đây $\dot\Delta$ thuộc kiểu $C_2$, với $\alpha_1$ ngắn, $\alpha_2$ dài và $\theta = 2\alpha_1 + \alpha_2$. Các nghiệm thực là các $\beta + n\delta$ với $\beta \in \{\pm\alpha_1, \pm\alpha_2, \pm(\alpha_1 + \alpha_2), \pm(2\alpha_1 + \alpha_2)\}$. Các nghiệm dài là $\pm\alpha_2 + n\delta$ và $\pm(2\alpha_1 + \alpha_2) + n\delta$, với mọi $n$.
:::

## Các ma trận xoắn khác

Với các ma trận xoắn khác, các danh sách có cùng dạng, nhưng ở đây ta không chứng minh chúng. Cho kiểu xoắn ấy khác $A_{2\ell}^{(2)}$. Cho $\mathring\Delta$ là hệ nghiệm hữu hạn của sơ đồ bỏ đi đỉnh $0$, trong $\mathbb{Z}\alpha_1 + \dots + \mathbb{Z}\alpha_\ell$. Theo dạng chuẩn hóa, các nghiệm ngắn của nó có bình phương độ dài $2$. Khi đó các nghiệm thực dương là các nghiệm dương của $\mathring\Delta$ và các $\beta + j\frac{(\beta \mid \beta)}{2}\delta$ với $\beta \in \mathring\Delta$ và $j \ge 1$ [@sharmaviswanath2012, Section 2]. Với $A_{2\ell}^{(2)}$ có $\ell > 1$, cho $\mathring\Delta$ là hệ nghiệm kiểu $B_\ell$ của sơ đồ bỏ đi đỉnh $\ell$, trong $\mathbb{Z}\alpha_0 + \dots + \mathbb{Z}\alpha_{\ell-1}$. Cho $\Phi_s$ là tập các nghiệm ngắn và $\Phi_l$ là tập các nghiệm dài của nó. Tài liệu nguồn đánh số các đỉnh theo thứ tự ngược lại. Khi đó các nghiệm thực có ba loại, với mọi $m \in \mathbb{Z}$ [@kanade2022, Section 2.1]. Các $2\beta + (2m + 1)\delta$ với $\beta \in \Phi_s$ có bình phương độ dài $4$. Các $\beta + m\delta$ với $\beta \in \Phi_l$ có bình phương độ dài $2$. Các $\beta + m\delta$ với $\beta \in \Phi_s$ có bình phương độ dài $1$.

::: check chk:rirt-affine-real
1. Với $A_2^{(1)}$, viết $r_0(\alpha_1 + 2\delta)$ dưới dạng $\beta + n\delta$.
2. Với $A_2^{(2)}$, cho biết $(5, 2)$, $(6, 2)$ và $(8, 3)$ có phải là nghiệm hay không.
:::
