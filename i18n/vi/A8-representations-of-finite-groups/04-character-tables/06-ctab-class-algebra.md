---
title: "Đại số lớp"
source: content/A8-representations-of-finite-groups/04-character-tables/06-ctab-class-algebra.md
source_hash: "9e5a87ef"
translator: agent
reviewed_by: ""
---

## Các hằng số lớp

Với một lớp $C$, gọi $z_C = \sum_{x \in C} x$ là tổng lớp của nó trong $\mathbb{C}[G]$. Theo @prop:chor-class-sums, các tổng lớp tạo thành một cơ sở của tâm của $\mathbb{C}[G]$, và tích của chúng là các tổ hợp nguyên của các tổng lớp. Ta đánh số các lớp là $C_1, \dots, C_r$, với $g_k \in C_k$, và viết $z_i$ cho $z_{C_i}$.

::: definition def:ctab-class-constants (Hằng số đại số lớp)
**Hằng số đại số lớp** $a_{ijk}$ là số các cặp $(x, y) \in C_i \times C_j$ với $xy = g_k$.
:::

::: lean def:ctab-class-constants
:::

Số này không phụ thuộc vào cách chọn $g_k$ trong $C_k$. Nếu $g_k' = hg_kh^{-1}$ thì $(x, y) \mapsto (hxh^{-1}, hyh^{-1})$ là một song ánh giữa hai tập cặp. Hệ số của $g_k$ trong $z_iz_j$ là $a_{ijk}$, và do đó
$$ z_iz_j = \sum_{k=1}^{r} a_{ijk}z_k . $$
Đây là các hằng số $a_{CDE}$ của @prop:chor-class-sums. Frobenius bắt đầu lý thuyết của mình từ chúng vào năm 1896. Bảng đặc trưng cho ta các hằng số này.

