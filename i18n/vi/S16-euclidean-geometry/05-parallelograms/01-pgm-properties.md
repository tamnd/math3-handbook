---
title: Các tính chất của hình bình hành
source: content/S16-euclidean-geometry/05-parallelograms/01-pgm-properties.md
source_hash: "280ac9ea"
translator: agent
reviewed_by: ""
---

Một tứ giác $ABCD$ có bốn đỉnh $A$, $B$, $C$ và $D$, trong đó không có ba đỉnh nào nằm trên một đường thẳng, và bốn cạnh $AB$, $BC$, $CD$ và $DA$. Thứ tự các chữ cái là quan trọng: $A$ và $C$ là hai đỉnh đối nhau, và các cạnh $AB$ và $CD$ là hai cạnh đối nhau. Các đoạn thẳng $AC$ và $BD$ là hai đường chéo của nó. Như trong S7, Chương 3, một hình bình hành là một tứ giác có hai cặp cạnh song song. Vậy $ABCD$ là một hình bình hành khi $AB \parallel DC$ và $AD \parallel BC$. Ở đây ta nói hai đoạn thẳng song song khi hai đường thẳng chứa chúng song song.

S7 đã đo các cạnh và các góc của hình bình hành và thấy rằng các cạnh đối bằng nhau và các góc đối bằng nhau. S7 cũng đưa ra một lý do: cắt hình bình hành dọc theo một đường chéo, và xoay một nửa chồng lên nửa kia. Trong mục này ta chứng minh các sự kiện đó từ các tiên đề, cùng với một sự kiện nữa về hai đường chéo.

## Hai đường chéo cắt nhau

Trong mọi hình vẽ một hình bình hành, hai đường chéo cắt nhau. Một chứng minh cần sự kiện này, vì nó cần hai đỉnh $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Chỉ khi đó các góc tại $A$ và $C$ trong @fig:pgm-properties mới là một cặp góc so le trong. Ta chứng minh sự kiện này cho mọi tứ giác lồi. Nhớ lại từ @def:pll-convex rằng một đa giác là lồi khi, với mỗi cạnh, tất cả các đỉnh còn lại nằm về một phía của đường thẳng chứa cạnh đó. Không đỉnh nào trong số đó nằm trên đường thẳng ấy.

::: lemma lem:pgm-convex (Hình bình hành là tứ giác lồi)
Mọi hình bình hành đều là đa giác lồi.
:::

::: proof
Cho $ABCD$ là một hình bình hành. Xét cạnh $AB$. Đường thẳng $DC$ song song với đường thẳng $AB$, nên đoạn thẳng $CD$ không cắt đường thẳng $AB$. Theo Tiên đề 3 (b), @def:prf-axiom-plane, $C$ và $D$ nằm cùng phía đối với đường thẳng $AB$. Cùng lập luận này đúng với mỗi cạnh trong ba cạnh còn lại, vì mỗi cạnh song song với cạnh đối của nó.
:::

::: lemma lem:pgm-diagonals (Hai đường chéo của một tứ giác lồi cắt nhau)
Cho $ABCD$ là một tứ giác lồi. Khi đó $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$, và $A$ và $C$ nằm ở hai phía khác nhau của đường thẳng $BD$. Vậy hai đường chéo $AC$ và $BD$ cắt nhau tại một điểm $O$ nằm giữa $A$ và $C$ và nằm giữa $B$ và $D$.
:::

::: proof
Trước hết, $D$ không nằm trên đường thẳng $AC$. Nếu có thì $A$ nằm trên đường thẳng $CD$, nhưng tính lồi đặt $A$ về một phía của đường thẳng $CD$. Tương tự, $B$ không nằm trên đường thẳng $AC$.

Giả sử $B$ và $D$ nằm cùng phía đối với đường thẳng $AC$. Theo tính lồi, $B$ nằm ở phía của đường thẳng $AD$ có chứa $C$. Vậy $B$ nằm trong góc $\angle CAD$ (@def:prf-angle). Cũng theo tính lồi, $C$ nằm ở phía của đường thẳng $AB$ có chứa $D$, và ở phía của đường thẳng $AD$ có chứa $B$. Vậy $C$ nằm trong góc $\angle BAD$. Phép cộng góc, @def:prf-axiom-protractor (c), bây giờ cho hai đẳng thức:
$$ \angle CAD = \angle CAB + \angle BAD, \qquad \angle BAD = \angle BAC + \angle CAD. $$
Cộng chúng lại và giản ước $\angle CAD + \angle BAD$. Kết quả là $0 = 2 \angle BAC$. Nhưng số đo của một góc lớn hơn $0$. Đây là một mâu thuẫn, nên $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Cùng lập luận đó, với các chữ cái được xoay vòng, cho tứ giác $BCDA$, chứng tỏ rằng $A$ và $C$ nằm ở hai phía khác nhau của đường thẳng $BD$.

