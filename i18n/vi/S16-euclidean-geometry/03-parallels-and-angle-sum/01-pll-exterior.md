---
title: Bất đẳng thức góc ngoài
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/01-pll-exterior.md
source_hash: "5fe92ebb"
translator: agent
reviewed_by: ""
---

Trong mục này và mục sau, ta chỉ dùng Tiên đề 1 đến 5. Mọi điều ta chứng minh ở đây đều đúng mà không cần tiên đề nào về đường thẳng song song. Hình học của Tiên đề 1 đến 5 có một tên gọi: *hình học trung lập*, vì nó không đứng về phía nào trong câu hỏi về đường thẳng song song.

Cho $ABC$ là một tam giác. Kéo dài cạnh $BC$ về phía $C$ đến một điểm $D$, sao cho $C$ nằm giữa $B$ và $D$. Góc $\angle ACD$ nằm ngoài tam giác, cạnh góc của tam giác tại $C$.

::: definition def:pll-exterior-angle (Góc ngoài và các góc trong không kề)
Cho $ABC$ là một tam giác, và cho $D$ là một điểm sao cho $C$ nằm giữa $B$ và $D$. Góc $\angle ACD$ là một góc ngoài của tam giác tại $C$. Các góc $\angle A$ và $\angle B$ của tam giác, tại hai đỉnh còn lại, là các **góc trong không kề** của góc ngoài này.
:::

