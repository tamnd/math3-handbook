---
title: Tia phân giác là một quỹ tích
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/06-iso-angle-bisector.md
source_hash: "6bde5333"
translator: agent
reviewed_by: ""
---

Đường trung trực là quỹ tích các điểm cách đều hai điểm. Bây giờ ta thay hai điểm bằng hai đường thẳng. Những điểm nào cách đều hai cạnh của một góc? Câu trả lời là *tia phân giác* (S12, và @exr:prf-bisector-unique): tia $OD$ nằm trong $\angle AOB$ với $\angle AOD = \angle DOB$. Khoảng cách đến một đường thẳng được đo dọc theo đường vuông góc, như trong @def:iso-distance-to-line, nên chứng minh dùng các tam giác vuông, như trong @fig:iso-angle-bisector.

::: figure fig:iso-angle-bisector {fig=s16-iso-angle-bisector width=0.6}
Tia $OD$ là tia phân giác của $\angle AOB$. Điểm $P$ trên tia này có chân đường vuông góc $F$ trên $OA$ và $G$ trên $OB$. Hai tam giác vuông $OFP$ và $OGP$ có chung cạnh huyền $OP$, nên chúng bằng nhau, và $PF = PG$.
:::

::: theorem thm:iso-angle-bisector (Định lý tia phân giác)
Cho $\angle AOB$ là một góc, và $P \ne O$ là một điểm. Gọi $F$ và $G$ là chân các đường vuông góc kẻ từ $P$ đến các đường thẳng $OA$ và $OB$.

(a) Nếu $P$ nằm trên tia phân giác của $\angle AOB$ thì $F$ nằm trên tia $OA$, $G$ nằm trên tia $OB$, và $PF = PG$.

(b) Nếu $P$ nằm trong $\angle AOB$, hai chân $F$ và $G$ nằm trên các tia $OA$ và $OB$ và khác $O$, và $PF = PG$, thì $P$ nằm trên tia phân giác của $\angle AOB$.
:::

::: proof
(a) Cho $P$ nằm trên tia phân giác, như trong @fig:iso-angle-bisector. Khi đó $\angle AOP = \frac{1}{2}\angle AOB < 90^\circ$. Trước hết ta chứng minh rằng $F$ nằm trên tia $OA$ và $F \ne O$. Nếu $F = O$ thì $\angle AOP = 90^\circ$, điều này sai. Nếu $F$ nằm trên tia đối của tia $OA$ thì $\angle POF = 180^\circ - \angle AOP > 90^\circ$ (hai góc kề bù), và $\triangle POF$ có một góc vuông tại $F$ và một góc tù tại $O$, trái với định lý tổng ba góc (@thm:pll-angle-sum). Vậy $F$ nằm trên tia $OA$, và $\angle POF = \angle AOP$. Tương tự, $G$ nằm trên tia $OB$, và $\angle POG = \angle BOP$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle POF = \angle POG$ | cả hai đều bằng $\frac{1}{2}\angle AOB$ |
| 2. $\angle PFO = \angle PGO = 90^\circ$ | $F$ và $G$ là chân các đường vuông góc |
| 3. $OP = OP$ | cùng một đoạn thẳng, đối diện với các góc vuông |
| 4. $\triangle POF \cong \triangle POG$ | 1, 2, 3 và g.g.c (@thm:pll-aas) |
| 5. $PF = PG$ | 4 |

(b) Bây giờ cho $P$ nằm trong góc với $PF = PG$ và các chân nằm trên hai cạnh của góc.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle PFO = \angle PGO = 90^\circ$ | $F$ và $G$ là chân các đường vuông góc |
| 2. $OP = OP$, $PF = PG$ | cùng một cạnh huyền, và giả thiết |
| 3. $\triangle OFP \cong \triangle OGP$ | 1, 2 và cạnh huyền-cạnh góc vuông (@thm:iso-rhs) |
| 4. $\angle FOP = \angle GOP$ | 3 |
| 5. $\angle AOP = \angle POB$ | 4, vì $F$ nằm trên tia $OA$ và $G$ nằm trên tia $OB$ |
| 6. Tia $OP$ là tia phân giác | 5, $P$ nằm trong góc, và @exr:prf-bisector-unique |
:::

Vậy bên trong một góc, tia phân giác là quỹ tích các điểm cách đều hai đường thẳng chứa hai cạnh của góc. Chứng minh của (b) dùng việc các chân đường vuông góc rơi trên hai cạnh. Nhận xét sau xét các điểm còn lại.

