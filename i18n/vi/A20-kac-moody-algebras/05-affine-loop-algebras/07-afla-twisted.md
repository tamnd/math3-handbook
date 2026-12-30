---
title: "Một đại số vòng xoắn"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/07-afla-twisted.md
source_hash: "52e7de58"
translator: agent
reviewed_by: ""
---

Một tự đẳng cấu cấp $2$ của $\mathfrak{sl}_3$ cắt ra một đại số con của đại số vòng. Cùng với mở rộng tâm của nó, đại số con này thể hiện $A_2^{(2)}$, ma trận afin nhỏ nhất không phải là ma trận không xoắn.

Các ma trận kiểu $X^{(1)}$ không vét hết danh sách afin của Chương 1. Với các ma trận còn lại, người ta dùng các điểm bất động của một tự đẳng cấu có cấp hữu hạn. Ta làm đầy đủ trường hợp nhỏ nhất.

::: definition def:afla-twisted-loop (Đại số vòng xoắn) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $\sigma$ là một tự đẳng cấu của $\dot{\mathfrak{g}}$ với $\sigma^2 = 1$, và cho $\dot{\mathfrak{g}} = \mathfrak{g}_0 \oplus \mathfrak{g}_1$, trong đó $\mathfrak{g}_0$ và $\mathfrak{g}_1$ là các không gian riêng ứng với $1$ và $-1$. **Đại số vòng xoắn** của $\sigma$ là
$$ L(\dot{\mathfrak{g}}, \sigma) = \bigoplus_{n \text{ chẵn}} t^n \mathfrak{g}_0 \ \oplus\ \bigoplus_{n \text{ lẻ}} t^n \mathfrak{g}_1 \ \subseteq\ L\dot{\mathfrak{g}} . $$
:::

Nó là tập các điểm bất động của tự đẳng cấu $\tau(t^n x) = (-1)^n t^n \sigma(x)$ của $L\dot{\mathfrak{g}}$, nên nó là một đại số con.

## Tự đẳng cấu của $\mathfrak{sl}_3$

Cho $J$ là ma trận cỡ $3$ có $1$ trên đường chéo phụ và $0$ ở các vị trí khác, và cho $E_{ij}$ là các đơn vị ma trận. Đặt
$$ \sigma(x) = -J x^T J, \qquad \sigma(E_{ij}) = -E_{4-j,\,4-i} . $$
Ánh xạ $x \mapsto -x^T$ là một tự đẳng cấu của $\mathfrak{sl}_3$, và $x \mapsto JxJ$ cũng vậy, vì $J^2 = 1$. Vậy $\sigma$ là một tự đẳng cấu, và $\sigma^2 = 1$. Nó gửi các phần tử sinh $E_{12}, -E_{23}$ đến $-E_{23}, E_{12}$, nên nó hoán đổi hai đỉnh của sơ đồ. Nó giữ nguyên dạng vết: $\operatorname{tr}(\sigma(x)\sigma(y)) = \operatorname{tr}(x^T y^T) = \operatorname{tr}(xy)$.

