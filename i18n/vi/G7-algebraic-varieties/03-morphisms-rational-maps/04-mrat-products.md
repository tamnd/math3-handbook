---
title: "Tích"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/04-mrat-products.md
source_hash: "234819c9"
translator: agent
reviewed_by: ""
---

Tích của hai đa tạp afin nằm trong $\mathbb{A}^n \times \mathbb{A}^m = \mathbb{A}^{n + m}$. Với các không gian xạ ảnh không có công thức như vậy: $\mathbb{P}^1 \times \mathbb{P}^1$ không là $\mathbb{P}^2$ (@exr:mrat-quadric-plane). Vậy ta cần một cách khác để đặt $\mathbb{P}^n \times \mathbb{P}^m$ vào một không gian xạ ảnh.

## Phép nhúng Segre

Một vectơ cột $a \ne 0$ có độ dài $n + 1$ và một vectơ hàng $b \ne 0$ có độ dài $m + 1$ có một tích, là ma trận $(a_ib_j)$ hạng $1$. Các phần tử của nó dùng cả hai điểm, và không có gì bị mất.

::: proposition prop:mrat-segre (Phép nhúng Segre) {lean="none: Mathlib has no Segre map of projective spaces, and its image with the equations z_ij z_kl = z_il z_kj needs a computation that Mathlib does not give"}
Cho $N = (n + 1)(m + 1) - 1$, và cho $z_{ij}$ với $0 \le i \le n$ và $0 \le j \le m$ là các tọa độ của $\mathbb{P}^N$. Ánh xạ
$$ \sigma : \mathbb{P}^n \times \mathbb{P}^m \to \mathbb{P}^N , \qquad \sigma([a], [b]) = [a_ib_j]_{i, j} $$ {#eq:mrat-segre}
là đơn ánh. Ảnh của nó là đa tạp xạ ảnh $\Sigma_{n, m}$ với các phương trình $z_{ij}z_{kl} = z_{il}z_{kj}$.
:::

::: proof
Ánh xạ được định nghĩa tốt, vì các nhân tử $\lambda$ của $a$ và $\mu$ của $b$ cho nhân tử $\lambda\mu$ của ma trận. Các phương trình nói rằng mọi định thức con cỡ $2 \times 2$ của ma trận $(z_{ij})$ bằng $0$, tức là hạng của nó nhiều nhất là $1$. Một ma trận khác không hạng $1$ là tích của một cột $a$ và một hàng $b$. Ở đây $a$ sinh ra không gian cột và $b$ sinh ra không gian hàng. Vậy ma trận, ngay cả khi chỉ biết sai khác một nhân tử, xác định $[a]$ và $[b]$.
:::

Ánh xạ $\sigma$ là **phép nhúng Segre**. Ta dùng nó để làm cho $\mathbb{P}^n \times \mathbb{P}^m$ thành một đa tạp xạ ảnh: các tập đóng và các hàm chính quy của nó là các tập đóng và các hàm chính quy của $\Sigma_{n, m}$. Mệnh đề tiếp theo nói điều này có nghĩa gì trong các tọa độ của hai nhân tử. Ta gọi một đa thức $F$ theo $x_0, \dots, x_n, y_0, \dots, y_m$ là *song thuần nhất* bậc $(d, e)$ nếu mỗi đơn thức của nó có bậc $d$ theo các $x_i$ và bậc $e$ theo các $y_j$. Khi đó phương trình $F = 0$ có nghĩa tại các điểm của $\mathbb{P}^n \times \mathbb{P}^m$.

::: proposition prop:mrat-product (Tích của các không gian xạ ảnh) {lean="none: Mathlib has no product of projective varieties with its Zariski topology and its bihomogeneous equations"}
1. Các tập con đóng của $\mathbb{P}^n \times \mathbb{P}^m$ là các tập không điểm chung của các đa thức song thuần nhất.
2. Tập mở $U_i \times U_j$ đẳng cấu với $\mathbb{A}^n \times \mathbb{A}^m = \mathbb{A}^{n + m}$.
3. Hai phép chiếu là các cấu xạ. Một ánh xạ $\varphi$ từ một đa tạp tựa xạ ảnh $Z$ đến $\mathbb{P}^n \times \mathbb{P}^m$ là một cấu xạ khi và chỉ khi cả hai thành phần của nó $Z \to \mathbb{P}^n$ và $Z \to \mathbb{P}^m$ là các cấu xạ.
4. Cho $Y \subseteq \mathbb{A}^m$ là đóng. Các tập con đóng của $\mathbb{P}^n \times Y$ là các tập không điểm chung của các đa thức thuần nhất theo $x_0, \dots, x_n$ và có các hệ số trong $k[Y]$.
:::

::: proof
1. Nếu ta đặt $z_{ij} = x_iy_j$ trong một dạng bậc $d$ thì ta được một đa thức song thuần nhất bậc $(d, d)$. Mọi đa thức có bậc này đều thu được như vậy, vì mỗi đơn thức của nó là tích của $d$ nhân tử $x_iy_j$. Nếu $F$ có bậc $(d, e)$ với $d < e$ thì $F$ có cùng các không điểm với các đa thức $x_0^{e - d}F, \dots, x_n^{e - d}F$ gộp lại. Chúng có bậc $(e, e)$. Trường hợp $d > e$ là tương tự.
2. Lấy $i = j = 0$. Tập $\sigma(U_0 \times U_0)$ là phần của $\Sigma_{n, m}$ với $z_{00} \ne 0$. Với $z_{00} = 1$ các phương trình cho $z_{ij} = z_{i0}z_{0j}$. Vậy phần này là đồ thị của một ánh xạ đa thức trên không gian $\mathbb{A}^{n + m}$ với các tọa độ $z_{10}, \dots, z_{n0}, z_{01}, \dots, z_{0m}$, và nó đẳng cấu với không gian đó. Các giá trị là $z_{i0} = x_i/x_0$ và $z_{0j} = y_j/y_0$.
3. Mọi khẳng định đều mang tính địa phương, nên chỉ cần xét các tập $U_i \times U_j$ và các nghịch ảnh của chúng. Ở đó một ánh xạ là một cấu xạ khi và chỉ khi các tọa độ của nó là chính quy (@prop:mrat-to-affine). Các tọa độ của một cặp điểm là các tọa độ của hai điểm gộp lại.
4. Coi $\mathbb{A}^m$ là mảnh $y_0 \ne 0$ của $\mathbb{P}^m$. Một tập con đóng của $\mathbb{P}^n \times Y$ là giao của $\mathbb{P}^n \times Y$ với một tập con đóng của $\mathbb{P}^n \times \mathbb{P}^m$, nên phần 1 với $y_0 = 1$ cho các đa thức như vậy. Ngược lại cho $F$ thuần nhất bậc $d$ theo $x$ với các hệ số trong $k[Y]$. Hãy nâng các hệ số thành các đa thức theo $y_1, \dots, y_m$. Điều này không làm thay đổi các giá trị của $F$ tại các điểm của $\mathbb{P}^n \times Y$. Cho $e$ ít nhất bằng các bậc của các đa thức nâng. Khi đó $y_0^e\,F(x, y_1/y_0, \dots, y_m/y_0)$ là song thuần nhất bậc $(d, e)$, và nó có cùng các không điểm với $F$ ở nơi $y_0 \ne 0$. Vậy theo phần 1 các không điểm của $F$ lập thành một tập con đóng của $\mathbb{P}^n \times Y$. Nó cũng đóng trong $\mathbb{P}^n \times \mathbb{A}^m$, vì $Y$ là đóng.
:::

Với các đa tạp tựa xạ ảnh $X \subseteq \mathbb{P}^n$ và $Y \subseteq \mathbb{P}^m$ tập $X \times Y$ là giao của một tập con mở và một tập con đóng của $\mathbb{P}^n \times \mathbb{P}^m$. Vậy nó là một đa tạp tựa xạ ảnh, và phần 3 cũng đúng cho nó. Nếu $X$ và $Y$ là xạ ảnh thì $X \times Y$ là xạ ảnh. Với $X$ và $Y$ afin ta được lại tích của @def:avar-product, theo phần 2. Như trong Chương 1, tôpô này không là tôpô tích.

::: example ex:mrat-quadric (Mặt bậc hai xw = yz)
Với $n = m = 1$ đa tạp $\Sigma_{1, 1}$ là mặt bậc hai $xw = yz$ trong $\mathbb{P}^3$, trong đó ma trận có các hàng $(x, y)$ và $(z, w)$. Các tập $\{ p \} \times \mathbb{P}^1$ và $\mathbb{P}^1 \times \{ q \}$ trở thành các đường thẳng, vì $\sigma$ là tuyến tính theo mỗi nhân tử. Vậy hai họ đường thẳng phủ mặt bậc hai (@fig:mrat-segre). Hai đường thẳng của cùng một họ là rời nhau, và hai đường thẳng của hai họ khác nhau gặp nhau tại một điểm $\sigma(p, q)$. Nếu $\operatorname{char} k \ne 2$ thì mặt bậc hai này có hạng $4$, và mọi mặt bậc hai hạng $4$ trong $\mathbb{P}^3$ là tương đương xạ ảnh (@thm:pvar-quadrics). Vậy mỗi mặt trong số đó có hai họ đường thẳng như vậy.

Cùng ánh xạ đó hoạt động trên một trường hữu hạn $\mathbb{F}_q$. Nó cho thấy rằng ở đó mặt bậc hai có $(q + 1)^2$ điểm. Ta cũng có thể đếm các ma trận. Có $q^4 - 1$ ma trận khác không, và $(q^2 - 1)(q^2 - q)$ trong số chúng là khả nghịch. Các ma trận còn lại có hạng $1$. Hiệu là $(q^2 - 1)(q + 1)$, và chia cho $q - 1$ vô hướng lại cho $(q + 1)^2$.
:::

::: figure fig:mrat-segre {fig=g7-mrat-segre width=0.62}
Một mặt bậc hai hạng $4$, được vẽ là $x^2 + y^2 = z^2 + 1$ trong không gian thực $\mathbb{A}^3$. Qua mỗi điểm có hai đường thẳng nằm trên mặt, mỗi họ một đường.
:::

## Đường chéo và đồ thị

Trong tôpô một không gian là Hausdorff khi và chỉ khi đường chéo của nó là đóng trong tích. Tôpô Zariski gần như không bao giờ là Hausdorff. Nhưng tôpô của $X \times X$ mịn hơn tôpô tích, và rốt cuộc đường chéo vẫn đóng.

::: proposition prop:mrat-graph (Đường chéo và đồ thị) {lean="none: Mathlib has no product of quasi-projective varieties with its Zariski topology, which is not the product topology, so the diagonal and the graph have no statement there"}
Cho $X$ và $Y$ là các đa tạp tựa xạ ảnh và $\varphi, \psi : X \to Y$ là các cấu xạ.

1. Đường chéo $\Delta_Y = \{ (q, q) : q \in Y \}$ là đóng trong $Y \times Y$.
2. Đồ thị $\Gamma_\varphi = \{ (p, \varphi(p)) : p \in X \}$ là đóng trong $X \times Y$ và đẳng cấu với $X$.
3. Tập mà $\varphi = \psi$ là đóng trong $X$. Nếu $\varphi = \psi$ trên một tập con trù mật của $X$ thì $\varphi = \psi$.
:::

Chứng minh là @exr:mrat-graph. Trong $\mathbb{P}^m \times \mathbb{P}^m$ đường chéo là tập không điểm của các đa thức $x_iy_j - x_jy_i$, vì $[a] = [b]$ có nghĩa là ma trận với các hàng $a$ và $b$ có hạng $1$. Phần 3 sẽ là lý do để một ánh xạ hữu tỉ có một miền xác định được định nghĩa tốt.

::: check chk:mrat-products
1. $\Sigma_{2, 1}$ nằm trong không gian xạ ảnh nào, và có bao nhiêu phương trình $z_{ij}z_{kl} = z_{il}z_{kj}$ là khác nhau và không tầm thường?
2. Tìm hai đường thẳng trên mặt bậc hai $xw = yz$ đi qua điểm $[1 : 1 : 1 : 1]$.
3. Tập con của $\mathbb{P}^1 \times \mathbb{P}^1$ với phương trình $x_0y_0^2 = x_1y_1^2$ có đóng không? Những điểm nào của nó có $y_1 = 0$?
:::
