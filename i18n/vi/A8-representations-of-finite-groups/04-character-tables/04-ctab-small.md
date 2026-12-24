---
title: "Bảng đặc trưng của các nhóm nhỏ"
source: content/A8-representations-of-finite-groups/04-character-tables/04-ctab-small.md
source_hash: "14a62535"
translator: agent
reviewed_by: ""
---

## Nhóm cyclic và tích trực tiếp

Cho $G = C_n = \langle g \rangle$ và $\zeta = e^{2\pi i/n}$. Mỗi lớp có một phần tử, và theo @thm:rgal-abelian-degree-one, cả $n$ đặc trưng bất khả quy đều tuyến tính. Một đặc trưng tuyến tính được xác định bởi giá trị của nó tại $g$, một căn bậc $n$ của đơn vị. Vậy các đặc trưng là $\chi_j(g^k) = \zeta^{jk}$ với $j = 0, \dots, n - 1$, và bảng là ma trận $(\zeta^{jk})_{j,k}$. Bảng có trọng số $U = n^{-1/2}(\zeta^{jk})$ của nó là ma trận của biến đổi Fourier rời rạc.

Với tích của hai nhóm, bảng là tích của các bảng. Với các đặc trưng $\chi$ của $G$ và $\psi$ của $H$, gọi $\chi \times \psi$ là hàm $(g, h) \mapsto \chi(g)\psi(h)$ trên $G \times H$.

::: proposition prop:ctab-direct-product (Tích trực tiếp) {lean="none: chứng minh cần việc các tích của các đặc trưng bất khả quy của hai nhóm là tất cả các đặc trưng bất khả quy của tích trực tiếp, điều này được để lại cho một lượt sau"}
Các đặc trưng bất khả quy của $G \times H$ là các $\chi \times \psi$ với $\chi \in \operatorname{Irr}(G)$ và $\psi \in \operatorname{Irr}(H)$, và chúng đôi một phân biệt.
:::

::: proof
Cho $\chi$ và $\psi$ ứng với $\rho$ trên $V$ và $\sigma$ trên $W$. Khi đó $(g, h) \mapsto \rho(g) \otimes \sigma(h)$ là một biểu diễn của $G \times H$ trên $V \otimes W$, và $\operatorname{tr}(A \otimes B) = \operatorname{tr}A \operatorname{tr}B$. Vậy $\chi \times \psi$ là một đặc trưng. Tổng trên $G \times H$ tách thành tích của các tổng, nên
$$ \langle \chi \times \psi, \chi' \times \psi' \rangle_{G \times H} = \langle \chi, \chi' \rangle_G\,\langle \psi, \psi' \rangle_H . $$
Do đó các $\chi \times \psi$ trực chuẩn, nên chúng bất khả quy và đôi một phân biệt. Phép liên hợp trong $G \times H$ tác động trên từng thành phần, nên các lớp của $G \times H$ là các tích $C \times D$ của các lớp. Số các lớp này bằng số các đặc trưng $\chi \times \psi$, và @thm:chor-basis cho thấy không có đặc trưng nào khác.
:::

Vậy bảng của $G \times H$ là tích Kronecker của hai bảng. @exr:ctab-klein viết bảng của $C_2 \times C_2$ theo cách này.

## Nhóm nhị diện

Cho $D_n = \langle r, s : r^n = s^2 = 1,\ srs^{-1} = r^{-1} \rangle$, có cấp $2n$. Vì $sr^ks^{-1} = r^{-k}$ và $r(r^ks)r^{-1} = r^{k+2}s$, các lớp như sau.

- Với $n$ lẻ: $\{1\}$, các cặp $\{r^k, r^{-k}\}$ với $1 \le k \le (n-1)/2$, và cả $n$ phép phản xạ. Đó là $(n + 3)/2$ lớp.
- Với $n$ chẵn: $\{1\}$, $\{r^{n/2}\}$, các cặp $\{r^k, r^{-k}\}$ với $1 \le k < n/2$, các phép phản xạ $r^{2k}s$, và các phép phản xạ $r^{2k+1}s$. Đó là $n/2 + 3$ lớp.