::: example ex:afla-a22-parts (Hai phần)
Phần bất động $\mathfrak{g}_0$ có cơ sở
$$ H = E_{11} - E_{33}, \qquad X = E_{12} - E_{23}, \qquad Y = E_{21} - E_{32}, $$
với $[H, X] = X$, $[H, Y] = -Y$ và $[X, Y] = H$. Vậy $X$, $2Y$, $2H$ là một cơ sở chuẩn của $\mathfrak{sl}_2$, và $\mathfrak{g}_0 \cong \mathfrak{sl}_2$. Phần $\mathfrak{g}_1$ có số chiều $8 - 3 = 5$ và cơ sở
$$ \begin{aligned} E_{13}, \quad E_{12} + E_{23}, \quad E_{11} - 2E_{22} + E_{33}, \quad E_{21} + E_{32}, \quad E_{31}, \end{aligned} $$
với các trị riêng đối với $\operatorname{ad} H$ là $2, 1, 0, -1, -2$. Các trị riêng của $\operatorname{ad} H$ trên $\mathfrak{g}_0$ là $1, 0, -1$. Như một môđun trên $\mathfrak{g}_0$, phần $\mathfrak{g}_1$ là môđun bất khả quy có số chiều $5$: một phép tính trực tiếp cho
$$ \begin{aligned} (\operatorname{ad} X)\colon E_{31} \mapsto -(E_{21} + E_{32}) \mapsto -(E_{11} - 2E_{22} + E_{33}) \mapsto 3(E_{12} + E_{23}) \mapsto 6E_{13}, \end{aligned} $$
$$ \begin{aligned} (\operatorname{ad} Y)\colon E_{13} \mapsto E_{12} + E_{23} \mapsto -(E_{11} - 2E_{22} + E_{33}) \mapsto -3(E_{21} + E_{32}) \mapsto 6E_{31} . \end{aligned} $$
:::

## Sự thể hiện của $A_2^{(2)}$

Cho $\hat{\mathfrak{g}}^\sigma = L(\mathfrak{sl}_3, \sigma) \oplus \mathbb{C}K \oplus \mathbb{C}d$, với móc @eq:afla-full-bracket trong đó đối chu trình $\psi$ được thay bởi $\tfrac12\psi$:
$$ [t^m x, t^n y] = t^{m+n}[x, y] + \tfrac12\, m\, \delta_{m, -n}\operatorname{tr}(xy)\, K . $$
Một bội của một đối chu trình là một đối chu trình, và $d = t\,\frac{d}{dt}$ đưa $L(\mathfrak{sl}_3, \sigma)$ vào chính nó, nên đây là một đại số Lie. Đại số con Cartan của nó là $\mathfrak{h} = \mathbb{C}H \oplus \mathbb{C}K \oplus \mathbb{C}d$. Đặt
$$ \begin{aligned} e_0 = X, \quad f_0 = 2Y, \quad e_1 = tE_{31}, \quad f_1 = t^{-1}E_{13}, \quad \alpha_0^\vee = 2H, \quad \alpha_1^\vee = -H + \tfrac12 K . \end{aligned} $$
Cho $\alpha_0, \alpha_1, \delta \in \mathfrak{h}^*$ có các giá trị $(1, 0, 0)$, $(-2, 0, 1)$, $(0, 0, 1)$ tại $(H, K, d)$.

