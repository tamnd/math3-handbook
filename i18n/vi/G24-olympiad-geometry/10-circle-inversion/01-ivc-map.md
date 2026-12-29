---
title: "Phép biến hình"
source: content/G24-olympiad-geometry/10-circle-inversion/01-ivc-map.md
source_hash: "3041ea05"
translator: agent
reviewed_by: ""
---

Một phép vị tự có tâm $O$ nhân mọi khoảng cách đến $O$ với cùng một số. Phép nghịch đảo thay đổi các khoảng cách này theo cách khác: một điểm gần $O$ đi ra xa, và một điểm ở xa đi về gần $O$. Tích của khoảng cách từ một điểm đến $O$ và khoảng cách từ ảnh của nó đến $O$ không đổi.

## Định nghĩa

::: definition def:ivc-inversion (Phép nghịch đảo) {lean="none: G24 không viết Lean; Mathlib có EuclideanGeometry.inversion trong Mathlib/Geometry/Euclidean/Inversion/Basic.lean, và ở đó tâm nghịch đảo có ảnh là chính nó"}
Cho $O$ là một điểm, cho $k > 0$, và gọi $\Gamma$ là đường tròn có tâm $O$ và bán kính $k$. *Phép nghịch đảo* với tâm nghịch đảo $O$ và bán kính nghịch đảo $k$ biến mỗi điểm $P \ne O$ thành điểm $P'$ của tia $OP$ thỏa mãn
$$ \lvert OP \rvert \cdot \lvert OP' \rvert = k^2 . $$ {#eq:ivc-product}
Điểm $O$ không có ảnh. Ta gọi $\Gamma$ là đường tròn nghịch đảo, và gọi $P$ và $P'$ là hai điểm nghịch đảo của nhau.
:::

Lấy $O$ làm gốc tọa độ và đồng nhất mỗi điểm với vectơ vị trí của nó (@def:coord-position-vector). Khi đó ảnh của $P$ là
$$ P' = \frac{k^2}{\lvert P \rvert^2} \, P . $$
Ảnh $P'$ không bao giờ là $O$, và ảnh của $P'$ lại là $P$, vì $P$ nằm trên tia $OP'$. Vậy khi thực hiện phép nghịch đảo hai lần, mọi điểm trở về chỗ cũ, và phép nghịch đảo là một song ánh của mặt phẳng bỏ đi điểm $O$. Ta nói ngắn gọn: “hai lần như không”.

Các điểm của $\Gamma$ đứng yên, và không có điểm nào khác đứng yên, vì $P' = P$ có nghĩa là $\lvert OP \rvert^2 = k^2$. Một điểm nằm bên trong $\Gamma$ đi ra bên ngoài $\Gamma$, và một điểm nằm bên ngoài đi vào bên trong: $\lvert OP \rvert < k$ khi và chỉ khi $\lvert OP' \rvert > k$.

Chương 11 của G2 thêm vào mặt phẳng một điểm $\infty$ làm ảnh của $O$. Ở đây ta không thêm điểm nào. Khi nói ảnh của một đường thẳng hoặc một đường tròn đi qua $O$, ta hiểu là ảnh của đường đó sau khi bỏ đi điểm $O$.

## Cách dựng

Cho $P \ne O$ là một điểm nằm bên trong $\Gamma$. Đường thẳng đi qua $P$ và vuông góc với $OP$ cắt $\Gamma$ tại một điểm $T$, vì $\lvert OP \rvert < k$. Tiếp tuyến tại $T$ vuông góc với $OT$ (@thm:cir-tangent-radius). Góc $POT$ nhọn, nên tiếp tuyến này cắt tia $OP$ tại một điểm $X$ (@fig:ivc-map (a)).

::: figure fig:ivc-map {fig=g24-ivc-map width=0.95}
(a) Cách dựng điểm nghịch đảo của một điểm $P$ nằm bên trong $\Gamma$: đường vuông góc tại $P$, điểm $T$, và tiếp tuyến tại $T$. (b) Hai tam giác $OAB$ và $OB'A'$ đồng dạng. Các góc bằng nhau được đánh dấu giống nhau.
:::

Hai tam giác $OPT$ và $OTX$ có chung góc tại $O$, và lần lượt có góc vuông tại $P$ và tại $T$. Theo @thm:smr-aa, chúng đồng dạng, nên $\lvert OP \rvert / \lvert OT \rvert = \lvert OT \rvert / \lvert OX \rvert$. Từ đó $\lvert OP \rvert \cdot \lvert OX \rvert = k^2$, nên $X = P'$. Với một điểm $Q$ nằm bên ngoài $\Gamma$, ta làm ngược lại: kẻ một tiếp tuyến $QT$, và chân đường vuông góc kẻ từ $T$ đến $OQ$ là $Q'$.

## Khoảng cách và góc

