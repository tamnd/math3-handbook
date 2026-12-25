---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/04-character-tables/exercises.md
source_hash: "42ca470d"
translator: agent
reviewed_by: ""
---

::: exercise exr:ctab-klein {level=1}
Viết bảng của $C_2 \times C_2$ bằng @prop:ctab-direct-product. Kiểm tra các hệ thức theo hàng và theo cột, và liệt kê các nhóm con chuẩn tắc dưới dạng giao của các hạt nhân.
:::

::: exercise exr:ctab-centralizers {level=1}
Dùng @thm:ctab-column-orthogonality để tìm cấp của các tâm hóa tử và cỡ của các lớp của $D_5$ và của $A_4$ từ các bảng của @fig:ctab-dihedral và @fig:ctab-a4.
:::

::: exercise exr:ctab-s3-last-row {level=1}
Nhóm $S_3$ có ba lớp và các đặc trưng tuyến tính $1$ và $\operatorname{sgn}$. Tìm hàng cuối cùng của bảng của nó bằng phương pháp của Mục 4.2, không dùng đến một biểu diễn.
:::

::: exercise exr:ctab-a4-kernels {level=1}
Từ bảng của $A_4$, tìm hạt nhân của mỗi đặc trưng bất khả quy, mọi nhóm con chuẩn tắc của $A_4$, nhóm con dẫn xuất và tâm.
:::

::: exercise exr:ctab-column-proof {level=2}
Chứng minh @thm:ctab-column-orthogonality theo một cách thứ hai. Cho $h \in G$ có lớp $C$, và gọi $\delta_C$ là hàm bằng $1$ trên $C$ và bằng $0$ ở những chỗ khác.

1. Chứng minh rằng $\langle \delta_C, \chi \rangle = |C|\,\overline{\chi(h)}/|G|$.
2. Khai triển $\delta_C$ theo cơ sở $\operatorname{Irr}(G)$ của các hàm lớp (@thm:chor-basis), và tính giá trị tại $g$.
:::

::: exercise exr:ctab-kernel-proof {level=2}
Gọi $\chi$ là đặc trưng của $\rho$, và đặt $Z(\chi) = \{g \in G : |\chi(g)| = \chi(1)\}$.

1. Chứng minh rằng $Z(\chi)$ là tập các $g$ với $\rho(g)$ là một vô hướng, và rằng nó là một nhóm con chuẩn tắc chứa $\ker\chi$.
2. Chứng minh rằng $Z(\chi)/\ker\chi$ là nhóm cyclic.
3. Tìm $Z(\psi)$ và $\ker\psi$ với đặc trưng $\psi$ bậc $2$ của $D_4$, và với $\psi$ bậc $3$ của $A_4$.
:::

::: exercise exr:ctab-direct-product-proof {level=2}
Chứng minh @prop:ctab-direct-product mà không đếm các lớp. Chứng minh rằng các $\chi \times \psi$ trực chuẩn, và dùng @cor:chor-sum-squares để chứng minh rằng không có đặc trưng bất khả quy nào khác. Sau đó cho biết bậc của các đặc trưng bất khả quy của $C_2 \times S_3$ và của $S_3 \times S_3$.
:::

::: exercise exr:ctab-d5 {level=2}
Dùng bảng của $D_5$ trong @fig:ctab-dihedral.

1. Kiểm tra rằng $\psi_1$ và $\psi_2$ trực chuẩn, bằng cách dùng $\varphi^2 = \varphi + 1$.
2. Chứng minh rằng $\psi_1^2 = \chi_1 + \chi_2 + \psi_2$.
3. Tìm mọi nhóm con chuẩn tắc của $D_5$ từ bảng.
:::

::: exercise exr:ctab-commuting-proof {level=2}
1. Chứng minh @prop:ctab-commuting-pairs bằng bổ đề Burnside (@thm:act-burnside) cho tác động của $G$ lên chính nó bằng phép liên hợp.
2. Cho $G$ là một nhóm không abel. Chứng minh rằng $G/Z(G)$ không phải là nhóm cyclic, và rằng $k \le (|G| + |Z(G)|)/2$, trong đó $k$ là số lớp.
3. Suy ra rằng hai phần tử ngẫu nhiên của $G$ giao hoán với xác suất nhiều nhất là $5/8$, và rằng $D_4$ đạt được giá trị này.
:::

::: exercise exr:ctab-s4-products {level=2}
Trong $S_4$, gọi $t$ là lớp các phép chuyển vị.

1. Tính $z_tz_t$ bằng @thm:ctab-class-constants.
2. Kiểm tra kết quả bằng cách đếm các tích của hai phép chuyển vị.
3. Có bao nhiêu cách viết $(1\ 2\ 3\ 4)$ thành một tích $xy$ của một phép chuyển vị $x$ và một $3$-chu trình $y$? Dùng công thức, và liệt kê các cặp.
:::

::: exercise exr:ctab-gl2f3-compute {level=2 compute=true}
Dựng $\mathrm{GL}_2(\mathbb{F}_3)$ dưới dạng $48$ ma trận của nó, hoặc dưới dạng các hoán vị của $8$ vectơ khác không của $\mathbb{F}_3^2$. Tính các lớp cùng cấp và cỡ của chúng, rồi chạy @alg:ctab-dixon và @alg:ctab-check. Tìm các hàng có $-I$ trong hạt nhân, và ghép chúng với bảng của $S_4$. Kiểm tra rằng bảng có $8$ lớp và các bậc $1, 1, 2, 2, 2, 3, 3, 4$, và tìm nơi $i\sqrt{2}$ xuất hiện.
:::

