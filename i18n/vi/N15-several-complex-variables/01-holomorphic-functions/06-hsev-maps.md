---
title: "Ánh xạ chỉnh hình"
source: content/N15-several-complex-variables/01-holomorphic-functions/06-hsev-maps.md
source_hash: "e2dc7b87"
translator: agent
reviewed_by: ""
---

Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở. Một ánh xạ $F = (F_1, \ldots, F_m) \colon \Omega \to \mathbb{C}^m$ được gọi là *chỉnh hình* nếu mọi thành phần của nó đều thuộc $\mathcal{O}(\Omega)$. Đạo hàm của $F$ tại $z$ là ma trận phức cỡ $m \times n$
$$ F'(z) = \bigl( \partial_j F_i(z) \bigr)_{i, j} . $$ {#eq:hsev-matrix}
Đạo hàm thực của $F$ là ánh xạ $h \mapsto F'(z) h$, tuyến tính trên $\mathbb{C}$. Nếu $G$ chỉnh hình ở gần $F(z)$, thì @thm:chain-rule-rn nói rằng $G \circ F$ có đạo hàm $h \mapsto G'(F(z)) F'(z) h$. Ánh xạ này tuyến tính trên $\mathbb{C}$. Vậy $G \circ F$ chỉnh hình, và
$$ (G \circ F)'(z) = G'(F(z)) \, F'(z) . $$ {#eq:hsev-chain}

## Hai định thức

Với $m = n$, ánh xạ $F$ có hai định thức: định thức $\det F'(z)$ của ma trận phức cỡ $n \times n$, và định thức $J_F(z)$ của ma trận thực cỡ $2n \times 2n$.

::: proposition prop:hsev-jacobian (Định thức Jacobi thực) {lean="none: thư viện có kết quả này cho các ánh xạ tuyến tính phức"}
Cho $F \colon \Omega \to \mathbb{C}^n$ chỉnh hình trên tập mở $\Omega \subseteq \mathbb{C}^n$. Dùng cùng một thứ tự các tọa độ thực trong không gian nguồn và trong không gian đích, chẳng hạn $(x_1, \ldots, x_n, y_1, \ldots, y_n)$ hoặc $(x_1, y_1, \ldots, x_n, y_n)$. Khi đó
$$ J_F = \lvert \det F' \rvert^2 . $$ {#eq:hsev-jacobian}
:::

::: proof
Trước hết lấy thứ tự $(x_1, \ldots, x_n, y_1, \ldots, y_n)$. Viết $F'(z) = A = R + iS$ với các ma trận thực $R$, $S$ cỡ $n \times n$. Với các vectơ thực $x, y$, ta có $A(x + iy) = (Rx - Sy) + i(Sx + Ry)$. Vậy ma trận thực là ma trận thứ nhất sau đây:
$$ \begin{pmatrix} R & -S \\ S & R \end{pmatrix} , \qquad \begin{pmatrix} A & iA \\ S & R \end{pmatrix} , \qquad \begin{pmatrix} A & 0 \\ S & \bar A \end{pmatrix} . $$
Ta được ma trận thứ hai khi cộng $i$ lần hàng khối dưới vào hàng khối trên. Ta được ma trận thứ ba khi lấy cột khối bên phải trừ đi $i$ lần cột khối bên trái, vì $R - iS = \bar A$. Các bước này không làm thay đổi định thức. Theo @lem:inv-block-det áp dụng cho ma trận chuyển vị, định thức là $\det A \cdot \det \bar A = \lvert \det A \rvert^2$.

Một thứ tự khác trong không gian nguồn và không gian đích hoán vị các hàng và các cột theo cùng một cách. Hai dấu triệt tiêu nhau.
:::

Vậy $J_F \ge 0$: các ánh xạ chỉnh hình giữ nguyên định hướng của $\mathbb{R}^{2n}$ ở nơi $\det F' \ne 0$. Nếu $F$ là đơn ánh và $\det F'$ không có không điểm trên $\Omega$, thì $F(\Omega)$ mở và @thm:cvar-change-of-variables cho ta thể tích $\lambda(F(\Omega)) = \int_\Omega \lvert \det F' \rvert^2 \, d\lambda$.

::: example ex:hsev-fold (Một ánh xạ có ảnh không mở)
Cho $F(z, w) = (z, zw)$ trên $\mathbb{C}^2$. Khi đó
$$ F'(z, w) = \begin{pmatrix} 1 & 0 \\ w & z \end{pmatrix} , \qquad \det F' = z , \qquad J_F = \lvert z \rvert^2 . $$
Cả đường thẳng $z = 0$ được biến thành gốc tọa độ. Một điểm $(u, v)$ với $u \ne 0$ là ảnh của đúng một điểm là $(u, v/u)$. Vậy ảnh gồm mọi $(u, v)$ có $u \ne 0$ và gốc tọa độ. Ảnh chứa $(0, 0)$ và không chứa điểm nào trong các điểm $(0, \frac1k)$, nên không mở. Định lý ánh xạ mở không còn đúng cho các ánh xạ vào $\mathbb{C}^2$.
:::

