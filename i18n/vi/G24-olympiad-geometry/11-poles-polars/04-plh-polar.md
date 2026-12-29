---
title: "Đường đối cực"
source: content/G24-olympiad-geometry/11-poles-polars/04-plh-polar.md
source_hash: "ea2798f3"
translator: agent
reviewed_by: ""
---

Trong ví dụ mở đầu chương, các tiếp tuyến kẻ từ $P$ tiếp xúc với đường tròn tại $U$ và $V$, và cách dựng tìm ra đường thẳng $UV$. Đường thẳng này được xác định bởi $P$ và đường tròn. Nó vẫn tồn tại khi $P$ nằm bên trong đường tròn, dù khi đó không có tiếp tuyến nào.

Trong mục này, $\omega$ là một đường tròn có tâm $O$ và bán kính $r$. Ta lấy $O$ làm gốc tọa độ và đồng nhất mỗi điểm với vectơ vị trí của nó (@def:coord-position-vector), như trong Chương 10.

::: definition def:plh-polar (Đường đối cực của một điểm) {lean="none: G24 không viết Lean; định nghĩa là một đường thẳng đi qua điểm nghịch đảo"}
Cho $P \ne O$, và gọi $P'$ là điểm nghịch đảo của $P$ đối với $\omega$ (@def:ivc-inversion). *Đường đối cực* của $P$ đối với $\omega$ là đường thẳng đi qua $P'$ và vuông góc với $OP$. Điểm $P$ được gọi là *cực* của đường thẳng này.
:::

Mỗi đường thẳng không đi qua $O$ là đường đối cực của đúng một điểm. Thật vậy, chân $F$ của đường vuông góc hạ từ $O$ xuống đường thẳng đó phải là $P'$, nên $P$ là điểm nghịch đảo của $F$. Đường thẳng đi qua $O$ không có cực, và tâm $O$ không có đường đối cực.

::: proposition prop:plh-la-hire (Định lý La Hire) {lean="none: G24 không viết Lean; chứng minh là một phép tính với tích vô hướng"}
Cho $P$ và $X$ là hai điểm khác $O$.

(a) $X$ nằm trên đường đối cực của $P$ khi và chỉ khi $P \cdot X = r^2$.

(b) $X$ nằm trên đường đối cực của $P$ khi và chỉ khi $P$ nằm trên đường đối cực của $X$.

(c) Nếu $P$ nằm bên ngoài $\omega$ thì đường đối cực của $P$ cắt $\omega$ tại hai điểm $U$ và $V$, và $PU$ và $PV$ là các tiếp tuyến kẻ từ $P$. Nếu $P$ nằm trên $\omega$ thì đường đối cực là tiếp tuyến tại $P$. Nếu $P$ nằm bên trong $\omega$ thì đường đối cực không cắt $\omega$.
:::

@fig:plh-opening (b) cho thấy một cực và đường đối cực của nó, cùng với một cực thứ hai nằm trên đường đối cực này.

::: proof
(a) Theo @def:ivc-inversion, $P' = (r^2 / \lvert P \rvert^2) P$, nên $P \cdot P' = r^2$. Một điểm $X \ne P'$ nằm trên đường đối cực khi và chỉ khi $X - P'$ vuông góc với $P$ (@cor:dot-perpendicular), tức là khi $P \cdot X = P \cdot P' = r^2$ (@prop:dot-rules). Điểm $X = P'$ thỏa mãn cả hai điều kiện.

(b) Điều kiện trong (a) đối xứng theo $P$ và $X$.

(c) Khoảng cách từ $O$ đến đường đối cực là $d = \lvert OP' \rvert = r^2 / \lvert OP \rvert$. Các điểm của đường đối cực là $P' + t \mathbf{u}$, với một vectơ đơn vị $\mathbf{u} \perp P$ và $t$ là số thực, và chúng cách $O$ một khoảng $\sqrt{d^2 + t^2}$. Vậy đường đối cực cắt $\omega$ tại hai điểm nếu $d < r$, tại một điểm nếu $d = r$, và không cắt $\omega$ nếu $d > r$. Ba trường hợp này lần lượt là $\lvert OP \rvert > r$, $\lvert OP \rvert = r$ và $\lvert OP \rvert < r$.

Cho $X$ là một điểm của $\omega$, khi đó $X \cdot X = r^2$. Theo (a), $X$ nằm trên đường đối cực khi và chỉ khi $X \cdot (P - X) = 0$, tức là khi $X = P$ hoặc $XP \perp OX$. Theo @thm:cir-tangent-radius, $XP \perp OX$ có nghĩa là $XP$ là tiếp tuyến tại $X$. Với $P$ nằm trên $\omega$ thì $P' = P$, và đường đối cực là đường thẳng đi qua $P$ và vuông góc với $OP$, tức là tiếp tuyến tại $P$.
:::

