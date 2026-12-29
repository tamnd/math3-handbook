---
title: "Phép nghịch đảo có tâm tại một đỉnh"
source: content/G24-olympiad-geometry/10-circle-inversion/05-ivc-vertex.md
source_hash: "f66cddad"
translator: agent
reviewed_by: ""
---

Thực hiện phép nghịch đảo có tâm tại một đỉnh $A$ với bán kính thích hợp, rồi một phép đối xứng trục, ta được một phép biến hình đổi chỗ $B$ và $C$. Nó cũng đổi chỗ đường thẳng $BC$ và đường tròn ngoại tiếp. Vậy một câu hỏi về một đường tròn tiếp xúc với đường tròn ngoại tiếp trở thành một câu hỏi về một đường tròn tiếp xúc với một đường thẳng.

Trong mục này, $ABC$ là một tam giác có các cạnh $a$, $b$, $c$ và nửa chu vi $s$. Đường tròn ngoại tiếp $\Gamma$ của nó có tâm $O$ và bán kính $R$, còn $I$ và $I_a$ là tâm đường tròn nội tiếp và tâm đường tròn bàng tiếp góc $A$.

::: proposition prop:ivc-root-bc (Phép nghịch đảo với k bình phương bằng bc) {lean="none: G24 không viết Lean; phép biến hình này là một phép nghịch đảo rồi một phép đối xứng trục"}
Gọi $\Phi$ là phép biến hình có được khi thực hiện phép nghịch đảo có tâm $A$ và $k^2 = bc$, rồi phép đối xứng $\sigma$ qua đường phân giác của góc $A$.

(a) $\Phi(B) = C$ và $\Phi(C) = B$, và $\Phi(\Phi(X)) = X$ với mọi điểm $X \ne A$.

(b) $\Phi$ biến tia $AB$ bỏ đi điểm $A$ thành tia $AC$ bỏ đi điểm $A$, và ngược lại. Nó biến đường thẳng $BC$ thành $\Gamma$ bỏ đi điểm $A$, và biến $\Gamma$ bỏ đi điểm $A$ thành đường thẳng $BC$.

(c) $\Phi$ biến mỗi đường tròn không đi qua $A$ thành một đường tròn không đi qua $A$. Nó bảo toàn sự tiếp xúc tại các điểm khác $A$, và bảo toàn góc giữa hai đường cong.
:::

::: proof
Phép đối xứng $\sigma$ giữ nguyên điểm $A$, bảo toàn khoảng cách và biến mỗi tia gốc $A$ thành một tia gốc $A$. Vậy $\sigma(X)' = \sigma(X')$ với mọi $X \ne A$.

(a) Phép nghịch đảo biến $B$ thành điểm của tia $AB$ cách $A$ một khoảng $bc/c = b$. Phép đối xứng $\sigma$ biến tia $AB$ thành tia $AC$, nên $\Phi(B)$ là điểm của tia $AC$ cách $A$ một khoảng $b$, tức là $C$. Tương tự, $\Phi(C) = B$. Ta có thể đổi thứ tự của $\sigma$ và phép nghịch đảo mà kết quả không đổi, và mỗi phép này thực hiện hai lần thì mọi điểm trở về chỗ cũ, nên $\Phi(\Phi(X)) = X$.

(b) Phép nghịch đảo biến mỗi tia gốc $A$ thành chính nó, và $\sigma$ đổi chỗ hai tia $AB$ và $AC$. Đường thẳng $BC$ không đi qua $A$. Theo @thm:ivc-line-circle (b), ảnh của nó qua phép nghịch đảo là một đường tròn đi qua $A$, bỏ đi điểm $A$, và sau khi thực hiện $\sigma$ thì điều này vẫn đúng. Đường tròn cuối cùng đi qua $\Phi(B) = C$ và $\Phi(C) = B$, nên nó là $\Gamma$. Câu thứ hai suy ra từ (a).

(c) Điều này suy ra từ @thm:ivc-line-circle (d), @prop:ivc-tangent (a) và @prop:ivc-angle, vì $\sigma$ bảo toàn khoảng cách.
:::

Khi $b = c$, đường phân giác là đường trung trực của $BC$, và mọi điều trên vẫn đúng. Ta nói rằng một đường tròn *tiếp xúc với tia* $AB$ khi nó tiếp xúc với đường thẳng $AB$ tại một điểm của tia này khác $A$.

