---
title: "Các hình nói gì về vành"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/07-dsrg-dictionary.md
source_hash: "f90df3e9"
translator: agent
reviewed_by: ""
---

Bây giờ ta có một từ điển. Một bên là các hình gồm điểm và đường thẳng, bên kia là các luật cho một vành chia $D$. Ta thêm hai mục từ. Mục từ thứ nhất là về các mặt phẳng hữu hạn.

::: corollary cor:dsrg-finite (Các mặt phẳng Desargues hữu hạn) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng Desargues hữu hạn cấp $n$. Khi đó $\Pi$ là mặt phẳng Pappus, $n$ là một lũy thừa của số nguyên tố, và $\Pi$ đẳng cấu với $\mathbf{P}^2(\mathbb{F}_n)$.
:::

::: proof
Theo @thm:dsrg-coordinates, $\Pi \cong \mathbf{P}^2(D)$ với một vành chia $D$ nào đó. Số điểm trên một đường thẳng của $\mathbf{P}^2(D)$ bằng số phần tử của $D$ cộng một. Vậy $D$ có $n$ phần tử. Theo @thm:csa-little-wedderburn, một vành chia hữu hạn là một trường. Vậy $n$ là một lũy thừa của số nguyên tố và $D \cong \mathbb{F}_n$. Mặt phẳng này là mặt phẳng Pappus theo @cor:dsrg-pappian.
:::

Hệ quả này chỉ nói về điểm và đường thẳng: trong một mặt phẳng hữu hạn, nếu mọi hình Desargues khép kín, thì mọi hình Pappus khép kín. Nhưng chứng minh đi qua vành, và nó dùng định lý Wedderburn. Trong một mặt phẳng vô hạn, khẳng định này sai. Mặt phẳng $\mathbf{P}^2(\mathbb{H})$ là mặt phẳng Desargues theo @thm:dsrg-desargues, và nó không phải là mặt phẳng Pappus theo @thm:rpp-pappus-commutative.

::: example ex:dsrg-open-pappus (Một hình không khép kín trên các quaternion)
Ta đi theo chứng minh của @thm:rpp-pappus-commutative với $a = i$ và $c = j$. Trong bản đồ $z = 1$, lấy các điểm $(1, 0)$, $(i, 0)$, $(j, 0)$ trên trục $x$ và $(0, 1)$, $(0, -i)$, $(0, -j)$ trên trục $y$. Đường thẳng qua $(p, 0)$ và $(0, q)$ là $y = -q p^{-1} x + q$, với hệ số góc ở bên trái của $x$.

| Điểm giao chéo | Đường thẳng thứ nhất | Hệ số góc | Đường thẳng thứ hai | Hệ số góc |
| --- | --- | --- | --- | --- |
| $C_{12}$ | $(1, 0)$, $(0, -i)$ | $i$ | $(i, 0)$, $(0, 1)$ | $i$ |
| $C_{13}$ | $(1, 0)$, $(0, -j)$ | $j$ | $(j, 0)$, $(0, 1)$ | $j$ |
| $C_{23}$ | $(i, 0)$, $(0, -j)$ | $k$ | $(j, 0)$, $(0, -i)$ | $-k$ |

Trong hai hàng đầu, các hệ số góc bằng nhau, nên các điểm giao chéo nằm trên đường thẳng $z = 0$. Trong hàng thứ ba, chúng không bằng nhau. Hai đường thẳng là $y = kx - j$ và $y = -kx - i$. Chúng cắt nhau tại điểm có $2kx = j - i$, nên $x = -\frac{1}{2} k (j - i) = \frac{1}{2} (i + j)$, và khi đó $y = kx - j = -\frac{1}{2}(i + j)$. Vậy $C_{23}$ nằm trong bản đồ, và hình không khép kín.
:::

## Ba điểm chéo

Bốn điểm mà không có ba điểm nào cùng nằm trên một đường thẳng có sáu đường thẳng nối. Các đường thẳng này cắt nhau tại ba điểm nữa, đó là các điểm chéo $AB \cap CD$, $AC \cap BD$ và $AD \cap BC$. Trong một hình vẽ, ba điểm này không bao giờ cùng nằm trên một đường thẳng. Trong mặt phẳng Fano, chúng luôn cùng nằm trên một đường thẳng.

::: proposition prop:dsrg-fano (Các điểm chéo) {lean="none: this library has not stated it yet"}
Cho $D$ là một vành chia. Nếu $2 = 0$ trong $D$, thì ba điểm chéo của mỗi tứ đỉnh của $\mathbf{P}^2(D)$ cùng nằm trên một đường thẳng. Nếu $2 \ne 0$ trong $D$, thì điều này không xảy ra với tứ đỉnh nào.
:::