Vậy đường đối cực của một điểm nằm bên ngoài $\omega$ là đường thẳng $UV$ đi qua hai tiếp điểm. Định lý La Hire cho phép ta chuyển qua lại giữa một điểm và các đường thẳng đi qua điểm đó. Mọi đường thẳng đi qua $P$ mà không đi qua $O$ đều có cực nằm trên đường đối cực của $P$.

## Đường đối cực và hàng điểm điều hòa

Định lý sau đây cho ta tìm đường đối cực từ các hàng điểm điều hòa mà không dùng đến tâm và điểm nghịch đảo.

::: theorem thm:plh-polar-harmonic (Đường đối cực từ hàng điểm điều hòa) {lean="none: G24 không viết Lean; chứng minh dùng trung điểm của dây cung và tích vô hướng"}
Cho $P \ne O$ là một điểm không nằm trên $\omega$, và cho một đường thẳng $\ell$ đi qua $P$ cắt $\omega$ tại hai điểm $C$ và $D$. Điểm liên hợp điều hòa của $P$ đối với $C$ và $D$ là giao điểm $Q$ của $\ell$ và đường đối cực của $P$. Điểm liên hợp điều hòa này là $\infty$ khi và chỉ khi $\ell$ song song với đường đối cực, và khi đó $P$ là trung điểm của $CD$.
:::

::: proof
Gọi $N$ là trung điểm của $CD$. Tâm $O$ nằm trên đường trung trực của $CD$, nên $N = O$ hoặc $N \perp \ell$. Chọn một chiều trên $\ell$, với vectơ đơn vị $\mathbf{e}$ theo chiều đó. Với một điểm $X$ của $\ell$, $X = N + \overline{NX} \, \mathbf{e}$, và $P$ cũng có công thức tương tự. Vậy theo @prop:dot-rules,
$$ P \cdot X = \lvert ON \rvert^2 + \overline{NP} \cdot \overline{NX} . $$
Theo định lý Pythagoras, $\lvert ON \rvert^2 = r^2 - \lvert NC \rvert^2$, và điều này hiển nhiên đúng khi $N = O$. Kết hợp với định lý La Hire (a), $X$ nằm trên đường đối cực khi và chỉ khi $\overline{NP} \cdot \overline{NX} = \lvert NC \rvert^2$.

Hai điểm $C$ và $D$ không nằm trên đường đối cực. Nếu một trong hai điểm nằm trên đó thì theo định lý La Hire (c), $\ell$ là tiếp tuyến tại điểm này, nhưng $\ell$ cắt $\omega$ tại hai điểm. Bây giờ áp dụng @prop:plh-midpoint cho cặp $C$, $D$ và trung điểm $N$ của nó: $(C, D; P, X) = -1$ khi và chỉ khi $\overline{NP} \cdot \overline{NX} = \lvert NC \rvert^2$. Vậy một điểm $X$ của $\ell$ là điểm liên hợp điều hòa của $P$ khi và chỉ khi $X$ nằm trên đường đối cực.

Đường đối cực vuông góc với $OP$. Vậy $\ell$ song song với đường đối cực khi và chỉ khi $\ell \perp OP$, tức là khi $N = P$. Trong trường hợp này $P$ là trung điểm của $CD$, và $(C, D; P, \infty) = -1$. Trong trường hợp còn lại, $\ell$ cắt đường đối cực tại một điểm $Q$, và $(C, D; P, Q) = -1$.
:::

::: lemma lem:plh-diagonal-polar (Các điểm chéo nằm trên đường đối cực) {lean="none: G24 không viết Lean; bổ đề kết hợp tứ giác toàn phần và đường đối cực"}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của $\omega$. Giả sử hai đường thẳng $AB$ và $CD$ cắt nhau tại $P$, hai đường thẳng $AD$ và $BC$ cắt nhau tại $X$, và hai đường thẳng $AC$ và $BD$ cắt nhau tại $Y$. Khi đó $P \ne O$, và đường đối cực của $P$ là đường thẳng $XY$.
:::

::: proof
Điểm $P$ không nằm trên $\omega$, vì nó nằm trên cả hai đường thẳng $AB$ và $CD$, mà hai đường này không có điểm chung nào trên $\omega$. Nếu $P = O$ thì phép đối xứng qua $O$ đổi chỗ $A$ với $B$ và $C$ với $D$, và nó biến đường thẳng $AD$ thành đường thẳng $BC$. Khi đó $AD \parallel BC$, trái với giả thiết. Vậy $P \ne O$.

