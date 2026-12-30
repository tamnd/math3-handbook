---
title: "Lời giải"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/solutions.md
source_hash: "8c54867d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rirt-opening
$r_1(1, 0) = (1, 2)$, $r_0(1, 2) = (3, 2)$ và $r_1(3, 2) = (3, 4)$. Vậy $r_1r_0r_1(\alpha_0) = (3, 4) = \alpha_1 + 3\delta$, nằm trên đường thẳng $y - x = 1$.
:::

::: answer chk:rirt-weyl
Ở đây $\langle \alpha_0, \alpha_1^\vee \rangle = a_{10} = -1$ và $\langle \alpha_1, \alpha_0^\vee \rangle = a_{01} = -4$. Vậy $r_1(\alpha_0) = \alpha_0 + \alpha_1$, và $\langle \alpha_0 + \alpha_1, \alpha_0^\vee \rangle = 2 - 4 = -2$ cho $r_0r_1(\alpha_0) = 3\alpha_0 + \alpha_1$. Đây là phần tử thứ tư $\alpha_1 + 3\alpha_0$ của dây, và trên đó $\alpha_0^\vee$ tác động bằng phép nhân với $2$.
:::

::: answer chk:rirt-coxeter

1. Với $(2, -3; -3, 2)$, $p = a_{12}a_{21} = 9 \ge 4$, nên $m_{12} = \infty$. Với $(2, -1; -3, 2)$, $p = 3$, nên $m_{12} = 6$.
2. $r_1r_2(\alpha_1) = r_1(\alpha_1 + \alpha_2) = \alpha_2$, $r_1r_2(\alpha_2) = r_1(-\alpha_2) = -\alpha_1 - \alpha_2$ và $r_1r_2(\alpha_1 + \alpha_2) = r_1(\alpha_1) = -\alpha_1$. Vậy $N(r_1r_2) = \{\alpha_2, \alpha_1 + \alpha_2\}$, có $2 = \ell(r_1r_2)$ phần tử.
:::

::: answer chk:rirt-tits
Lấy $h_0 = (1, 1)$, nằm trong $C$, và $w = r_0$. Khi đó $r_0(1, 1) = (-1, 1 + 2) = (-1, 3)$.
:::

::: answer chk:rirt-real
Theo ma trận, $r_1(\alpha_0^\vee) = \alpha_0^\vee - \langle \alpha_1, \alpha_0^\vee \rangle\alpha_1^\vee = \alpha_0^\vee + 4\alpha_1^\vee$, và đây là đối nghiệm của $r_1(\alpha_0)$. Theo phần 5 của @prop:rirt-real: $(\alpha_0 \mid \alpha_1) = -2$, nên $(\alpha \mid \alpha) = 1 - 4 + 4 = 1$. Ngoài ra $\nu^{-1}(\alpha_0) = \frac12\alpha_0^\vee$ và $\nu^{-1}(\alpha_1) = 2\alpha_1^\vee$, nên $\alpha^\vee = 2\nu^{-1}(\alpha) = \alpha_0^\vee + 4\alpha_1^\vee$.
:::

::: answer chk:rirt-imaginary
Ở đây $\langle (x, y), \alpha_1^\vee \rangle = 2x - 3y$ và $\langle (x, y), \alpha_2^\vee \rangle = 2y - 3x$. Với $(3, 2)$, các số này là $0$ và $-5$, nên $(3, 2) \in \mathcal{K}$. Với $(4, 1)$, số thứ nhất là $5$, và $r_1(4, 1) = (-1, 1)$, không nằm trong $Q_+$ và cũng không nằm trong $-Q_+$. Vậy $(4, 1)$ không phải là nghiệm. Với $(5, 3)$, số thứ nhất là $1$, và $r_1(5, 3) = (4, 3)$, với các giá trị $-1$ và $-6$. Vậy $(4, 3) \in \mathcal{K}$, và $(5, 3)$ là một nghiệm ảo.
:::

::: answer chk:rirt-affine-real

