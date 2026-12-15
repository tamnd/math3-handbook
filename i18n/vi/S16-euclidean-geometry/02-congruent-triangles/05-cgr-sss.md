---
title: Trường hợp c.c.c
source: content/S16-euclidean-geometry/02-congruent-triangles/05-cgr-sss.md
source_hash: "8adffde5"
translator: agent
reviewed_by: ""
---

Bây giờ ta trở lại câu hỏi về các thanh gỗ. Ba thanh gỗ cố định ba cạnh của một tam giác. Ba cạnh có cố định luôn các góc không?

::: theorem thm:cgr-sss (c.c.c)
Cho $ABC$ và $DEF$ là hai tam giác có
$$ AB = DE, \qquad BC = EF, \qquad CA = FD. $$
Khi đó $\triangle ABC \cong \triangle DEF$.
:::

Lần này không có góc nào được cho, nên ta không thể dùng ngay c.g.c hay g.c.g. Ý tưởng là dựng một bản sao của $DEF$ trên cạnh $AB$, như trong @fig:cgr-sss, ở phía bên kia của đường thẳng $AB$ so với $C$. Khi đó bản sao và $ABC$ tạo thành hai tam giác cân, và định lý về hai góc ở đáy cho góc mà c.g.c cần.

::: figure fig:cgr-sss {fig=s16-cgr-sss width=1.0}
Chứng minh trường hợp c.c.c. Tam giác $ABG$ là một bản sao của $DEF$ ở phía bên kia của đường thẳng $AB$, nên $AG = AC$ và $BG = BC$. Đoạn thẳng $CG$ cắt đường thẳng $AB$ tại $H$. (a) $H$ nằm giữa $A$ và $B$. (b) $H$ là $A$. (c) $H$ nằm ngoài đoạn $AB$, về phía $A$.
:::

::: proof
**Bước 1: bản sao.** Lấy phía của đường thẳng $AB$ không chứa $C$. Theo tiên đề thước đo góc, @def:prf-axiom-protractor, có một tia gốc $A$ ở phía này tạo với tia $AB$ một góc bằng $\angle EDF$. Theo tiên đề thước thẳng, @def:prf-axiom-ruler, trên tia đó có một điểm $G$ với $AG = DF$. Bây giờ $AB = DE$, $\angle BAG = \angle EDF$ và $AG = DF$, nên c.g.c cho $\triangle ABG \cong \triangle DEF$. Đặc biệt $BG = EF$. Cùng với dữ kiện, ta được
$$ AG = DF = AC \qquad \text{và} \qquad BG = EF = BC. $$

**Bước 2: điểm $H$.** Hai điểm $C$ và $G$ nằm khác phía đối với đường thẳng $AB$, nên theo tiên đề chia mặt phẳng, @def:prf-axiom-plane, đoạn thẳng $CG$ cắt đường thẳng này tại một điểm $H$. Ta chứng minh rằng $\angle ACB = \angle AGB$. Có năm trường hợp: $H$ nằm giữa $A$ và $B$; $H$ là $A$; $H$ nằm ngoài đoạn $AB$, về phía $A$; $H$ là $B$; $H$ nằm ngoài đoạn $AB$, về phía $B$. Hai trường hợp cuối là trường hợp thứ hai và thứ ba khi đổi chỗ hai chữ $A$ và $B$. @fig:cgr-sss cho thấy ba trường hợp đầu.

**Trường hợp (a): $H$ nằm giữa $A$ và $B$.** Tam giác $ACG$ có $AC = AG$, nên hai góc ở đáy của nó bằng nhau: $\angle ACG = \angle AGC$, theo @thm:cgr-base-angles. Tương tự, tam giác $BCG$ cho $\angle BCG = \angle BGC$. Điểm $H$ nằm trong góc $\angle ACB$, và cũng nằm trong $\angle AGB$. Vậy theo phép cộng góc của tiên đề thước đo góc,
$$ \angle ACB = \angle ACG + \angle GCB = \angle AGC + \angle CGB = \angle AGB. $$

