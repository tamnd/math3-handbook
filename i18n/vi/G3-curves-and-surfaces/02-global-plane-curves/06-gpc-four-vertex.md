---
title: Định lý bốn đỉnh
source: content/G3-curves-and-surfaces/02-global-plane-curves/06-gpc-four-vertex.md
source_hash: "61636a79"
translator: agent
reviewed_by: ""
---

Dọc theo một đường cong đóng, độ cong đạt một giá trị lớn nhất và một giá trị nhỏ nhất, nên đạo hàm của nó triệt tiêu ít nhất hai lần. Với một đường elip, đạo hàm triệt tiêu bốn lần, tại các đầu mút của hai trục. Mục này chứng minh rằng bốn là số nhỏ nhất cho mọi đường cong lồi đóng với $\kappa_s > 0$, một định lý của Mukhopadhyaya năm 1909. Chứng minh chỉ dùng việc hai tích phân triệt tiêu và một đường thẳng đi qua hai điểm của đường cong.

::: definition def:gpc-vertex (Đỉnh)
Một **đỉnh của đường cong** phẳng chính quy $\boldsymbol{\beta}$ thuộc lớp $C^3$ là một điểm $\boldsymbol{\beta}(s)$ tại đó $\kappa_s'(s) = 0$.
:::

::: lean def:gpc-vertex
:::

Với một tham số chính quy bất kỳ $t$, $d\kappa_s/dt = (d\kappa_s/ds)\,(ds/dt)$ với $ds/dt > 0$, nên các đỉnh là các không điểm của $d\kappa_s/dt$. Trên một đường tròn, mọi điểm đều là đỉnh. Một đường cong đóng có ít nhất hai đỉnh, tại đó $\kappa_s$ đạt giá trị lớn nhất và giá trị nhỏ nhất (@thm:extreme-value).

::: example ex:gpc-ellipse-vertices (Các đỉnh của một đường elip)
Với đường elip $(a\cos t, b\sin t)$ có $a > b > 0$, @eq:gpc-ellipse-curvature cho $\kappa_s = ab\,D^{-3/2}$ với $D = a^2\sin^2 t + b^2\cos^2 t$. Khi đó $dD/dt = (a^2 - b^2)\sin 2t$, nên
$$ \frac{d\kappa_s}{dt} = -\frac{3ab}{2}\,(a^2 - b^2)\,\frac{\sin 2t}{D^{5/2}} . $$
Biểu thức này bằng $0$ đúng khi $\sin 2t = 0$, tại $t = 0, \pi/2, \pi, 3\pi/2$. Đường elip có bốn đỉnh, là các đầu mút của các trục của nó.
:::

## Hai tích phân