::: lemma lem:ivc-similar (Tam giác đồng dạng và công thức khoảng cách) {lean="none: G24 không viết Lean; Mathlib có công thức khoảng cách dưới tên EuclideanGeometry.dist_inversion_inversion trong Mathlib/Geometry/Euclidean/Inversion/Basic.lean"}
Gọi $A'$ và $B'$ là ảnh của hai điểm $A \ne O$ và $B \ne O$ qua phép nghịch đảo có tâm $O$ và bán kính $k$.

(a) Với mọi điểm $A$ và $B$ như thế, dù có thẳng hàng với $O$ hay không,
$$ \lvert A'B' \rvert = \frac{k^2 \, \lvert AB \rvert}{\lvert OA \rvert \, \lvert OB \rvert} . $$ {#eq:ivc-distance}

(b) Nếu $O$, $A$, $B$ không thẳng hàng thì hai tam giác $OAB$ và $OB'A'$ đồng dạng, trong đó $A$ ứng với $B'$ và $B$ ứng với $A'$. Vậy $\angle OAB = \angle OB'A'$ và $\angle OBA = \angle OA'B'$. Hai bộ ba $O$, $A$, $B$ và $O$, $B'$, $A'$ chạy ngược chiều nhau, và
$$ \measuredangle OAB \equiv -\measuredangle OB'A' . $$
:::

::: proof
Lấy $O$ làm gốc tọa độ, và đặt $a = \lvert A \rvert$ và $b = \lvert B \rvert$.

(a) Ta có $A' = (k^2/a^2) A$ và $B' = (k^2/b^2) B$. Khai triển bình phương của độ dài bằng tích vô hướng, ta được
$$ \lvert A' - B' \rvert^2 = k^4 \Big( \frac{1}{a^2} - \frac{2\, A \cdot B}{a^2 b^2} + \frac{1}{b^2} \Big) = \frac{k^4 \, \lvert A - B \rvert^2}{a^2 b^2} , $$
vì $\lvert A - B \rvert^2 = b^2 - 2\,A \cdot B + a^2$. Lấy căn bậc hai, ta được công thức cần chứng minh.

(b) Hai góc $AOB$ và $B'OA'$ bằng nhau, vì $A'$ nằm trên tia $OA$ và $B'$ nằm trên tia $OB$. Ngoài ra
$$ \frac{\lvert OB' \rvert}{\lvert OA \rvert} = \frac{k^2}{ab} = \frac{\lvert OA' \rvert}{\lvert OB \rvert} . $$
Theo @thm:smr-sas, tam giác $OB'A'$ đồng dạng với $OAB$, trong đó $O$ ứng với $O$, $B'$ ứng với $A$ và $A'$ ứng với $B$. Từ đó ta có hai cặp góc bằng nhau. Để xét chiều, ta dùng ký hiệu $[U, V] = U_x V_y - U_y V_x$ trong chứng minh của @lem:dan-orientation. Chiều của $O$, $A$, $B$ là dấu của $[A, B]$ (@def:dan-orientation), và
$$ [B', A'] = \frac{k^4}{a^2 b^2} [B, A] = -\frac{k^4}{a^2 b^2} [A, B] , $$
nên hai bộ ba chạy ngược chiều nhau. Theo @prop:dan-signed, $\measuredangle OAB \equiv \pm \angle OAB$ và $\measuredangle OB'A' \equiv \mp \angle OB'A'$, trong đó hai dấu được xác định bởi hai chiều. Hai góc thông thường bằng nhau, nên hai góc định hướng đối nhau.
:::

::: pitfall pit:ivc-centre (Tâm của đường tròn ảnh)
Phép nghịch đảo không phải là phép đồng dạng, và nó làm thay đổi hình dạng của một hình. Trong @lem:ivc-similar (b), độ lớn của góc tại $A$ được giữ nguyên, nhưng góc này chuyển sang đỉnh $B'$ của tam giác kia. Góc $ABC$, với $A$, $B$, $C$ đều khác $O$, nói chung không được giữ nguyên. Đặc biệt, @sec:ivc-circles cho thấy ảnh của một đường tròn thường là một đường tròn, nhưng tâm của đường tròn ảnh không phải là ảnh của tâm đường tròn ban đầu. Đừng bao giờ viết “tâm biến thành tâm”.
:::

::: check chk:ivc-map
1. Cho $k = 6$ và $\lvert OP \rvert = 4$. Tìm $\lvert OP' \rvert$. Điểm $P'$ nằm bên trong hay bên ngoài $\Gamma$?
2. Cho $O$ là gốc tọa độ và $k = 5$. Tìm ảnh của $(3, 4)$ và $(1, 2)$.
3. Cho $\lvert OA \rvert = 2$, $\lvert OB \rvert = 8$, $\angle AOB = 90^\circ$ và $k = 4$. Tính $\lvert A'B' \rvert$ từ vị trí của $A'$ và $B'$, rồi tính lại bằng @eq:ivc-distance.
4. Trong cách dựng ở trên, vì sao tiếp tuyến tại $T$ cắt tia $OP$ mà không cắt tia đối của nó?
:::