## Hàm ngược và hàm ẩn

::: theorem thm:hsev-inverse (Hàm ngược và hàm ẩn) {lean="none: thư viện có phần 1, nhưng không có phần 2 ở cùng dạng này"}
1. Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $F \colon \Omega \to \mathbb{C}^n$ là một ánh xạ chỉnh hình, $a \in \Omega$ và $\det F'(a) \ne 0$. Khi đó có các tập mở $U \subseteq \Omega$ với $a \in U$ và $V \subseteq \mathbb{C}^n$ sao cho $F \colon U \to V$ là song ánh và $F^{-1} \colon V \to U$ chỉnh hình. Với $z \in U$, ta có $(F^{-1})'(F(z)) = F'(z)^{-1}$.

2. Cho $\Omega \subseteq \mathbb{C}^n \times \mathbb{C}^k$ là một tập mở, với các điểm được viết là $(z, w)$. Cho $F \colon \Omega \to \mathbb{C}^k$ chỉnh hình với $F(a, b) = 0$, và giả sử ma trận $\bigl( \partial F_i / \partial w_j (a, b) \bigr)$ cỡ $k \times k$ khả nghịch. Khi đó có các tập mở $W_0 \subseteq \mathbb{C}^n$ với $a \in W_0$ và $W \subseteq \mathbb{C}^k$ với $b \in W$ và $W_0 \times W \subseteq \Omega$, và một ánh xạ chỉnh hình $g \colon W_0 \to W$, sao cho với mọi $(z, w) \in W_0 \times W$
$$ F(z, w) = 0 \quad \text{khi và chỉ khi} \quad w = g(z) . $$ {#eq:hsev-implicit}
:::

::: proof
*Phần 1.* Theo @prop:hsev-jacobian, đạo hàm thực của $F$ tại $a$ khả nghịch. Theo @thm:hsev-equivalent, $F$ trơn. Định lý thực, @thm:inverse-function, cho ta $U$ và $V$ và một ánh xạ ngược thuộc lớp $C^1$ trên $V$. Đạo hàm thực của ánh xạ ngược tại $F(z)$ là nghịch đảo của đạo hàm thực của $F$ tại $z$. Đó là ánh xạ ngược của ánh xạ $h \mapsto F'(z) h$, nên nó tuyến tính trên $\mathbb{C}$. Do đó $F^{-1}$ chỉnh hình.

*Phần 2.* Đặt $\Phi(z, w) = (z, F(z, w))$ trên $\Omega$. Ma trận $\Phi'(a, b)$ có các khối $I$ và $0$ ở trên, và $\partial F / \partial z$ và $\partial F / \partial w$ ở dưới, nên định thức của nó là $\det (\partial F / \partial w)(a, b) \ne 0$. Theo phần 1, $\Phi$ là đơn ánh trên một tập mở $U$ chứa $(a, b)$, với một ánh xạ ngược chỉnh hình trên tập mở $\Phi(U)$. Chọn các tập mở $W_1$ và $W$ với $(a, b) \in W_1 \times W \subseteq U$. Khi đó $\Phi(W_1 \times W)$ mở, và tập sau đây cũng mở:
$$ W_0 = \{ z \in W_1 : (z, 0) \in \Phi(W_1 \times W) \} . $$
Tập $W_0$ chứa $a$, vì $\Phi(a, b) = (a, 0)$. Cho $z \in W_0$. Khi đó $(z, 0) = \Phi(z_1, w)$ với một $(z_1, w) \in W_1 \times W$ nào đó, nên $z_1 = z$ và $F(z, w) = 0$. Chỉ có một $w \in W$ như vậy, vì $\Phi$ là đơn ánh. Gọi giá trị đó là $g(z)$. Giá trị này được cho bởi $k$ thành phần cuối của $\Phi^{-1}(z, 0)$, nên $g$ chỉnh hình.
:::

::: definition def:hsev-biholomorphic (Ánh xạ song chỉnh hình) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ và $D \subseteq \mathbb{C}^m$ là các tập mở khác rỗng. Ánh xạ $F \colon \Omega \to D$ được gọi là *song chỉnh hình* nếu $F$ là một song ánh chỉnh hình và $F^{-1}$ chỉnh hình. Nếu có một ánh xạ như vậy và $\Omega$ là một miền, thì $D$ cũng là một miền, và hai miền này được gọi là **các miền song chỉnh hình với nhau**. Một ánh xạ song chỉnh hình $\Omega \to \Omega$ là một *tự đẳng cấu* của $\Omega$. Các tự đẳng cấu tạo thành nhóm $\operatorname{Aut}(\Omega)$.
:::

Theo @eq:hsev-chain, $(F^{-1})'(F(z)) \, F'(z) = I$ và $F'(z) (F^{-1})'(F(z)) = I$. Vậy $F'(z)$ khả nghịch và $m = n$. Chẳng hạn, ánh xạ afin $z \mapsto (a_1 + r_1 z_1, \ldots, a_n + r_n z_n)$ biến $\Delta^n$ thành $P(a, r)$. Vậy mọi đa đĩa trong $\mathbb{C}^n$ đều song chỉnh hình với nhau. Mọi hình cầu cũng song chỉnh hình với $B_n$.

Với $n = 1$, một hàm chỉnh hình đơn ánh có đạo hàm không có không điểm, theo @prop:argp-univalent-derivative, và do đó hàm ngược của nó chỉnh hình. Điều tương tự đúng cho các ánh xạ chỉnh hình đơn ánh giữa các tập mở của $\mathbb{C}^n$, và Mục 8.3 chứng minh điều này.

## Đa tạp con phức

::: definition def:hsev-submanifold (Đa tạp con phức) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $0 \le k \le n$. Tập $M \subseteq \Omega$ là một *đa tạp con phức* có số chiều $k$ nếu mỗi $p \in M$ có một lân cận mở $U \subseteq \Omega$ cùng với một ánh xạ song chỉnh hình $F$ từ $U$ lên một tập mở $V \subseteq \mathbb{C}^n$ sao cho
$$ F(U \cap M) = \{ \zeta \in V : \zeta_{k+1} = \cdots = \zeta_n = 0 \} . $$ {#eq:hsev-flat}
:::

Nếu ta bỏ qua cấu trúc phức, thì $F$ là một bản đồ lát cắt theo nghĩa của G4, @def:sie-slice-chart, với các tọa độ thực theo thứ tự $(x_1, y_1, \ldots, x_n, y_n)$. Vậy $M$ là một đa tạp con thực nhúng có số chiều $2k$.

::: proposition prop:hsev-equations (Đa tạp con cho bởi các phương trình) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $M \subseteq \Omega$ và $0 \le k \le n$. Khi đó $M$ là một đa tạp con phức có số chiều $k$ khi và chỉ khi mỗi $p \in M$ có một lân cận mở $U \subseteq \Omega$ và các hàm $h_1, \ldots, h_{n-k} \in \mathcal{O}(U)$ với hai tính chất. Tập các không điểm chung của các hàm này trong $U$ là $M \cap U$, và ma trận $\bigl( \partial_j h_i(p) \bigr)$ có hạng $n - k$.
:::

::: proof
Nếu $M$ là một đa tạp con, ta lấy $n - k$ thành phần cuối của $F$ trong @eq:hsev-flat. Các hàng của ma trận khả nghịch $F'(p)$ độc lập tuyến tính.

Ngược lại, ta đánh số các tọa độ sao cho $n - k$ cột cuối của ma trận độc lập tuyến tính. Đặt $F(z) = (z_1, \ldots, z_k, h_1(z), \ldots, h_{n-k}(z))$. Khi đó $\det F'(p) \ne 0$. Theo phần 1 của @thm:hsev-inverse, $F$ là ánh xạ song chỉnh hình từ một lân cận nhỏ hơn của $p$ lên một tập mở, và @eq:hsev-flat đúng ở đó.
:::

::: example ex:hsev-cross (Một đường cong và một hình chữ thập)
Với $h = zw - c$, ma trận là $(w \;\; z)$, và chỉ tại gốc tọa độ ma trận này mới bằng 0. Vậy $\{ zw = c \}$ là một đa tạp con phức có số chiều 1 của $\mathbb{C}^2$ nếu $c \ne 0$. Với $c = 0$, hình chữ thập bỏ đi gốc tọa độ cũng là một đa tạp con phức như vậy.

Ở gần gốc tọa độ, hình chữ thập $M$ không là một đa tạp con phức. Giả sử $F$ là một bản đồ như trong @eq:hsev-flat với $p = 0$. Ở gần 0, $M$ không phải là một điểm và không mở trong $\mathbb{C}^2$, nên $k = 1$. Khi đó một đĩa nhỏ trong $\mathbb{C}$ ứng với một lân cận $N$ của 0 trong $M$. Một đĩa bỏ đi một điểm thì liên thông. Nhưng $N$ bỏ đi 0 tách thành hai phần khác rỗng và mở trong tập còn lại, mỗi phần nằm trên một đường thẳng.
:::

::: check chk:hsev-maps
1. Cho $F(z, w) = (z + w^2, w)$. Tìm $F'$ và ánh xạ ngược. Ánh xạ $F$ làm thay đổi thể tích như thế nào?
2. Phương trình $F(z, w) = w^2 - z = 0$ đúng tại $(1, 1)$ và tại $(0, 0)$. Tại điểm nào thì áp dụng được phần 2 của @thm:hsev-inverse, và $g$ là gì?
3. Tập $\{ (z, w) : z^2 + w^2 = 1 \}$ có phải là một đa tạp con phức của $\mathbb{C}^2$ không?
:::