::: proof
Cho $[p], [q], [r], [o]$ là bốn điểm đó. Các vectơ $p, q, r$ là một cơ sở. Vậy $o = p \alpha + q \beta + r \gamma$, và không vô hướng nào trong số này là $0$, vì không có ba điểm nào cùng nằm trên một đường thẳng. Ta thay $p$ bằng $p \alpha$, $q$ bằng $q \beta$ và $r$ bằng $r \gamma$. Khi đó $o = p + q + r$. Vậy $q + r = o - p$ nằm trong không gian con sinh bởi $q$ và $r$ và trong không gian con sinh bởi $o$ và $p$. Vậy các điểm chéo là
$$ [q + r], \qquad [p + r], \qquad [p + q] . $$ {#eq:dsrg-diagonal}
Chúng cùng nằm trên một đường thẳng khi và chỉ khi có $\lambda, \mu, \nu$, không phải tất cả đều bằng $0$, với
$$ (q + r) \lambda + (p + r) \mu + (p + q) \nu = 0 . $$
Điều này có nghĩa là $\mu + \nu = 0$, $\lambda + \nu = 0$ và $\lambda + \mu = 0$. Hai phương trình đầu cho $\lambda = \mu = -\nu$, và phương trình thứ ba trở thành $2 \nu = 0$. Nếu $2 = 0$, thì $\lambda = \mu = \nu = 1$ là một nghiệm. Nếu $2 \ne 0$, thì $\nu = 0$, và cả ba đều bằng $0$.
:::

Khẳng định rằng các điểm chéo của một tứ đỉnh không bao giờ cùng nằm trên một đường thẳng được gọi là **tiên đề Fano**. Mặt phẳng có bảy điểm cho thấy rằng tiên đề này không suy ra được từ P1, P2 và P3. Trong một mặt phẳng Desargues, một tứ đỉnh quyết định cho mọi tứ đỉnh khác. Trong một mặt phẳng không phải là mặt phẳng Desargues, cả hai loại có thể cùng xảy ra (@exr:dsrg-both-kinds).

::: example ex:dsrg-fano-small (Đặc số hai và ba)
Lấy tứ đỉnh $[1:0:0]$, $[0:1:0]$, $[0:0:1]$, $[1:1:1]$. Các điểm chéo là $[0:1:1]$, $[1:0:1]$ và $[1:1:0]$. Đường thẳng qua hai điểm đầu là $x + y = z$. Điểm thứ ba nằm trên đường thẳng này khi và chỉ khi $1 + 1 = 0$. Trên $\mathbb{F}_2$ và $\mathbb{F}_4$, điều này đúng. Trên $\mathbb{F}_3$, điều này không đúng, vì $1 + 1 = 2$. Ở đó, đường thẳng $x + y = z$ chứa điểm $[1:-1:0]$ của đường thẳng $z = 0$, và điểm này không phải là một đỉnh của tứ đỉnh và cũng không phải là một điểm chéo.
:::

## Từ điển

| Trong mặt phẳng | Trong vành | Vị trí |
| --- | --- | --- |
| mọi phép elation với một trục $l$ đều tồn tại | một nhóm phép tịnh tiến $T$ với một vành chia $K$ | @lem:dsrg-kernel |
| cũng có mọi phép vị tự xạ ảnh với trục $l$ và một tâm $O$ | $T$ có số chiều $2$, và mặt phẳng là $\mathbf{P}^2(D)$ | @thm:dsrg-coordinates |
| mỗi hình Desargues khép kín | tọa độ trong một vành chia $D$ | @thm:dsrg-coordinates |
| mỗi hình Pappus khép kín | $ab = ba$ với mọi $a, b \in D$ | @cor:dsrg-pappian |
| tiên đề Fano | $2 \ne 0$ trong $D$ | @prop:dsrg-fano |
| mặt phẳng đẳng cấu với mặt phẳng đối ngẫu của nó | $D \cong D^{\mathrm{op}}$ | @thm:dsrg-plane, @thm:dsrg-coordinates |

Bảng này có một chỗ trống. Nó không nói gì về các mặt phẳng mà trong đó chỉ một số hình khép kín. Với các mặt phẳng đó, có các hệ thống số yếu hơn, và Chương 6 nghiên cứu chúng. Chương sau đi theo hướng ngược lại và thêm một chiều. Khi đó hình Desargues tự động khép kín.

::: check chk:dsrg-dictionary
1. Có một mặt phẳng hữu hạn nào là mặt phẳng Desargues và không phải là mặt phẳng Pappus không? Có một mặt phẳng vô hạn như vậy không?
2. Tìm ba điểm chéo của tứ đỉnh $[1:0:0]$, $[0:1:0]$, $[0:0:1]$, $[1:i:j]$ của $\mathbf{P}^2(\mathbb{H})$.
3. Tiên đề Fano có đúng trong $\mathbf{P}^2(\mathbb{F}_9)$ không? Và trong $\mathbf{P}^2(\mathbb{F}_8)$ thì sao?
:::