1. $\langle \alpha_1, \alpha_0^\vee \rangle = -1$, nên $r_0(\alpha_1 + 2\delta) = \alpha_1 + \alpha_0 + 2\delta = \alpha_1 + (\delta - \alpha_1 - \alpha_2) + 2\delta = -\alpha_2 + 3\delta$.
2. Với $(5, 2)$, $x - 2y = 1$, nên nó là một nghiệm thực có bình phương độ dài $1$. Với $(6, 2)$, $x - 2y = 2$ nhưng $4 \nmid 6$, và nó không phải là một bội của $\delta = (2, 1)$, nên nó không phải là nghiệm. Với $(8, 3)$, $x - 2y = 2$ và $4 \mid 8$, nên nó là một nghiệm thực có bình phương độ dài $4$.
:::

::: answer chk:rirt-affine-weyl

1. $\langle \alpha_1, K \rangle = 0$ và $(\alpha_1 \mid \alpha_1) = 2$, nên $t_{\alpha_1}(\alpha_1) = \alpha_1 - 2\delta$. Vì $\langle \delta, K \rangle = 0$ và $(\delta \mid \alpha_1) = 0$, $t_{\alpha_1}(\delta) = \delta$.
2. Trên $A_0$, $0 < (x \mid \theta) < 1$. Vì $(\theta \mid \theta) = 2$, trên $A_0 + 2\theta$ ta có $4 < (x \mid \theta) < 5$. Vậy các tường $H_{\theta, k}$ với $k = 1, 2, 3, 4$ nằm giữa hai hốc này: có bốn tường.
:::

::: answer chk:rirt-hyperbolic

1. $r_2(21, 8) = (21, 63 - 8) = (21, 55)$ và $r_1(8, 21) = (55, 21)$.
2. $q(9, 4) = 81 - 108 + 16 = -11 < 0$, nên $(9, 4)$ là một nghiệm ảo. Thật vậy, $r_1(9, 4) = (3, 4)$, và $\langle (3, 4), \alpha_1^\vee \rangle = -6$, $\langle (3, 4), \alpha_2^\vee \rangle = -1$, nên $(3, 4) \in \mathcal{K}$.
:::

## Bài tập

::: solution exr:rirt-a11-orbit
$r_1(1, 0) = (1, 2)$ và $r_0(1, 2) = (3, 2) = -\alpha_1 + 3\delta$. Theo @sec:rirt-opening, $r_0r_1$ gửi $-\alpha_1 + n\delta$ đến $-\alpha_1 + (n + 2)\delta$, và nghịch đảo $r_1r_0$ của nó gửi phần tử ấy đến $-\alpha_1 + (n - 2)\delta$. Vì $\alpha_0 = -\alpha_1 + \delta$, ta được $(r_0r_1)^m(\alpha_0) = -\alpha_1 + (2m + 1)\delta$ với mọi $m \in \mathbb{Z}$.
:::

::: solution exr:rirt-order-six
$r_1(x, y) = (y - x, y)$ và $r_2(x, y) = (x, 3x - y)$, nên $r_1r_2(x, y) = (2x - y, 3x - y)$. Ma trận $\begin{pmatrix} 2 & -1 \\ 3 & -1 \end{pmatrix}$ có vết $1$ và định thức $1$, nên các trị riêng của nó là các nghiệm của đa thức $t^2 - t + 1$. Đó là các căn nguyên thủy bậc sáu của đơn vị, nên ma trận có cấp $6$. Để kiểm tra, ta có $(r_1r_2)^3 = -1$.
:::

::: solution exr:rirt-fixed
$r_i\lambda = \lambda$ khi và chỉ khi $\langle \lambda, \alpha_i^\vee \rangle\alpha_i = 0$. Các $r_i$ sinh ra $W$, nên $W$ cố định $\lambda$ khi và chỉ khi mọi $\langle \lambda, \alpha_i^\vee \rangle = 0$. Với một ma trận afin không phân tích được, $\dim \mathfrak{h}^* = n + 1$ và các $\alpha_i^\vee$ độc lập, nên các $\lambda$ này lập thành một đường thẳng. Nó chứa $\delta = \sum_j a_j\alpha_j$, vì $\langle \delta, \alpha_i^\vee \rangle = \sum_j a_{ij}a_j = 0$: các nhãn sinh ra hạt nhân của $A$ (@thm:gcmx-form).
:::