Hoán tử $srs^{-1}r^{-1} = r^{-2}$ cho thấy $D_n' = \langle r^2 \rangle$. Với $n$ lẻ, nhóm con này là $\langle r \rangle$, có chỉ số $2$, và hai đặc trưng tuyến tính gửi $s$ tới $\pm 1$ và $r$ tới $1$. Với $n$ chẵn, nó có chỉ số $4$, và bốn đặc trưng tuyến tính gửi $r$ và $s$ tới $\pm 1$ một cách độc lập.

Với $1 \le j < n/2$, đặt $\rho_j(r) = \operatorname{diag}(\zeta^j, \zeta^{-j})$ và cho $\rho_j(s)$ đổi chỗ hai vectơ cơ sở. Các ma trận này thỏa mãn các hệ thức, và đặc trưng là
$$ \psi_j(r^k) = 2\cos(2\pi jk/n), \qquad \psi_j(r^ks) = 0 . $$
Viết $\psi_j(r^k) = \zeta^{jk} + \zeta^{-jk}$. Khi đó $|\psi_j(r^k)|^2 = 2 + \zeta^{2jk} + \zeta^{-2jk}$, và tổng theo $k$ của hai số hạng cuối bằng $0$ vì $\zeta^{2j} \ne 1$. Vậy $\langle \psi_j, \psi_j \rangle = 2n/2n = 1$, và $\psi_j$ bất khả quy. Các giá trị $\psi_j(r) = 2\cos(2\pi j/n)$ khác nhau với các $j$ khác nhau trong khoảng đó. Việc đếm giờ đã xong: với $n$ lẻ có $2 + (n-1)/2$ đặc trưng, và với $n$ chẵn có $4 + (n/2 - 1)$. Cả hai số đều bằng số các lớp. Để kiểm tra, các bình phương cho $2 + 4(n-1)/2 = 2n$ và $4 + 4(n/2 - 1) = 2n$.

Cho $\varphi = (1 + \sqrt{5})/2$ là tỉ số vàng, với $\varphi^2 = \varphi + 1$. Khi đó $2\cos(2\pi/5) = \varphi - 1$ và $2\cos(4\pi/5) = -\varphi$. @fig:ctab-dihedral cho thấy bảng của $D_5$ và $D_6$.

::: figure fig:ctab-dihedral {fig=a8-ctab-dihedral width=0.95}
Bên trái: bảng của $D_5$, với các lớp $1$, $\{r, r^4\}$, $\{r^2, r^3\}$ và năm phép phản xạ. Hai hàng bậc $2$ nhận các giá trị $\varphi - 1$ và $-\varphi$ tại $r$ và $r^2$, theo hai thứ tự ngược nhau. Bên phải: bảng của $D_6$, với bốn hàng tuyến tính và hai hàng bậc $2$.
:::

## Hai nhóm cấp 8

Các nhóm $D_4$ và $Q_8$ là hai nhóm cấp $8$ không abel (@thm:cls-order-eight). Bảng của chúng giống nhau.

::: proposition prop:ctab-d4-q8 (D4 và Q8 có chung một bảng) {lean="none: phát biểu là một phép tính với một bảng đặc trưng cụ thể, được để lại cho một lượt sau"}
Các nhóm $D_4$ và $Q_8$ không đẳng cấu. Với phép tương ứng $1 \leftrightarrow 1$, $r^2 \leftrightarrow -1$, $r \leftrightarrow i$, $s \leftrightarrow j$, $rs \leftrightarrow k$ giữa các đại diện lớp, bảng đặc trưng của chúng bằng nhau.
:::

::: proof
Nhóm $D_4$ có năm phần tử cấp $2$, đó là $r^2$ và bốn phép phản xạ. Nhóm $Q_8$ có một, đó là $-1$. Vậy chúng không đẳng cấu.

Cho $G$ là một trong hai nhóm, và $z$ là phần tử $r^2$ hoặc $-1$. Trong cả hai trường hợp $Z(G) = \{1, z\}$, và các lớp là $\{1\}$, $\{z\}$ và ba lớp $\{x, zx\}$. Nhóm thương $G/Z(G)$ có cấp $4$, và ảnh của $r$ và $s$, hoặc của $i$ và $j$, là hai phần tử khác nhau cấp $2$. Nhóm cyclic $C_4$ chỉ có một phần tử cấp $2$, nên nhóm thương là $C_2 \times C_2$. Nó abel, nên $G' \subseteq Z(G)$, và $G' \ne 1$ vì $G$ không abel. Do đó $G' = Z(G)$, và theo @prop:ctab-derived, $G$ có bốn đặc trưng tuyến tính. Chúng là các đặc trưng được nâng từ bốn đặc trưng của $C_2 \times C_2$, và chúng khớp nhau qua phép tương ứng giữa các lớp.

