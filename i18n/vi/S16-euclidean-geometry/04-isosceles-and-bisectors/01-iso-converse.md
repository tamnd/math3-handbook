---
title: Hai góc bằng nhau cho hai cạnh bằng nhau
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/01-iso-converse.md
source_hash: "1186f605"
translator: agent
reviewed_by: ""
---

Ở Chương 2, ta đã chứng minh rằng hai góc ở đáy của một tam giác cân thì bằng nhau (@thm:cgr-base-angles). Mệnh đề đảo của nó nói rằng một tam giác có hai góc bằng nhau thì có hai cạnh bằng nhau. Ở Chương 1, ta đã thấy rằng một mệnh đề đảo có thể sai, nên nó cần một chứng minh riêng. Ở đây mệnh đề đảo đúng, và chứng minh dùng cùng ý tưởng với chứng minh của Pappus cho định lý về hai góc ở đáy: ta cho tam giác tương ứng với chính nó.

::: theorem thm:iso-converse (Hai góc bằng nhau cho hai cạnh bằng nhau)
Nếu hai góc của một tam giác bằng nhau thì hai cạnh đối diện với chúng bằng nhau. Viết bằng ký hiệu: trong $\triangle ABC$, nếu $\angle B = \angle C$ thì $AC = AB$.
:::

Chứng minh so sánh tam giác với chính nó, đọc theo một thứ tự khác, như trong @fig:iso-converse.

::: figure fig:iso-converse {fig=s16-iso-converse width=0.7}
(a) Một tam giác có $\angle B = \angle C$. (b) Cùng tam giác đó với các tên đọc theo thứ tự $A$, $C$, $B$. Phép tương ứng $A \leftrightarrow A$, $B \leftrightarrow C$, $C \leftrightarrow B$ khớp với các dữ kiện góc-cạnh-góc, nên cạnh $AB$ của tam giác thứ nhất tương ứng với cạnh $AC$ của tam giác thứ hai.
:::

::: proof
Giả thiết: $\triangle ABC$ có $\angle B = \angle C$, như trong @fig:iso-converse. Cần chứng minh: $AB = AC$.

Ta so sánh $\triangle ABC$ với $\triangle ACB$, cùng một tam giác đọc theo thứ tự khác.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle ABC = \angle ACB$ | Giả thiết |
| 2. $BC = CB$ | cùng một đoạn thẳng |
| 3. $\angle ACB = \angle ABC$ | 1, đọc từ phải sang trái |
| 4. $\triangle ABC \cong \triangle ACB$ | 1, 2, 3 và g.c.g (@thm:cgr-asa), với $A \leftrightarrow A$, $B \leftrightarrow C$, $C \leftrightarrow B$ |
| 5. $AB = AC$ | 4: các cạnh tương ứng của hai tam giác bằng nhau thì bằng nhau |

Ở hàng 4, góc tại $B$ của tam giác thứ nhất tương ứng với góc tại $C$ của tam giác thứ hai, và cả hai đều kề cạnh $BC$. Đó là dữ kiện của g.c.g.
:::

Nếu phép tương ứng ở hàng 4 có vẻ lạ, hãy vẽ một bản sao thứ hai của tam giác trên giấy can, lật nó lại, và đặt nó lên tam giác thứ nhất. Đỉnh $B$ của bản sao rơi vào $C$, và $C$ rơi vào $B$. Chứng minh nói đúng điều đó mà không cần giấy.

Định lý về hai góc ở đáy và mệnh đề đảo của nó gộp lại thành một khẳng định với “khi và chỉ khi”.

::: corollary cor:iso-iff (Tam giác cân khi và chỉ khi có hai góc bằng nhau)
Một tam giác có hai cạnh bằng nhau khi và chỉ khi nó có hai góc bằng nhau. Hai góc bằng nhau đối diện với hai cạnh bằng nhau.
:::

::: corollary cor:iso-equilateral (Tam giác đều và tam giác có ba góc bằng nhau)
Một tam giác là tam giác đều khi và chỉ khi ba góc của nó bằng nhau. Khi đó mỗi góc bằng $60^\circ$.
:::

::: proof
Nếu $AB = BC = CA$ thì theo @thm:cgr-base-angles, $\angle C = \angle A$ vì $AB = BC$, và $\angle A = \angle B$ vì $BC = CA$. Nếu $\angle A = \angle B = \angle C$ thì theo @thm:iso-converse, $BC = CA$ và $CA = AB$. Trong cả hai trường hợp, ba góc bằng nhau và có tổng bằng $180^\circ$ theo @thm:pll-angle-sum, nên mỗi góc bằng $60^\circ$.
:::

## Đường thẳng kẻ từ đỉnh

