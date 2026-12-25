---
title: Căn Jacobson
source: content/A6-modules/12-jacobson-radical/01-jrad-radical.md
source_hash: "ddc6787e"
translator: agent
reviewed_by: ""
---

## Các iđêan trái tối đại

Bắt đầu với $R = \mathbb{Z}/72$. Các iđêan của nó là các $d\mathbb{Z}/72$ với $d \mid 72$, và một iđêan là tối đại khi thương $\mathbb{Z}/d$ là một trường. Vì $72 = 2^3 \cdot 3^2$, có hai iđêan tối đại, $(2)$ và $(3)$. Giao của chúng là $(6)$, gồm $12$ bội của $6$ (@fig:jrad-maximal). Mỗi phần tử này đều lũy linh: $6^3 = 216 = 3 \cdot 72$. Định nghĩa dưới đây lấy giao này trong một vành bất kỳ.

::: figure fig:jrad-maximal {fig=a6-jrad-maximal width=0.9}
$72$ phần tử của $\mathbb{Z}/72$ xếp thành sáu hàng, mỗi hàng $12$ phần tử, sao cho $n = 12q + c$ nằm ở cột $c$. Iđêan tối đại $(2)$ là sáu cột chẵn, và $(3)$ là các cột $0$, $3$, $6$ và $9$. Giao của chúng, căn $(6)$, là các cột $0$ và $6$, tô màu nhấn: $12$ phần tử.
:::

::: definition def:jrad-jacobson-radical (Căn Jacobson)
**Căn Jacobson** $J(R)$ của một vành $R$ là giao của mọi iđêan trái tối đại của $R$.
:::

::: lean def:jrad-jacobson-radical
:::

Nếu $R \neq 0$, thì $R$ là một môđun cyclic có một thương đơn $R/\mathfrak{m}$ (@cor:ssm-simple-quotient), nên $R$ có một iđêan trái tối đại $\mathfrak{m}$, và $J(R) \neq R$. Định nghĩa dùng các iđêan trái. Dưới đây ta chỉ ra rằng các iđêan phải tối đại cho cùng một tập, và $J(R)$ là một iđêan hai phía.

## Các mô tả của căn

Với một môđun trái $S$, linh hóa tử $\operatorname{Ann}(S) = \{ r \in R : rS = 0 \}$ là một iđêan hai phía: nếu $rS = 0$, thì $(ar)S = 0$ và $(ra)S \subseteq rS = 0$.

::: theorem thm:jrad-characterizations (Các đặc trưng của căn) {lean="none: thư viện này chỉ có sự tương đương của các điều kiện 1 và 3"}
Với $x$ trong một vành $R$, các điều sau là tương đương.

1. $x \in J(R)$.
2. $xS = 0$ với mỗi $R$-môđun trái đơn $S$.
3. $1 - rx$ có nghịch đảo trái với mỗi $r \in R$.
4. $1 - rx$ là phần tử khả nghịch với mỗi $r \in R$.
5. $1 - xr$ là phần tử khả nghịch với mỗi $r \in R$.

Vậy $J(R) = \bigcap_S \operatorname{Ann}(S)$ là một iđêan hai phía, và nó cũng là giao của các iđêan phải tối đại của $R$.
:::

::: proof
1 ⇔ 2. Theo @prop:ssm-simple-cyclic, mỗi môđun đơn có dạng $S \cong R/\mathfrak{m}$ với $\mathfrak{m}$ là một iđêan trái tối đại, và $\operatorname{Ann}(s)$ là một iđêan trái tối đại với mỗi $s \neq 0$ trong $S$. Vậy $\operatorname{Ann}(S) = \bigcap_{s \neq 0} \operatorname{Ann}(s)$ chứa $J(R)$. Ngược lại, $\mathfrak{m} = \operatorname{Ann}(1 + \mathfrak{m})$ trong $R/\mathfrak{m}$, nên $\bigcap_S \operatorname{Ann}(S) \subseteq \bigcap_{\mathfrak{m}} \mathfrak{m} = J(R)$.

1 ⇒ 3. Giả sử $1 - rx$ không có nghịch đảo trái. Khi đó $R(1 - rx) \neq R$, và môđun cyclic $R/R(1 - rx)$ có một thương đơn $R/\mathfrak{m}$, với $\mathfrak{m} \supseteq R(1 - rx)$ tối đại. Vì $x \in \mathfrak{m}$, cũng có $rx \in \mathfrak{m}$, và $1 = (1 - rx) + rx \in \mathfrak{m}$. Điều này vô lý.

3 ⇒ 1. Giả sử $x \notin \mathfrak{m}$ với một iđêan trái tối đại $\mathfrak{m}$. Khi đó $\mathfrak{m} + Rx = R$, nên $1 = m + rx$ với $m \in \mathfrak{m}$. Bây giờ $1 - rx = m$ nằm trong $\mathfrak{m}$. Nếu $y m = 1$, thì $1 \in \mathfrak{m}$. Vậy $1 - rx$ không có nghịch đảo trái.