::: proposition prop:afla-a22 (Một thể hiện của $A_2^{(2)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $A = \left(\begin{smallmatrix} 2 & -4 \\ -1 & 2 \end{smallmatrix}\right)$, ma trận của $A_2^{(2)}$ trong @sec:gcmx-classification. Khi đó $(\mathfrak{h}, \{\alpha_0, \alpha_1\}, \{\alpha_0^\vee, \alpha_1^\vee\})$ là một thể hiện của $A$, và ánh xạ giữ nguyên mọi phần tử của $\mathfrak{h}$ và gửi $e_i, f_i$ đến $e_i, f_i$ là một đẳng cấu $\mathfrak{g}(A) \to \hat{\mathfrak{g}}^\sigma$. Hơn nữa:

1. $\delta = 2\alpha_0 + \alpha_1$ là nghiệm ảo cơ sở, và $\alpha_0^\vee + 2\alpha_1^\vee = K$ là phần tử tâm chính tắc;
2. các nghiệm là $\pm\alpha_0 + n\delta$ với $n \in \mathbb{Z}$, $\pm 2\alpha_0 + n\delta$ với $n$ lẻ, và $n\delta$ với $n \ne 0$, tất cả đều có bội $1$.
:::

::: proof
Kế hoạch: như với @thm:afla-realization, ta kiểm tra ma trận, các hệ thức, tính sinh và điều kiện về iđêan, rồi dùng @prop:kmal-recognition.

*Các trọng.* Với $v \in \mathfrak{g}_0 \cup \mathfrak{g}_1$ có $[H, v] = wv$, phần tử $t^n v$ có trọng $w\alpha_0 + n\delta$, theo các giá trị tại $H$, $K$, $d$. Vậy $e_0$, $f_0$ có các trọng $\pm\alpha_0$, còn $e_1 = tE_{31}$, $f_1$ có các trọng $\pm(-2\alpha_0 + \delta) = \pm\alpha_1$.

*Ma trận.* $[e_0, f_0] = 2[X, Y] = 2H$, và, với $\operatorname{tr}(E_{31}E_{13}) = 1$,
$$ [e_1, f_1] = [E_{31}, E_{13}] + \tfrac12 K = E_{33} - E_{11} + \tfrac12 K = -H + \tfrac12 K . $$
Các phần tử $a_{ij} = \langle \alpha_j, \alpha_i^\vee \rangle$ là $\alpha_0(2H) = 2$, $\alpha_1(2H) = -4$, $\alpha_0(-H + \tfrac12 K) = -1$ và $\alpha_1(-H + \tfrac12 K) = 2$. Các nghiệm độc lập tuyến tính nhờ các giá trị của chúng tại $H$ và $d$, và các đối nghiệm độc lập tuyến tính nhờ các thành phần của chúng theo $K$. Hạng của $A$ là $1$, và $\dim \mathfrak{h} = 3 = 2 \cdot 2 - 1$.

*Các hệ thức.* Các trọng cho $[h, e_i] = \langle \alpha_i, h \rangle e_i$ và $[h, f_i] = -\langle \alpha_i, h \rangle f_i$. Móc $[e_0, f_1] = t^{-1}[X, E_{13}]$ có $H$-trọng $1 + 2 = 3$, và $[e_1, f_0] = 2t[E_{31}, Y]$ có $H$-trọng $-3$. Không có vectơ nào của $\mathfrak{sl}_3$ có các trọng này, nên cả hai móc bằng $0$.

*Tính sinh.* Cho $\mathfrak{g}'$ là đại số con sinh bởi $\mathfrak{h}$ và các $e_i$, $f_i$. Nó chứa $H, X, Y$, do đó chứa $t^0\mathfrak{g}_0$. Với $n \in \mathbb{Z}$, cho $V_n$ là tập các $v$ trong $\mathfrak{g}_0$ ($n$ chẵn) hoặc trong $\mathfrak{g}_1$ ($n$ lẻ) với $t^n v \in \mathfrak{g}'$. Mỗi $V_n$ ổn định dưới $\operatorname{ad} X$ và $\operatorname{ad} Y$. Ta có $E_{31} \in V_1$, và dãy của @ex:afla-a22-parts cho cả năm vectơ cơ sở, nên $V_1 = \mathfrak{g}_1$. Tương tự, $E_{13} \in V_{-1}$ cho $V_{-1} = \mathfrak{g}_1$. Tiếp theo, $[\mathfrak{g}_0, \mathfrak{g}_1]$ là một môđun con khác không của $\mathfrak{g}_1$, nên nó bằng $\mathfrak{g}_1$. Và $[\mathfrak{g}_1, \mathfrak{g}_1] \subseteq \mathfrak{g}_0$ là một iđêan của $\mathfrak{g}_0$ chứa $[E_{31}, E_{13}] = -H$; vì $\mathfrak{g}_0 \cong \mathfrak{sl}_2$ đơn, iđêan này bằng $\mathfrak{g}_0$. Với $n \ge 1$, $[tu, t^n v] = t^{n+1}[u, v]$ không có số hạng theo $K$. Vậy nếu $V_n$ đầy đủ, tức là $V_n$ bằng $\mathfrak{g}_0$ hoặc $\mathfrak{g}_1$ tùy theo $n$ chẵn hay lẻ, thì $V_{n+1}$ cũng đầy đủ, và bằng quy nạp, mọi $V_n$ với $n \ge 1$ đều đầy đủ. Trường hợp $n \le -1$ cũng vậy, với $t^{-1}\mathfrak{g}_1$. Vậy $\mathfrak{g}' = \hat{\mathfrak{g}}^\sigma$.

*Các iđêan.* Trọng $0$ có không gian $\mathfrak{h}$, và mỗi trọng khác có một đường thẳng $t^n\mathbb{C}v$. Cho $I$ là một iđêan với $I \cap \mathfrak{h} = 0$; theo @lem:kmal-weight-parts, nó là bao tuyến tính của các vectơ trọng. Cho $t^n v \in I$ có trọng $w\alpha_0 + n\delta \ne 0$. Dạng $\operatorname{tr}$ không suy biến trên $\mathfrak{sl}_3$, $\mathfrak{g}_0 \perp \mathfrak{g}_1$ vì $\sigma$ giữ nguyên dạng này, và dạng này ghép cặp các $H$-trọng $w$ và $-w$. Vậy có $u$ trong cùng phần với $H$-trọng $-w$ và $\operatorname{tr}(vu) = 1$. Khi đó $[t^n v, t^{-n}u] = [v, u] + \tfrac12 nK$. Với $n \ne 0$, thành phần của nó theo $K$ khác $0$. Với $n = 0$, ta có $w = \pm 1$, và $[v, u]$ là một bội khác không của $[X, Y] = H$. Trong cả hai trường hợp, $I \cap \mathfrak{h} \ne 0$, điều này không thể xảy ra. Vậy $I = 0$, và @prop:kmal-recognition cho đẳng cấu.

*Phần 1 và 2.* Các nhãn của $A_2^{(2)}$ là $(2, 1)$ và các đối nhãn là $(1, 2)$ (@def:gcmx-marks). Vậy nghiệm ảo cơ sở là $2\alpha_0 + \alpha_1$, với các giá trị $(0, 0, 1)$, tức là $\delta$; và $2H + 2(-H + \tfrac12 K) = K$. Các trọng $w\alpha_0 + n\delta$ với $n$ chẵn có $w \in \{1, 0, -1\}$, đến từ $\mathfrak{g}_0$; các trọng với $n$ lẻ có $w \in \{2, 1, 0, -1, -2\}$, đến từ $\mathfrak{g}_1$. Mỗi không gian là một đường thẳng, trừ không gian của trọng $0$.
:::

Cách đánh số ở đây ngược với cách đánh số trong @thm:afla-realization. Ở đó $e_1, \dots, e_\ell$ nằm ở bậc $0$ và $e_0$ mang $t$. Ở đây $e_0$ nằm ở bậc $0$, và $e_1$ mang $t$. Phần tử $d$ là toán tử bậc $t\,\frac{d}{dt}$, nên $\delta$, dạng có $\delta(d) = 1$ và triệt tiêu trên $H$ và $K$, là nghiệm ảo cơ sở $\sum_i a_i\alpha_i$ của Chương 1. Phần tử $d$ này không phải là phần tử $d$ của @sec:ivbf-affine. Phần tử $d$ của mục ấy phải thỏa $\langle \alpha_i, d \rangle = \delta_{i0}$, và ở đây phần tử đó là $d' = H + 2d$, sai khác một bội của $K$.

Thừa số $\tfrac12$ trong đối chu trình cố định tỉ lệ của $K$. Với chính $\psi$, cùng các $e_i$ và $f_i$ ấy cho $\alpha_0^\vee + 2\alpha_1^\vee = 2K$. Với $\tfrac12\psi$, dạng $(t^m x \mid t^n y) = \tfrac12\delta_{m, -n}\operatorname{tr}(xy)$, $(K \mid d) = 1$, $(K \mid K) = (d \mid d) = 0$ là bất biến theo phép tính trong @prop:afla-form. Trên các đối nghiệm, nó cho ma trận $\left(\begin{smallmatrix} 4 & -2 \\ -2 & 1 \end{smallmatrix}\right)$. Đây là $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_i a_{ji}$ với $\varepsilon = (2, \tfrac12) = (a_0/a_0^\vee, a_1/a_1^\vee)$, như trong @ex:ivbf-normalized-twisted. Nghiệm $\pm\alpha_0 + n\delta$ có bình phương độ dài $1$, và $\pm 2\alpha_0 + n\delta$ có bình phương độ dài $4$. Đây là các nghiệm thực của @prop:rirt-affine-real, viết với $\alpha_1 = \delta - 2\alpha_0$. @fig:afla-twisted cho thấy sự phân bậc.

::: figure fig:afla-twisted {fig=a20-afla-twisted width=0.9}
Cơ sở của $L(\mathfrak{sl}_3, \sigma)$ ở các bậc $n = -2, \dots, 3$: cột $n$ chứa các trị riêng $w$ của $\operatorname{ad} H$ trên phần đi cùng $t^n$, ba trị riêng với $n$ chẵn và năm trị riêng với $n$ lẻ. Điểm $(n, w)$ có trọng $w\alpha_0 + n\delta$. Được tô nổi bật: $e_0$ tại $(0, 1)$ và $e_1$ tại $(1, -2)$. Đường tròn tại $(1, 0)$ là nghiệm $\delta$.
:::

`TestA22` kiểm tra các phép tính này: $\sigma$, các móc của hai phần, ma trận $A$, các hệ thức của @eq:kmal-relations, tổng $2K$ ứng với $\psi$ và ma trận Gram.

## Trường hợp tổng quát

Cùng một cách dựng dùng được cho mọi tự đẳng cấu sơ đồ. Ta chỉ phát biểu kết quả này, không chứng minh.

::: theorem thm:afla-twisted (Các đại số afin xoắn) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $\dot{\mathfrak{g}}$ là đại số đơn kiểu $A_{2\ell - 1}$, $A_{2\ell}$, $D_{\ell + 1}$, $E_6$ hoặc $D_4$, và cho $\sigma$ là một tự đẳng cấu sơ đồ của $\dot{\mathfrak{g}}$ có cấp $r$, với $r = 3$ trong trường hợp cuối và $r = 2$ trong các trường hợp còn lại. Cho $\eta = e^{2\pi i/r}$, và định nghĩa $\tau$ trên $\hat L \oplus \mathbb{C}d$ bởi $\tau(t^n x) = \eta^{-n} t^n \sigma(x)$, $\tau(K) = K$, $\tau(d) = d$. Khi đó các điểm bất động của $\tau$ lập thành một đại số đẳng cấu với $\mathfrak{g}(A)$, với $A$ có kiểu $A_{2\ell - 1}^{(2)}$, $A_{2\ell}^{(2)}$, $D_{\ell + 1}^{(2)}$, $E_6^{(2)}$ hoặc $D_4^{(3)}$, theo cùng thứ tự.
:::

Phát biểu này là [@kleshchev2007, Proposition 8.2.1], và cách dựng này là chủ đề của [@kac1990, Chapter 8]. Với $r = 2$, các điểm bất động là đại số vòng xoắn cùng với $K$ và $d$ được thêm vào. @prop:afla-a22 là trường hợp $A_2^{(2)}$, với các phần tử sinh được viết ra cụ thể.

::: check chk:afla-twisted

1. Tính $\sigma(E_{12} + E_{23})$ và $\sigma(E_{11} - 2E_{22} + E_{33})$ từ $\sigma(E_{ij}) = -E_{4-j,4-i}$.
2. Viết nghiệm $\alpha_0 + \alpha_1$ dưới dạng $w\alpha_0 + n\delta$, và cho một vectơ của $\hat{\mathfrak{g}}^\sigma$ có trọng này.
:::
