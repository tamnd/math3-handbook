---
title: "Bảng đặc trưng bằng phép cảm sinh"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/05-indr-tables.md
source_hash: "9a8b26d5"
translator: agent
reviewed_by: ""
---

Các đặc trưng tuyến tính dễ tìm: chúng đến từ thương abel $G/[G, G]$ (@prop:rgal-linear-abelianization). Các đặc trưng có bậc lớn hơn thì khó hơn. Phép cảm sinh từ một nhóm con cho các đặc trưng bậc $[G : H]\psi(1)$, và chuẩn của chúng cho biết chúng còn cách bất khả quy bao xa. Mục này dựng bốn bảng theo cách đó.

## Nhóm thay phiên $A_4$

Nhóm $A_4$ có bốn lớp của $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 3\ 2)$, với các cỡ $1, 3, 4, 4$. Các $3$-chu trình $(1\ 2\ 3)$ và $(1\ 3\ 2)$ không liên hợp trong $A_4$: tâm hóa tử của $(1\ 2\ 3)$ trong $A_4$ là nhóm con do nó sinh ra, nên lớp của nó có $12/3 = 4$ phần tử. Nhóm con $V_4$ gồm các tích của hai phép chuyển vị rời nhau là nhóm con chuẩn tắc, và $A_4/V_4 \cong C_3$ được sinh bởi ảnh của $(1\ 2\ 3)$. Vậy $A_4$ có ba đặc trưng tuyến tính $1$, $\lambda$ và $\bar\lambda$, với $\lambda(1\ 2\ 3) = \omega$ và $\lambda = 1$ trên $V_4$.

Theo @thm:chor-basis, $A_4$ có bốn đặc trưng bất khả quy, và theo @cor:chor-sum-squares, đặc trưng thứ tư có bậc $d$ với $12 = 3 + d^2$, nên $d = 3$. Phép cảm sinh tìm ra nó. Gọi $\mu$ là đặc trưng tuyến tính của $V_4$ với $\mu = 1$ tại $(1\ 2)(3\ 4)$ và $\mu = -1$ tại $(1\ 3)(2\ 4)$ và $(1\ 4)(2\ 3)$. Đặt $\psi = \operatorname{Ind}_{V_4}^{A_4}\mu$. Lớp của $(1\ 2)(3\ 4)$ là tập ba tích của hai phép chuyển vị rời nhau, và nó nằm trong $V_4$. Theo @thm:indr-induced-character,
$$ \psi(1) = 3, \qquad \psi((1\ 2)(3\ 4)) = \tfrac{12}{4 \cdot 3}(1 - 1 - 1) = -1, $$
và $\psi = 0$ tại các $3$-chu trình. Khi đó $\langle \psi, \psi \rangle = \frac{1}{12}(9 + 3) = 1$, nên $\psi$ bất khả quy.

| lớp | $1$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 3\ 2)$ |
|---|---|---|---|---|
| cỡ | $1$ | $3$ | $4$ | $4$ |
| $1$ | $1$ | $1$ | $1$ | $1$ |
| $\lambda$ | $1$ | $1$ | $\omega$ | $\omega^2$ |
| $\bar\lambda$ | $1$ | $1$ | $\omega^2$ | $\omega$ |
| $\psi$ | $3$ | $-1$ | $0$ | $0$ |

Nhóm $A_4$ bắc cầu kép trên $\{1, 2, 3, 4\}$, vì nhóm con ổn định $A_3$ của $4$ bắc cầu trên $\{1, 2, 3\}$. Đặc trưng hoán vị của nó là $4, 0, 1, 1$, và $\pi - 1 = \psi$ theo @thm:indr-doubly-transitive. Cùng một đặc trưng xuất hiện theo hai cách.

## Từ $A_4$ lên $S_4$

Thu hẹp năm đặc trưng bất khả quy của $S_4$ về $A_4$. Hai đặc trưng tuyến tính thu hẹp thành $1$. Đặc trưng $\chi_2 = 2, 0, 2, -1, 0$ thu hẹp thành $2, 2, -1, -1$, tức là $\lambda + \bar\lambda$. Các đặc trưng $\chi_3$ và $\chi_3' = \operatorname{sgn} \cdot \chi_3$ trùng nhau trên các hoán vị chẵn, và cả hai đều thu hẹp thành $\psi$. @fig:indr-s4-a4 vẽ các thu hẹp này. Luật thuận nghịch đọc chúng từ dưới lên:
$$ \operatorname{Ind}1 = 1 + \operatorname{sgn}, \qquad \operatorname{Ind}\lambda = \operatorname{Ind}\bar\lambda = \chi_2, \qquad \operatorname{Ind}\psi = \chi_3 + \chi_3'. $$

::: figure fig:indr-s4-a4 {fig=a8-indr-s4-a4 width=0.9}
Các đặc trưng bất khả quy của $S_4$ (phía trên) và của $A_4$ (phía dưới), với một cạnh cho mỗi thành phần của một thu hẹp. Mọi bội đều bằng $1$. Hai đặc trưng $\lambda$ và $\bar\lambda$ chỉ gặp $\chi_2$, còn $\psi$ gặp cả hai đặc trưng bậc $3$.
:::