::: solution exr:rirt-connected-sum
Sắp thứ tự $J$ thành $j_1, \dots, j_m$ sao cho mỗi $j_k$ với $k \ge 2$ được nối với một $j_s$ đứng trước nó; một đồ thị liên thông có một thứ tự như vậy. Đặt $\beta_k = \alpha_{j_1} + \dots + \alpha_{j_k}$. Theo giả thiết quy nạp, $\beta_k$ là một nghiệm. Với $j = j_{k+1}$, $\beta_k - \alpha_j$ có một hệ số $-1$ và một hệ số dương, nên nó không phải là nghiệm, và $p = 0$ trong @prop:rirt-string. Vậy $q = -\langle \beta_k, \alpha_j^\vee \rangle = -\sum_{s \le k} a_{j j_s} \ge 1$, vì mọi số $-a_{j j_s}$ đều $\ge 0$ và có một số dương. Vậy $\beta_{k+1} = \beta_k + \alpha_j$ là một nghiệm.
:::

::: solution exr:rirt-simple-string
Lấy $\beta = \alpha_j$ trong @prop:rirt-string. Phần tử $\alpha_j - \alpha_i$ không nằm trong $Q_+$ và cũng không nằm trong $-Q_+$, nên $p = 0$, và $q = p - \langle \alpha_j, \alpha_i^\vee \rangle = -a_{ij}$. Dây $\alpha_j, \dots, \alpha_j - a_{ij}\alpha_i$ có $1 - a_{ij}$ phần tử.
:::

::: solution exr:rirt-translation-form
Đặt $k = \langle \lambda, K \rangle = (\lambda \mid \delta)$, $k' = \langle \mu, K \rangle$, $c = (\lambda \mid \beta) + \frac12(\beta \mid \beta)k$ và $c' = (\mu \mid \beta) + \frac12(\beta \mid \beta)k'$. Vì $(\beta \mid \delta) = (\delta \mid \delta) = 0$,
$$ (t_\beta\lambda \mid t_\beta\mu) = (\lambda \mid \mu) + k'(\lambda \mid \beta) + k(\beta \mid \mu) + kk'(\beta \mid \beta) - kc' - k'c = (\lambda \mid \mu) . $$
Ngoài ra $t_\beta\Lambda_0 = \Lambda_0 + \beta - \frac12(\beta \mid \beta)\delta$, và phần tử này bằng $\Lambda_0$ chỉ khi $\beta = 0$.
:::

::: solution exr:rirt-translation-length
Ở đây $\theta = \alpha_1$ và $(\alpha_1 \mid \alpha_1) = 2$. Viết $x = s\alpha_1$ trong $V$. Các tường là $2s = k$ với $k \in \mathbb{Z}$, và $A_0$ là $0 < 2s < 1$. Theo Mục 4.8, $t_{m\alpha_1}$ tác động như $s \mapsto s + m$, nên $t_{m\alpha_1}(A_0)$ là $2m < 2s < 2m + 1$. Với $m > 0$, các tường $2s = 1, \dots, 2m$ nằm ở giữa, và với $m < 0$, đó là các tường $2s = 2m + 1, \dots, 0$. Trong cả hai trường hợp có $2|m|$ tường, nên $\ell(t_{m\alpha_1}) = 2|m|$ theo @prop:rirt-alcoves. Điều này phù hợp với $t_{\alpha_1} = r_0r_1$ của @ex:rirt-dihedral.
:::

::: solution exr:rirt-parabolic
Với $j, k \in J$, $r_j(\alpha_k) = \alpha_k - a_{jk}\alpha_j$, chỉ dùng đến $A_J$. Vậy phép hạn chế cho một đồng cấu $\rho$ từ $W_J$ đến $\mathrm{GL}(Q_J)$, và ảnh của nó được sinh bởi các phép phản xạ đơn của $A_J$ trên $Q_J$. Theo phần 4 của @prop:rirt-length cho $A_J$, nhóm Weyl của $A_J$ tác động trung thành trên $Q_J$, nên ảnh ấy chính là nhóm Weyl này. Cho $\rho(w) = 1$. Với $i \notin J$, $w\alpha_i \in \alpha_i + Q_J$, vì mỗi $r_j$ cộng thêm một bội của $\alpha_j$. Đó là một nghiệm có hệ số $1$ tại $\alpha_i$, nên nó dương. Ngoài ra $w\alpha_j = \alpha_j$ với $j \in J$. Theo phần 4 của @prop:rirt-length, $w = 1$. Nếu $A_J$ không thuộc kiểu hữu hạn, nhóm Weyl của nó vô hạn theo @cor:rirt-finite-weyl, nên $W_J$ và $W$ vô hạn.
:::

