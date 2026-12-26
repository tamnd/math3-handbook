---
title: "Phép nổ tại một điểm của mặt phẳng"
source: content/G7-algebraic-varieties/09-blowing-up/02-blw-point.md
source_hash: "b71228e9"
translator: agent
reviewed_by: ""
---

## Các cặp gồm một điểm và một đường thẳng

Ta viết $[u : v]$ cho đường thẳng đi qua gốc tọa độ của $\mathbb{A}^2$ và chứa điểm $(u, v)$. Một điểm $(x, y)$ nằm trên đường thẳng này khi và chỉ khi $xv = yu$.

::: definition def:blw-plane (Phép nổ mặt phẳng)
**Phép nổ tại một điểm**, ở đây là tại gốc tọa độ $0$ của $\mathbb{A}^2$, là tập hợp
$$ B = \{ ((x, y), [u : v]) \in \mathbb{A}^2 \times \mathbb{P}^1 : xv = yu \} $$ {#eq:blw-plane}
cùng với cấu xạ $\sigma : B \to \mathbb{A}^2$, $((x, y), [u : v]) \mapsto (x, y)$. Tập $E = \sigma^{-1}(0) = \{ 0 \} \times \mathbb{P}^1$ là **đường cong ngoại lệ** của phép nổ.
:::

::: lean def:blw-plane
:::

Theo @prop:mrat-product, $B$ đóng trong $\mathbb{A}^2 \times \mathbb{P}^1$. Các tập mở $u \ne 0$ và $v \ne 0$ phủ nó. Trong tập thứ nhất ta có thể lấy $u = 1$. Khi đó $y = xv$, còn $x$ và $v = y/x$ là tự do. Ta viết $y_1 = v$. Trong tập thứ hai, $v = 1$ và $x = yu$, và ta viết $x_1 = u$. Vậy $B$ là hợp của hai tập mở đẳng cấu với $\mathbb{A}^2$ (@fig:blw-charts). Trên hai tập đó $\sigma$ là
$$ (x, y_1) \mapsto (x, xy_1) \qquad \text{và} \qquad (x_1, y) \mapsto (x_1y, y) . $$ {#eq:blw-charts}
Đường cong $E$ là đường thẳng $x = 0$ trong bản đồ thứ nhất và là đường thẳng $y = 0$ trong bản đồ thứ hai. Trên phần chung ta có $x_1 = 1/y_1$ và $y = xy_1$.

::: figure fig:blw-charts {fig=g7-blw-charts width=0.95}
Mặt phẳng và hai bản đồ của phép nổ của nó. Đường cong $E$ là đường thẳng đứng nét đậm trong bản đồ thứ nhất và là đường nằm ngang nét đậm trong bản đồ thứ hai. Đường nét đậm còn lại trong mỗi hình là $y = 2x$. Các đường thẳng đi qua gốc tọa độ của mặt phẳng trở thành các đường thẳng song song, chúng cắt $E$ tại các điểm khác nhau. Bản đồ thứ nhất thiếu đường thẳng $x = 0$, và bản đồ thứ hai thiếu đường thẳng $y = 0$.
:::

::: proposition prop:blw-plane (Phép nổ mặt phẳng) {lean="none: thư viện này chỉ có song ánh trên các điểm ngoài gốc tọa độ, chưa có đẳng cấu, tính trơn và bao đóng"}
1. Tập $B$ là một mặt trơn bất khả quy.
2. Ánh xạ $\sigma$ là toàn ánh, và nó thu hẹp thành một đẳng cấu $B \setminus E \to \mathbb{A}^2 \setminus \{ 0 \}$.
3. Đường cong $E$ đẳng cấu với $\mathbb{P}^1$, và $B$ là bao đóng của $B \setminus E$ trong $\mathbb{A}^2 \times \mathbb{P}^1$.
:::

::: proof
Hai bản đồ đẳng cấu với $\mathbb{A}^2$, nên $B$ trơn và có số chiều $2$. Chúng là các tập mở bất khả quy có điểm chung, vì vậy hợp $B$ của chúng bất khả quy. Nếu $(x, y) \ne 0$ thì $[x : y]$ là phần tử $[u : v]$ duy nhất với $xv = yu$. Ánh xạ ngược của $\sigma$ trên $\mathbb{A}^2 \setminus \{ 0 \}$ là cấu xạ $q \mapsto (q, [x(q) : y(q)])$. Điều này cho phần 2, vì $\sigma(E) = \{ 0 \}$. Một tập con mở khác rỗng của không gian bất khả quy $B$ là trù mật trong nó, và $B$ là đóng.
:::

Trên $\mathbb{R}$ ta có thể vẽ $B$. Hãy quay một đường thẳng quanh gốc tọa độ của một mặt phẳng nằm ngang, và đồng thời nâng nó lên. Các đường thẳng quét thành một mặt xoắn (@fig:blw-surface). Sau nửa vòng quay ta gặp lại chính đường thẳng ban đầu, nên cạnh trên và cạnh dưới của hình phải được dán lại với nhau. Gần $E$ ta được một dải Möbius.

::: figure fig:blw-surface {fig=g7-blw-surface width=0.62}
Phép nổ mặt phẳng thực tại một điểm. Mỗi đường thẳng đi qua điểm đó được vẽ ở độ cao ứng với hướng của nó. Trục thẳng đứng là $E$. Đường thẳng cao nhất và đường thẳng thấp nhất là cùng một đường thẳng của phép nổ.
:::

## Một điểm của một đa tạp

Các cặp trong $B$ với $q \ne 0$ là đồ thị của ánh xạ $q \mapsto [x(q) : y(q)]$, tức là phép chiếu từ gốc tọa độ. Cách làm này dùng được cho mọi đa tạp.

::: definition def:blw-variety (Phép nổ một đa tạp tại một điểm) {lean="none: Mathlib has no projection from a point and no products of quasi-projective varieties, so the blow-up of a variety at a point has no statement there"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp tựa xạ ảnh, $p \in X$, và gọi $\pi_p$ là phép chiếu từ $p$ (@def:vdim-projection). *Phép nổ $X$ tại $p$* là bao đóng $\widetilde{X}$ của đồ thị
$$ \{ (q, \pi_p(q)) : q \in X, \ q \ne p \} \subseteq X \times \mathbb{P}^{n - 1} $$
trong $X \times \mathbb{P}^{n - 1}$, cùng với phép chiếu thứ nhất $\sigma : \widetilde{X} \to X$. Tập $E = \sigma^{-1}(p)$ là *tập ngoại lệ*, và nó là đường cong ngoại lệ nếu nó là một đường cong.
:::

Một cơ sở khác của không gian các dạng tuyến tính triệt tiêu tại $p$ chỉ làm thay đổi các tọa độ của $\mathbb{P}^{n - 1}$. Đồ thị là đóng trong $(X \setminus \{ p \}) \times \mathbb{P}^{n - 1}$ (@prop:mrat-graph). Vậy nó là $\widetilde{X} \setminus E$, và
$$ \sigma : \widetilde{X} \setminus E \to X \setminus \{ p \} \quad \text{là một đẳng cấu.} $$ {#eq:blw-outside}
Nếu $X$ xạ ảnh thì $\widetilde{X}$ xạ ảnh, vì nó là một tập con đóng của $X \times \mathbb{P}^{n - 1}$ (@prop:mrat-segre). Nếu $X$ bất khả quy và không phải là một điểm thì $\widetilde{X}$ bất khả quy và có cùng số chiều. Với một tập mở $U \subseteq X$ có $p \in U$, phép nổ $U$ là $\sigma^{-1}(U)$. Cho $p$ là gốc tọa độ của một mảnh afin $\mathbb{A}^n$ với các tọa độ $x_1, \dots, x_n$. Khi đó $\pi_p(q) = [x_1(q) : \dots : x_n(q)]$, và với $X = \mathbb{A}^2$ ta lại được $B$.

Định nghĩa này dùng phép nhúng của $X$. Trên một mặt trơn chỉ có hai hàm là quan trọng, và mọi cách chọn các tham số địa phương đều cho cùng một kết quả.

::: proposition prop:blw-local (Phép nổ tại một điểm trơn của một mặt) {lean="none: Mathlib has no local parameters at a point of a variety as regular functions, so the local form of the blow-up has no statement there"}
Cho $X$ là một đa tạp tựa xạ ảnh và $p$ là một điểm trơn của $X$ với $\dim_p X = 2$. Cho $s, t$ là các tham số địa phương tại $p$. Khi đó $p$ có một lân cận mở $U$ mà trên đó $s$ và $t$ chính quy, với $p$ là không điểm chung duy nhất của chúng, và có một đẳng cấu trên $U$
$$ \sigma^{-1}(U) \;\cong\; U_{s, t} = \{ (q, [a : b]) \in U \times \mathbb{P}^1 : s(q)\,b = t(q)\,a \} . $$ {#eq:blw-local}
Vậy $E$ đẳng cấu với $\mathbb{P}^1$. Mọi điểm của $E$ đều trơn trên $\widetilde{X}$. Tại điểm $(p, [1 : c])$ các hàm $s$ và $t/s - c$ là các tham số địa phương, và $E$ có phương trình $s = 0$ ở đó.
:::

::: proof
Cho $x_1, \dots, x_n$ là các tọa độ afin với $p$ là gốc. Các $x_i$ sinh ra iđêan $\mathfrak{m}_p$, và $s, t$ cũng vậy. Vậy có các hàm với
$$ x_i = a_is + b_it , \qquad s = \sum_i c_ix_i , \qquad t = \sum_i d_ix_i $$
trên một lân cận mở afin $U$ của $p$. Gọi $A$ là ma trận với các hàng $(a_i, b_i)$, và gọi $D$ là ma trận với các hàng $(c_i)$ và $(d_i)$. Ta thế các đẳng thức đầu vào hai đẳng thức cuối. Vì $s$ và $t$ độc lập modulo $\mathfrak{m}_p^2$, ma trận $D(p)A(p)$ là ma trận đơn vị. Vậy $A(p)$ có hạng $2$. Ta thu nhỏ $U$, sao cho $A(q)$ có hạng $2$ với mọi $q \in U$ và $U$ bất khả quy (@prop:tspc-one-component). Nếu $s(q) = t(q) = 0$ thì mọi $x_i(q) = 0$, nên $q = p$.

*Bao đóng.* Tập $U_{s, t}$ đóng trong $U \times \mathbb{P}^1$. Trong mỗi bản đồ của hai bản đồ của $\mathbb{P}^1$, nó được cho bởi một phương trình trong một đa tạp bất khả quy có số chiều $3$. Vậy mọi thành phần của nó có số chiều ít nhất $2$ (@cor:vdim-many-equations). Phần $\{ p \} \times \mathbb{P}^1$ có số chiều $1$ và không chứa thành phần nào. Do đó $U_{s, t}$ là bao đóng của phần nằm trên $U \setminus \{ p \}$ của nó, và ở phần này $[a : b] = [s(q) : t(q)]$.

*Đẳng cấu.* Xét các ánh xạ
$$ (q, w) \mapsto (q, A(q)w) , \qquad (q, v) \mapsto (q, D(q)v) $$
cho các vectơ cột $w$ có độ dài $2$ và $v$ có độ dài $n$, sai khác các nhân tử. Ánh xạ thứ nhất là một cấu xạ trên $U_{s, t}$, vì $A(q)$ có hạng $2$. Trên $q \ne p$ nó chuyển vectơ $(s, t)$ thành $(x_1, \dots, x_n)$. Theo phần về bao đóng, nó đưa $U_{s, t}$ vào $\sigma^{-1}(U)$. Vectơ $v = (x_1, \dots, x_n)(q)$ thỏa mãn $v = A(q)D(q)v$. Đây là một điều kiện đóng trên $(q, v)$, nên nó cũng đúng trên $\sigma^{-1}(U)$. Do đó $D(q)v \ne 0$ ở đó, và ánh xạ thứ hai là một cấu xạ từ $\sigma^{-1}(U)$ đến $U_{s, t}$, cũng nhờ bao đóng. Hai ánh xạ là nghịch đảo của nhau trên $U \setminus \{ p \}$, vì vậy chúng là nghịch đảo của nhau (@prop:mrat-graph).

*Các điểm trơn.* Đặt $e = (p, [1 : c])$. Trong bản đồ $a = 1$ tập $U_{s, t}$ là $\{ (q, b) : t(q) = b\,s(q) \} \subseteq U \times \mathbb{A}^1$. Các hàm $s$, $t$ và $b - c$ sinh ra iđêan tối đại của vành địa phương tại $e$, và $t = bs$. Vậy $s$ và $b - c$ sinh ra nó. Mọi thành phần đi qua $e$ có số chiều ít nhất $2$, nên $e$ là một điểm trơn với các tham số địa phương này. Trên $E$ ta có $s = 0$. Đảo lại, $s = 0$ cho $t = 0$ và $q = p$. Với $e = (p, [0 : 1])$ ta đổi chỗ $s$ và $t$.
:::

Vậy gần $E$ phép nổ trông giống như phép nổ mặt phẳng, với $s$ và $t$ thay cho $x$ và $y$. Một đẳng cấu giữa các mặt gần $p$ cho một đẳng cấu giữa các phép nổ gần $E$. Ta gọi một điểm của $E$ là một *hướng* tại $p$.

::: corollary cor:blw-smooth-surface (Có thể lặp lại phép nổ) {lean="none: Mathlib has no blow-up of a variety and no smooth projective surfaces, so this corollary has no statement there"}
Cho $X$ là một mặt xạ ảnh trơn bất khả quy và $p \in X$. Khi đó $\widetilde{X}$ là một mặt xạ ảnh trơn bất khả quy. Nếu mọi điểm của $X$ có một lân cận đẳng cấu với một tập con mở của $\mathbb{A}^2$ thì $\widetilde{X}$ cũng có tính chất này.
:::

::: proof
Khẳng định thứ nhất là @eq:blw-outside cùng với @prop:blw-local. Với khẳng định thứ hai, cho $U$ là một lân cận của $p$ với một đẳng cấu đến một tập con mở của $\mathbb{A}^2$, chuyển $p$ thành $0$. Khi đó $\sigma^{-1}(U)$ đẳng cấu với một tập con mở của $B$, và hai bản đồ của $B$ là các mặt phẳng. Bên ngoài $E$ không có gì thay đổi.
:::

Mọi điểm của $\mathbb{P}^2$ nằm trong một mặt phẳng afin. Vậy sau bất kỳ số phép nổ nào, ta vẫn có thể làm việc với hai tọa độ và với các đa thức gần mỗi điểm.

::: check chk:blw-point
1. Điểm nào của $E$ không nằm trong bản đồ thứ nhất của $B$, và nó thuộc về đường thẳng nào của mặt phẳng?
2. Cho $p$ là một điểm trơn của một đường cong $X$. Chứng tỏ rằng $\sigma : \widetilde{X} \to X$ là một song ánh.
3. Cho $X = V(xy, xz) \subseteq \mathbb{A}^3$ và $p = 0$. Tập $E$ là gì?
:::