Mũi tên cũng đi theo chiều ngược lại. Giả sử ta biết bảng của $A_4$, mà không biết bảng của $S_4$. Công thức theo lớp cho $\operatorname{Ind}\lambda$ trên các lớp của $S_4$. Lớp của $(1\ 2\ 3)$ trong $S_4$ có $8$ phần tử, tất cả đều nằm trong $A_4$: bốn phần tử với $\lambda = \omega$ và bốn phần tử với $\lambda = \omega^2$. Vậy
$$ \operatorname{Ind}\lambda((1\ 2\ 3)) = \tfrac{24}{12 \cdot 8}(4\omega + 4\omega^2) = -1, \qquad \operatorname{Ind}\lambda = 2, 0, 2, -1, 0. $$
Chuẩn của nó là $\frac{1}{24}(4 + 3 \cdot 4 + 8) = 1$, nên nó bất khả quy. Tương tự, $\operatorname{Ind}\psi = 6, 0, -2, 0, 0$ có chuẩn $\frac{1}{24}(36 + 3 \cdot 4) = 2$. Nó là tổng của hai đặc trưng bất khả quy, và tổng các bình phương của mọi bậc buộc cả hai đều có bậc $3$. Một trong hai là $\pi - 1 = \chi_3$ của tác động trên các điểm, và đặc trưng còn lại là $\operatorname{Ind}\psi - \chi_3$. Cùng với $\operatorname{Ind}1 = 1 + \operatorname{sgn}$, phép cảm sinh từ $A_4$ cho toàn bộ bảng của $S_4$.

## Các nhóm con abel

::: proposition prop:indr-abelian-subgroup (Bậc và các nhóm con abel) {lean="none: chứng minh cần tính thuận nghịch Frobenius cho biểu diễn và một thành phần tuyến tính của phép hạn chế xuống A, phần này được để lại cho một lượt sau"}
Cho $A$ là một nhóm con abel của $G$. Khi đó $\chi(1) \le [G : A]$ với mọi $\chi \in \operatorname{Irr}(G)$.
:::

::: proof
Theo @cor:indr-constituent, $\chi$ là một thành phần của $\operatorname{Ind}_A^G\lambda$ với một $\lambda \in \operatorname{Irr}(A)$ nào đó. Theo @thm:rgal-abelian-degree-one, $\lambda(1) = 1$. Vậy $\chi(1) \le [G : A]$.
:::

Vậy một nhóm có một nhóm con abel chỉ số $2$ chỉ có các đặc trưng bất khả quy bậc $1$ và $2$. Điều này bao gồm các nhóm nhị diện và $Q_8$. Cận này thường còn xa mới chặt: trong $A_5$, các nhóm con abel lớn nhất có cấp $5$, và cận $12$ lớn hơn nhiều so với bậc lớn nhất là $5$.

## Các nhóm nhị diện

Cho $D_n = \langle r, s \rangle$ với $r^n = s^2 = 1$ và $srs^{-1} = r^{-1}$, có cấp $2n$, và đặt $\zeta = e^{2\pi i/n}$. Các phép quay tạo thành nhóm con cyclic $C_n = \langle r \rangle$ chỉ số $2$, với các đặc trưng tuyến tính $\lambda_k(r^j) = \zeta^{jk}$ với $k = 0, \dots, n - 1$. Lớp của $r^j$ trong $D_n$ là $\{r^j, r^{-j}\}$, và công thức theo lớp cho $\operatorname{Ind}\lambda_k(r^j) = \zeta^{jk} + \zeta^{-jk}$, kể cả khi $r^j = r^{-j}$. Tại các phép phản xạ, $\operatorname{Ind}\lambda_k = 0$. Vậy $\operatorname{Res}\operatorname{Ind}\lambda_k = \lambda_k + \lambda_{-k}$, và theo luật thuận nghịch, $\langle \operatorname{Ind}\lambda_k, \operatorname{Ind}\lambda_k \rangle = \langle \lambda_k, \lambda_k + \lambda_{-k} \rangle$. Giá trị này bằng $1$ khi $2k \not\equiv 0 \pmod n$, và bằng $2$ trong trường hợp còn lại. Các giá trị cũng cho thấy $\operatorname{Ind}\lambda_k = \operatorname{Ind}\lambda_{-k}$. Với $n$ lẻ, các giá trị $k = 1, \dots, (n - 1)/2$ cho $(n - 1)/2$ đặc trưng bất khả quy bậc $2$. Theo luật thuận nghịch, $\langle \operatorname{Ind}\lambda_k, \operatorname{Ind}\lambda_l \rangle = \langle \lambda_k, \lambda_l + \lambda_{-l} \rangle = 0$ với $1 \le k < l \le (n - 1)/2$, nên các đặc trưng này phân biệt. Cùng với hai đặc trưng tuyến tính, $2 + 4 \cdot \frac{n - 1}{2} = 2n$. Vậy đây là toàn bộ danh sách. @exr:indr-dihedral xét trường hợp $n$ chẵn.

