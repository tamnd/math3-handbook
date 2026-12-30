---
title: "Hai đối nghiệm trùng nhau"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/01-afla-opening.md
source_hash: "4f3795f0"
translator: agent
reviewed_by: ""
---

Các vòng nhận giá trị trong $\mathfrak{sl}_2$ mang các phần tử sinh của $A_1^{(1)}$, nhưng hai đối nghiệm của nó trở thành $h$ và $-h$. Một phần tử tâm tách hai đối nghiệm ấy ra.

Lấy $\mathfrak{sl}_2$ với cơ sở $e, f, h$, sao cho $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$. Cho $\mathbb{C}[t, t^{-1}]$ là đại số các đa thức Laurent. Một vòng trong $\mathfrak{sl}_2$ là một tổng hữu hạn $\sum_n t^n x_n$ với $x_n \in \mathfrak{sl}_2$. Ở đây $t^n x$ là cách viết tắt của $t^n \otimes x$. Các vòng lập thành một đại số Lie $L\mathfrak{sl}_2$ với móc
$$ [t^m x, t^n y] = t^{m+n} [x, y] . $$
Đó là đại số Lie $\mathfrak{sl}_2$ sau khi mở rộng vô hướng từ $\mathbb{C}$ lên $\mathbb{C}[t, t^{-1}]$, nên đồng nhất thức Jacobi đúng. Vòng $t^n x$ có bậc $n$.

Bây giờ đặt
$$ e_1 = e, \qquad f_1 = f, \qquad e_0 = tf, \qquad f_0 = t^{-1}e . $$
@fig:afla-opening cho thấy bốn phần tử này giữa các vectơ cơ sở. Khi đó $[e_1, f_1] = h$ và $[e_0, f_0] = t^0 [f, e] = -h$. Ngoài ra $[e_0, f_1] = t[f, f] = 0$ và $[e_1, f_0] = t^{-1}[e, e] = 0$. Vậy các ứng viên cho các đối nghiệm là $\alpha_1^\vee = h$ và $\alpha_0^\vee = -h$. Chúng tác động lên các phần tử sinh như sau:
$$ [\alpha_0^\vee, e_0] = [-h, tf] = 2e_0, \qquad [\alpha_0^\vee, e_1] = -2e_1, \qquad [\alpha_1^\vee, e_0] = -2e_0, \qquad [\alpha_1^\vee, e_1] = 2e_1 . $$
Các số $2, -2, -2, 2$ là các phần tử của $A = \left(\begin{smallmatrix} 2 & -2 \\ -2 & 2 \end{smallmatrix}\right)$, ma trận của $A_1^{(1)}$. Vậy mọi hệ thức của @eq:kmal-relations đều đúng, nhưng với $\alpha_0^\vee + \alpha_1^\vee = 0$.

Điều này không được phép. Một thể hiện của $A$ cần các đối nghiệm độc lập tuyến tính (@def:kmal-realization), và $A$ có hạng $1$, nên $\mathfrak{h}$ cần có số chiều $2 \cdot 2 - 1 = 3$. Trong $\mathfrak{g}(A)$, phần tử $K = \alpha_0^\vee + \alpha_1^\vee$ khác $0$, và tâm là bao tuyến tính của nó (@prop:kmal-centre, @def:ivbf-normalized). Đại số $L\mathfrak{sl}_2$ đã mất phần tử này.

Cách sửa là thêm một vectơ cơ sở mới $K$ giao hoán với mọi phần tử, và đổi móc của các vòng thành
$$ [t^m x, t^n y] = t^{m+n} [x, y] + m \delta_{m, -n} \operatorname{tr}(xy) K . $$ {#eq:afla-sl2-bracket}
Mục 5.3 chứng minh rằng đây là một móc Lie. Bây giờ
$$ [e_0, f_0] = [tf, t^{-1}e] = -h + \operatorname{tr}(fe) K = -h + K . $$
Vậy $\alpha_0^\vee = K - h$ và $\alpha_1^\vee = h$ độc lập tuyến tính, và tổng của chúng là $K$. Vectơ cơ sở thứ ba của $\mathfrak{h}$ là phép suy dẫn $d$ với $[d, t^n x] = n t^n x$; phép suy dẫn này đếm bậc.

Bây giờ ta lấy bậc làm chỉ số: $e_n = t^n e$, $f_n = t^n f$, $h_n = t^n h$. Trong cơ sở này, $e_1$ là $te$, không phải phần tử sinh $e_1 = e$ ở trên. Móc @eq:afla-sl2-bracket trở thành
$$ \begin{aligned} [e_m, f_n] &= h_{m+n} + m \delta_{m, -n} K, & [h_m, e_n] &= 2e_{m+n}, \\ [h_m, f_n] &= -2f_{m+n}, & [h_m, h_n] &= 2m \delta_{m, -n} K , \end{aligned} $$
vì $\operatorname{tr}(ef) = 1$ và $\operatorname{tr}(h^2) = 2$, và $[e_m, e_n] = [f_m, f_n] = 0$.

Cách sửa này dùng được cho mọi đại số Lie đơn hữu hạn chiều $\dot{\mathfrak{g}}$, và đó là cách sửa duy nhất: sai khác một hệ số tỉ lệ và một phép tương đương, các vòng có đúng một số hạng tâm (@thm:afla-cohomology).

::: check chk:afla-opening

1. Trong $L\mathfrak{sl}_2$, tính $[e_0, e_1]$, $[e_0, [e_0, e_1]]$ và $[e_0, [e_0, [e_0, e_1]]]$. Móc cuối cùng cho thấy hệ thức nào của @thm:kmal-serre?
2. Với @eq:afla-sl2-bracket, tính $[h_2, h_{-2}]$ và $[e_{-1}, f_1]$.
:::
