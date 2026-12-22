---
title: "Các phép cắt sắc"
source: content/N13-harmonic-analysis/05-littlewood-paley/04-hlp-sharp.md
source_hash: "6f583f36"
translator: agent
reviewed_by: ""
---

Trên đường thẳng ta cũng có thể chia các tần số mà không có phần chồng lên nhau. Với một khoảng $I \subset \mathbb{R}$ gọi $S_I$ là toán tử có ký hiệu $1_I$. Với $I$ có các đầu mút $a < b$, phép điều biến $M_a f(x) = e^{2\pi i a x} f(x)$ và biến đổi Hilbert cho, như trong @eq:hht-modulation,
$$ S_I = \frac i2 \big( M_a H M_{-a} - M_b H M_{-b} \big) . $$ {#eq:hlp-interval}
Theo @thm:hht-riesz vế phải là một toán tử bị chặn trên $L^p(\mathbb{R})$ với $1 < p < \infty$, và nó định nghĩa $S_I$ ở đó. Với một danh sách các khoảng ta cần một cận cho cả danh sách. Các thừa số $M_a$ không thay đổi $|f|$ và cũng không thay đổi $|Hf|$, nên mọi khoảng dẫn đến cùng một toán tử $H$.

::: lemma lem:hlp-intervals (Một danh sách các khoảng) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Cho $1 < p < \infty$. Có $C_p$ sao cho với mọi khoảng bị chặn $I_1, \dots, I_N$ và mọi $f_1, \dots, f_N \in L^p(\mathbb{R})$
$$ \Big\lVert \Big( \sum_{j=1}^N |S_{I_j} f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p \Big\lVert \Big( \sum_{j=1}^N |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$ {#eq:hlp-intervals}
:::

::: proof
Gọi $a_j < b_j$ là các đầu mút của $I_j$. Theo @eq:hlp-interval $|S_{I_j} f_j| \le \frac12 |H M_{-a_j} f_j| + \frac12 |H M_{-b_j} f_j|$. Ta áp dụng @prop:hlp-marcinkiewicz-zygmund với $T = H$ cho danh sách $(M_{-a_j} f_j)_j$, rồi cho danh sách $(M_{-b_j} f_j)_j$. Trong cả hai trường hợp vế phải của @eq:hlp-marcinkiewicz-zygmund là vế phải của @eq:hlp-intervals. Vậy $C_p = \frac{B_p}{A_p} N_p$ là đủ, ở đó $N_p$ là chuẩn của $H$.
:::

::: theorem thm:hlp-sharp (Các mảnh cắt sắc) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Cho $1 < p < \infty$, và với $j \in \mathbb{Z}$ gọi $D_j$ là toán tử trên $L^p(\mathbb{R})$ có ký hiệu $1_{\{2^j \le |\xi| < 2^{j+1}\}}$. Có $c_p, C_p > 0$ với
$$ c_p \lVert f \rVert_p \le \Big\lVert \Big( \sum_{j \in \mathbb{Z}} |D_j f|^2 \Big)^{1/2} \Big\rVert_p \le C_p \lVert f \rVert_p \qquad (f \in L^p(\mathbb{R})) . $$ {#eq:hlp-sharp}
:::

Toán tử $D_j$ chỉ thấy $\Delta_j f$ và $\Delta_{j+1} f$, nên các phép cắt sắc tác động lên một danh sách mà ta đã biết độ lớn.

::: proof
*Cận trên.* Với $2^j \le |\xi| < 2^{j+1}$ các ký hiệu của $\Delta_j$ và $\Delta_{j+1}$ có tổng $1$, theo @eq:hlp-telescope. Vậy $D_j f = D_j (\Delta_j f + \Delta_{j+1} f)$ với $f \in L^2 \cap L^p$, và với $f \in L^p$ vì mọi toán tử này bị chặn trên $L^p$. Toán tử $D_j$ là tổng của các $S_I$ ứng với hai khoảng. Với $|j| \le J$ ta được từ @lem:hlp-intervals
$$ \Big\lVert \Big( \sum_{|j| \le J} |D_j f|^2 \Big)^{1/2} \Big\rVert_p \le 2 C_p \Big\lVert \Big( \sum_{|j| \le J} |\Delta_j f + \Delta_{j+1} f|^2 \Big)^{1/2} \Big\rVert_p \le 4 C_p \lVert Sf \rVert_p , $$
và @thm:hlp-littlewood-paley chặn vế phải. Cho $J \to \infty$.

*Cận dưới.* Gọi $D f$ là căn bậc hai trong @eq:hlp-sharp. Cho $f \in L^2 \cap L^p$, và cho $h$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn. Các giá của các ký hiệu rời nhau và phủ mọi $\xi \ne 0$, nên định lý Plancherel cho
$$ \int f \, \overline{h} \, dx = \sum_j \int D_j f \, \overline{D_j h} \, dx , \qquad \Big| \int f \, \overline{h} \, dx \Big| \le \int Df \, Dh \, dx \le \lVert Df \rVert_p \, C_{p'} \lVert h \rVert_{p'} . $$
Theo @lem:hip-converse $\lVert f \rVert_p \le C_{p'} \lVert Df \rVert_p$. Với $f \in L^p$ lấy $f_i \in L^2 \cap L^p$ sao cho $f_i \to f$ trong $L^p$. Khi đó
$$ \lVert f_i \rVert_p \le C_{p'} \lVert Df_i \rVert_p \le C_{p'} \lVert Df \rVert_p + C_{p'} C_p \lVert f_i - f \rVert_p , $$
vì $Df_i \le Df + D(f_i - f)$. Khi $i \to \infty$ ta được khẳng định.
:::

Với $p = 1$ cận trên sai, và chỉ một mảnh $D_0 f$ đã có thể có chuẩn vô hạn (@exr:hlp-sharp-endpoint). Trong $\mathbb{R}^n$ với $n \ge 2$ toán tử có ký hiệu $1_{\{1 \le |\xi| < 2\}}$ chỉ bị chặn trên $L^p$ với $p = 2$ (Chương 12).

::: remark rem:hlp-rubio (Các khoảng tùy ý)
Cho $I_1, I_2, \dots$ là các khoảng rời nhau bất kỳ của $\mathbb{R}$, và cho $2 \le p < \infty$. Định lý của Rubio de Francia nói rằng
$$ \Big\lVert \Big( \sum_j |S_{I_j} f|^2 \Big)^{1/2} \Big\rVert_p \le C_p \lVert f \rVert_p \qquad (f \in L^p(\mathbb{R})) $$ {#eq:hlp-rubio}
với một hằng số không phụ thuộc vào các khoảng [@rubiodefrancia1985]. Với $p = 2$ đây là định lý Plancherel. @exr:hlp-arbitrary-intervals chứng minh định lý cho các khoảng $[j, j + 1)$, và cho thấy nó sai với $1 < p < 2$.
:::

::: check chk:hlp-sharp
1. Viết $S_I$ với $I = [a, \infty)$ theo $H$, và kiểm tra công thức trên các ký hiệu.
2. Vì sao nói chung @eq:hlp-rubio không có cận dưới với $p = 2$? Khi nào nó có một cận dưới?
3. Bước nào của chứng minh của @thm:hlp-sharp sai với các mảnh có ký hiệu $1_{[j, j+1)}$?
:::