3 ⇒ 4. Cho $u = 1 - rx$ và $yu = 1$. Khi đó $y = 1 + yrx = 1 - (-yr)x$. Theo 3 áp dụng cho phần tử $-yr$, $y$ có một nghịch đảo trái $z$. Khi đó $z = z(yu) = (zy)u = u$, nên $uy = zy = 1$. Vậy $u$ là phần tử khả nghịch với nghịch đảo $y$. Điều kiện 4 kéo theo 3 ngay lập tức.

4 ⇔ 5. Nếu $1 - rx$ có nghịch đảo $v$, thì $1 - xr$ có nghịch đảo $1 + xvr$:
$$ (1 - xr)(1 + xvr) = 1 - xr + x(1 - rx)vr = 1, \qquad (1 + xvr)(1 - xr) = 1 - xr + xv(1 - rx)r = 1 . $$
Cùng công thức đó với hai chữ $x$ và $r$ đổi chỗ cho nhau cho chiều ngược lại.

Điều kiện 2 cho $J(R) = \bigcap_S \operatorname{Ann}(S)$, một giao của các iđêan hai phía. Điều kiện 5 không nhắc đến iđêan trái. Áp dụng 1 ⇔ 4 cho vành đối $R^{\mathrm{op}}$ (@def:lmod-opposite-ring), có các iđêan trái là các iđêan phải của $R$. Nó nói rằng $x$ nằm trong mỗi iđêan phải tối đại đúng khi 5 đúng.
:::

Trong $\mathbb{Z}/72$, các môđun đơn là $\mathbb{Z}/2$ và $\mathbb{Z}/3$, và $x$ linh hóa cả hai đúng khi $6 \mid x$. Điều kiện 4 cho một phép kiểm tra không cần danh sách các iđêan tối đại. Trong $\mathbb{Z}$, phần tử $x = 2$ không qua được phép kiểm tra đó, vì $1 - 2 \cdot 2 = -3$ không khả nghịch.

## Phần tử khả nghịch và phần tử lũy linh

::: proposition prop:jrad-unit-criterion (Phần tử khả nghịch modulo căn) {lean="none: thư viện này chưa phát biểu tiêu chuẩn trong thương theo căn"}
Cho $R$ là một vành.

1. Nếu $x \in R$ lũy linh, thì $1 - x$ khả nghịch.
2. Một phần tử $u \in R$ khả nghịch đúng khi ảnh $\bar u$ của nó trong $R/J(R)$ khả nghịch.
:::

::: proof
1. Nếu $x^m = 0$, thì $(1 - x)(1 + x + \dots + x^{m-1}) = 1 - x^m = 1$, và điều tương tự đúng khi đổi thứ tự hai thừa số.

2. Một đồng cấu vành biến phần tử khả nghịch thành phần tử khả nghịch. Ngược lại, cho $\bar u \bar v = \bar v \bar u = 1$. Khi đó $uv = 1 - j$ và $vu = 1 - j'$ với $j, j' \in J(R)$. Theo @thm:jrad-characterizations, $uv$ và $vu$ khả nghịch. Vậy $u$ có nghịch đảo phải $v(uv)^{-1}$ và nghịch đảo trái $(vu)^{-1}v$, nên $u$ khả nghịch.
:::

Trong $\mathbb{Z}/72$, nghịch đảo của $1 + 6$ là $1 - 6 + 36 = 31$, vì $6^3 = 0$. Kiểm tra: $7 \cdot 31 = 217 = 3 \cdot 72 + 1$.

::: proposition prop:jrad-quotient (Căn của một thương)
Cho $f : R \to R'$ là một đồng cấu vành toàn ánh. Khi đó $f(J(R)) \subseteq J(R')$. Nếu $I$ là một iđêan hai phía với $I \subseteq J(R)$, thì $J(R/I) = J(R)/I$. Nói riêng $J(R/J(R)) = 0$.
:::

::: proof
Nếu $\mathfrak{m}'$ là một iđêan trái tối đại của $R'$, thì $R/f^{-1}(\mathfrak{m}') \cong R'/\mathfrak{m}'$ là đơn, nên $f^{-1}(\mathfrak{m}')$ là một iđêan trái tối đại. Nó chứa $J(R)$, nên $f(J(R)) \subseteq \mathfrak{m}'$. Với khẳng định thứ hai, các iđêan trái tối đại của $R/I$ là các $\mathfrak{m}/I$ với $\mathfrak{m}$ tối đại trong $R$ (@thm:modh-isomorphism-theorems). Mỗi $\mathfrak{m}$ chứa $I$, nên giao của các $\mathfrak{m}/I$ là $J(R)/I$.
:::

::: lean prop:jrad-quotient
:::

::: check chk:jrad-radical
1. Hãy tìm $J(\mathbb{Z}/12)$ từ các iđêan tối đại của $\mathbb{Z}/12$.
2. Hãy tìm nghịch đảo của $1 + 12$ trong $\mathbb{Z}/72$ bằng chuỗi hình học.
3. Hãy dùng điều kiện 4 của @thm:jrad-characterizations để chứng minh rằng $3 \notin J(\mathbb{Z})$.
:::