Theo Tiên đề 3 (b), đoạn thẳng $BD$ cắt đường thẳng $AC$ tại một điểm $O$, và đoạn thẳng $AC$ cắt đường thẳng $BD$ tại một điểm $O'$. Hai đường thẳng $AC$ và $BD$ khác nhau, nên theo @thm:prf-lines-meet-once chúng chỉ cắt nhau tại một điểm. Cả $O$ và $O'$ đều nằm trên cả hai đường thẳng, nên $O = O'$. Điểm này nằm trên cả hai đường chéo. Nó không phải là một đỉnh, vì không đỉnh nào nằm trên đường thẳng chứa đường chéo kia.
:::

Bổ đề này sai với một tứ giác có một chỗ lõm, như trong @fig:pgm-diagonals (b). Ở đó đường chéo $AC$ nằm bên ngoài tứ giác, và $B$ và $D$ nằm cùng phía đối với đường thẳng $AC$. Trong chứng minh, các bước không còn đúng là “$B$ nằm trong $\angle CAD$” và “$C$ nằm trong $\angle BAD$”: cả hai bước này đã dùng tính lồi. Ở đây thì $D$ nằm trong $\angle BAC$.

::: figure fig:pgm-diagonals {fig=s16-pgm-diagonals width=0.68}
(a) Trong một tứ giác lồi, hai đường chéo cắt nhau tại một điểm $O$ nằm trên cả hai đường chéo. (b) Trong một tứ giác có một chỗ lõm tại $D$, đường chéo $BD$ nằm bên trong và đường chéo $AC$ (nét đứt) nằm bên ngoài. Hai đoạn thẳng $AC$ và $BD$ không cắt nhau.
:::

## Ba tính chất

::: theorem thm:pgm-properties (Các tính chất của hình bình hành)
Cho $ABCD$ là một hình bình hành có hai đường chéo cắt nhau tại $O$. Khi đó:

(a) các cạnh đối bằng nhau: $AB = CD$ và $BC = DA$;

(b) các góc đối bằng nhau: $\angle A = \angle C$ và $\angle B = \angle D$;

(c) hai đường chéo cắt nhau tại trung điểm của mỗi đường: $AO = OC$ và $BO = OD$.
:::

::: figure fig:pgm-properties {fig=s16-pgm-properties width=0.83}
(a) Đường chéo $AC$ chia hình bình hành thành hai tam giác, và các góc so le trong tại $A$ và $C$ bằng nhau từng cặp. (b) Các tam giác $AOB$ và $COD$ cho các nửa của hai đường chéo.
:::

::: proof
Theo @lem:pgm-convex và @lem:pgm-diagonals, $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$, và $A$ và $C$ nằm ở hai phía khác nhau của đường thẳng $BD$. Xem @fig:pgm-properties (a).

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle BAC = \angle DCA$ | hai góc so le trong tạo bởi cát tuyến $AC$ với hai đường thẳng song song $AB$ và $DC$, @thm:pll-parallel-alternate |
| 2. $\angle BCA = \angle DAC$ | hai góc so le trong tạo bởi cát tuyến $AC$ với hai đường thẳng song song $BC$ và $AD$, @thm:pll-parallel-alternate |
| 3. $AC = CA$ | cùng một đoạn thẳng |
| 4. $\triangle ABC \cong \triangle CDA$ | g.c.g, @thm:cgr-asa, với 1, 3 và 2 |
| 5. $AB = CD$, $BC = DA$ và $\angle B = \angle D$ | các phần tương ứng của 4 |
| 6. $\angle A = \angle BAC + \angle CAD$ và $\angle C = \angle DCA + \angle ACB$ | $C$ nằm trong $\angle BAD$ và $A$ nằm trong $\angle BCD$, theo tính lồi; phép cộng góc, @def:prf-axiom-protractor |
| 7. $\angle A = \angle C$ | 6, với 1 và 2 |

