---
title: "Các trọng cơ bản và vectơ Weyl"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/06-afla-weights.md
source_hash: "903aa047"
translator: agent
reviewed_by: ""
---

Các trọng cơ bản của $X^{(1)}$ đến từ các trọng cơ bản của $\dot{\mathfrak{g}}$ bằng cách cộng thêm các bội của $\Lambda_0$. Các đối nhãn cho các mức, và số Coxeter đối ngẫu cho mức của $\rho$.

Giữ các ký hiệu của @sec:afla-roots. Các giá trị $\langle \lambda, \alpha_i^\vee \rangle$ với $i = 0, \dots, \ell$ chỉ xác định $\lambda \in \mathfrak{h}^*$ sai khác một bội của $\delta$, vì $\delta$ triệt tiêu trên mọi đối nghiệm và $\delta(d) = 1$. Ta cố định bội đó bằng giá trị tại $d$.

::: definition def:afla-fundamental (Các trọng cơ bản của $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Các *trọng cơ bản* của $\hat{\mathfrak{g}}$ là các $\Lambda_0, \dots, \Lambda_\ell \in \mathfrak{h}^*$ với $\langle \Lambda_i, \alpha_j^\vee \rangle = \delta_{ij}$ và $\langle \Lambda_i, d \rangle = 0$. Một trọng $\lambda \in \mathfrak{h}^*$ là *nguyên* nếu mọi $\langle \lambda, \alpha_i^\vee \rangle$ đều là số nguyên, và là *nguyên trội* nếu ngoài ra chúng đều $\ge 0$. Cho $P$ và $P_+$ là tập các trọng như thế.
:::

Trọng $\Lambda_0$ chính là trọng của @sec:ivbf-affine. Nó triệt tiêu trên $\alpha_1^\vee, \dots, \alpha_\ell^\vee$, do đó trên $\dot{\mathfrak{h}}$, và $\langle \Lambda_0, K \rangle = \langle \Lambda_0, \alpha_0^\vee + \theta^\vee \rangle = 1$. Cho $\omega_1, \dots, \omega_\ell \in \dot{\mathfrak{h}}^*$ là các [[fundamental-weight|trọng cơ bản]] của $\dot{\mathfrak{g}}$, với $\langle \omega_i, \alpha_j^\vee \rangle = \delta_{ij}$, và cho $\dot\rho = \omega_1 + \dots + \omega_\ell$ là vectơ Weyl của $\dot{\mathfrak{g}}$ (@prop:wchf-rho). Như trong @sec:afla-realization, chúng triệt tiêu trên $K$ và $d$.

::: proposition prop:afla-weights (Các trọng của $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
1. $\Lambda_i = \omega_i + a_i^\vee \Lambda_0$ với $i = 1, \dots, \ell$.
2. $P = \bigoplus_i \mathbb{Z}\Lambda_i \oplus \mathbb{C}\delta$ và $P_+ = \sum_i \mathbb{Z}_{\ge 0}\Lambda_i + \mathbb{C}\delta$. Trọng $\lambda = \sum_i m_i \Lambda_i + c\delta$ có mức $k = \sum_i a_i^\vee m_i$, và $k \ge 0$ với $\lambda \in P_+$.
3. Với mỗi $k \ge 0$, modulo $\mathbb{C}\delta$ chỉ có hữu hạn phần tử của $P_+$ có mức $k$. Ánh xạ $\lambda \mapsto \lambda|_{\dot{\mathfrak{h}}}$ là một song ánh từ tập này lên tập các trọng nguyên trội $\mu$ của $\dot{\mathfrak{g}}$ với $\langle \mu, \theta^\vee \rangle \le k$.
4. Vectơ $\rho = \Lambda_0 + \dots + \Lambda_\ell$ là một vectơ Weyl của $\hat{\mathfrak{g}}$ (@def:ivbf-weyl-vector), và $\rho = \dot\rho + h^\vee \Lambda_0$, trong đó $h^\vee$ là số Coxeter đối ngẫu. Mức của nó là $h^\vee$.
:::

::: proof
*Phần 1.* Cả hai vế triệt tiêu tại $d$. Tại $\alpha_j^\vee$ với $j \ge 1$, vế phải bằng $\delta_{ij} + 0$. Tại $\alpha_0^\vee = K - \theta^\vee$, vế phải bằng $-\langle \omega_i, \theta^\vee \rangle + a_i^\vee = 0$, vì $\theta^\vee = \sum_{j \ge 1} a_j^\vee \alpha_j^\vee$ (@prop:afla-form).

*Phần 2.* Các đối nghiệm và $d$ lập thành một cơ sở của $\mathfrak{h}$, và $\Lambda_0, \dots, \Lambda_\ell, \delta$ là cơ sở đối ngẫu của nó. Vậy $\lambda = \sum_i \langle \lambda, \alpha_i^\vee \rangle \Lambda_i + \langle \lambda, d \rangle \delta$, và điều này cho $P$ và $P_+$. Mức là $\langle \lambda, K \rangle = \sum_i a_i^\vee m_i$, vì $\delta(K) = 0$. Mọi $a_i^\vee > 0$, nên $k \ge 0$ trên $P_+$.

*Phần 3.* Modulo $\mathbb{C}\delta$, một phần tử của $P_+$ có mức $k$ là một bộ $(m_0, \dots, m_\ell)$ các số nguyên $m_i \ge 0$ với $\sum_i a_i^\vee m_i = k$. Mỗi $m_i \le k$, nên chỉ có hữu hạn bộ như thế. Theo phần 1, hạn chế lên $\dot{\mathfrak{h}}$ là $\mu = \sum_{i \ge 1} m_i \omega_i$, một trọng nguyên trội, và $\langle \mu, \theta^\vee \rangle = \sum_{i \ge 1} a_i^\vee m_i = k - m_0 \le k$. Ngược lại, cho trước $\mu$, các số $m_i = \langle \mu, \alpha_i^\vee \rangle$ với $i \ge 1$ và $m_0 = k - \langle \mu, \theta^\vee \rangle$ cho tạo ảnh duy nhất.

*Phần 4.* $\langle \rho, \alpha_j^\vee \rangle = 1$ với mọi $j$. Theo phần 1, $\rho = \Lambda_0 + \sum_{i \ge 1}(\omega_i + a_i^\vee \Lambda_0) = \dot\rho + (1 + \sum_{i \ge 1} a_i^\vee)\Lambda_0$. Vì $a_0^\vee = 1$, hệ số này là $h^\vee = \sum_i a_i^\vee$ (@def:gcmx-marks). Mức của $\dot\rho$ bằng $0$, nên mức của $\rho$ là $h^\vee$.
:::

Theo @def:ivbf-weyl-vector, các vectơ Weyl còn lại là $\rho + c\delta$; ta chọn vectơ có $\langle \rho, d \rangle = 0$. Vì $\langle \dot\rho, \theta^\vee \rangle = \sum_{i \ge 1} a_i^\vee$, phần 4 cũng cho $h^\vee = 1 + \langle \dot\rho, \theta^\vee \rangle$.

::: example ex:afla-levels (Các trọng có mức thấp)
Với $A_\ell^{(1)}$, mọi đối nhãn đều bằng $1$, vì $\theta^\vee = \alpha_1^\vee + \dots + \alpha_\ell^\vee$. Vậy các phần tử của $P_+$ có mức $k$, modulo $\mathbb{C}\delta$, là các $\sum_i m_i \Lambda_i$ với $m_0 + \dots + m_\ell = k$, và có $\binom{k + \ell}{\ell}$ phần tử như thế. Với $\widehat{\mathfrak{sl}}_2$ ở mức $2$, chúng là $2\Lambda_0$, $\Lambda_0 + \Lambda_1$ và $2\Lambda_1$. Với $\widehat{\mathfrak{sl}}_3$ ở mức $2$ có $6$ phần tử, từ $2\Lambda_0$ đến $\Lambda_1 + \Lambda_2$; @fig:afla-levels cho thấy các mức $1, 2, 3$. Ở đây $h^\vee = \ell + 1$.

Với $C_2$, $\alpha_1$ ngắn, ta có $\theta^\vee = \alpha_1^\vee + \alpha_2^\vee$ (@ex:afla-g2), nên các đối nhãn của $C_2^{(1)}$ là $(1, 1, 1)$ và $h^\vee = 3$. Theo phần 2 của @prop:afla-form, $a_i^\vee = \tfrac12 a_i(\alpha_i \mid \alpha_i)$; với các nhãn $(1, 2, 1)$ và các bình phương độ dài $1, 2$, ta lại được $a_1^\vee = 1$, $a_2^\vee = 1$. Với $G_2$, $\alpha_1$ ngắn, ta có $\theta^\vee = \alpha_1^\vee + 2\alpha_2^\vee$, nên các đối nhãn là $(1, 1, 2)$ và $h^\vee = 4$; phép kiểm tra thứ hai là $a_1^\vee = \tfrac12 \cdot 3 \cdot \tfrac23 = 1$ và $a_2^\vee = \tfrac12 \cdot 2 \cdot 2 = 2$. Cả hai đều khớp với bảng của @sec:gcmx-marks. Ở mức $1$, đại số $G_2^{(1)}$ có hai trọng $\Lambda_0, \Lambda_1$; ở mức $2$, nó có $2\Lambda_0$, $\Lambda_0 + \Lambda_1$, $2\Lambda_1$ và $\Lambda_2$. Phép kiểm thử `TestCountLevel` đếm các tập này.
:::

::: figure fig:afla-levels {fig=a20-afla-levels width=0.9}
Các phần tử $m_0\Lambda_0 + m_1\Lambda_1 + m_2\Lambda_2$ của $P_+$ có mức $k = 1, 2, 3$ của $\widehat{\mathfrak{sl}}_3$, modulo $\mathbb{C}\delta$. Mỗi điểm nằm tại trọng tâm $(m_0P_0 + m_1P_1 + m_2P_2)/k$ của một tam giác, nên các đỉnh là $k\Lambda_0, k\Lambda_1, k\Lambda_2$. Số điểm lần lượt là $3, 6, 10$.
:::

::: check chk:afla-weights

1. Liệt kê các phần tử của $P_+$ có mức $3$ của $G_2^{(1)}$, modulo $\mathbb{C}\delta$.
2. Viết $\rho$ của $C_2^{(1)}$ dưới dạng $\dot\rho + c\Lambda_0$, và cho biết mức của nó.
:::
