---
title: "Sự thể hiện"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/04-afla-realization.md
source_hash: "5f82f450"
translator: agent
reviewed_by: ""
---

Một phép suy dẫn đếm bậc biến mở rộng tâm thành một đại số Kac-Moody. Ta chứng minh điều này bằng cách nhận diện của Chương 2: các hệ thức, tính sinh, và các iđêan.

Giữ các ký hiệu của @sec:afla-loop. Ánh xạ $D(t^n x) = n t^n x$, $D(K) = 0$ là một [[lie-derivation|phép suy dẫn]] của $\hat L$, tức là toán tử $t\,\frac{d}{dt}$. Thật vậy, $D$ của móc @eq:afla-hat-bracket là $(m + n)t^{m+n}[x, y]$, và $[Dt^m x, t^n y] + [t^m x, Dt^n y]$ thêm vào số hạng $(m + n)\,m\,\delta_{m, -n}(x \mid y)K$, mà số hạng này bằng $0$. Với một phép suy dẫn $D$ của một đại số Lie $L$, không gian $\mathbb{C}d \oplus L$ với $[d, a] = D(a)$ là một đại số Lie: đồng nhất thức Jacobi có $d$ chính là quy tắc $D[a, b] = [Da, b] + [a, Db]$.

::: definition def:afla-affine (Đại số Lie afin) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
**Đại số Lie afin** của $\dot{\mathfrak{g}}$ là $\hat{\mathfrak{g}} = L\dot{\mathfrak{g}} \oplus \mathbb{C}K \oplus \mathbb{C}d$, với $K$ là phần tử tâm và
$$ \begin{aligned} &[t^m x + aK + bd,\ t^n y + a'K + b'd] \\ &\quad = t^{m+n}[x, y] + m\,\delta_{m, -n}(x \mid y)\,K + b\,n\,t^n y - b'\,m\,t^m x . \end{aligned} $$ {#eq:afla-full-bracket}
*Đại số con Cartan* của nó là $\mathfrak{h} = \dot{\mathfrak{h}} \oplus \mathbb{C}K \oplus \mathbb{C}d$, trong đó $\dot{\mathfrak{h}} = t^0\dot{\mathfrak{h}}$.
:::

