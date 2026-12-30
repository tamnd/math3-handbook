---
title: "Định lý Ptolemy"
source: content/G24-olympiad-geometry/07-lengths-sines/05-lgt-ptolemy.md
source_hash: "622cbf6e"
translator: agent
reviewed_by: ""
---

Một tứ giác $ABCD$ nội tiếp một đường tròn có bốn cạnh và hai đường chéo. Với một hình vuông cạnh $1$, hai tích của các cặp cạnh đối diện có tổng bằng $2$, đúng bằng tích $\sqrt2 \cdot \sqrt2$ của hai đường chéo. Định lý Ptolemy nói rằng điều này đúng với mọi tứ giác nội tiếp. Với bốn điểm khác nhau bất kỳ, tổng này lớn hơn hoặc bằng tích của hai đường chéo, và định lý cho biết chính xác khi nào hai giá trị này bằng nhau.

## Bốn điểm theo thứ tự

Ta nói rằng bốn điểm khác nhau $A$, $B$, $C$, $D$ của một đường tròn nằm theo thứ tự vòng quanh $A, B, C, D$ khi ta có thể viết chúng dưới dạng $O + R\,\mathbf{e}(\theta)$, với $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)$ như trong @sec:lgt-isogonal, và $\theta_A < \theta_B < \theta_C < \theta_D < \theta_A + 360^\circ$. Ta nói rằng $A$ và $C$ *tách* $B$ và $D$ khi bốn điểm nằm trên đường tròn theo thứ tự $A, B, C, D$ hoặc theo thứ tự $A, D, C, B$. Khi đó $B$ và $D$ cũng tách $A$ và $C$. Với bốn điểm khác nhau của một đường thẳng, ta cũng nói như vậy khi đúng một trong hai điểm $B$ và $D$ nằm giữa $A$ và $C$.

Với các điểm của một đường tròn, ta có thể kiểm tra điều này bằng *tiêu chuẩn khác phía* sau đây. Quay các trục sao cho $\theta_A = -\varphi$ và $\theta_C = \varphi$ với $0^\circ < \varphi < 180^\circ$. Khi đó trong hệ tọa độ gốc $O$, đường thẳng $AC$ có phương trình $x = R \cos \varphi$. Một điểm có $-180^\circ < \theta \le 180^\circ$ thỏa mãn $x > R \cos\varphi$ khi và chỉ khi $\lvert \theta \rvert < \varphi$. Vậy $A$ và $C$ tách $B$ và $D$ khi và chỉ khi $B$ và $D$ nằm khác phía đối với đường thẳng $AC$.

## Định lý