::: theorem thm:ivc-mixtilinear (Các đường tròn tiếp xúc với hai cạnh và với đường tròn ngoại tiếp) {lean="none: G24 không viết Lean; chứng minh biến đổi các đường tròn bằng phép biến hình của prop:ivc-root-bc"}
(a) Có đúng hai đường tròn tiếp xúc với hai tia $AB$ và $AC$ và tiếp xúc với $\Gamma$. Các tiếp điểm trên hai tia cách $A$ một khoảng $t$, với $t = bc/s$ hoặc $t = bc/(s - a)$.

(b) Đường tròn ứng với $t = bc/s$ tiếp xúc với hai cạnh $AB$ và $AC$ tại các điểm $K$ và $L$ nằm bên trong hai cạnh này, và tiếp xúc trong với $\Gamma$. $\Phi$ biến nó thành đường tròn bàng tiếp góc $A$, và $I$ là trung điểm của $KL$.

(c) Đường tròn ứng với $t = bc/(s - a)$ tiếp xúc với hai tia tại điểm $K^*$ nằm trên phần kéo dài của cạnh $AB$ về phía $B$ và điểm $L^*$ nằm trên phần kéo dài của cạnh $AC$ về phía $C$, và tiếp xúc ngoài với $\Gamma$. $\Phi$ biến nó thành đường tròn nội tiếp, và $I_a$ là trung điểm của $K^* L^*$.
:::

::: proof
*Hai độ dài trên đường phân giác.* Theo @thm:law-cosines và @thm:dha-double,
$$ 2 \cos^2 \tfrac{A}{2} = 1 + \cos A = \frac{(b + c)^2 - a^2}{2bc} = \frac{2s(s - a)}{bc} . $$
Từ các tam giác vuông $AFI$ và $AF_aI_a$ trong chứng minh của @prop:tcc-exradius, ta có $\lvert AI \rvert = (s - a)/\cos\frac{A}{2}$ và $\lvert AI_a \rvert = s/\cos\frac{A}{2}$. Vậy $\lvert AI \rvert = bc \cos\frac{A}{2} / s$, $\lvert AI_a \rvert = bc \cos\frac{A}{2} / (s - a)$, và $\lvert AI \rvert \lvert AI_a \rvert = bc$. Cả hai điểm nằm trên tia phân giác, và $\sigma$ giữ nguyên mọi điểm của tia này, nên $\Phi(I) = I_a$.

*Từ $\Gamma$ đến đường thẳng $BC$.* Cho đường tròn $\omega$ tiếp xúc với hai tia $AB$ và $AC$ tại $K$ và $L$. Theo @thm:cir-equal-tangents, $\lvert AK \rvert = \lvert AL \rvert = t$. Áp dụng @prop:iso-apex-line cho tam giác $AKL$, ta thấy trung điểm của $KL$ nằm trên tia phân giác và cách $A$ một khoảng $t \cos\frac{A}{2}$. Điểm $A$ không nằm trên $\omega$. Theo @prop:ivc-root-bc, $\Phi(\omega)$ là một đường tròn tiếp xúc với hai tia $AB$ và $AC$ tại các điểm cách $A$ một khoảng $x = bc/t$. Tiếp điểm của $\omega$ và $\Gamma$ không phải là $A$, nên theo các phần từ (a) đến (c) của mệnh đề đó, $\omega$ tiếp xúc với $\Gamma$ khi và chỉ khi $\Phi(\omega)$ tiếp xúc với đường thẳng $BC$.

*Các đường tròn tiếp xúc với ba đường thẳng.* Cho một đường tròn tiếp xúc với hai tia $AB$ và $AC$ tại $Y$ và $Z$, với $\lvert AY \rvert = \lvert AZ \rvert = x$, và tiếp xúc với đường thẳng $BC$ tại $X$. Vì các đoạn tiếp tuyến kẻ từ $B$ bằng nhau nên $\lvert BX \rvert = \lvert BY \rvert = \lvert x - c \rvert$, và điều này cũng đúng khi $B = Y$. Tương tự, $\lvert CX \rvert = \lvert x - b \rvert$. Nếu $X$ không nằm trên cạnh $BC$ thì $a = \bigl\lvert \lvert x - c \rvert - \lvert x - b \rvert \bigr\rvert \le \lvert b - c \rvert$. Nếu $X$ nằm trên cạnh này và $x$ nằm giữa $b$ và $c$ thì $a = \lvert b - c \rvert$. Cả hai điều này đều sai theo bất đẳng thức tam giác. Vậy hoặc $x \ge b, c$ và $2x - b - c = a$, hoặc $x \le b, c$ và $b + c - 2x = a$.