Điều này chứng minh (a) và (b). Với (c), xem @fig:pgm-properties (b).

| Khẳng định | Lý do |
| --- | --- |
| 8. $\angle OAB = \angle OCD$ | cùng các góc như trong 1, vì $O$ nằm trên tia $AC$ và trên tia $CA$ |
| 9. $\angle OBA = \angle ODC$ | hai góc so le trong tạo bởi cát tuyến $BD$ với hai đường thẳng song song $AB$ và $DC$, @thm:pll-parallel-alternate |
| 10. $\triangle OAB \cong \triangle OCD$ | g.c.g, với 8, $AB = CD$ từ 5, và 9 |
| 11. $AO = CO$ và $BO = DO$ | các phần tương ứng của 10 |
:::

Ở hàng 9, hai góc là so le trong vì $A$ và $C$ nằm ở hai phía khác nhau của đường thẳng $BD$. Đây là chỗ dùng nửa sau của @lem:pgm-diagonals.

Các góc trong cùng phía tạo bởi hai đường thẳng song song có tổng bằng $180^\circ$ (@thm:pll-parallel-alternate). Cạnh $AB$ là một cát tuyến của hai đường thẳng song song $AD$ và $BC$, và $C$ và $D$ nằm cùng phía đối với nó. Vậy $\angle A + \angle B = 180^\circ$. Tương tự, mỗi cặp góc kề nhau của một hình bình hành có tổng bằng $180^\circ$. Vậy một góc xác định cả bốn góc.

::: example ex:pgm-numbers
Trong hình bình hành $PQRS$, $\angle P = 58^\circ$, $PQ = 9$, $QR = 5$, và hai đường chéo cắt nhau tại $O$ với $PO = 6$ và $QO = 4$. Khi đó $\angle R = 58^\circ$ và $\angle Q = \angle S = 180^\circ - 58^\circ = 122^\circ$. Các cạnh là $RS = 9$ và $SP = 5$. Hai đường chéo là $PR = 2 \cdot 6 = 12$ và $QS = 2 \cdot 4 = 8$. Hai đường chéo không bằng nhau, và đường này không phải là một nửa của đường kia. Định lý không nói điều gì như vậy.
:::

## Hai đường thẳng song song luôn cách nhau một khoảng không đổi

Phần (a) có một dạng hữu ích cho hai đường thẳng song song.

::: corollary cor:pgm-parallel-segments (Các đoạn thẳng song song nằm giữa hai đường thẳng song song)
Cho $\ell$ và $m$ là hai đường thẳng song song. Nếu hai đường thẳng song song cắt $\ell$ tại $A$ và $B$, và cắt $m$ tại $D$ và $C$, thì $AD = BC$. Đặc biệt, mọi đoạn thẳng vuông góc với $\ell$ có một đầu mút trên $\ell$ và đầu mút kia trên $m$ đều có cùng độ dài.
:::

::: proof
Tứ giác $ABCD$ có $AB \parallel DC$, nằm trên $\ell$ và $m$, và $AD \parallel BC$. Vậy nó là một hình bình hành, và @thm:pgm-properties (a) cho $AD = BC$. Hai đường thẳng vuông góc với $\ell$ thì song song theo @cor:pll-corresponding-parallel, nên câu thứ hai là một trường hợp của câu thứ nhất.
:::

Vậy độ dài của một đoạn vuông góc nằm giữa $\ell$ và $m$ không phụ thuộc vào chỗ ta vẽ nó. Ta gọi độ dài này là khoảng cách giữa hai đường thẳng song song. Hai thanh ray, các dòng kẻ của một quyển vở và hai mép của một cái thước là các đường thẳng song song, và hệ quả này nói rằng khoảng cách đo ở một chỗ cũng là khoảng cách ở mọi chỗ.

::: check chk:pgm-properties
1. Trong hình bình hành $ABCD$, $\angle B = 107^\circ$. Hãy tìm ba góc còn lại.
2. Hai đường chéo của một hình bình hành dài 10 và 14. Bốn nửa đường chéo dài bao nhiêu?
3. Trong chứng minh của @thm:pgm-properties, hàng nào dùng Tiên đề 6?
:::