::: theorem thm:lgt-ptolemy (Định lý Ptolemy) {lean="none: G24 không viết Lean; chứng minh dùng tam giác thùy túc và một đẳng thức giữa các sin"}
Với bốn điểm khác nhau $A$, $B$, $C$, $D$ của mặt phẳng, ta có
$$ \lvert AB \rvert \cdot \lvert CD \rvert + \lvert BC \rvert \cdot \lvert DA \rvert \ge \lvert AC \rvert \cdot \lvert BD \rvert . $$ {#eq:lgt-ptolemy}
Dấu bằng xảy ra khi và chỉ khi bốn điểm cùng nằm trên một đường tròn hoặc cùng nằm trên một đường thẳng, đồng thời $A$ và $C$ tách $B$ và $D$.
:::

Đẳng thức cho một tứ giác nội tiếp là **định lý Ptolemy**, còn @eq:lgt-ptolemy là bất đẳng thức Ptolemy. Mệnh đề không thay đổi khi ta đổi chỗ $B$ và $D$. @fig:lgt-ptolemy cho thấy một tứ giác nội tiếp và tam giác thùy túc được dùng để chứng minh bất đẳng thức.

::: figure fig:lgt-ptolemy {fig=g24-lgt-ptolemy width=1.0}
(a) Bốn điểm của một đường tròn theo thứ tự $A, B, C, D$, cùng hai đường chéo. (b) Một điểm $D$ không nằm trên đường tròn ngoại tiếp của $ABC$, và các chân $D_a$, $D_b$, $D_c$ của các đường vuông góc kẻ từ $D$ đến các đường thẳng chứa cạnh. Ba cạnh của tam giác thùy túc này có độ dài bằng ba tích trong @eq:lgt-ptolemy chia cho $2R$.
:::

::: proof
*Bất đẳng thức.* Trước hết giả sử $A$, $B$, $C$ không thẳng hàng, và gọi $D_a$, $D_b$, $D_c$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến $BC$, $CA$, $AB$. Theo @prop:tcc-pedal-sides, $\lvert D_c D_a \rvert = b \lvert DB \rvert / (2R)$, $\lvert D_b D_c \rvert = a \lvert DA \rvert / (2R)$ và $\lvert D_a D_b \rvert = c \lvert DC \rvert / (2R)$. Nhân hai vế của bất đẳng thức tam giác $\lvert D_c D_a \rvert \le \lvert D_c D_b \rvert + \lvert D_b D_a \rvert$ với $2R$, ta được @eq:lgt-ptolemy. Dấu bằng chỉ xảy ra khi $D_b$ nằm trên đoạn thẳng $D_c D_a$. Khi đó ba chân thẳng hàng, và $D$ nằm trên đường tròn ngoại tiếp của $ABC$ (@thm:tcc-simson). Nếu $A$, $B$, $C$ thẳng hàng nhưng bốn điểm không cùng nằm trên một đường thẳng thì $A$, $D$, $C$ không thẳng hàng, và ta đổi chỗ $B$ và $D$.

*Bốn điểm của một đường thẳng.* Gọi $a$, $b$, $c$, $d$ là tọa độ của chúng trên đường thẳng. Khi đó ta có
$$ (a - c)(b - d) = (a - b)(c - d) + (a - d)(b - c) . $$
Vậy @eq:lgt-ptolemy đúng, và dấu bằng xảy ra khi và chỉ khi hai tích ở vế phải cùng dấu. Tích của hai tích này là $\bigl((a - b)(b - c)\bigr) \cdot \bigl((a - d)(c - d)\bigr)$. Thừa số thứ nhất dương khi và chỉ khi $b$ nằm giữa $a$ và $c$, còn thừa số thứ hai dương khi và chỉ khi $d$ không nằm giữa $a$ và $c$. Vậy hai tích cùng dấu khi và chỉ khi đúng một trong hai số $b$ và $d$ nằm giữa $a$ và $c$.

*Bốn điểm của một đường tròn theo thứ tự.* Giả sử thứ tự là $A, B, C, D$, và đặt $2u = \theta_B - \theta_A$, $2v = \theta_C - \theta_B$, $2w = \theta_D - \theta_C$. Khi đó $u$, $v$, $w$ dương và $u + v + w < 180^\circ$. Theo @thm:afm-addition và @thm:dha-double, hai điểm của đường tròn ứng với các góc $x$ và $y$ cách nhau một khoảng $2R \lvert \sin \tfrac12(x - y) \rvert$, vì
$$ \lvert R\,\mathbf{e}(x) - R\,\mathbf{e}(y) \rvert^2 = 2R^2 - 2R^2 \cos(x - y) = 4R^2 \sin^2 \tfrac12 (x - y) . $$
Vậy sáu khoảng cách bằng $2R$ nhân với $\sin u$, $\sin v$, $\sin w$, $\sin(u + v + w)$ cho các cạnh, và nhân với $\sin(u + v)$, $\sin(v + w)$ cho các đường chéo. Theo @eq:lgt-product, ta có
$$ \begin{aligned} &2\sin u \sin w + 2\sin v \sin(u + v + w) \\ &\qquad = \cos(u - w) - \cos(u + w) + \cos(u + w) - \cos(u + 2v + w) \\ &\qquad = 2 \sin(u + v) \sin(v + w) . \end{aligned} $$
Đây chính là trường hợp dấu bằng trong @eq:lgt-ptolemy.

*Trường hợp dấu bằng.* Nếu bốn điểm nằm trên một đường thẳng thì bước thứ hai đã trả lời câu hỏi. Nếu không, theo bước thứ nhất, dấu bằng buộc bốn điểm cùng nằm trên một đường tròn. Viết chúng theo thứ tự các góc của chúng, bắt đầu từ $A$. Nếu $C$ không phải là điểm thứ ba thì thứ tự là $A, C, B, D$ hoặc $A, C, D, B$, hoặc một trong hai thứ tự này đọc ngược lại. Áp dụng bước thứ ba cho thứ tự đó, ta được một đẳng thức thứ hai. Ta cộng đẳng thức này với đẳng thức trong @eq:lgt-ptolemy. Với thứ tự $A, C, B, D$, ta được $2 \lvert BC \rvert \lvert DA \rvert = 0$, và với thứ tự $A, C, D, B$, ta được $2 \lvert AB \rvert \lvert CD \rvert = 0$. Cả hai điều đều sai, nên $C$ là điểm thứ ba, và do đó $A$ và $C$ tách $B$ và $D$. Ngược lại, bước thứ ba cho dấu bằng trên một đường tròn, và bước thứ hai cho dấu bằng trên một đường thẳng.
:::

## Một điểm và một tam giác đều

::: corollary cor:lgt-equilateral (Tam giác đều) {lean="none: G24 không viết Lean; hệ quả là định lý Ptolemy cho một tứ giác"}
Cho $ABC$ là một tam giác đều có đường tròn ngoại tiếp $\Gamma$. Với mọi điểm $P$, $\lvert PA \rvert \le \lvert PB \rvert + \lvert PC \rvert$. Dấu bằng xảy ra khi và chỉ khi $P$ nằm trên cung $BC$ của $\Gamma$ không chứa $A$. Điều này có nghĩa là $P = B$, hoặc $P = C$, hoặc $P$ nằm trên $\Gamma$ và khác phía với $A$ đối với $BC$.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:lgt-equilateral, điểm $P$, đỉnh $A$ và đoạn thẳng $BC$ tạo thành một tứ giác $PBAC$ có hai đường chéo $PA$ và $BC$. Các cạnh của nó là $PB$, $PC$ và hai cạnh của tam giác.

::: figure fig:lgt-equilateral {fig=g24-lgt-equilateral width=0.55}
Tam giác đều $ABC$ và một điểm $P$ trên cung $BC$ không chứa $A$. Ở đây $\lvert PA \rvert = \lvert PB \rvert + \lvert PC \rvert$.
:::

::: proof
Với $P = B$ và $P = C$, cả hai vế đều bằng $a$. Với $P = A$, vế trái là $0 < 2a$. Trong các trường hợp còn lại, bốn điểm $P$, $B$, $A$, $C$ khác nhau, và @thm:lgt-ptolemy cho
$$ \lvert PB \rvert \cdot \lvert AC \rvert + \lvert BA \rvert \cdot \lvert CP \rvert \ge \lvert PA \rvert \cdot \lvert BC \rvert . $$
Chia hai vế cho $a$. Dấu bằng xảy ra khi và chỉ khi $P$, $B$, $A$, $C$ cùng nằm trên một đường tròn hoặc một đường thẳng, đồng thời $P$ và $A$ tách $B$ và $C$. Khi đó $B$ và $C$ cũng tách $P$ và $A$. Bốn điểm không nằm trên một đường thẳng, nên đường tròn đó là $\Gamma$, và theo tiêu chuẩn khác phía ở trên, $P$ và $A$ nằm khác phía đối với $BC$.
:::

::: check chk:lgt-ptolemy
1. Cho một hình chữ nhật có các cạnh $p$ và $q$. Định lý Ptolemy nói gì về bốn đỉnh của nó?
2. Cho $A$, $B$, $C$, $D$ là bốn điểm của một đường thẳng có tọa độ $0$, $1$, $3$, $4$. Tính cả hai vế của @eq:lgt-ptolemy, rồi làm lại với thứ tự $0$, $3$, $1$, $4$.
3. Cho $A$, $B$, $C$ nằm trên một đường thẳng, còn $D$ không nằm trên đường thẳng đó. Dấu bằng trong @eq:lgt-ptolemy có thể xảy ra không?
:::
