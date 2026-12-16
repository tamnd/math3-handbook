---
title: Đường trung trực là một quỹ tích
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/05-iso-perp-bisector.md
source_hash: "2a013c88"
translator: agent
reviewed_by: ""
---

Câu hỏi mở đầu của chương này hỏi về những điểm cách đều hai thị trấn. Những câu hỏi loại này hỏi về một tập hợp điểm được mô tả bằng một điều kiện. Một tập hợp như vậy có một tên gọi.

::: definition def:iso-locus (Quỹ tích)
Một **quỹ tích** là tập hợp tất cả các điểm thỏa mãn một điều kiện cho trước.
:::

Để tìm một quỹ tích, ta phải chứng minh hai điều: mọi điểm thỏa mãn điều kiện đều thuộc tập hợp ta nêu ra, và mọi điểm của tập hợp đó đều thỏa mãn điều kiện. Chỉ chứng minh một chiều là không đủ. Ví dụ, trung điểm của $AB$ cách đều $A$ và $B$, nhưng nó không phải là toàn bộ quỹ tích.

Nhớ lại từ S12 rằng *đường trung trực* của một đoạn thẳng $AB$ là đường thẳng đi qua trung điểm của $AB$ và vuông góc với $AB$. Theo @prop:prf-midpoint và @thm:prf-perpendicular-unique, mỗi đoạn thẳng có đúng một đường trung trực. Trong @fig:iso-perp-bisector, đó là đường thẳng $m$.

::: figure fig:iso-perp-bisector {fig=s16-iso-perp-bisector width=0.6}
Đường thẳng $m$ là đường trung trực của $AB$, với $M$ là trung điểm. Một điểm $P$ của $m$ cho hai tam giác $PMA$ và $PMB$ bằng nhau theo trường hợp c.g.c, nên $PA = PB$.
:::

::: theorem thm:iso-perp-bisector (Định lý đường trung trực)
Cho $A \ne B$ là hai điểm. Một điểm $P$ thỏa mãn $PA = PB$ khi và chỉ khi $P$ nằm trên đường trung trực của $AB$. Vậy đường trung trực của $AB$ là quỹ tích các điểm cách đều $A$ và $B$.
:::

::: proof
Gọi $m$ là đường trung trực và $M$ là trung điểm của $AB$, như trong @fig:iso-perp-bisector.

*Các điểm của $m$ cách đều $A$ và $B$.* Cho $P$ nằm trên $m$. Nếu $P = M$ thì $PA = PB$ theo định nghĩa trung điểm. Nếu $P \ne M$, đây là @exr:cgr-perp-midpoint:

| Khẳng định | Lý do |
| --- | --- |
| 1. $MA = MB$ | $M$ là trung điểm |
| 2. $\angle PMA = \angle PMB = 90^\circ$ | $m \perp AB$ tại $M$ |
| 3. $PM = PM$ | cùng một đoạn thẳng |
| 4. $\triangle PMA \cong \triangle PMB$ | 1, 2, 3 và c.g.c (@def:cgr-axiom-sas) |
| 5. $PA = PB$ | 4 |

*Các điểm cách đều $A$ và $B$ nằm trên $m$.* Cho $PA = PB$. Nếu $P$ nằm trên đường thẳng $AB$ thì $P$ nằm giữa $A$ và $B$. Thật vậy, nếu không thì một đầu mút, chẳng hạn $A$, trùng với $P$ hoặc nằm giữa $P$ và $B$, và khi đó $PB = PA + AB > PA$ (@prop:prf-between-numbers). Vậy $P$ là trung điểm $M$, theo @prop:prf-midpoint, và nằm trên $m$. Nếu $P$ không nằm trên đường thẳng $AB$:

| Khẳng định | Lý do |
| --- | --- |
| 1. $PA = PB$, $MA = MB$, $PM = PM$ | Giả thiết, trung điểm, cùng một đoạn thẳng |
| 2. $\triangle PMA \cong \triangle PMB$ | 1 và c.c.c (@thm:cgr-sss) |
| 3. $\angle PMA = \angle PMB$ | 2 |
| 4. $\angle PMA + \angle PMB = 180^\circ$ | hai góc kề bù (@def:prf-linear-pair) |
| 5. $\angle PMA = 90^\circ$ | 3 và 4 |
| 6. Đường thẳng $PM$ là $m$ | 5, và @thm:prf-perpendicular-unique tại $M$ |
:::

Nửa sau của chứng minh là cùng lập luận như trong @prop:iso-apex-line: trong tam giác cân $PAB$, đường thẳng nối đỉnh với trung điểm của cạnh đáy thì vuông góc với cạnh đáy.