Trong tam giác cân $ABC$ có $AB = AC$, đỉnh $A$ nằm giữa hai cạnh bằng nhau là đỉnh của tam giác cân, và $BC$ là cạnh đáy. Bốn đường thẳng đi qua $A$ có tên gọi. Tia phân giác của $\angle A$ chia đôi góc đó. Đường trung tuyến kẻ từ $A$ đi đến trung điểm $M$ của $BC$. Đường cao kẻ từ $A$ là đường thẳng đi qua $A$ và vuông góc với $BC$. Đường trung trực của $BC$ đi qua $M$ và vuông góc với $BC$. Trong một tam giác bất kỳ, bốn đường thẳng này khác nhau. Trong một tam giác cân, chúng là một đường thẳng.

::: proposition prop:iso-apex-line (Một đường thẳng kẻ từ đỉnh)
Cho $AB = AC$, và cho $M$ là trung điểm của $BC$. Khi đó đường thẳng $AM$ là tia phân giác của $\angle BAC$ và vuông góc với $BC$. Vậy tia phân giác của góc ở đỉnh, đường trung tuyến kẻ từ đỉnh, đường cao kẻ từ đỉnh và đường trung trực của cạnh đáy là cùng một đường thẳng.
:::

::: proof
Câu thứ nhất là @cor:cgr-isosceles-half, đã chứng minh ở Chương 2 bằng c.c.c. Vậy $AM$ là tia phân giác của $\angle BAC$ và vuông góc với $BC$ tại trung điểm của nó. Mỗi đường trong bốn đường thẳng là duy nhất: tia phân giác theo @exr:prf-bisector-unique, đường trung tuyến theo Tiên đề 1, đường cao theo @thm:pll-perpendicular-exists và đường trung trực theo @thm:prf-perpendicular-unique. Đường thẳng $AM$ có cả bốn tính chất, nên nó là cả bốn đường thẳng.
:::

::: example ex:iso-angles (Các góc của tam giác cân)
(a) Một tam giác cân có góc ở đỉnh bằng $40^\circ$. Hai góc ở đáy bằng nhau, và ba góc có tổng bằng $180^\circ$, nên mỗi góc ở đáy bằng $\frac{180^\circ - 40^\circ}{2} = 70^\circ$.

(b) Trong $\triangle PQR$, $\angle P = 50^\circ$ và $\angle Q = 80^\circ$. Khi đó $\angle R = 180^\circ - 50^\circ - 80^\circ = 50^\circ = \angle P$. Theo @thm:iso-converse, hai cạnh đối diện với $P$ và $R$ bằng nhau: $QR = PQ$. Tam giác này cân, dù không có độ dài nào được cho.
:::

::: example ex:iso-two-column (Một chứng minh dùng mệnh đề đảo)
Giả thiết: $AB = AC$ trong $\triangle ABC$, và các điểm $D$ trên $AB$ và $E$ trên $AC$ sao cho $\angle ADE = \angle ABC$ và $\angle AED = \angle ACB$. Cần chứng minh: $AD = AE$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle ABC = \angle ACB$ | Giả thiết $AB = AC$, và @thm:cgr-base-angles |
| 2. $\angle ADE = \angle AED$ | Giả thiết, và 1 |
| 3. $AD = AE$ | 2, và @thm:iso-converse trong $\triangle ADE$ |

Chứng minh dùng định lý về hai góc ở đáy trong một tam giác và mệnh đề đảo của nó trong một tam giác khác. Cách làm này rất hay gặp.
:::

::: pitfall pit:iso-wrong-sides (Hai cạnh bằng nhau đối diện với hai góc bằng nhau)
Từ $\angle B = \angle C$ trong $\triangle ABC$, một học sinh viết “nên $AB = BC$”. Hai cạnh bằng nhau là hai cạnh đối diện với hai góc bằng nhau: $AC$ đối diện với $B$, và $AB$ đối diện với $C$. Vậy $AC = AB$. Để tìm cạnh đối diện với một góc, hãy lấy hai chữ cái không phải là đỉnh của góc đó.
:::

::: check chk:iso-converse
1. Trong $\triangle XYZ$, $\angle X = \angle Z = 72^\circ$. Hai cạnh nào bằng nhau? Tìm $\angle Y$.
2. Một tam giác cân có một góc ở đáy bằng $35^\circ$. Tìm góc ở đỉnh của nó.
3. Một tam giác có các góc $(2x)^\circ$, $(x + 35)^\circ$ và $(x + 5)^\circ$. Tìm $x$, và cho biết tam giác có cân không.
4. Trong $\triangle ABC$ có $AB = AC$, tia phân giác của $\angle A$ cắt $BC$ tại $D$, và $BC = 10$ cm. Tìm $BD$ và $\angle ADB$.
:::