::: solution exr:rirt-tits-a11
Modulo $\mathbb{R}K$, các tọa độ là $(x_0, x_1)$, và $\langle \delta, h \rangle = x_0 + x_1$. Nón trên $[k, k + 1]$ gồm $\{0\}$ và các điểm có $x_0 + x_1 > 0$ và $k \le x_1/(x_0 + x_1) \le k + 1$. Mỗi số thực nằm trong một đoạn $[k, k + 1]$ nào đó, nên hợp của các nón này là $\{0\} \cup \{x_0 + x_1 > 0\}$. Nghịch ảnh của $0$ trong $\mathfrak{h}_{\mathbb{R}}$ là $\mathbb{R}K$. Theo Mục 4.4, các nón này là các ảnh của $C$, nên hợp của chúng là $X$. Điều này phù hợp với @cor:rirt-affine-tits.
:::

::: solution exr:rirt-stabilizer
Chứng minh thứ nhất. Theo @thm:rirt-affine-weyl, mỗi $w \in W$ là $t_\beta\dot w$ với $\beta \in M$ và $\dot w \in \dot W$. Mỗi $\dot w$ cố định $\Lambda_0$, nên $w\Lambda_0 = t_\beta\Lambda_0 = \Lambda_0 + \beta - \frac12(\beta \mid \beta)\delta$. Phần tử này bằng $\Lambda_0$ khi và chỉ khi $\beta = 0$, tức là khi $w \in \dot W$.

Chứng minh thứ hai. $\langle \alpha_i, d \rangle = \delta_{i0} \ge 0$, nên $d \in C$. Theo phần 2 của @prop:rirt-tits, nhóm con ổn định của nó được sinh bởi các $r_i$ có $\langle \alpha_i, d \rangle = 0$, tức là $r_1, \dots, r_\ell$. Vậy nó là $\dot W$. Theo @prop:ivbf-normalized, $\nu(d) = a_0\Lambda_0 = \Lambda_0$, và $\nu(wh) = w\nu(h)$ theo @prop:rirt-real. Vì $\nu$ là một song ánh, $\Lambda_0$ và $d$ có cùng nhóm con ổn định.
:::

::: solution exr:rirt-a22-height
Với $x + y \le 10$, công thức cho: $x - 2y = 1$: $(1, 0)$, $(3, 1)$, $(5, 2)$, $(7, 3)$; $x - 2y = -1$: $(1, 1)$, $(3, 2)$, $(5, 3)$; $x - 2y = 2$ và $4 \mid x$: $(4, 1)$; $x - 2y = -2$ và $4 \mid x$: $(0, 1)$, $(4, 3)$. Có mười nghiệm. Bảy nghiệm đầu có bình phương độ dài $1$, còn $(4, 1)$, $(0, 1)$, $(4, 3)$ có bình phương độ dài $4$.

Bằng các phép phản xạ, với $r_0(x, y) = (4y - x, y)$ và $r_1(x, y) = (x, x - y)$:
$$ (1, 0) \xrightarrow{r_1} (1, 1) \xrightarrow{r_0} (3, 1) \xrightarrow{r_1} (3, 2) \xrightarrow{r_0} (5, 2) \xrightarrow{r_1} (5, 3) \xrightarrow{r_0} (7, 3) , $$
và $(0, 1) \xrightarrow{r_0} (4, 1) \xrightarrow{r_1} (4, 3)$. Các bước tiếp theo $(7, 4)$ và $(8, 3)$ có chiều cao $11$. Mọi phép phản xạ khác làm giảm chiều cao hoặc cho một nghiệm âm. Hai danh sách trùng nhau.
:::