Hai đường thẳng bất kỳ trong bốn đường thẳng $AC$, $BD$, $AD$, $BC$ đều cắt nhau. Không có ba đường nào trong số đó cùng đi qua một điểm, vì hai trong ba đường cắt nhau tại một điểm của $\omega$ không nằm trên đường thứ ba. Áp dụng @thm:plh-quadrilateral với các tên $A$, $C$, $B$, $D$, $Y$, $X$ lần lượt thay cho $A$, $B$, $C$, $D$, $E$, $F$. Các đường chéo là $AB$, $CD$ và $XY$. Vậy điểm liên hợp điều hòa của $P$ đối với $A$ và $B$ là giao điểm của $XY$ và $AB$, hoặc là $\infty$ nếu $XY \parallel AB$. Điều tương tự cũng đúng trên $CD$.

Theo @thm:plh-polar-harmonic, đường đối cực của $P$ cắt $AB$ và $CD$ tại cùng những điểm như $XY$, và song song với $AB$ hoặc $CD$ trong cùng những trường hợp như $XY$. Hai đường thẳng $AB$ và $CD$ không song song, nên $XY$ cắt một trong hai đường, chẳng hạn cắt $CD$ tại một điểm $H$, và đường đối cực đi qua $H$. Nếu $XY$ cũng cắt $AB$, tại $G$, thì $G \ne H$, vì $G$ và $H$ không phải là $P$. Khi đó cả hai đường đều là $GH$. Nếu $XY \parallel AB$ thì cả hai đường đều là đường thẳng đi qua $H$ và song song với $AB$.
:::

## Vẽ tiếp tuyến chỉ bằng thước thẳng

Bây giờ ta trả lời được câu hỏi ở đầu chương, kể cả trường hợp có các đường thẳng song song.

::: algorithm alg:plh-ruler-tangent (Vẽ tiếp tuyến kẻ từ một điểm chỉ bằng thước thẳng) {lean="none: G24 không viết Lean; thuật toán là một phép dựng hình bằng thước thẳng"}
Cho trước: một đường tròn $\omega$ và một điểm $P$ nằm bên ngoài $\omega$.

1. Vẽ hai đường thẳng đi qua $P$ và cắt $\omega$, một đường tại $A$, $B$ và một đường tại $C$, $D$.
2. Nếu $AD \parallel BC$ hoặc $AC \parallel BD$, vẽ một đường thẳng thứ ba đi qua $P$ và cắt $\omega$, rồi dùng nó thay cho đường thẳng thứ hai.
3. Gọi $X$ là giao điểm của $AD$ và $BC$, và gọi $Y$ là giao điểm của $AC$ và $BD$.
4. Đường thẳng $XY$ cắt $\omega$ tại $U$ và $V$. Vẽ hai đường thẳng $PU$ và $PV$.
:::

::: proof
Theo @lem:plh-diagonal-polar, $XY$ là đường đối cực của $P$. Theo định lý La Hire (c), đường này cắt $\omega$ tại $U$ và $V$, và $PU$ và $PV$ là các tiếp tuyến.

Còn phải chỉ ra rằng bước 2 chỉ cần thêm một đường thẳng. Giả sử $AD \parallel BC$. Đường trung trực của hai dây cung $AD$ và $BC$ đều đi qua $O$ và có cùng phương, nên chúng là một đường thẳng $s$. Phép đối xứng qua $s$ đổi chỗ $A$ với $D$ và $B$ với $C$. Phép này biến đường thẳng $AB$ thành đường thẳng $DC$, nên nó giữ nguyên giao điểm $P$ của hai đường, và $s$ là đường thẳng $OP$. Vậy đường thẳng thứ hai là ảnh đối xứng của đường thẳng thứ nhất qua $OP$. Trường hợp $AC \parallel BD$ cho cùng kết quả. Chỉ có một đường thẳng là ảnh đối xứng của đường thẳng thứ nhất, nên đường thẳng thứ ba dùng được.
:::

::: check chk:plh-polar

Cho $\omega$ có tâm $(0, 0)$ và bán kính $2$.

1. Tìm đường đối cực của $P = (4, 0)$ và của $X = (1, 1)$.
2. Tìm các tiếp điểm của các tiếp tuyến kẻ từ $(4, 0)$.
3. Trục $x$ cắt $\omega$ tại $C = (2, 0)$ và $D = (-2, 0)$. Tìm điểm $Q$ của trục $x$ nằm trên đường đối cực của $P = (4, 0)$, và tính $(C, D; P, Q)$.
4. Dùng định lý La Hire và câu 1 để xác định xem $X = (1, 1)$ có nằm trên đường đối cực của $P = (4, 0)$ hay không.
:::