Do đó $x = s$ hoặc $x = s - a$. Theo @prop:rax-tangent-converse (b) và @prop:tcc-tangent-lengths, đường tròn này là đường tròn bàng tiếp góc $A$ hoặc đường tròn nội tiếp. Ngược lại, cả hai đường tròn ấy tiếp xúc với ba đường thẳng. Vì $t = bc/x$ nên (a) được chứng minh, và $\Phi$ biến hai đường tròn trong (a) thành đường tròn bàng tiếp và đường tròn nội tiếp.

*Kiểu tiếp xúc.* Gọi $W$ và $\rho$ là tâm và bán kính của $\omega$. Theo @prop:hmt-tangent-circles, $\lvert OW \rvert$ bằng $R + \rho$, $R - \rho$ hoặc $\rho - R$. Nếu $\lvert OW \rvert = R + \rho$ hoặc $\lvert OW \rvert = \rho - R$ thì theo bất đẳng thức tam giác, mỗi điểm $X$ của $\omega$ thỏa mãn $\lvert OX \rvert \ge R$. Nếu $\lvert OW \rvert = R - \rho$ thì mỗi điểm $X$ thỏa mãn $\lvert OX \rvert \le R$.

Với $t = bc/s$, ta có $t < c$ và $t < b$, vì $s > b$ và $s > c$. Vậy $K$ và $L$ nằm bên trong hai cạnh, và $K$ nằm bên trong $\Gamma$ theo @lem:cir-inside. Do đó $\lvert OW \rvert = R - \rho$, và $\omega$ tiếp xúc trong với $\Gamma$. Trung điểm của $KL$ cách $A$ một khoảng $bc \cos\frac{A}{2}/s = \lvert AI \rvert$, nên nó là $I$. Vậy (b) được chứng minh.

Với $t = bc/(s - a)$, ta có $t > c$ và $t > b$, vì $s - a < b$ và $s - a < c$. Vậy $K^*$ và $L^*$ nằm trên phần kéo dài của hai cạnh về phía $B$ và về phía $C$, và $K^*$ nằm bên ngoài $\Gamma$ theo @lem:cir-inside. Điều này loại trừ $\lvert OW \rvert = R - \rho$. Nếu $\lvert OW \rvert = \rho - R$ thì $\lvert AW \rvert \le \lvert AO \rvert + \lvert OW \rvert = \rho$. Nhưng trong tam giác vuông $AK^*W$, ta có $\lvert AW \rvert^2 = \rho^2 + t^2$, mâu thuẫn. Vậy $\lvert OW \rvert = R + \rho$, và $\omega$ tiếp xúc ngoài với $\Gamma$. Trung điểm của $K^* L^*$ cách $A$ một khoảng $bc\cos\frac{A}{2}/(s - a) = \lvert AI_a \rvert$, nên nó là $I_a$. Vậy (c) được chứng minh.
:::

Xét đường tròn $\omega$ trong (b). Tiếp điểm $T$ của $\omega$ và $\Gamma$ nằm trên cả $\Gamma$ và $\omega$. Vậy $\Phi(T)$ nằm trên cả đường thẳng $BC$ và đường tròn bàng tiếp, nên nó là tiếp điểm $D_a$ của đường tròn bàng tiếp góc $A$ với đường thẳng $BC$. Do đó hai đường thẳng $AT$ và $AD_a$ đối xứng với nhau qua đường phân giác của góc $A$, như trong @fig:ivc-vertex.

::: figure fig:ivc-vertex {fig=g24-ivc-vertex width=0.42}
Tam giác có $a = 4$, $b = 6$, $c = 5$, nên $bc/s = 4$. Đường tròn $\omega$ tiếp xúc với $AB$ tại $K$, với $AC$ tại $L$ và với $\Gamma$ tại $T$, và $I$ là trung điểm của $KL$. Phép biến hình $\Phi$ biến $\omega$ thành đường tròn bàng tiếp và biến $T$ thành $D_a$.
:::

::: check chk:ivc-vertex
1. Với $a = 4$, $b = 6$, $c = 5$, tìm $\lvert AK \rvert$ và $\lvert AK^* \rvert$.
2. Đường phân giác của góc $A$ cắt $BC$ tại $D$ và cắt lại $\Gamma$ tại $N$. Tìm $\Phi(N)$. Từ đó suy ra điều gì về $\lvert AD \rvert \lvert AN \rvert$?
3. Vì sao phép nghịch đảo với $k^2 = bc$, khi không có phép đối xứng, không biến $B$ thành $C$?
4. Trong chứng minh của @thm:ivc-mixtilinear, vì sao đường tròn ảnh không thể là đường tròn bàng tiếp góc $B$?
:::
