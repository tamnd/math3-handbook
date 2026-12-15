---
title: Hai tam giác bằng nhau là một phép tương ứng
source: content/S16-euclidean-geometry/02-congruent-triangles/01-cgr-matching.md
source_hash: "c228bc70"
translator: agent
reviewed_by: ""
---

Trong S12, hai hình bằng nhau khi một phép dời hình của mặt phẳng, một phép tịnh tiến, một phép lật hay một phép quay, đưa hình này trùng với hình kia. Các tiên đề của chúng ta không nói gì về phép dời hình. Chúng chỉ nói về điểm, đường thẳng, độ dài và góc. Vì vậy ta cần một định nghĩa hai tam giác bằng nhau chỉ dùng độ dài và góc.

Khi một phép dời hình đưa tam giác $ABC$ trùng với tam giác $DEF$, nó đưa mỗi đỉnh tới một đỉnh. Nếu nó đưa $A$ tới $D$, $B$ tới $E$ và $C$ tới $F$ thì nó đưa cạnh $AB$ trùng với cạnh $DE$, và góc tại $A$ trùng với góc tại $D$. Như vậy phép dời hình cho tương ứng sáu yếu tố của tam giác này với sáu yếu tố của tam giác kia, và mỗi yếu tố có cùng độ lớn với yếu tố tương ứng của nó. Ta lấy điều này làm định nghĩa.

Trong chương này, $AB = DE$ nghĩa là hai đoạn thẳng $AB$ và $DE$ có cùng độ dài, và $\angle ABC = \angle DEF$ nghĩa là hai góc có cùng số đo. Khi không có góc nào khác cùng đỉnh, ta viết $\angle A$ cho góc của tam giác tại $A$.

::: definition def:cgr-congruent (Hai tam giác bằng nhau)
Cho $ABC$ và $DEF$ là hai tam giác. Ta viết $\triangle ABC \cong \triangle DEF$ khi phép tương ứng $A \to D$, $B \to E$, $C \to F$ làm cho cả sáu cặp yếu tố tương ứng bằng nhau:
$$ AB = DE, \quad BC = EF, \quad CA = FD, \qquad \angle A = \angle D, \quad \angle B = \angle E, \quad \angle C = \angle F. $$
Khi đó hai tam giác bằng nhau, và hai yếu tố tương ứng với nhau được gọi là các yếu tố tương ứng.
:::

Ký hiệu $\cong$ được đọc là “bằng”. Mệnh đề $\triangle ABC \cong \triangle DEF$ nói nhiều hơn “hai tam giác bằng nhau”. Thứ tự của các chữ cái cho phép tương ứng: chữ cái thứ nhất ứng với chữ cái thứ nhất, chữ cái thứ hai với chữ cái thứ hai, và chữ cái thứ ba với chữ cái thứ ba.

::: example ex:cgr-read-parts
Giả sử $\triangle PQR \cong \triangle KLM$. Phép tương ứng là $P \to K$, $Q \to L$, $R \to M$. Đọc các cạnh từ các cặp chữ cái ở cùng vị trí: $PQ = KL$, $QR = LM$ và $PR = KM$. Đọc các góc từ từng chữ cái: $\angle P = \angle K$, $\angle Q = \angle L$ và $\angle R = \angle M$. Bạn không cần hình vẽ cho việc này. Các tên gọi đã chứa đủ sáu sự kiện.
:::

Trên hình vẽ, các cạnh bằng nhau có cùng số vạch nhỏ, và các góc bằng nhau có cùng số cung. @fig:cgr-matching cho thấy hai tam giác được đánh dấu theo cách này. Tam giác thứ hai bị lật lại, nên phép tương ứng không dễ thấy.

::: figure fig:cgr-matching {fig=s16-cgr-matching width=0.83}
Hai tam giác bằng nhau. Các cạnh có cùng số vạch thì bằng nhau, và các góc có cùng số cung thì bằng nhau. Các góc tại $C$ và $P$ không có dấu; chúng cũng bằng nhau.
:::

::: example ex:cgr-find-order
Tìm phép tương ứng trong @fig:cgr-matching. Góc tại $A$ có một cung, góc tại $Q$ cũng vậy, nên $A \to Q$. Góc tại $B$ có hai cung, giống góc tại $R$, nên $B \to R$. Các đỉnh còn lại tương ứng với nhau: $C \to P$. Vậy ta viết $\triangle ABC \cong \triangle QRP$. Kiểm tra một cạnh: $AB$ có một vạch, và $QR$ có một vạch. Mệnh đề $\triangle ABC \cong \triangle PQR$ sẽ khẳng định $AB = PQ$, và điều đó sai trong hình.
:::

::: pitfall pit:cgr-letter-order (Viết sai thứ tự các chữ cái)
Hai mệnh đề $\triangle ABC \cong \triangle QRP$ và $\triangle ABC \cong \triangle PQR$ nói hai điều khác nhau. Chỉ một trong hai đúng với @fig:cgr-matching. Một mệnh đề hai tam giác bằng nhau viết sai thứ tự các chữ cái sẽ cho các cặp yếu tố bằng nhau sai ở mọi bước sau. Hãy tìm phép tương ứng trước, từ các dấu hoặc từ các lý do, rồi viết các chữ cái theo đúng thứ tự đó.
:::

Bạn có thể liệt kê các đỉnh của cả hai tam giác theo một thứ tự khác, miễn là giữ các cặp đi cùng nhau. Phép tương ứng $A \to Q$, $B \to R$, $C \to P$ cũng có thể viết là $\triangle BCA \cong \triangle RPQ$ hoặc $\triangle QRP \cong \triangle ABC$. Nhận xét sau tập hợp các sự kiện này.

::: remark rem:cgr-rules
Ba quy tắc suy ra từ định nghĩa, vì các số bằng nhau tuân theo chúng.

1. Mọi tam giác đều bằng chính nó: $\triangle ABC \cong \triangle ABC$.
2. Nếu $\triangle ABC \cong \triangle DEF$ thì $\triangle DEF \cong \triangle ABC$.
3. Nếu $\triangle ABC \cong \triangle DEF$ và $\triangle DEF \cong \triangle GHI$ thì $\triangle ABC \cong \triangle GHI$.

Với quy tắc 3, $AB = DE$ và $DE = GH$ cho $AB = GH$, và tương tự với năm yếu tố còn lại.
:::

Để chứng tỏ hai tam giác bằng nhau từ định nghĩa, ta phải kiểm tra sáu đẳng thức. Như thế là nhiều việc. Phần còn lại của chương chỉ ra rằng ba đẳng thức là đủ, nếu đó là ba đẳng thức đúng. Đó là các trường hợp c.g.c, g.c.g và c.c.c.

::: check chk:cgr-matching
1. Giả sử $\triangle XYZ \cong \triangle UVW$. Cạnh nào bằng $YZ$? Góc nào bằng $\angle W$?
2. $\triangle ABC \cong \triangle QRP$ có nói cùng một điều với $\triangle BAC \cong \triangle RQP$ không?
3. $\triangle ABC \cong \triangle QRP$ có nói cùng một điều với $\triangle CAB \cong \triangle QRP$ không?
:::
