---
title: Cạnh lớn hơn và góc lớn hơn
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/02-iso-larger-side.md
source_hash: "607731e3"
translator: agent
reviewed_by: ""
---

Hai cạnh bằng nhau đối diện với hai góc bằng nhau. Nếu hai cạnh không bằng nhau thì sao? Hãy vẽ một tam giác dài và hẹp, và góc lớn nhất nằm đối diện với cạnh dài nhất. Mục này chứng minh điều đó, và mệnh đề đảo của nó. Chứng minh là của Euclid (Quyển I, Mệnh đề 18 và 19 [@heath1908]), và bước chính của nó là bất đẳng thức góc ngoài của Chương 3.

::: theorem thm:iso-larger-side (Cạnh lớn hơn đối diện với góc lớn hơn)
Cho $ABC$ là một tam giác.

(a) Nếu $AC > AB$ thì $\angle B > \angle C$.

(b) Nếu $\angle B > \angle C$ thì $AC > AB$.
:::

Nói bằng lời: trong hai cạnh của một tam giác, cạnh dài hơn đối diện với góc lớn hơn, và trong hai góc, góc lớn hơn đối diện với cạnh dài hơn. @fig:iso-larger-side cho thấy ý tưởng chứng minh của (a).

::: figure fig:iso-larger-side {fig=s16-iso-larger-side width=0.5}
$AC > AB$, nên điểm $D$ của $AC$ với $AD = AB$ nằm giữa $A$ và $C$. Tam giác $ABD$ cân, và $\angle ADB$ là một góc ngoài của $\triangle BDC$.
:::

::: proof
(a) Giả thiết $AC > AB$. Trên tia $AC$ có một điểm $D$ với $AD = AB$ (Tiên đề 2). Vì $AD = AB < AC$ nên điểm $D$ nằm giữa $A$ và $C$, như trong @fig:iso-larger-side. Ta so sánh ba góc.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle ABD = \angle ADB$ | $AB = AD$, và @thm:cgr-base-angles trong $\triangle ABD$ |
| 2. $\angle ADB > \angle C$ | $\angle ADB$ là một góc ngoài của $\triangle BDC$, và $C$ là một góc trong không kề: @thm:pll-exterior-inequality |
| 3. $D$ nằm trong $\angle ABC$ | $D$ nằm giữa $A$ và $C$ |
| 4. $\angle ABC = \angle ABD + \angle DBC > \angle ABD$ | 3, và Tiên đề 4 (c) |
| 5. $\angle ABC > \angle ADB > \angle C$ | 4, 1 và 2 |

Vậy $\angle B > \angle C$.

(b) Giả thiết $\angle B > \angle C$. Ta chứng minh $AC > AB$ bằng phản chứng, nên giả sử $AC \le AB$. Có hai trường hợp. Nếu $AC = AB$ thì $\angle B = \angle C$ theo @thm:cgr-base-angles. Nếu $AC < AB$ thì $\angle C > \angle B$ theo phần (a), với vai trò của $B$ và $C$ đổi cho nhau. Cả hai trường hợp đều trái với $\angle B > \angle C$. Vậy $AC > AB$.
:::

Hàng 3 cần một lập luận nhỏ. Theo @lem:prf-ray-one-side, một điểm nằm giữa $A$ và $C$ thì nằm cùng phía với $C$ đối với đường thẳng $BA$ và cùng phía với $A$ đối với đường thẳng $BC$. Từ đây trở đi, ta dùng những sự kiện như vậy về phần trong của một tam giác mà không giải thích thêm.

Phần (b) cho thấy một cách thường dùng để chứng minh một mệnh đề đảo. Với hai độ dài có ba khả năng: nhỏ hơn, bằng nhau hoặc lớn hơn. Nếu hai khả năng dẫn đến mâu thuẫn thì khả năng thứ ba xảy ra. Cùng phương pháp này chứng minh các mệnh đề đảo ở những chương sau.

