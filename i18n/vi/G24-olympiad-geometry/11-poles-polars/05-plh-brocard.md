---
title: "Định lý Brocard"
source: content/G24-olympiad-geometry/11-poles-polars/05-plh-brocard.md
source_hash: "0ceda6f4"
translator: agent
reviewed_by: ""
---

Bốn điểm của một đường tròn cho sáu đường thẳng, chia thành ba cặp đường thẳng đối diện. Mỗi cặp có một giao điểm, và @lem:plh-diagonal-polar nói rằng đường thẳng đi qua hai trong ba giao điểm là đường đối cực của điểm còn lại. Vậy ba giao điểm này và tâm tạo thành một hình có ba góc vuông.

::: theorem thm:plh-brocard (Định lý Brocard) {lean="none: G24 không viết Lean; chứng minh áp dụng ba lần bổ đề về các điểm chéo"}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của một đường tròn $\omega$ có tâm $O$. Giả sử hai đường thẳng $AB$ và $CD$ cắt nhau tại $P$, hai đường thẳng $AD$ và $BC$ cắt nhau tại $Q$, và hai đường thẳng $AC$ và $BD$ cắt nhau tại $R$.

(a) Đường đối cực của $P$, $Q$, $R$ lần lượt là các đường thẳng $QR$, $RP$, $PQ$.

(b) Ba điểm $P$, $Q$, $R$ tạo thành một tam giác, và $O$ là trực tâm của tam giác này.
:::

Nếu một cặp đường thẳng đối diện song song với nhau thì cặp đó không có giao điểm, và định lý không áp dụng được. Giả sử $AB \parallel CD$, và hai cặp còn lại cắt nhau. Khi đó @exr:plh-brocard-parallel chỉ ra rằng $Q$ và $R$ nằm trên đường thẳng đi qua $O$ và vuông góc với $AB$, và $R$ nằm trên đường đối cực của $Q$. @fig:plh-brocard minh họa định lý.

::: figure fig:plh-brocard {fig=g24-plh-brocard width=0.75}
Các đường thẳng nối bốn điểm của một đường tròn cắt nhau tại $P$, $Q$, $R$. Mỗi cạnh của tam giác $PQR$ nằm trên đường đối cực của đỉnh đối diện, và tâm $O$ là trực tâm (các đường cao màu xám).
:::

::: proof
(a) Theo @lem:plh-diagonal-polar, $P \ne O$ và đường đối cực của $P$ là $QR$. Áp dụng bổ đề cho các điểm $A$, $D$, $B$, $C$ theo thứ tự này. Khi đó hai đường thẳng $AD$ và $BC$ cắt nhau tại $Q$, hai đường thẳng $AC$ và $DB$ cắt nhau tại $R$, và hai đường thẳng $AB$ và $DC$ cắt nhau tại $P$. Vậy $Q \ne O$, và đường đối cực của $Q$ là $RP$. Tương tự, các điểm $A$, $C$, $B$, $D$ cho $R \ne O$ và đường đối cực của $R$ là $QP$.

(b) Hai điểm $Q$ và $R$ khác nhau. Thật vậy, giả sử $Q = R$. Khi đó hai đường thẳng $AD$ và $AC$ cắt nhau tại điểm này, nên $Q = A$, và $A$ nằm trên đường thẳng $BC$, mâu thuẫn. Tương tự, $P \ne Q$ và $P \ne R$. Theo định lý La Hire (a), một điểm chỉ nằm trên đường đối cực của chính nó nếu điểm đó nằm trên $\omega$, mà $P$ không nằm trên $\omega$ (@lem:plh-diagonal-polar). Vậy $P$ không nằm trên đường thẳng $QR$, và $PQR$ là một tam giác.

Đường đối cực $QR$ của $P$ vuông góc với $OP$, nên đường thẳng $OP$ là đường cao kẻ từ $P$. Tương tự, $OQ$ là đường cao kẻ từ $Q$. Vậy $O$ nằm trên hai đường cao, và $O$ là trực tâm.
:::

Một tam giác mà mỗi đường thẳng chứa cạnh là đường đối cực của đỉnh đối diện được gọi là *tam giác tự đối cực*. Vậy $PQR$ là tam giác tự đối cực.

::: example ex:plh-brocard-orthogonal (Đường tròn có đường kính là một cạnh của tam giác trong định lý Brocard)
Với các điểm trong @thm:plh-brocard, chứng minh rằng đường tròn đường kính $PQ$ trực giao với $\omega$.
:::

*Từ hình vẽ đến ý tưởng.* Điểm $Q$ nằm trên đường đối cực của $P$. Tiêu chuẩn trực giao của hai đường tròn cần phương tích của $O$, còn định lý La Hire cho tích vô hướng $P \cdot Q$. Khi lấy $O$ làm gốc tọa độ, hai số này bằng nhau.

::: proof
Lấy $O$ làm gốc tọa độ, và gọi $r$ là bán kính của $\omega$. Theo @thm:plh-brocard (a), $Q$ nằm trên đường đối cực của $P$, nên $P \cdot Q = r^2$ theo định lý La Hire (a). Đường tròn $\sigma$ đường kính $PQ$ có tâm $(P + Q)/2$ và bán kính $\lvert P - Q \rvert / 2$. Vậy theo @prop:dot-rules,
$$ \operatorname{pow}(O, \sigma) = \frac{\lvert P + Q \rvert^2 - \lvert P - Q \rvert^2}{4} = P \cdot Q = r^2 . $$
Theo @prop:rax-orthogonal, $\sigma$ và $\omega$ trực giao.
:::

::: check chk:plh-brocard

1. Cho $A$, $B$, $C$, $D$ nằm trên $\omega$ theo thứ tự này. Những điểm nào trong ba điểm $P$, $Q$, $R$ nằm bên trong $\omega$?
2. Vì sao $O$ không bao giờ nằm trên một cạnh của tam giác $PQR$?
3. Các tiếp tuyến kẻ từ $P$ tiếp xúc với $\omega$ tại $U$ và $V$. Hai điểm $U$ và $V$ nằm trên đường thẳng nào?
:::