**Trường hợp (b): $H$ là $A$.** Khi đó $C$, $A$ và $G$ thẳng hàng, và $A$ nằm trên đoạn thẳng $CG$. Tam giác $BCG$ có $BC = BG$, nên hai góc ở đáy của nó bằng nhau. Góc $\angle BCG$ chính là góc $\angle BCA$, và $\angle BGC$ là $\angle BGA$, nên $\angle ACB = \angle AGB$.

**Trường hợp (c): $H$ nằm ngoài đoạn $AB$, về phía $A$.** Bây giờ $A$ nằm giữa $H$ và $B$, và $A$ nằm trong góc $\angle BCG$ và trong $\angle BGC$. Hai tam giác cân cho $\angle BCG = \angle BGC$ và $\angle ACG = \angle AGC$, như trong trường hợp (a). Lần này ta trừ:
$$ \angle ACB = \angle BCG - \angle ACG = \angle BGC - \angle AGC = \angle AGB. $$

**Bước 3: kết thúc.** Trong mỗi trường hợp, $CA = GA$, $\angle ACB = \angle AGB$ và $CB = GB$. Vậy c.g.c cho $\triangle CAB \cong \triangle GAB$, tức là $\triangle ABC \cong \triangle ABG$. Cùng với $\triangle ABG \cong \triangle DEF$ từ Bước 1 và quy tắc 3 của @rem:cgr-rules, ta được $\triangle ABC \cong \triangle DEF$.
:::

Điều này trả lời câu hỏi mở đầu của chương. Độ dài của ba thanh gỗ xác định cả sáu yếu tố của tam giác, kể cả các góc. Vì vậy một tam giác bằng các thanh gỗ không thể đổi hình dạng nếu độ dài của một thanh không đổi. Bốn thanh gỗ không xác định một tứ giác: một hình vuông và một hình thoi có thể có bốn cạnh như nhau, như @fig:cgr-opening cho thấy.

Trường hợp c.c.c cho ta một cách nhìn thứ hai về tam giác cân. Đoạn thẳng từ đỉnh đến trung điểm của cạnh đáy chia nó thành hai nửa bằng nhau.

::: corollary cor:cgr-isosceles-half (Đường thẳng từ đỉnh đến trung điểm của cạnh đáy)
Cho $ABC$ là một tam giác có $AB = AC$, và cho $M$ là trung điểm của $BC$. Khi đó $AM$ là tia phân giác của góc $\angle BAC$, và $AM$ vuông góc với $BC$.
:::

::: proof
| Khẳng định | Lý do |
| --- | --- |
| 1. $AB = AC$ | giả thiết |
| 2. $BM = CM$ | $M$ là trung điểm của $BC$ |
| 3. $AM = AM$ | cùng một đoạn thẳng |
| 4. $\triangle ABM \cong \triangle ACM$ | c.c.c, @thm:cgr-sss, với 1, 2 và 3 |
| 5. $\angle BAM = \angle CAM$ | các yếu tố tương ứng của 4 |
| 6. $\angle AMB = \angle AMC$ | các yếu tố tương ứng của 4 |
| 7. $\angle AMB + \angle AMC = 180^\circ$ | $B$, $M$, $C$ thẳng hàng: hai góc kề bù, @def:prf-axiom-protractor |
| 8. $\angle AMB = \angle AMC = 90^\circ$ | 6 và 7 |

Hàng 5 nói rằng $AM$ là tia phân giác của $\angle BAC$, và hàng 8 nói rằng $AM$ vuông góc với $BC$.
:::

::: check chk:cgr-sss
1. Hai tam giác $ABC$ và $XYZ$ có $AB = YZ$, $BC = ZX$ và $CA = XY$. Viết hai tam giác bằng nhau mà c.c.c cho.
2. Trong chứng minh của c.c.c, vì sao ta dựng bản sao ở phía bên kia của đường thẳng $AB$ so với $C$?
3. Một khung tứ giác gồm bốn thanh gỗ có thêm thanh thứ năm dọc theo một đường chéo. Khung có cứng không? Hãy dùng c.c.c.
:::