::: corollary cor:iso-longest-side (Cạnh dài nhất)
Trong một tam giác vuông, cạnh huyền dài hơn mỗi cạnh góc vuông. Trong một tam giác có một góc tù, cạnh đối diện với góc tù là cạnh dài nhất.
:::

::: proof
Theo @thm:pll-angle-sum, ba góc có tổng bằng $180^\circ$. Nếu một góc bằng $90^\circ$ hoặc lớn hơn thì hai góc kia có tổng bằng $90^\circ$ hoặc nhỏ hơn, nên mỗi góc trong hai góc đó nhỏ hơn $90^\circ$ và nhỏ hơn góc thứ nhất. Theo @thm:iso-larger-side (b), cạnh đối diện với góc thứ nhất dài hơn mỗi cạnh còn lại.
:::

::: example ex:iso-order (Sắp thứ tự các cạnh và các góc)
(a) Một tam giác $PQR$ có $\angle P = 35^\circ$ và $\angle Q = 65^\circ$. Khi đó $\angle R = 80^\circ$. Các góc theo thứ tự tăng dần là $P$, $Q$, $R$, nên các cạnh theo thứ tự tăng dần là các cạnh đối diện với chúng: $QR < PR < PQ$.

(b) Một tam giác có các cạnh $AB = 5$, $BC = 7$ và $CA = 9$. Cạnh dài nhất $CA$ đối diện với $B$, và cạnh ngắn nhất $AB$ đối diện với $C$. Vậy $\angle C < \angle A < \angle B$.
:::

::: example ex:iso-inside-base (Một đoạn thẳng từ đỉnh đến cạnh đáy)
Trong $\triangle ABC$, $AB = AC$, và $D$ là một điểm nằm giữa $B$ và $C$. Ta chứng minh rằng $AD < AB$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle ADB > \angle C$ | $\angle ADB$ là một góc ngoài của $\triangle ADC$: @thm:pll-exterior-inequality |
| 2. $\angle C = \angle B$ | $AB = AC$, và @thm:cgr-base-angles |
| 3. $\angle ADB > \angle B$ | 1 và 2 |
| 4. $AB > AD$ | 3, và @thm:iso-larger-side (b) trong $\triangle ABD$ |

Vậy mỗi đoạn thẳng từ đỉnh đến một điểm nằm trong cạnh đáy đều ngắn hơn hai cạnh bằng nhau. @exr:iso-cevian-shorter yêu cầu chứng minh cùng sự kiện này trong một tam giác bất kỳ.
:::

::: pitfall pit:iso-proportional (Lớn hơn, nhưng không tỉ lệ)
@thm:iso-larger-side so sánh độ lớn. Nó không nói rằng các cạnh tỉ lệ với các góc. Hãy cắt một tam giác đều làm đôi dọc theo đường thẳng nối một đỉnh với trung điểm của cạnh đối diện. Mỗi nửa có các góc $30^\circ$, $60^\circ$ và $90^\circ$ (@cor:iso-equilateral và @prop:iso-apex-line). Cạnh dài nhất của nó là một cạnh của tam giác đều, và cạnh ngắn nhất của nó là một nửa cạnh đó, nên cạnh dài nhất gấp đôi cạnh ngắn nhất. Nhưng góc lớn nhất gấp ba góc nhỏ nhất. Định lý cho ta thứ tự, và không hơn.
:::

::: check chk:iso-larger-side
1. Trong $\triangle ABC$, $\angle A = 72^\circ$ và $\angle B = 54^\circ$. Cạnh nào dài nhất? Hai cạnh nào bằng nhau?
2. Một tam giác có các cạnh 4, 6 và 8. Hãy gọi tên góc lớn nhất bằng cạnh đối diện với nó.
3. Trong $\triangle KLM$, $KL = 7$, $LM = 7$ và $KM = 9$. Những góc nào bằng nhau? Góc nào lớn nhất?
:::
