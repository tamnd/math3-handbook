---
title: Hai góc ở đáy của tam giác cân
source: content/S16-euclidean-geometry/02-congruent-triangles/03-cgr-base-angles.md
source_hash: "b5a3a412"
translator: agent
reviewed_by: ""
---

Một tam giác cân có hai cạnh bằng nhau. Cho $ABC$ là một tam giác có $AB = AC$. Cạnh thứ ba $BC$ gọi là cạnh đáy, và $A$ là đỉnh. Hai góc $\angle B$ và $\angle C$ ở hai đầu cạnh đáy là các **góc ở đáy**. Hình vẽ gợi ý rằng chúng bằng nhau, và S12 đã tìm ra điều này bằng cách gấp tam giác theo một đường thẳng đi qua $A$. Sau đây là một chứng minh từ các tiên đề.

::: theorem thm:cgr-base-angles (Hai góc ở đáy)
Trong tam giác $ABC$ có $AB = AC$, hai góc ở đáy bằng nhau: $\angle B = \angle C$.
:::

Chứng minh so sánh tam giác với chính nó. Đọc tam giác một lần là $ABC$ và một lần là $ACB$, như trong @fig:cgr-base-angles. Phép tương ứng là $A \to A$, $B \to C$ và $C \to B$.

::: figure fig:cgr-base-angles {fig=s16-cgr-base-angles width=0.68}
(a) Một tam giác có $AB = AC$. (b) Cùng tam giác đó, được lật lại và đọc là $ACB$. Phép tương ứng $A \to A$, $B \to C$, $C \to B$ cho hai tam giác bằng nhau, nên hai góc ở đáy bằng nhau.
:::

::: proof
| Khẳng định | Lý do |
| --- | --- |
| 1. $AB = AC$ | giả thiết |
| 2. $\angle BAC = \angle CAB$ | cùng một góc, đọc theo thứ tự ngược lại |
| 3. $AC = AB$ | giả thiết |
| 4. $\triangle ABC \cong \triangle ACB$ | c.g.c, @def:cgr-axiom-sas, với 1, 2 và 3 |
| 5. $\angle ABC = \angle ACB$ | các yếu tố tương ứng của 4: $B \to C$ |
:::

Chứng minh này có thể trông như một mẹo. c.g.c nói về hai tam giác, mà ở đây chỉ có một. Nhưng định nghĩa hai tam giác bằng nhau (@def:cgr-congruent) nói về một phép tương ứng giữa các đỉnh, và không có gì trong đó đòi hỏi hai tam giác khác nhau. Phép tương ứng $A \to A$, $B \to C$, $C \to B$ của tam giác với chính nó là một phép tương ứng hợp lệ, và c.g.c áp dụng được cho nó. Chứng minh này là của Pappus ở Alexandria, cách đây hơn 1500 năm. Chứng minh của chính Euclid dài hơn; phần ghi chú của chương này mô tả nó.

Hai sự kiện suy ra ngay. Một tam giác đều có ba cạnh bằng nhau, nên nó cân theo ba cách.

::: corollary cor:cgr-equilateral (Tam giác đều)
Ba góc của một tam giác đều bằng nhau.
:::

::: proof
Cho $AB = BC = CA$. Từ $AB = AC$, @thm:cgr-base-angles cho $\angle B = \angle C$. Từ $BA = BC$, cùng định lý đó với đỉnh $B$ cho $\angle A = \angle C$. Vậy cả ba góc bằng nhau.
:::

Còn mệnh đề đảo thì sao? Mệnh đề đảo của @thm:cgr-base-angles nói: nếu $\angle B = \angle C$ thì $AB = AC$. Nó cũng đúng. Chứng minh của nó cần trường hợp g.c.g ở mục sau, và Chương 4 đưa ra chứng minh đó.

Ví dụ tiếp theo dùng định lý này cùng với phần nói về hai góc kề bù của tiên đề thước đo góc, @def:prf-axiom-protractor: hai góc tạo thành một đường thẳng có tổng bằng $180^\circ$.

::: example ex:cgr-extended
Cho $ABC$ là một tam giác có $AB = AC$. Kéo dài $AB$ về phía $B$ đến một điểm $D$, và kéo dài $AC$ về phía $C$ đến một điểm $E$, với $BD = CE$. Ta chứng minh rằng $\angle DBC = \angle ECB$ và $DC = EB$. Hãy vẽ hình trước khi đọc tiếp.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle ABC = \angle ACB$ | hai góc ở đáy, @thm:cgr-base-angles |
| 2. $\angle DBC = 180^\circ - \angle ABC$ | $A$, $B$, $D$ thẳng hàng: hai góc kề bù, @def:prf-axiom-protractor |
| 3. $\angle ECB = 180^\circ - \angle ACB$ | $A$, $C$, $E$ thẳng hàng: hai góc kề bù |
| 4. $\angle DBC = \angle ECB$ | 1, 2 và 3 |
| 5. $BD = CE$ | giả thiết |
| 6. $BC = CB$ | cùng một đoạn thẳng |
| 7. $\triangle DBC \cong \triangle ECB$ | c.g.c, với 5, 4 và 6 |
| 8. $DC = EB$ | các yếu tố tương ứng của 7 |

Ở hàng 7, phép tương ứng là $D \to E$, $B \to C$, $C \to B$. Góc tại $B$ xen giữa $DB$ và $BC$, và góc tại $C$ xen giữa $EC$ và $CB$, như c.g.c đòi hỏi.
:::

Hai góc $\angle DBC$ và $\angle ECB$ ở phía dưới cạnh đáy bằng nhau. Euclid chứng minh điều này cùng với định lý về hai góc ở đáy, trong mệnh đề thứ năm của quyển thứ nhất [@heath1908].

::: check chk:cgr-base-angles
1. Trong tam giác $PQR$, ta biết $PQ = PR$. Hai góc nào bằng nhau? Cạnh nào là cạnh đáy?
2. Trong tam giác $ABC$ có $AB = AC = 7$ cm, $BC = 4$ cm và $\angle B = 73^\circ$, $\angle C$ bằng bao nhiêu?
3. Trong chứng minh của @thm:cgr-base-angles, vì sao ta không thể viết $\triangle ABC \cong \triangle ABC$ ở hàng 4 mà vẫn được cùng kết quả?
:::