Đặc trưng thứ năm $\psi$ có $\psi(1)^2 = 8 - 4$, nên $\psi(1) = 2$. Theo công thức của Mục 4.2, $\psi(g) = -\frac{1}{2}\sum_\lambda \lambda(g)$ trên bốn đặc trưng tuyến tính $\lambda$. Tại $z$, mỗi $\lambda$ bằng $1$, nên $\psi(z) = -2$. Tại $g \notin Z(G)$, tổng là tổng của bốn đặc trưng của $C_2 \times C_2$ tại một phần tử khác $1$, bằng $0$ theo tính trực giao theo cột. Vậy $\psi$ nhận các giá trị $2, -2, 0, 0, 0$ với cả hai nhóm.
:::

@fig:ctab-d4-q8 cho thấy bảng chung. Mặt phẳng của hình vuông cho $\psi$ với $D_4$. Với $Q_8$, các ma trận $i \mapsto \operatorname{diag}(i, -i)$ và $j \mapsto \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ cho $\psi$, với $k \mapsto \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}$.

::: figure fig:ctab-d4-q8 {fig=a8-ctab-d4-q8 width=0.95}
Bên trái: hình vuông, với phép quay một phần tư vòng $r$ và một gương $s$. Ở giữa: một bảng với hai dòng tên lớp, cho $D_4$ và cho $Q_8$. Bên phải: các đơn vị $i, j, k$ với $ij = k$, $jk = i$ và $ki = j$.
:::

## Nhóm A4

Theo @prop:alt-class-split, vì $C_{S_4}((1\ 2\ 3)) = \langle (1\ 2\ 3)\rangle \subseteq A_4$, tám $3$-chu trình của $A_4$ tách thành hai lớp cỡ $4$, lớp của $(1\ 2\ 3)$ và lớp của $(1\ 3\ 2)$. Cùng với $\{1\}$ và ba tích của hai phép chuyển vị, $A_4$ có bốn lớp. Nhóm Klein $V_4$ chuẩn tắc, và $A_4/V_4 \cong C_3$ được sinh bởi ảnh của $(1\ 2\ 3)$. Đặt $\omega = e^{2\pi i/3}$. Ba đặc trưng của $C_3$ nâng lên thành $\chi_1 = 1$, và thành $\chi_2$ và $\chi_3$ với $\chi_2((1\ 2\ 3)) = \omega$ và $\chi_3((1\ 2\ 3)) = \omega^2$. Cả hai đều bằng $1$ trên $V_4$.

Đặc trưng cuối cùng $\psi$ có $\psi(1)^2 = 12 - 3 = 9$, nên $\psi(1) = 3$. Công thức của Mục 4.2 cho $\psi(g) = -\frac{1}{3}(1 + \chi_2(g) + \chi_3(g))$. Tại $(1\ 2\ 3)$ giá trị này là $-\frac{1}{3}(1 + \omega + \omega^2) = 0$, và tại $(1\ 2)(3\ 4)$ nó là $-1$. Vậy $\psi = 3, 0, -1, 0$. Nó là đặc trưng $\pi - 1$ của $S_4$ thu hẹp về $A_4$, và các phép quay của một tứ diện đều cho nó trên $\mathbb{R}^3$. @fig:ctab-a4 cho thấy bảng.

::: figure fig:ctab-a4 {fig=a8-ctab-a4 width=0.95}
Bên trái: các căn bậc ba của đơn vị $1, \omega, \omega^2$ trên đường tròn đơn vị. Bên phải: bảng của $A_4$. Hai hàng tuyến tính khác $1$ nhận các giá trị $\omega$ và $\omega^2$ trên hai lớp $3$-chu trình, và hàng bậc $3$ là $3, 0, -1, 0$.
:::

::: check chk:ctab-small
1. $D_8$ có bao nhiêu lớp và bao nhiêu đặc trưng bậc $2$?
2. Chứng minh rằng $C_6 \cong C_2 \times C_3$ cho cùng một bảng như công thức $\zeta^{jk}$, sai khác thứ tự của các hàng và các cột.
3. Những phần tử nào của $A_4$ không liên hợp với nghịch đảo của chúng?
:::