::: solution exr:rirt-hyperbolic-compute
Các nghiệm thực: $(1, 0)$, $(0, 1)$, $(3, 1)$, $(1, 3)$, $(8, 3)$, $(3, 8)$, tất cả là sáu nghiệm. Tập $\mathcal{K}$ có $18$ điểm có chiều cao nhiều nhất $12$: $(1, 1)$, $(2, 2)$, $(2, 3)$, $(3, 2)$, $(3, 3)$, $(3, 4)$, $(4, 3)$, $(4, 4)$, $(4, 5)$, $(5, 4)$, $(4, 6)$, $(6, 4)$, $(5, 5)$, $(5, 6)$, $(6, 5)$, $(5, 7)$, $(7, 5)$, $(6, 6)$. Các phép phản xạ làm tăng chiều cao cho thêm $16$ điểm: $(1, 2)$, $(2, 1)$, $(2, 4)$, $(4, 2)$, $(2, 5)$, $(5, 2)$, $(3, 5)$, $(5, 3)$, $(3, 6)$, $(6, 3)$, $(3, 7)$, $(7, 3)$, $(4, 7)$, $(7, 4)$, $(4, 8)$, $(8, 4)$. Chỉ cần tăng chiều cao là đủ, vì phép đi xuống của Mục 4.9 đưa mỗi nghiệm xuống $\mathcal{K}$ qua các chiều cao nhỏ dần. Vậy có $34$ nghiệm ảo dương có chiều cao nhiều nhất $12$, và khi đếm trực tiếp các điểm có $q < 0$ ta cũng được $34$ điểm, chính là các điểm ấy.
:::

::: solution exr:rirt-multiples
Theo @thm:rirt-imaginary, $\alpha = \pm w\gamma$ với $w \in W$ và $\gamma \in \mathcal{K}$, vì $-\Delta^{\mathrm{im}}_+ = \Delta^{\mathrm{im}}_-$. Với $n \ge 1$, $n\gamma$ có cùng giá liên thông như $\gamma$ và $\langle n\gamma, \alpha_i^\vee \rangle = n\langle \gamma, \alpha_i^\vee \rangle \le 0$, nên $n\gamma \in \mathcal{K}$. Vậy $n\alpha = \pm w(n\gamma)$ là một nghiệm ảo, và $-n\alpha$ cũng vậy.
:::

::: solution exr:rirt-hyperbolic-general
Viết $(\alpha_i \mid \alpha_j) = b_{ij}$ với $A = DB$. Với một tập con thực sự $T$ của tập chỉ số, mỗi khối không phân tích được của $A_T = D_TB_T$ thuộc kiểu hữu hạn hoặc kiểu afin, nên $B_T$ nửa xác định dương theo @thm:gcmx-form. Một khối kiểu hữu hạn không có vectơ đẳng hướng khác không, và trong một khối kiểu afin các vectơ đẳng hướng chỉ là các bội của $\delta$ của khối ấy.

*Bước 1. Hai khối afin.* Không có hai tập rời nhau $T_1$, $T_2$ nào mà các khối của chúng thuộc kiểu afin và không có cạnh nào giữa chúng. Nếu có, thì $T_1 \cup T_2$ không phải là tập mọi chỉ số, vì $A$ không phân tích được, nên có một $k \notin T_1$ được nối với $T_1$, và $k \notin T_2$. Khi đó $T_1 \cup \{k\}$ là một tập con thực sự không phân tích được chứa tập afin $T_1$. Theo @cor:gcmx-contains và @prop:gcmx-affine-submatrix, nó thuộc kiểu bất định, trái với định nghĩa của ma trận hyperbolic.

*Bước 2. $(\alpha \mid \alpha) \le 0$ và $\alpha \neq 0$ cho $\alpha \in Q_+$ hoặc $\alpha \in -Q_+$.* Giả sử ngược lại, và viết $\alpha = \alpha_+ - \alpha_-$ với $\alpha_\pm \in Q_+$ có các giá rời nhau, cả hai khác không. Các giá này là các tập con thực sự, nên $(\alpha_\pm \mid \alpha_\pm) \ge 0$, và $(\alpha_+ \mid \alpha_-) \le 0$. Vậy $0 \ge (\alpha \mid \alpha) \ge (\alpha_+ \mid \alpha_+) + (\alpha_- \mid \alpha_-) \ge 0$. Khi đó $(\alpha_+ \mid \alpha_-) = 0$, nên không có cạnh nào giữa hai giá, và mỗi khối của mỗi giá thuộc kiểu afin. Điều này mâu thuẫn với Bước 1.

