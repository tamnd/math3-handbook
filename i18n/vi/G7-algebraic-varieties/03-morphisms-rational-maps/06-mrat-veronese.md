---
title: "Phép nhúng Veronese"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/06-mrat-veronese.md
source_hash: "d8b191e7"
translator: agent
reviewed_by: ""
---

Một thiết diện siêu phẳng dễ hiểu hơn một thiết diện với một siêu mặt bậc $d$. Phép nhúng Veronese biến thiết diện thứ hai thành thiết diện thứ nhất: nó dùng mọi đơn thức bậc $d$ làm các tọa độ mới.

Viết $x^\alpha = x_0^{\alpha_0} \cdots x_n^{\alpha_n}$ cho một vectơ số mũ $\alpha = (\alpha_0, \dots, \alpha_n)$, và cho $|\alpha|$ là tổng các phần tử của nó. Có $\binom{n + d}{n}$ đơn thức với $|\alpha| = d$. Cho $N = \binom{n + d}{n} - 1$, và cho các tọa độ $z_\alpha$ của $\mathbb{P}^N$ có các vectơ với $|\alpha| = d$ làm chỉ số.

::: proposition prop:mrat-veronese (Phép nhúng Veronese) {lean="none: Mathlib has no Veronese map of projective spaces, and the isomorphism onto its image needs morphisms of quasi-projective varieties that Mathlib does not have"}
Cho $d \ge 1$. Ánh xạ
$$ \nu_d : \mathbb{P}^n \to \mathbb{P}^N , \qquad \nu_d([x]) = [x^\alpha]_{|\alpha| = d} $$ {#eq:mrat-veronese}
là một đẳng cấu từ $\mathbb{P}^n$ lên đa tạp xạ ảnh $V$ với các phương trình
$$ z_\alpha z_\beta = z_\gamma z_\delta \quad \text{với mọi } \alpha, \beta, \gamma, \delta \text{ thỏa mãn } \alpha + \beta = \gamma + \delta . $$ {#eq:mrat-veronese-equations}
:::

::: proof
Các lũy thừa $x_i^d$ không có không điểm chung, nên $\nu_d$ là một cấu xạ theo @prop:mrat-forms. Ảnh của nó nằm trong $V$, vì $x^\alpha x^\beta = x^\gamma x^\delta$ nếu $\alpha + \beta = \gamma + \delta$. Cho $e_i$ là vectơ số mũ của $x_i$.

*Một tọa độ $z_{de_i}$ nào đó khác $0$.* Cho $z \in V$. Trong số mọi $\alpha$ với $z_\alpha \ne 0$ hãy chọn một vectơ có phần tử $\alpha_i$ lớn nhất có thể, nên $\alpha_i \ge 1$. Giả sử $\alpha \ne de_i$. Khi đó $\alpha_j \ge 1$ với một $j \ne i$ nào đó. Phương trình
$$ z_\alpha^2 = z_{\alpha + e_i - e_j}\, z_{\alpha - e_i + e_j} $$
cho thấy rằng $z_{\alpha + e_i - e_j} \ne 0$. Chỉ số này có phần tử $\alpha_i + 1$, lớn hơn trước, mâu thuẫn.

*Ánh xạ ngược.* Trên tập mở $V_i = \{ z \in V : z_{de_i} \ne 0 \}$ định nghĩa
$$ \psi_i(z) = [\, z_{(d - 1)e_i + e_0} : \dots : z_{(d - 1)e_i + e_n} \,] \in \mathbb{P}^n . $$
Nó là một cấu xạ, vì tọa độ với chỉ số $(d - 1)e_i + e_i$ khác $0$. Nếu $z = \nu_d([x])$ với $x_i \ne 0$ thì $\psi_i(z) = [x_i^{d - 1}x_0 : \dots : x_i^{d - 1}x_n] = [x]$.

Còn phải chứng tỏ $\nu_d(\psi_i(z)) = z$ với $z \in V_i$. Đặt $c = z_{de_i}$ và $x_j = z_{(d - 1)e_i + e_j}$. Cho $|\beta| = m < d$. Theo @eq:mrat-veronese-equations
$$ z_{(d - m)e_i + \beta}\, x_j = c\, z_{(d - m - 1)e_i + \beta + e_j} , $$
vì tổng các chỉ số bằng nhau. Ta dùng điều này một lần cho mỗi nhân tử của một đơn thức $x^\alpha$ với $|\alpha| = d$ sau nhân tử thứ nhất, và được $x^\alpha = c^{d - 1}z_\alpha$. Vậy $\nu_d(\psi_i(z)) = z$. Do đó $\nu_d$ là một song ánh lên $V$, và ánh xạ ngược của nó là cấu xạ $\psi_i$ trên mỗi $V_i$.
:::

Ánh xạ $\nu_d$ là **phép nhúng Veronese** bậc $d$. Với $n = 2$ và $d = 2$ sáu tọa độ là các đơn thức trong @fig:mrat-veronese, và ảnh là *mặt Veronese* trong $\mathbb{P}^5$.

::: figure fig:mrat-veronese {fig=g7-mrat-veronese width=0.6}
Sáu đơn thức bậc $2$ theo $x, y, z$, được đặt theo các số mũ của chúng. Hai cặp có cùng một điểm giữa có cùng một tích. Các cặp được đánh dấu cho $x^2 \cdot y^2 = (xy)^2$ và $xz \cdot yz = xy \cdot z^2$. Có sáu phương trình như vậy, và chúng xác định mặt Veronese.
:::

## Siêu mặt trở thành siêu phẳng

Cho $F = \sum c_\alpha x^\alpha$ là một dạng khác không bậc $d$, và cho $H_F$ là siêu phẳng $\sum c_\alpha z_\alpha = 0$ của $\mathbb{P}^N$. Khi đó
$$ \nu_d(V(F)) = \nu_d(\mathbb{P}^n) \cap H_F . $$ {#eq:mrat-hyperplane-section}
Vậy $\nu_d$ chuyển $\mathbb{P}^n \setminus V(F)$ thành một tập con đóng của $\mathbb{P}^N \setminus H_F$. Phần bù của một siêu phẳng là một bản sao của $\mathbb{A}^N$. Vì vậy phần bù của một siêu mặt trong $\mathbb{P}^n$ là afin. Điều này không thấy được trong các tọa độ của $\mathbb{P}^n$, nơi tập đó thường không nằm trong một mảnh chuẩn. @exr:mrat-complement tìm các hàm chính quy của nó.

::: example ex:mrat-veronese-degree (Các đường conic và bậc của mặt Veronese)
Mọi đường conic trong $\mathbb{P}^2$ là một thiết diện siêu phẳng của mặt Veronese, theo @eq:mrat-hyperplane-section. Hai siêu phẳng $H_F$ và $H_G$ cắt mặt này tại các điểm $\nu_2(p)$ với các điểm chung $p$ của các đường conic $F = 0$ và $G = 0$. *Bậc* của một mặt trong $\mathbb{P}^5$ là số điểm chung của nó với hai siêu phẳng ở vị trí tổng quát. Trên $\mathbb{C}$ các elip $x^2 + 4y^2 = 4z^2$ và $4x^2 + y^2 = 4z^2$ của @ex:pvar-two-ellipses có đúng bốn điểm chung, là các điểm $[x : y : z]$ với $x^2 = y^2 = \tfrac45z^2$. Chương 7 chứng minh rằng hai đường conic không có thành phần chung luôn có bốn điểm chung, nếu ta đếm kể cả bội. Vậy mặt Veronese có bậc $4$.
:::

Phép nhúng Segre và phép nhúng Veronese khớp với nhau. Cho $\delta : \mathbb{P}^n \to \mathbb{P}^n \times \mathbb{P}^n$ là ánh xạ đường chéo $p \mapsto (p, p)$. Khi đó $\sigma(\delta([x]))$ là ma trận đối xứng $(x_ix_j)$. Các phần tử của nó là các đơn thức bậc $2$. Vậy ta được hình vuông của @fig:mrat-square, trong đó $\iota$ viết các tọa độ $z_\alpha$ vào một ma trận đối xứng. Như vậy ảnh $\nu_2(\mathbb{P}^n)$ là tập các ma trận đối xứng hạng $1$ sai khác một nhân tử, và các phương trình @eq:mrat-veronese-equations với $d = 2$ là các định thức con cỡ $2 \times 2$ của nó.

::: figure fig:mrat-square {fig=g7-mrat-square width=0.72}
Phép nhúng Segre và phép nhúng Veronese trong một hình vuông, với $M = (n + 1)^2 - 1$. Cả hai đường từ $\mathbb{P}^n$ đến $\mathbb{P}^M$ chuyển $[x]$ thành ma trận $(x_ix_j)$. Với $n = 1$ đó là ma trận với các hàng $(x^2, xy)$ và $(xy, y^2)$.
:::

## Đường cong hữu tỉ chuẩn tắc

Với $n = 1$ ảnh của $\nu_d$ là đường cong
$$ \{ [s^d : s^{d - 1}t : s^{d - 2}t^2 : \dots : t^d] : [s : t] \in \mathbb{P}^1 \} \subseteq \mathbb{P}^d . $$ {#eq:mrat-normal-curve}
Một **đường cong hữu tỉ chuẩn tắc** trong $\mathbb{P}^d$ là một đường cong thu được từ đường cong này bằng một ánh xạ xạ ảnh. Theo @prop:mrat-veronese nó đẳng cấu với $\mathbb{P}^1$. Với $d = 2$ nó là một đường conic, $xz = y^2$, và với $d = 3$ nó là đường bậc ba xoắn (@def:pvar-twisted-cubic). Các phương trình của $V$ nói rằng mọi định thức con cỡ $2 \times 2$ của ma trận
$$ \begin{pmatrix} z_0 & z_1 & \dots & z_{d - 1} \\ z_1 & z_2 & \dots & z_d \end{pmatrix} $$
bằng $0$, trong đó $z_i$ là tọa độ cho $s^{d - i}t^i$. Một siêu phẳng $\sum c_iz_i = 0$ gặp đường cong ở nơi dạng hai biến $\sum c_is^{d - i}t^i$ bằng $0$. Vậy nó gặp đường cong tại ít nhất một và nhiều nhất $d$ điểm.

::: check chk:mrat-veronese
1. $N$ là gì với $\nu_3 : \mathbb{P}^2 \to \mathbb{P}^N$, và những siêu mặt nào trở thành các thiết diện siêu phẳng?
2. Siêu phẳng nào của $\mathbb{P}^5$ cắt mặt Veronese theo $\nu_2$ của đường thẳng $x = 0$?
3. Có bao nhiêu điểm khác nhau của đường bậc ba xoắn nằm trong mặt phẳng $z_0 = z_3$ trên $\mathbb{C}$?
:::