::: lemma lem:gpc-moment (Hai tích phân của độ cong)
Cho $\boldsymbol{\beta}$ là một đường cong phẳng đóng có tốc độ đơn vị, thuộc lớp $C^3$ và có độ dài $L$. Khi đó
$$ \int_0^L \kappa_s'(s)\,ds = 0 , \qquad \int_0^L \kappa_s'(s)\,\boldsymbol{\beta}(s)\,ds = \mathbf{0} . $$ {#eq:gpc-moment}
:::

::: proof
Tích phân thứ nhất là $\kappa_s(L) - \kappa_s(0) = 0$. Với tích phân thứ hai, lấy tích phân từng phần:
$$ \int_0^L \kappa_s'\,\boldsymbol{\beta}\,ds = \big[ \kappa_s\boldsymbol{\beta} \big]_0^L - \int_0^L \kappa_s\,\mathbf{T}\,ds = -\int_0^L \kappa_s\,\mathbf{T}\,ds . $$
Vì $J$ tuyến tính và $J^2 = -I$, $(J\mathbf{T})' = J\mathbf{T}' = \kappa_s J^2\mathbf{T} = -\kappa_s\mathbf{T}$. Vậy tích phân cuối cùng bằng $-\big[ J\mathbf{T} \big]_0^L = \mathbf{0}$.
:::

::: lean lem:gpc-moment
:::

## Đường oval

Chứng minh định lý cần một đường cong mà một đường thẳng cắt nó thành hai cung, mỗi cung ở một phía của đường thẳng. Các đường cong có $\kappa_s > 0$ và chỉ số $1$ có tính chất này.

Một đường cong phẳng đóng chính quy thuộc lớp $C^2$ có $\kappa_s > 0$ ở mọi nơi và chỉ số quay $1$ là một [đường oval]{.idx}.

::: proposition prop:gpc-oval (Đường oval là đơn và lồi)
Cho $\boldsymbol{\beta}$ là một đường oval có độ dài $L$, theo độ dài cung.

1. Với mọi $s$, hàm độ cao @eq:gpc-height có $h_s(u) > 0$ với mọi $u$ không sai khác $s$ một bội của $L$. Vậy $\boldsymbol{\beta}$ là đơn và lồi.
2. Cho $p < q < p + L$, và cho $\mathbf{w} \ne \mathbf{0}$ trực giao với $\boldsymbol{\beta}(q) - \boldsymbol{\beta}(p)$. Khi đó hàm $g(s) = (\boldsymbol{\beta}(s) - \boldsymbol{\beta}(p)) \cdot \mathbf{w}$ có một dấu ngặt trên $(p, q)$ và dấu ngặt ngược lại trên $(q, p + L)$.
:::

::: proof
1. Cho $\theta$ là một hàm góc. Nó tăng ngặt, vì $\theta' = \kappa_s > 0$, và $\theta(s + L) = \theta(s) + 2\pi$. Vì $J\mathbf{T}(s) = \mathbf{e}(\theta(s) + \pi/2)$,
$$ h_s'(u) = \mathbf{T}(u) \cdot J\mathbf{T}(s) = \sin\big( \theta(u) - \theta(s) \big) . $$
Cho $u^*$ là tham số trong $(s, s + L)$ với $\theta(u^*) = \theta(s) + \pi$. Khi đó $h_s' > 0$ trên $(s, u^*)$ và $h_s' < 0$ trên $(u^*, s + L)$. Vậy $h_s$ tăng từ $h_s(s) = 0$ rồi giảm về $h_s(s + L) = 0$, và $h_s > 0$ trên $(s, s + L)$. Đặc biệt ở đó $\boldsymbol{\beta}(u) \ne \boldsymbol{\beta}(s)$, nên đường cong là đơn, và nó lồi theo @def:gpc-convex-curve.

2. Trước hết, không có ba điểm nào của đường cong thẳng hàng. Giả sử $\boldsymbol{\beta}(s_1), \boldsymbol{\beta}(s_2), \boldsymbol{\beta}(s_3)$ thẳng hàng, với $\boldsymbol{\beta}(s_2) = \lambda\boldsymbol{\beta}(s_1) + (1 - \lambda)\boldsymbol{\beta}(s_3)$ cho một $0 < \lambda < 1$ nào đó. Hàm $\mathbf{x} \mapsto (\mathbf{x} - \boldsymbol{\beta}(s_2)) \cdot J\mathbf{T}(s_2)$ là afin, nên $0 = h_{s_2}(s_2) = \lambda h_{s_2}(s_1) + (1 - \lambda) h_{s_2}(s_3) > 0$ theo phần 1, mâu thuẫn. Vậy $g$ không có không điểm nào trong $[p, p + L)$ ngoài $p$ và $q$, và nó khác không và không đổi dấu trên mỗi cung mở trong hai cung. Giả sử hai dấu như nhau, chẳng hạn $g \ge 0$ ở mọi nơi. Khi đó $g$ đạt cực tiểu tại $p$, nên $g'(p) = \mathbf{T}(p) \cdot \mathbf{w} = 0$, và $\mathbf{T}(p)$ song song với dây cung. Khi đó $\boldsymbol{\beta}(q)$ nằm trên tiếp tuyến tại $\boldsymbol{\beta}(p)$, mâu thuẫn với $h_p(q) > 0$.
:::

## Định lý

**Định lý bốn đỉnh** nói rằng một đường cong đóng đơn chính quy thuộc lớp $C^3$ có ít nhất bốn đỉnh. Ta chứng minh nó cho các đường oval, nơi chứng minh ngắn nhất, và trở lại các đường cong đóng đơn tổng quát ở cuối mục. @fig:gpc-four-vertex cho thấy một đường elip với bốn đỉnh của nó, và một đường limaçon chỉ có hai đỉnh.

::: theorem thm:gpc-four-vertex (Định lý bốn đỉnh cho đường oval)
Một đường oval thuộc lớp $C^3$ có ít nhất bốn đỉnh.
:::

::: proof
Cho $\boldsymbol{\beta}$ là đường oval, theo độ dài cung với chu kỳ $L$. Nếu nó có vô hạn đỉnh trong $[0, L)$ thì không có gì phải chứng minh. Nếu không, $\kappa_s'$ có hữu hạn không điểm trong một chu kỳ, và giữa hai không điểm kề nhau nó có dấu không đổi. Đi một vòng quanh đường cong, dấu đổi một số chẵn lần. Nếu nó không bao giờ đổi thì $\kappa_s' \ge 0$ ở mọi nơi hoặc $\kappa_s' \le 0$ ở mọi nơi. Vì $\int_0^L \kappa_s' = 0$ theo @lem:gpc-moment, khi đó $\kappa_s' = 0$ ở mọi nơi, và mọi điểm đều là đỉnh.

Giả sử dấu đổi đúng hai lần, tại các tham số $p < q < p + L$. Khi đó $\kappa_s'$ có một dấu trên $(p, q)$ và dấu kia trên $(q, p + L)$, và nó không bằng $0$ trên toàn bộ $(p, q)$. Lấy $\mathbf{w}$ và $g$ như trong phần 2 của @prop:gpc-oval. Khi đó $g$ có một dấu ngặt trên $(p, q)$ và dấu ngược lại trên $(q, p + L)$. Vậy tích $\kappa_s'\,g$ có cùng một dấu, $\ge 0$ hoặc $\le 0$, trên cả chu kỳ. Theo @lem:gpc-moment,
$$ \int_0^L \kappa_s'(s)\,g(s)\,ds = \Big( \int_0^L \kappa_s'\,\boldsymbol{\beta}\,ds \Big) \cdot \mathbf{w} - \big( \boldsymbol{\beta}(p) \cdot \mathbf{w} \big) \int_0^L \kappa_s'\,ds = 0 . $$
Một hàm liên tục có một dấu với tích phân $0$ thì bằng $0$ ở mọi nơi. Vậy $\kappa_s'\,g = 0$, và vì $g \ne 0$ trên $(p, q)$, $\kappa_s' = 0$ trên $(p, q)$, mâu thuẫn.