*Bước 3.* Cho $\alpha \in Q_+$, $\alpha \neq 0$, $(\alpha \mid \alpha) \le 0$. Tập $W\alpha \cup -W\alpha$ gồm các phần tử có bình phương độ dài $\le 0$ và khác không, nên theo Bước 2 nó cắt $Q_+$. Lấy $\beta$ có chiều cao nhỏ nhất trong tập này và trong $Q_+$. Nếu $\langle \beta, \alpha_i^\vee \rangle > 0$, thì $r_i\beta$ nằm trong cùng tập ấy và có chiều cao nhỏ hơn. Theo Bước 2 và cách chọn $\beta$, $r_i\beta \in -Q_+$, nên $\beta$ là một bội của $\alpha_i$, nhưng $(m\alpha_i \mid m\alpha_i) > 0$. Vậy $\langle \beta, \alpha_i^\vee \rangle \le 0$ với mọi $i$. Giả sử giá của $\beta$ có nhiều khối. Khi đó $(\beta \mid \beta)$ là tổng các bình phương độ dài của chúng, mỗi số đều $\ge 0$, nên mọi số bằng $0$ và mọi khối thuộc kiểu afin, trái với Bước 1. Vậy $\beta \in \mathcal{K}$, và $\alpha$ là một nghiệm ảo theo @thm:rirt-imaginary. Cùng với @cor:rirt-imaginary-length, điều này chứng minh khẳng định; với $\alpha \in -Q_+$, dùng $-\alpha$.
:::

::: solution exr:rirt-a2-count
Ở đây $\dot\Delta_+ = \{\alpha_1, \alpha_2, \theta\}$ với $\theta = \alpha_1 + \alpha_2$. Với $x$ trong một hốc $U$, cho $a$, $b$, $c$ là phần nguyên của $(x \mid \alpha_1)$, $(x \mid \alpha_2)$, $(x \mid \theta)$; chúng không phụ thuộc vào $x \in U$. Vì $(x \mid \theta) = (x \mid \alpha_1) + (x \mid \alpha_2)$, $c = a + b + e$ với $e \in \{0, 1\}$. Ngược lại, với $a$, $b$ cho trước, hình bình hành mở $a < (x \mid \alpha_1) < a + 1$, $b < (x \mid \alpha_2) < b + 1$ chỉ cắt tường $H_{\theta, a + b + 1}$, và tường này cắt nó thành hai hốc. Vậy các hốc tương ứng với các bộ ba $(a, b, a + b + e)$. Số các tường $H_{\beta, k}$ nằm giữa $A_0$ và $U$ là $|a| + |b| + |c|$. Theo @prop:rirt-alcoves, ta phải đếm các bộ ba có $|a| + |b| + |c| = m$.

Đặt $c' = -c$, nên $a + b + c' = -e$. Cho $P$ là tổng các số dương trong $(a, b, c')$ và $N$ là tổng các giá trị tuyệt đối của các số âm. Khi đó $P + N = m$ và $P - N = -e$, nên $m \equiv e \pmod 2$. Với $m = 2j$, $e = 0$ và $P = N = j \ge 1$. Một số dương: số ấy là $j$, và hai số còn lại $\le 0$ có tổng $-j$, nên có $3(j + 1)$ bộ ba. Hai số dương có tổng $j$ và một số là $-j$: có $3(j - 1)$ bộ ba. Tổng cộng là $6j = 3m$. Với $m = 2j + 1$, $e = 1$, $P = j$ và $N = j + 1$. Với $j = 0$, có $3$ bộ ba. Với $j \ge 1$, cùng cách đếm ấy cho $3(j + 2) + 3(j - 1) = 6j + 3 = 3m$. Điều này phù hợp với `TestA2Lengths`.
:::

::: solution exr:rirt-lean-dihedral
Với $M_{01} = 0$, bổ đề nói $(s_0s_1)^0 = 1$, điều này đúng trong mọi nhóm. Với nghịch đảo, $(s_0s_1)(s_1s_0) = s_0(s_1s_1)s_0 = s_0s_0 = 1$ theo `simple_mul_simple_self` và tính kết hợp, nên $s_1s_0$ là nghịch đảo của $s_0s_1$. Một `CoxeterSystem M W` là một đẳng cấu `W ≃* M.Group`, trong đó `M.Group` là nhóm với các phần tử sinh $s_i$ và các hệ thức $(s_is_{i'})^{M_{ii'}} = 1$. Theo @thm:rirt-coxeter, nhóm Weyl của $A_1^{(1)}$ có các phần tử sinh $r_0$, $r_1$ và chỉ có các hệ thức $r_0^2 = r_1^2 = 1$, vì $m_{01} = \infty$. Đó là các hệ thức của `M.Group` với $M_{00} = M_{11} = 1$ và $M_{01} = 0$, nên $r_i \mapsto s_i$ cho đẳng cấu ấy.
:::