Định lý này có một hệ quả hữu ích. Một đường thẳng được xác định bởi hai điểm của nó (Tiên đề 1), nên hai điểm mà mỗi điểm cách đều $A$ và $B$ xác định đường trung trực.

::: corollary cor:iso-two-points (Hai điểm xác định đường trung trực)
Cho $P \ne Q$ là hai điểm với $PA = PB$ và $QA = QB$. Khi đó đường thẳng $PQ$ là đường trung trực của $AB$.
:::

::: proof
Theo @thm:iso-perp-bisector, cả $P$ và $Q$ đều nằm trên đường trung trực của $AB$. Theo Tiên đề 1, chỉ có một đường thẳng đi qua $P$ và $Q$, nên nó là đường trung trực.
:::

Đây là lý do phép dựng bằng thước và compa của S12 đúng. Vẽ hai đường tròn cùng bán kính có tâm $A$ và $B$. Tại các giao điểm $P$ và $Q$ của chúng, ta có $PA = PB$ và $QA = QB$. Đường thẳng $PQ$ là đường trung trực. (Việc hai đường tròn cắt nhau cần tiên đề đường tròn của Chương 11.)

::: example ex:iso-kite (Hai đường chéo của hình cánh diều)
Một hình cánh diều $ABCD$ có $AB = AD$ và $CB = CD$, với $A \ne C$. Theo @cor:iso-two-points, đường thẳng $AC$ là đường trung trực của đường chéo kia $BD$. Vậy hai đường chéo của hình cánh diều vuông góc với nhau, và đường thẳng $AC$ đi qua trung điểm của $BD$.
:::

::: example ex:iso-station (Nhà ga giữa hai thị trấn)
Hai thị trấn $A$ và $B$ nằm cùng phía đối với một tuyến đường sắt thẳng $r$. Phải xây nhà ga $S$ ở đâu trên $r$ để $SA = SB$? Theo @thm:iso-perp-bisector, $S$ phải nằm trên đường trung trực $m$ của $AB$, và cũng nằm trên $r$. Vậy $S$ là giao điểm của $m$ và $r$. Nếu $m$ không song song với $r$ thì có đúng một điểm như vậy (@thm:prf-lines-meet-once). Nếu $m$ song song với $r$, điều này xảy ra khi $AB$ vuông góc với $r$, thì không có nhà ga nào như vậy. Điều này trả lời câu hỏi mở đầu.
:::

::: example ex:iso-two-loci (Một điểm thỏa mãn hai điều kiện)
Tìm các điểm $P$ cách đều $A$ và $B$, đồng thời cách đều $B$ và $C$, trong đó $A$, $B$, $C$ không thẳng hàng. Theo @thm:iso-perp-bisector, điều kiện thứ nhất đặt $P$ trên đường trung trực $m_1$ của $AB$, và điều kiện thứ hai đặt $P$ trên đường trung trực $m_2$ của $BC$. Vậy đáp số là tập hợp các điểm chung của $m_1$ và $m_2$: một điểm nếu chúng cắt nhau, và không có điểm nào nếu chúng song song. Hai quỹ tích cùng nhau thường cho một điểm duy nhất theo cách này.
:::

::: pitfall pit:iso-one-direction (Chỉ chứng minh một chiều)
Một học sinh viết: “Mọi điểm trên đường trung trực đều cách đều $A$ và $B$, nên đường trung trực là quỹ tích.” Điều này chỉ chứng minh rằng đường trung trực là một phần của quỹ tích. Có thể có một điểm khác nằm ngoài đường thẳng đó cũng cách đều $A$ và $B$. Để nêu ra một quỹ tích, hãy chứng minh cả hai chiều, như trong @thm:iso-perp-bisector.
:::

Chương 9 dùng định lý này cho ba điểm $A$, $B$, $C$ không thẳng hàng. Một điểm nằm trên các đường trung trực của $AB$ và $BC$ thì cách đều $A$, $B$ và $C$, nên nó cũng nằm trên đường trung trực của $AC$. Ba đường trung trực gặp nhau tại một điểm, là tâm của đường tròn đi qua $A$, $B$ và $C$.

::: check chk:iso-perp-bisector
1. $PA = PB = 7$ cm và $AB = 10$ cm. Trung điểm $M$ của $AB$ cách $A$ bao xa, và $\angle PMA$ bằng bao nhiêu?
2. Hãy mô tả quỹ tích các điểm của một mặt phẳng cách một điểm cố định $O$ một khoảng 3 cm.
3. $P$ và $Q$ đều cách $A$ và $B$ 5 cm, và $P \ne Q$. Góc giữa hai đường thẳng $PQ$ và $AB$ bằng bao nhiêu?
:::