::: exercise exr:ctab-lean-commuting {level=2 lean=true}
Mathlib chứng minh @prop:ctab-commuting-pairs dưới tên `card_comm_eq_card_conjClasses_mul_card`. Hãy dùng nó để chứng minh khẳng định dưới đây. Ở đây `Nat.card (ConjClasses G)` là số $k$ các lớp.

```lean
import Mathlib

example (G : Type*) [Group G] [Finite G] :
    Nat.card {p : G × G // Commute p.1 p.2} = Nat.card (ConjClasses G) * Nat.card G := by
  sorry
```
:::

::: lean exr:ctab-lean-commuting
:::

::: exercise exr:ctab-normal-proof {level=3}
Cho $N$ là một nhóm con chuẩn tắc của $G$, và gọi $\operatorname{Irr}(G \mid N)$ là tập các $\chi \in \operatorname{Irr}(G)$ với $N \subseteq \ker\chi$.

1. Chứng minh rằng $\sum_{\chi \in \operatorname{Irr}(G \mid N)}\chi(1)^2 = |G : N|$.
2. Chứng minh rằng $\theta_N = \sum_{\chi \in \operatorname{Irr}(G \mid N)}\chi(1)\chi$ nhận giá trị $|G : N|$ trên $N$ và bằng $0$ ngoài $N$.
3. Suy ra một lần nữa rằng $N = \bigcap_{\chi \in \operatorname{Irr}(G \mid N)}\ker\chi$.
:::

::: exercise exr:ctab-class-constants-proof {level=3}
Cho $C_1, \dots, C_m$ là các lớp, không nhất thiết khác nhau, với $h_t \in C_t$, và cho $g \in G$. Gọi $N(g)$ là số các bộ $(x_1, \dots, x_m)$ với $x_t \in C_t$ và $x_1x_2\cdots x_m = g$.

1. Chứng minh rằng
$$ N(g) = \frac{|C_1|\cdots|C_m|}{|G|}\sum_{\chi \in \operatorname{Irr}(G)}\frac{\chi(h_1)\cdots\chi(h_m)\overline{\chi(g)}}{\chi(1)^{m-1}} . $$
2. Kiểm tra rằng trường hợp $m = 1$ chính là @thm:ctab-column-orthogonality.
3. Trong $A_5$, đếm các bộ ba $(x, y, w)$ với $x$ cấp $2$, $y$ cấp $3$, $w$ thuộc lớp của $(1\ 2\ 3\ 4\ 5)$, và $xyw = 1$.
:::

::: exercise exr:ctab-sl2f3 {level=3}
Cho $G = \mathrm{SL}_2(\mathbb{F}_3)$.

1. Chứng minh rằng $|G| = 24$, rằng $-I$ là phần tử cấp $2$ duy nhất, và rằng $G/\{\pm I\} \cong A_4$, qua tác động trên bốn đường thẳng của $\mathbb{F}_3^2$.
2. Đặt $a = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $b = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Chứng minh rằng $aba^{-1}b^{-1} = -I$.
3. Giả sử $G$ có $7$ lớp. Chứng minh rằng bậc của các đặc trưng bất khả quy của nó là $1, 1, 1, 2, 2, 2, 3$.
:::

::: exercise exr:ctab-three-classes {level=3}
Cho $G$ là một nhóm hữu hạn có đúng ba lớp.

1. Gọi $c_2$ và $c_3$ là cấp của các tâm hóa tử của hai lớp khác $\{1\}$. Chứng minh rằng $1 = 1/|G| + 1/c_2 + 1/c_3$.
2. Tìm mọi nghiệm với $c_2, c_3 \le |G|$.
3. Suy ra rằng $G$ là $C_3$ hoặc $S_3$.
:::

::: exercise exr:ctab-burnside-method {level=4 source=burnside1911}
Burnside đã tính các bảng trên $\mathbb{C}$ từ các ma trận lớp. Cho $G = D_4$, với các lớp $1$, $\{r^2\}$, $\{r, r^3\}$, $\{s, r^2s\}$ và $\{rs, r^3s\}$.

1. Tính các ma trận lớp $M_r$ và $M_s$ của các lớp của $r$ và $s$.
2. Chứng minh rằng $M_r$ có các trị riêng $2, 2, -2, -2, 0$, nên nó không tách $\mathbb{C}^5$ thành các đường thẳng.
3. Tách các không gian riêng của nó bằng $M_s$, và khôi phục bảng của $D_4$.
4. Chứng minh rằng với mọi nhóm, một tổ hợp $\sum_i c_iM_i$ với các hệ số phức $c_i$ thích hợp có $r$ trị riêng khác nhau.
:::

::: exercise exr:ctab-dixon-mod-p {level=4 source=dixon1967}
Chạy @alg:ctab-dixon bằng tay cho $A_4$. Đánh số các lớp của nó là $1$, $a$, $b$, $a'$, với $g = (1\ 2\ 3) \in a$, $(1\ 2)(3\ 4) \in b$ và $g^{-1} \in a'$.

1. Chứng minh rằng $e = 6$, và rằng $p = 7$ là số nguyên tố nhỏ nhất với $p \equiv 1 \pmod 6$ và $p^2 > 48$.
2. Chứng minh rằng $M_a$ có các hàng $(0, 1, 0, 0)$, $(0, 0, 0, 4)$, $(0, 3, 0, 0)$, $(4, 0, 4, 0)$.
3. Tìm các trị riêng và các vectơ riêng của $M_a$ theo modulo $7$.
4. Khôi phục các bậc, và các giá trị theo modulo $7$, với $z = 3$ là phần tử cấp $6$.
5. Khôi phục giá trị của một đặc trưng tuyến tính tại $g$ như một phần tử của $\mathbb{Z}[\zeta_6]$ từ công thức cho $m_t$.
:::