## Nhóm cấp 20

Gọi $F_{20}$ là nhóm các ánh xạ $x \mapsto ax + b$ của $\mathbb{Z}/5$, với $a \ne 0$. Các phép tịnh tiến $x \mapsto x + b$ tạo thành một nhóm con chuẩn tắc $T \cong C_5$, và $a$ cho một đẳng cấu $F_{20}/T \cong (\mathbb{Z}/5)^{\times}$, một nhóm cyclic cấp $4$ sinh bởi $2$. @fig:indr-f20 cho thấy hai phần tử tác động lên năm điểm.

::: figure fig:indr-f20 {fig=a8-indr-f20 width=0.85}
Nhóm $F_{20}$ tác động lên các điểm của $\mathbb{Z}/5$, được vẽ thành một ngũ giác. Bên trái: phép tịnh tiến $x \mapsto x + 1$ quay ngũ giác và không giữ điểm nào cố định. Bên phải: ánh xạ $x \mapsto 2x$ giữ cố định $0$ và di chuyển các điểm còn lại theo chu trình $1 \to 2 \to 4 \to 3 \to 1$.
:::

Các lớp được tìm từ phép liên hợp. Liên hợp $x \mapsto x + b$ bởi $x \mapsto cx$ cho $x \mapsto x + cb$, nên bốn phép tịnh tiến không tầm thường tạo thành một lớp. Một ánh xạ $x \mapsto ax + b$ với $a \ne 1$ giữ cố định điểm $b/(1 - a)$, và nó liên hợp bởi một phép tịnh tiến với $x \mapsto ax$. Vậy với mỗi $a \ne 1$, năm ánh xạ $x \mapsto ax + b$ tạo thành một lớp. Ta được năm lớp: $\{1\}$, $4$ phép tịnh tiến, và các lớp của $x \mapsto 4x$, $x \mapsto 2x$ và $x \mapsto 3x$, mỗi lớp có cỡ $5$.

Có bốn đặc trưng tuyến tính, từ $F_{20}/T \cong C_4$. Viết $a = 2^{\ell}$. Khi đó $\chi_k(x \mapsto ax + b) = i^{k\ell}$ với $k = 0, 1, 2, 3$. Đặc trưng thứ năm có bậc $4$, vì $20 = 4 \cdot 1 + 16$. Gọi $\theta$ là đặc trưng của $T$ với $\theta(x \mapsto x + b) = \zeta^b$, trong đó $\zeta = e^{2\pi i/5}$. Công thức theo lớp cho $\operatorname{Ind}_T^{F_{20}}\theta(1) = 4$, và trên các phép tịnh tiến
$$ \operatorname{Ind}\theta(x \mapsto x + 1) = \tfrac{20}{5 \cdot 4}(\zeta + \zeta^2 + \zeta^3 + \zeta^4) = -1. $$
Các lớp còn lại không giao $T$, nên $\operatorname{Ind}\theta = 4, -1, 0, 0, 0$. Chuẩn của nó là $\frac{1}{20}(16 + 4) = 1$, và bảng đã đầy đủ (@fig:indr-f20-table).

::: figure fig:indr-f20-table {fig=a8-indr-f20-table width=0.95}
Bảng đặc trưng của $F_{20}$, trên các lớp của $1$, $x + 1$, $4x$, $2x$ và $3x$, với các cỡ lớp ở trên cùng. Bốn đặc trưng tuyến tính đến từ thương $C_4$ và là hằng trên $T$. Hàng cuối cùng được cảm sinh từ $T$ và bằng $0$ bên ngoài $T$, trong các ô được tô màu.
:::

Nhóm $F_{20}$ cũng bắc cầu kép trên $\mathbb{Z}/5$. Nó bắc cầu nhờ các phép tịnh tiến, và nhóm con ổn định $\{x \mapsto ax\}$ của $0$ bắc cầu trên bốn điểm còn lại. Một phép tịnh tiến không có điểm bất động, và mỗi phần tử khác có một điểm bất động. Vậy $\pi = 5, 0, 1, 1, 1$, và $\pi - 1 = 4, -1, 0, 0, 0$ lại là đặc trưng cảm sinh. @exr:indr-affine-p làm điều tương tự cho $\mathbb{Z}/p$ với $p$ nguyên tố.

::: check chk:indr-tables
1. Tính $\operatorname{Ind}_{C_3}^{A_4}1$, trong đó $C_3 = \langle (1\ 2\ 3) \rangle$, và phân tích nó.
2. Dùng @prop:indr-abelian-subgroup để chặn bậc của các đặc trưng bất khả quy của $Q_8$.
3. Chứng minh rằng $\operatorname{Ind}_T^{F_{20}}\theta^2 = \operatorname{Ind}_T^{F_{20}}\theta$.
:::