Vậy dấu đổi ít nhất bốn lần, và mỗi lần đổi xảy ra tại một đỉnh khác nhau.
:::

::: figure fig:gpc-four-vertex {fig=g3-gpc-four-vertex width=1.0}
Đường elip $(2\cos t, \sin t)$ và đường limaçon $r = \frac12 + \cos t$, mỗi đường kèm độ cong có dấu của nó như một hàm của $t$. Các chấm đánh dấu các đỉnh. Đường elip có bốn đỉnh. Đường limaçon có $\kappa_s > 0$ nhưng chỉ số quay $2$, và nó chỉ có hai đỉnh.
:::

Không thể bỏ giả thiết chỉ số bằng $1$. Đường limaçon $\boldsymbol{\gamma}(t) = (b + \cos t)(\cos t, \sin t)$ với $b > 0$ có tốc độ $(b^2 + 1 + 2b\cos t)^{1/2}$, nên nó chính quy khi $b \ne 1$. Với một đường cong $r(t)$ trong tọa độ cực, độ cong có dấu là $(r^2 + 2r'^2 - r r'')/(r^2 + r'^2)^{3/2}$ (@exr:gpc-limacon-vertices), nên ở đây
$$ \kappa_s(t) = \frac{b^2 + 2 + 3b\cos t}{(b^2 + 1 + 2b\cos t)^{3/2}} . $$ {#eq:gpc-limacon-curvature}
Với $b = \frac12$, tử số ít nhất là $\frac34$, nên $\kappa_s > 0$, và chỉ số bằng $2$ theo @ex:gpc-index-examples. Đạo hàm là $d\kappa_s/dt = 3b\sin t\,(1 + b\cos t)/(b^2 + 1 + 2b\cos t)^{5/2}$, và với $b = \frac12$ nó chỉ triệt tiêu tại $t = 0$ và $t = \pi$. Tại đó $\kappa_s$ bằng $\frac{10}{9}$ và $6$. Vậy đường cong này có hai đỉnh.

## Vượt ra ngoài đường oval

Định lý bốn đỉnh đúng cho mọi đường cong đóng đơn thuộc lớp $C^3$ không phải là đường tròn, kể cả khi $\kappa_s$ đổi dấu. Mukhopadhyaya chứng minh nó cho các đường oval năm 1909 [@mukhopadhyaya1909], và Adolf Kneser cho mọi đường cong đóng đơn năm 1912. Một chứng minh ngắn cho mọi đường cong đóng đơn là của Robert Osserman [@osserman1985]. Ông dùng đường tròn nhỏ nhất chứa đường cong. Giả sử đường cong gặp đường tròn này tại $n$ mảnh tách rời. Khi đó $n \ge 2$ hoặc một mảnh là một cung của đường tròn, và đường cong có ít nhất $2n$ đỉnh, thêm hai đỉnh nếu một mảnh là một cung [@deturck2006].

Trong chứng minh của @thm:gpc-four-vertex, $\kappa_s'$ đổi dấu ít nhất bốn lần, nên $\kappa_s$ có ít nhất hai cực đại địa phương và hai cực tiểu địa phương. Điều ngược lại cũng đúng, và nó cho thấy đây là điều kiện duy nhất về độ cong của một đường cong đóng đơn.

::: theorem thm:gpc-dahlberg (Dahlberg)
Cho $\kappa$ là một hàm liên tục trên đường tròn, hoặc là một hằng số khác không hoặc có ít nhất hai cực đại địa phương và ít nhất hai cực tiểu địa phương. Khi đó có một đường cong đóng đơn mà độ cong tại điểm có tham số $t$ là $\kappa(t)$ [@dahlberg2005].
:::

Herman Gluck chứng minh điều này năm 1971 cho $\kappa > 0$. Björn Dahlberg chứng minh trường hợp tổng quát năm 1997. Ông mất tháng 1 năm 1998, và bài báo của ông xuất hiện năm 2005, do các đồng nghiệp biên tập [@deturck2006]. Trong định lý, tham số $t$ của đường cong không nhất thiết là độ dài cung. Nếu là độ dài cung thì sẽ cần điều kiện $\int \kappa = 2\pi$ của @thm:gpc-hopf.

::: check chk:gpc-four-vertex
1. Vì sao $\kappa_s'$ đổi dấu một số chẵn lần dọc theo một đường cong đóng thuộc lớp $C^3$ có hữu hạn đỉnh?
2. Với những $b > 1$ nào thì đường limaçon của @eq:gpc-limacon-curvature là một đường oval?
3. Các đỉnh của đồ thị $y = x^4$ nằm ở đâu, và vì sao điều này không mâu thuẫn với định lý?
:::