Đại số con $\mathfrak{h}$ là abel. Ta xem $\lambda \in \dot{\mathfrak{h}}^*$ như một phần tử của $\mathfrak{h}^*$ với $\lambda(K) = \lambda(d) = 0$, và cho $\delta \in \mathfrak{h}^*$ là dạng có $\delta(d) = 1$ và $\delta(\dot{\mathfrak{h}} \oplus \mathbb{C}K) = 0$. Với $x \in \dot{\mathfrak{g}}_\alpha$ và $h \in \dot{\mathfrak{h}}$, @eq:afla-full-bracket cho
$$ [h + aK + bd,\ t^n x] = (\alpha(h) + nb)\, t^n x, \qquad [h + aK + bd,\ t^n h'] = nb\, t^n h' . $$
Vậy $t^n x$ có trọng $\alpha + n\delta$, và $t^n h'$ có trọng $n\delta$.

## Các phần tử sinh

Lấy $e_i \in \dot{\mathfrak{g}}_{\alpha_i}$ và $f_i \in \dot{\mathfrak{g}}_{-\alpha_i}$ với $[e_i, f_i] = \alpha_i^\vee$, $i = 1, \dots, \ell$ (@thm:rtsp-sl2-of-root). Dạng ghép cặp $\dot{\mathfrak{g}}_{-\theta}$ với $\dot{\mathfrak{g}}_\theta$ (@prop:rtsp-orthogonality), nên ta có thể chọn $E_0 \in \dot{\mathfrak{g}}_{-\theta}$ và $F_0 \in \dot{\mathfrak{g}}_\theta$ với $(E_0 \mid F_0) = 1$. Đặt
$$ e_0 = tE_0, \qquad f_0 = t^{-1}F_0, \qquad \alpha_0 = \delta - \theta, \qquad \alpha_0^\vee = K - \theta^\vee , $$
và $\Pi = \{\alpha_0, \dots, \alpha_\ell\}$, $\Pi^\vee = \{\alpha_0^\vee, \dots, \alpha_\ell^\vee\}$. Theo các trọng ở trên, $e_0$ có trọng $-\theta + \delta = \alpha_0$. @fig:afla-realization cho thấy vị trí của $e_0$ và $f_0$ với $\mathfrak{sl}_3$.

::: figure fig:afla-realization {fig=a20-afla-realization width=0.95}
Các tầng $t^{-1}\mathfrak{sl}_3$, $\mathfrak{sl}_3$, $t\,\mathfrak{sl}_3$ của $L\mathfrak{sl}_3$, xếp theo bậc $j = 3n + \operatorname{ht}\alpha$ của $t^n x$ với $x \in \dot{\mathfrak{g}}_\alpha$; các chấm xếp chồng đếm số chiều. Cột tô bóng $j = 1$ chứa $e_1, e_2$ và $e_0 = tE_{31}$, còn cột $j = -1$ chứa các $f_i$. Hàng “dim” cho số chiều của bậc $j$ trên mọi tầng gộp lại.
:::

::: theorem thm:afla-realization (Sự thể hiện của $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $\dot{\mathfrak{g}}$ có kiểu $X$, và cho $\hat A = (a_{ij})_{0 \le i, j \le \ell}$ là ma trận kiểu $X^{(1)}$ mà @prop:gcmx-highest-root dựng từ ma trận $C^T$ của $\dot{\mathfrak{g}}$ (@thm:kmal-finite). Khi đó $(\mathfrak{h}, \Pi, \Pi^\vee)$ là một thể hiện của $\hat A$, và ánh xạ giữ nguyên mọi phần tử của $\mathfrak{h}$ và gửi $e_i, f_i$ đến $e_i, f_i$ là một đẳng cấu $\mathfrak{g}(\hat A) \to \hat{\mathfrak{g}}$.
:::

::: proof
Kế hoạch: tính các ghép cặp của $\Pi$ với $\Pi^\vee$ và so sánh với @eq:gcmx-extend. Sau đó kiểm tra các hệ thức, chỉ ra rằng các $e_i$, $f_i$ và $\mathfrak{h}$ sinh ra mỗi tầng $t^n\dot{\mathfrak{g}}$, và chỉ ra rằng mỗi iđêan khác không đều giao $\mathfrak{h}$ khác không. Khi đó @prop:kmal-recognition áp dụng được.

*Ma trận.* Với $i, j \ge 1$, $\langle \alpha_j, \alpha_i^\vee \rangle$ là phần tử của $C^T$. Vì $\delta$ triệt tiêu trên $\dot{\mathfrak{h}}$ và trên $K$, còn $\theta$, $\alpha_j$ triệt tiêu trên $K$,
$$ \langle \alpha_0, \alpha_j^\vee \rangle = -\langle \theta, \alpha_j^\vee \rangle, \qquad \langle \alpha_j, \alpha_0^\vee \rangle = -\langle \alpha_j, \theta^\vee \rangle = -\frac{2(\theta \mid \alpha_j)}{(\theta \mid \theta)}, \qquad \langle \alpha_0, \alpha_0^\vee \rangle = \langle \theta, \theta^\vee \rangle = 2 . $$
Hai giá trị đầu là $a_{j0}$ và $a_{0j}$ của @eq:gcmx-extend, với $a_{ij} = \langle \alpha_j, \alpha_i^\vee \rangle$. Đẳng thức $\alpha_j(h_\theta) = 2(\theta \mid \alpha_j)/(\theta \mid \theta)$ đúng với mọi dạng bất biến.

*Một thể hiện.* Nếu $\sum_i c_i \alpha_i = 0$, thì giá trị tại $d$ cho $c_0 = 0$, và khi đó mọi $c_i = 0$, vì $\alpha_1, \dots, \alpha_\ell$ là một cơ sở của $\dot{\mathfrak{h}}^*$. Nếu $\sum_i c_i \alpha_i^\vee = 0$, thì thành phần của nó theo $K$ cho $c_0 = 0$, và khi đó mọi $c_i = 0$. Ma trận $\hat A$ là afin, nên hạng của nó là $\ell$ (@thm:gcmx-trichotomy), và $\dim \mathfrak{h} = \ell + 2 = 2(\ell + 1) - \ell$.

*Các hệ thức.* Với $i, j \ge 1$, các hệ thức đúng trong $\dot{\mathfrak{g}}$ (@prop:dynk-serre-hold), và @eq:afla-full-bracket không thêm $K$ nào ở bậc $0$. Các trọng cho $[h, e_i] = \langle \alpha_i, h \rangle e_i$ và $[h, f_i] = -\langle \alpha_i, h \rangle f_i$ với mọi $i$ và mọi $h \in \mathfrak{h}$. Theo @eq:afla-finite-form với $\alpha = -\theta$, và $\nu^{-1}(-\theta) = -\theta^\vee$,
$$ [e_0, f_0] = [tE_0, t^{-1}F_0] = [E_0, F_0] + (E_0 \mid F_0)K = K - \theta^\vee = \alpha_0^\vee . $$
Với $j \ge 1$, $[e_0, f_j] = t[E_0, f_j]$ nằm trong $t\,\dot{\mathfrak{g}}_{-\theta - \alpha_j}$, và $[e_j, f_0] = t^{-1}[e_j, F_0]$ nằm trong $t^{-1}\dot{\mathfrak{g}}_{\theta + \alpha_j}$. Theo @prop:dynk-highest, $\theta + \alpha_j$ không phải là một nghiệm, nên cả hai móc bằng $0$.

*Tính sinh.* Cho $\mathfrak{g}'$ là đại số con sinh bởi $\mathfrak{h}$ và mọi $e_i, f_i$. Theo @prop:dynk-serre-hold, các $e_i$, $f_i$ ($i \ge 1$) và $\dot{\mathfrak{h}}$ sinh ra $t^0\dot{\mathfrak{g}}$. Với $n \in \mathbb{Z}$, cho $V_n = \{x \in \dot{\mathfrak{g}} : t^n x \in \mathfrak{g}'\}$. Vì $[y, t^n x] = t^n[y, x]$ với $y \in \dot{\mathfrak{g}}$, mỗi $V_n$ là một iđêan của $\dot{\mathfrak{g}}$. Ta có $E_0 \in V_1$, nên $V_1 = \dot{\mathfrak{g}}$, vì $\dot{\mathfrak{g}}$ đơn. Với $n \ge 1$, móc $[tx, t^n y] = t^{n+1}[x, y]$ không có $K$, nên $V_n = \dot{\mathfrak{g}}$ cho $[\dot{\mathfrak{g}}, \dot{\mathfrak{g}}] \subseteq V_{n+1}$; và $\dot{\mathfrak{g}}$ hoàn hảo. Bằng quy nạp, $V_n = \dot{\mathfrak{g}}$ với mọi $n \ge 1$. Tương tự, $F_0 \in V_{-1}$ cho $V_{-1} = \dot{\mathfrak{g}}$, và $[t^{-1}x, t^n y] = t^{n-1}[x, y]$ với $n \le -1$ cho $V_n = \dot{\mathfrak{g}}$ với mọi $n \le -1$. Vì $K, d \in \mathfrak{h}$, ta được $\mathfrak{g}' = \hat{\mathfrak{g}}$.

*Các iđêan.* Cho $I$ là một iđêan với $I \cap \mathfrak{h} = 0$. Đại số $\hat{\mathfrak{g}}$ là bao tuyến tính của các vectơ trọng, và $\delta$ độc lập với $\dot{\mathfrak{h}}^*$. Vậy các không gian trọng của nó là $\mathfrak{h}$ ứng với trọng $0$, các đường thẳng $t^n \dot{\mathfrak{g}}_\alpha$ ứng với $\alpha + n\delta$, $\alpha \in \dot\Delta$ (@thm:rtsp-dim-one), và $t^n\dot{\mathfrak{h}}$ ứng với $n\delta$, $n \ne 0$. Theo @lem:kmal-weight-parts, $I$ là tổng các phần của nó trong các không gian này, và phần của nó trong $\mathfrak{h}$ bằng $0$.

Giả sử $t^n X \in I$ với $0 \ne X \in \dot{\mathfrak{g}}_\alpha$. Chọn $Y \in \dot{\mathfrak{g}}_{-\alpha}$ với $(X \mid Y) = 1$. Theo @eq:afla-finite-form, $[t^n X, t^{-n} Y] = \nu^{-1}(\alpha) + nK$. Phần tử này nằm trong $I \cap \mathfrak{h}$, và nó khác $0$, vì $\nu^{-1}(\alpha) \ne 0$ nằm trong $\dot{\mathfrak{h}}$. Giả sử thay vào đó $t^n h \in I$ với $n \ne 0$ và $0 \ne h \in \dot{\mathfrak{h}}$. Dạng không suy biến trên $\dot{\mathfrak{h}}$ (@cor:rtsp-form-on-h), nên có $h' \in \dot{\mathfrak{h}}$ với $(h \mid h') = 1$. Khi đó $[t^n h, t^{-n}h'] = nK$ là một phần tử khác không của $I \cap \mathfrak{h}$. Cả hai trường hợp đều không thể xảy ra, nên $I = 0$.

Bây giờ @prop:kmal-recognition cho đẳng cấu $\mathfrak{g}(\hat A) \to \hat{\mathfrak{g}}$.
:::

Ở đây chỉ các trọng $n\delta$ với $n \ne 0$ mới cần đến số hạng tâm: nếu không có $K$, móc $[t^n X, t^{-n} Y]$ vẫn bằng $\nu^{-1}(\alpha) \ne 0$, nhưng $[t^n h, t^{-n} h']$ sẽ bằng $[h, h'] = 0$.

## Các hệ quả đầu tiên

Theo cách dựng, $\theta = \delta - \alpha_0$, nên $\delta - \alpha_0$ là nghiệm cao nhất của $\dot{\mathfrak{g}}$, như nhận xét ở @sec:ivbf-affine. Theo @prop:gcmx-highest-root, các nhãn của $\hat A$ là $a_0 = 1$ và các hệ số $a_j$ của $\theta = \sum_{j \ge 1} a_j \alpha_j$. Vậy nghiệm ảo cơ sở của @def:ivbf-normalized là $\sum_i a_i \alpha_i = \alpha_0 + \theta = \delta$, chính là $\delta$ của mục này. Ngoài ra $\langle \alpha_i, d \rangle = \delta_{i0}$, như với phần tử $d$ của @sec:ivbf-affine.

Đại số dẫn xuất là $[\hat{\mathfrak{g}}, \hat{\mathfrak{g}}] = \hat L = L\dot{\mathfrak{g}} \oplus \mathbb{C}K$, vì $\hat L$ hoàn hảo và $[d, t^n x] = n t^n x$, $[d, t^0 x] = 0$. Vậy $\hat L$ là đại số $\mathfrak{g}'(\hat A)$ của @prop:kmal-derived, và đại số vòng là $\mathfrak{g}'(\hat A)/\mathbb{C}K$. Đại số của @sec:afla-opening là trường hợp $\dot{\mathfrak{g}} = \mathfrak{sl}_2$, với $E_0 = f$ và $F_0 = e$.

::: example ex:afla-g2 (Ma trận của $G_2^{(1)}$ và của $C_2^{(1)}$)
Với $G_2$, $\alpha_1$ ngắn, ta có $C^T = \left(\begin{smallmatrix} 2 & -3 \\ -1 & 2 \end{smallmatrix}\right)$ và $\theta = 3\alpha_1 + 2\alpha_2$, một nghiệm dài. Khi đó $\langle \theta, \alpha_1^\vee \rangle = 3 \cdot 2 + 2 \cdot (-3) = 0$ và $\langle \theta, \alpha_2^\vee \rangle = 3 \cdot (-1) + 2 \cdot 2 = 1$. Với $(\alpha_2 \mid \alpha_2) = 2$ và $(\alpha_1 \mid \alpha_1) = \tfrac23$, ta được $\theta^\vee = \alpha_1^\vee + 2\alpha_2^\vee$, nên $\langle \alpha_1, \theta^\vee \rangle = 2 - 2 = 0$ và $\langle \alpha_2, \theta^\vee \rangle = -3 + 4 = 1$. Vậy hàng và cột của $0$ là $(2, 0, -1)$:
$$ \hat A = \begin{pmatrix} 2 & 0 & -1 \\ 0 & 2 & -3 \\ -1 & -1 & 2 \end{pmatrix} . $$
Với $C_2$, $\alpha_1$ ngắn, ta có $C^T = \left(\begin{smallmatrix} 2 & -2 \\ -1 & 2 \end{smallmatrix}\right)$, $\theta = 2\alpha_1 + \alpha_2$ và $\theta^\vee = \alpha_1^\vee + \alpha_2^\vee$. Ở đây $\langle \theta, \alpha_1^\vee \rangle = 2$, $\langle \theta, \alpha_2^\vee \rangle = 0$, $\langle \alpha_1, \theta^\vee \rangle = 1$ và $\langle \alpha_2, \theta^\vee \rangle = 0$, nên hàng và cột của $0$ là $(2, -1, 0)$ và $(2, -2, 0)$. Phép kiểm thử `TestUntwisted` dựng $\hat{\mathfrak{g}}$ từ các ma trận và kiểm tra mọi hệ thức với $A_1^{(1)}$, $A_2^{(1)}$, $C_2^{(1)}$ và $G_2^{(1)}$.
:::

::: check chk:afla-realization

1. Với $\dot{\mathfrak{g}} = \mathfrak{sl}_3$, lấy $E_0 = E_{31}$. Tìm $F_0$ với $(E_0 \mid F_0) = 1$ đối với dạng $\operatorname{tr}(xy)$, và tính $[e_0, f_0]$.
2. Giải thích vì sao $V_1$ là một iđêan của $\dot{\mathfrak{g}}$, nhưng $\{x : tx \in I\}$ không nhất thiết là một iđêan khi $I$ chỉ là một không gian con.
:::