::: remark rem:iso-feet (Khi nào các chân rơi trên hai cạnh)
Điều kiện về các chân trong (b) làm cho chứng minh ngắn gọn. Nếu $\angle AOB \le 90^\circ$ và $P$ nằm trong góc thì cả hai chân đều nằm trên hai cạnh; @exr:iso-feet-on-arms yêu cầu chứng minh điều này. Với một góc tù, lấy $P$ nằm trong góc, gần cạnh $OA$. Khi đó chân $F$ của nó nằm trên cạnh $OA$, nhưng chân $G$ của nó trên đường thẳng $OB$ có thể rơi trên tia đối của tia $OB$, và bước 5 trong chứng minh của (b) không còn đúng.

Một điểm như vậy không bao giờ cách đều hai đường thẳng, nên (b) cũng đúng khi không có điều kiện đó. Giả sử $PF = PG$. Các bước 1 đến 4 vẫn đúng, và $\angle FOP = \angle GOP$. Ở đây $\angle FOP = \angle AOP$, nhưng $\angle GOP$ là góc kề bù của $\angle POB$. Vậy $\angle AOP + \angle POB = 180^\circ$. Điều này sai, vì tổng đó bằng $\angle AOB < 180^\circ$. Nếu $G$ là điểm $O$ thì $PG = OP$ là cạnh huyền của tam giác vuông $OFP$, nên ta cũng có $PG \ne PF$.
:::

Nếu ta đo khoảng cách đến toàn bộ các đường thẳng $OA$ và $OB$, không phải đến các tia, thì quỹ tích lớn hơn. Hai đường thẳng cắt nhau tại $O$ tạo thành bốn góc, và các điểm cách đều hai đường thẳng là các điểm của hai đường thẳng chia đôi bốn góc này. Hai đường phân giác này vuông góc với nhau, vì nửa một góc cộng với nửa góc bù của nó bằng $90^\circ$.

::: example ex:iso-bisector-distance (Một điểm trên tia phân giác của góc 60 độ)
Cho $\angle AOB = 60^\circ$, và $P$ nằm trên tia phân giác của nó với $OP = 10$ cm. Theo (a), các chân $F$ và $G$ nằm trên hai cạnh, và $PF = PG$. Tam giác $OFP$ có góc $30^\circ$ tại $O$, $90^\circ$ tại $F$, và do đó $60^\circ$ tại $P$. Nó là một nửa của tam giác đều có cạnh $OP$, như trong @pit:iso-proportional, nên $PF = \frac{1}{2} OP = 5$ cm. Vậy $P$ cách mỗi cạnh 5 cm.
:::

::: example ex:iso-bisector-two-column (Một chứng minh dùng định lý tia phân giác)
Trong $\triangle ABC$, tia phân giác của $\angle A$ cắt $BC$ tại $D$, và $AB = AC$. Gọi $F$ và $G$ là chân các đường vuông góc kẻ từ $D$ đến $AB$ và $AC$. Ta chứng minh rằng $BF = CG$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $DF = DG$ | $D$ nằm trên tia phân giác của $\angle A$: @thm:iso-angle-bisector (a) |
| 2. $BD = CD$ | tia phân giác kẻ từ đỉnh đi qua trung điểm của cạnh đáy: @prop:iso-apex-line |
| 3. $\angle DFB = \angle DGC = 90^\circ$ | $F$ và $G$ là chân các đường vuông góc |
| 4. $\triangle DFB \cong \triangle DGC$ | 1, 2, 3 và cạnh huyền-cạnh góc vuông (@thm:iso-rhs) |
| 5. $BF = CG$ | 4 |
:::

::: example ex:iso-incentre-preview (Ba tia phân giác của một tam giác)
Trong $\triangle ABC$, cho các tia phân giác của $\angle B$ và $\angle C$ cắt nhau tại $I$. Theo (a), $I$ cách đều hai đường thẳng $BA$ và $BC$, và cách đều hai đường thẳng $CB$ và $CA$. Vậy $I$ cách đều hai đường thẳng $AB$ và $AC$. Chương 9 kiểm tra điều kiện về các chân và kết luận theo (b) rằng $I$ cũng nằm trên tia phân giác của $\angle A$. Điểm $I$ là tâm của đường tròn tiếp xúc với ba cạnh.
:::

::: check chk:iso-angle-bisector
1. $P$ nằm trên tia phân giác của $\angle AOB$ và cách đường thẳng $OA$ 4 cm. Nó cách đường thẳng $OB$ bao xa?
2. Bên trong $\angle AOB = 70^\circ$, một điểm $P$ cách mỗi cạnh 3 cm. $\angle AOP$ bằng bao nhiêu?
3. Tại sao chứng minh của (a) cần định lý tổng ba góc của Chương 3?
:::