Hai góc $\angle ACB$ và $\angle ACD$ là hai góc kề bù, nên theo @def:prf-axiom-protractor
$$ \angle ACB + \angle ACD = 180^\circ. $$ {#eq:pll-linear-pair}
Mỗi đỉnh có hai góc ngoài, mỗi góc ở một phía, và chúng là hai góc đối đỉnh. Vì vậy theo @thm:prf-vertical-angles chúng bằng nhau, và ta lấy góc nào cũng được.

S12 phát biểu rằng góc ngoài bằng tổng hai góc trong không kề với nó. Phát biểu đó cần tiên đề song song, và ta chứng minh nó ở @sec:pll-angle-sum. Không có tiên đề đó, ta vẫn chứng minh được một bất đẳng thức. Nó có từ thời Euclid, Quyển I, Mệnh đề 16 [@heath1908].

::: theorem thm:pll-exterior-inequality (Bất đẳng thức góc ngoài)
Một góc ngoài của tam giác lớn hơn mỗi góc trong không kề với nó.
:::

Ý tưởng chứng minh ở trong @fig:pll-exterior-proof. Ta chép góc tại $A$ sang đỉnh $C$, nhờ trung điểm $M$ của $AC$, và ta thấy rằng bản sao nằm gọn trong góc ngoài.

::: figure fig:pll-exterior-proof {fig=s16-pll-exterior-proof width=0.6}
Chứng minh bất đẳng thức góc ngoài. $M$ là trung điểm của $AC$, và $E$ nằm trên tia $BM$ với $ME = BM$. Hai tam giác $ABM$ và $CEM$ bằng nhau, nên hai góc được tô bằng nhau, và góc được tô tại $C$ là một phần của góc ngoài $\angle ACD$.
:::

::: proof
Ta chứng minh rằng $\angle ACD > \angle A$. Cho $M$ là trung điểm của $AC$, và cho $E$ là điểm trên tia $BM$, ngoài đoạn $BM$ về phía $M$, với $ME = BM$. Cả hai điểm đều tồn tại theo @def:prf-axiom-ruler.

| Khẳng định | Lý do |
| --- | --- |
| 1. $AM = CM$ | $M$ là trung điểm của $AC$ |
| 2. $BM = EM$ | cách chọn $E$ |
| 3. $\angle AMB = \angle CME$ | hai góc đối đỉnh, @thm:prf-vertical-angles |
| 4. $\triangle AMB \cong \triangle CME$ | 1, 3, 2 và c.g.c, @def:cgr-axiom-sas |
| 5. $\angle BAM = \angle ECM$ | các yếu tố tương ứng của 4 |
| 6. $E$ nằm trong góc $\angle ACD$ | xem bên dưới |
| 7. $\angle ACD = \angle ACE + \angle ECD$ | 6 và phép cộng góc, @def:prf-axiom-protractor |
| 8. $\angle ACD > \angle ACE = \angle A$ | 7, vì $\angle ECD > 0$, và 5 |

Bước 6 cần một lý do, vì hình vẽ có thể đánh lừa ta. Đoạn thẳng $BE$ cắt đường thẳng $AC$ tại $M$, nên $B$ và $E$ nằm khác phía đối với đường thẳng $AC$. Đoạn thẳng $BD$ cắt đường thẳng $AC$ tại $C$, nên $B$ và $D$ cũng nằm khác phía đối với nó. Theo @def:prf-axiom-plane, $E$ và $D$ nằm cùng phía đối với đường thẳng $AC$. Tiếp theo, đoạn thẳng $AM$ không cắt đường thẳng $BC$, vì đường thẳng $AC$ chỉ cắt đường thẳng $BC$ tại $C$, và $C$ không nằm giữa $A$ và $M$. Vậy $M$ nằm cùng phía với $A$ đối với đường thẳng $BC$. Đoạn thẳng $ME$ cũng không cắt đường thẳng $BC$, vì đường thẳng $BM$ chỉ cắt đường thẳng $BC$ tại $B$, và $B$ không nằm trên đoạn thẳng $ME$. Vậy $E$ nằm cùng phía với $M$, tức là phía của $A$. Một điểm nằm ở phía của $CA$ có $D$, và ở phía của $CD$ có $A$, thì nằm trong góc $\angle ACD$.

Với góc không kề còn lại, $\angle B$, hãy dùng góc ngoài $\angle BCF$, trong đó $F$ nằm trên tia đối của tia $CA$. Cùng chứng minh đó, với trung điểm của $BC$, cho $\angle BCF > \angle B$. Hai góc $\angle BCF$ và $\angle ACD$ là hai góc đối đỉnh, nên cũng có $\angle ACD > \angle B$.
:::

Bất đẳng thức này có hai hệ quả nhanh.

::: corollary cor:pll-two-angles (Hai góc của một tam giác)
Tổng của hai góc bất kỳ của một tam giác nhỏ hơn $180^\circ$.
:::

::: proof
Lấy các góc tại $A$ và $C$ của một tam giác $ABC$, và góc ngoài $\angle ACD$ tại $C$. Theo @thm:pll-exterior-inequality, $\angle A < \angle ACD$. Cộng $\angle ACB$ vào hai vế và dùng @eq:pll-linear-pair: $\angle A + \angle ACB < \angle ACD + \angle ACB = 180^\circ$. Hai góc bất kỳ của tam giác là góc tại một đỉnh nào đó và một góc không kề của góc ngoài tại đỉnh đó, nên cùng lập luận ấy đúng với mọi cặp.
:::

::: corollary cor:pll-one-obtuse (Nhiều nhất một góc không nhọn)
Một tam giác có nhiều nhất một góc vuông hoặc góc tù. Đặc biệt, hai góc ở đáy của một tam giác cân là góc nhọn.
:::

::: proof
Nếu hai góc đều bằng $90^\circ$ hoặc lớn hơn thì tổng của chúng ít nhất là $180^\circ$, trái với @cor:pll-two-angles. Hai góc ở đáy của một tam giác cân bằng nhau theo @thm:cgr-base-angles. Nếu chúng không nhọn thì tam giác sẽ có hai góc bằng $90^\circ$ hoặc lớn hơn.
:::

::: example ex:pll-point-on-side
Cho $D$ là một điểm của cạnh $BC$ của tam giác $ABC$, nằm giữa $B$ và $C$. Ta chứng minh rằng $\angle ADC > \angle ABC$. Trong tam giác $ABD$, điểm $C$ nằm trên tia $BD$, ngoài đoạn $BD$ về phía $D$. Vậy $\angle ADC$ là một góc ngoài của tam giác $ABD$ tại $D$, và $\angle ABD = \angle ABC$ là một góc trong không kề của nó. Theo @thm:pll-exterior-inequality, $\angle ADC > \angle ABC$.
:::

::: example ex:pll-no-two-perpendiculars
Ta chỉ ra rằng từ một điểm $P$ không nằm trên đường thẳng $\ell$, không có hai đường thẳng khác nhau cùng vuông góc với $\ell$. Giả sử hai đường thẳng như vậy cắt $\ell$ tại hai điểm $F$ và $G$. Khi đó tam giác $PFG$ có hai góc vuông, tại $F$ và tại $G$. Điều này không thể xảy ra theo @cor:pll-one-obtuse. Ta dùng lại sự kiện này ở @sec:pll-alternate.
:::

::: pitfall pit:pll-inequality-not-sum (Lớn hơn không có nghĩa là bằng tổng)
Bất đẳng thức góc ngoài nói rằng $\angle ACD$ lớn hơn $\angle A$ và lớn hơn $\angle B$. Nó không nói rằng $\angle ACD = \angle A + \angle B$. Đẳng thức đó đúng, nhưng chứng minh của nó cần Tiên đề 6. Trước @sec:pll-angle-sum, một chứng minh chỉ được dùng bất đẳng thức.
:::

::: remark rem:pll-sphere (Trên mặt cầu, bất đẳng thức không đúng)
Trên bề mặt Trái Đất, cho các “đường thẳng” là các đường tròn lớn, như đường xích đạo và các đường tròn đi qua hai cực. Lấy một tam giác có một đỉnh ở Bắc Cực và hai đỉnh trên đường xích đạo, cách nhau một phần tư vòng. Mỗi góc trong ba góc của nó bằng $90^\circ$, nên góc ngoài tại một đỉnh trên đường xích đạo bằng $90^\circ$, và nó không lớn hơn góc không kề tại đỉnh kia trên đường xích đạo. Chứng minh ở trên không đúng vì hai đường tròn lớn cắt nhau hai lần, tại hai điểm đối xứng nhau qua tâm mặt cầu, và Tiên đề 1 sai ở đó. Khi đó điểm $E$ của chứng minh có thể rơi vào phía sai.
:::

::: check chk:pll-exterior
1. Một góc ngoài của tam giác bằng $70^\circ$. Bạn có thể nói gì về hai góc trong không kề với nó? Góc trong tại cùng đỉnh đó bằng bao nhiêu?
2. Một tam giác có thể có các góc $95^\circ$ và $90^\circ$ không? Hãy nêu định lý.
3. Trong @fig:pll-exterior-proof, tam giác nào bằng $\triangle ABM$? Hãy nêu phép tương ứng giữa các đỉnh.
:::