::: theorem thm:ctab-class-constants (Các hằng số lớp từ bảng) {lean="none: chứng minh cần việc các đặc trưng bất khả quy lập thành một cơ sở của không gian các hàm lớp, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Với mọi lớp $C_i, C_j, C_k$,
$$ a_{ijk} = \frac{|C_i|\,|C_j|}{|G|}\sum_{\chi \in \operatorname{Irr}(G)}\frac{\chi(g_i)\chi(g_j)\overline{\chi(g_k)}}{\chi(1)} . $$
:::

::: proof
Gọi $\omega_\chi$ là đặc trưng trung tâm của $\chi$ (@def:chor-central-character). Nó là một đồng cấu đại số với $\omega_\chi(z_i) = |C_i|\chi(g_i)/\chi(1)$. Áp dụng nó cho $z_iz_j = \sum_l a_{ijl}z_l$:
$$ \frac{|C_i||C_j|\chi(g_i)\chi(g_j)}{\chi(1)^2} = \sum_{l} a_{ijl}\frac{|C_l|\chi(g_l)}{\chi(1)} . $$
Nhân với $\chi(1)\overline{\chi(g_k)}$ và cộng theo $\chi \in \operatorname{Irr}(G)$. Ở vế phải, @thm:ctab-column-orthogonality cho $\sum_\chi \chi(g_l)\overline{\chi(g_k)} = \delta_{lk}|G|/|C_k|$. Vậy vế phải trở thành $a_{ijk}|G|$, và chia cho $|G|$ ta được công thức.
:::

@fig:ctab-class-algebra cho thấy các tích của các tổng lớp với $S_3$, với các lớp $1$, lớp $t$ của ba phép chuyển vị, và lớp $c$ của hai $3$-chu trình.

::: figure fig:ctab-class-algebra {fig=a8-ctab-class-algebra width=0.95}
Bên trái: các tích của các tổng lớp của $S_3$. Tích $z_tz_t = 3z_1 + 3z_c$ được đánh dấu. Bên phải: chín tích $xy$ của hai phép chuyển vị. Ba tích trên đường chéo bằng $1$, và mỗi $3$-chu trình xuất hiện ba lần.
:::

Công thức kiểm chứng điều này. Bảng của $S_3$ có các hàng $1, 1, 1$, rồi $1, -1, 1$, rồi $2, 0, -1$. Với $a_{ttc}$, tổng là $1 + 1 + 0 = 2$, và $\frac{3 \cdot 3}{6} \cdot 2 = 3$. Với $a_{ccc}$, tổng là $1 + 1 + \frac{(-1)^3}{2} = \frac{3}{2}$, và $\frac{2 \cdot 2}{6} \cdot \frac{3}{2} = 1$. Vậy $z_cz_c = 2z_1 + z_c$, vì $(1\ 2\ 3)^2 = (1\ 3\ 2)$ và $(1\ 2\ 3)(1\ 3\ 2) = 1$.

Trong $A_5$, cho $C_i = C_j$ là lớp của $15$ phần tử đối hợp và $C_k$ là lớp $K$ của $(1\ 2\ 3\ 4\ 5)$. Tổng trên năm hàng là $1 + \frac{\varphi}{3} + \frac{1 - \varphi}{3} + 0 + 0 = \frac{4}{3}$, nên
$$ a_{ijk} = \frac{15 \cdot 15}{60} \cdot \frac{4}{3} = 5 . $$
Vậy một $5$-chu trình là tích của hai phần tử đối hợp của $A_5$ theo đúng năm cách. Ta có thể thấy năm cặp đó. Nếu $s$ là một phần tử đối hợp với $sgs^{-1} = g^{-1}$, thì $(sg)^2 = 1$ và $g = s \cdot (sg)$. Với $g = (1\ 2\ 3\ 4\ 5)$, năm phép phản xạ của một ngũ giác có các đỉnh $1, \dots, 5$ theo thứ tự là các $s$ như vậy, và chúng là hoán vị chẵn.

## Các cặp giao hoán

Các hằng số đếm nghiệm của các phương trình trong $G$. Phép đếm đơn giản nhất là đếm các cặp giao hoán.

::: proposition prop:ctab-commuting-pairs (Các cặp giao hoán)
Cho $G$ có $k$ lớp. Số các cặp $(x, y) \in G \times G$ với $xy = yx$ là $k|G|$.
:::

::: proof
Với một $x$ cố định, số các $y$ là $|C_G(x)|$. Lớp $C$ của $x$ có $|G|/|C_G(x)|$ phần tử theo @prop:act-class-size, nên mỗi lớp đóng góp $|C| \cdot |G|/|C| = |G|$. Có $k$ lớp.
:::

::: lean prop:ctab-commuting-pairs
:::

Bảng đặc trưng cho một chứng minh thứ hai. Theo @thm:ctab-column-orthogonality, $|C_G(x)| = \sum_\chi |\chi(x)|^2$. Cộng theo $x$ ta được $\sum_\chi |G|\langle \chi, \chi \rangle = k|G|$. @exr:ctab-commuting-proof cho một chứng minh thứ ba qua bổ đề Burnside. Vậy $S_3$ có $18$ cặp giao hoán, $D_4$ và $Q_8$ mỗi nhóm có $40$, $S_4$ có $120$ và $A_5$ có $300$.

Thương $k/|G|$ là xác suất để hai phần tử chọn ngẫu nhiên giao hoán với nhau. Với $A_5$, nó là $5/60 = 1/12$. Với một nhóm không abel, nó không vượt quá $5/8$, và $D_4$ đạt cận này.

::: check chk:ctab-class-algebra
1. Dùng công thức để tính $a_{tt1}$ trong $S_3$, và kiểm tra bằng cách đếm.
2. Trong $S_4$, vì sao $(1\ 2\ 3\ 4)$ không phải là tích của hai phép chuyển vị?
3. $A_4$ có bao nhiêu cặp giao hoán?
:::
