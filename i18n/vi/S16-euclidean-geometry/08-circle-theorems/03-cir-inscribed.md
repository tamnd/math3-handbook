---
title: "Định lý góc nội tiếp"
source: content/S16-euclidean-geometry/08-circle-theorems/03-cir-inscribed.md
source_hash: "6b29b392"
translator: agent
reviewed_by: ""
---

Hai điểm $A$ và $B$ của một đường tròn chia nó thành hai phần, mỗi phần nằm về một phía của đường thẳng $AB$. Để nói về các góc trên đường tròn, ta đặt tên cho các phần này và cho chúng một số đo.

::: definition def:cir-arc (Cung và số đo của cung)
Cho $A$ và $B$ là hai điểm của đường tròn tâm $O$. Hai điểm $A$ và $B$, cùng với các điểm của đường tròn nằm về một phía của đường thẳng $AB$, tạo thành một **cung** $AB$. Các điểm nằm ở phía kia cho cung $AB$ thứ hai.

Nếu $AB$ là một đường kính thì cả hai cung đều là nửa đường tròn, và số đo của mỗi cung là $180^\circ$. Ngược lại, cung nằm ở phía của $AB$ không chứa $O$ là cung nhỏ, có số đo $\angle AOB$, và cung nằm ở phía chứa $O$ là cung lớn, có số đo $360^\circ - \angle AOB$.
:::

Để nói rõ ta muốn nói đến cung nào trong hai cung, ta gọi tên một điểm nằm trên nó: cung $ACB$ là cung $AB$ chứa $C$. Hai cung $AB$ có số đo với tổng bằng $360^\circ$, như các góc quanh một điểm.

::: definition def:cir-inscribed-angle (Góc nội tiếp)
Cho $A$, $B$ và $C$ là ba điểm của một đường tròn. Góc $\angle ACB$ là một **góc nội tiếp**. Nó chắn cung $AB$ không chứa $C$.
:::

Góc ở tâm $\angle AOB$ và góc nội tiếp $\angle ACB$ cùng nhìn một dây cung $AB$, một góc nhìn từ tâm và một góc nhìn từ đường tròn. Định lý cho biết chúng liên hệ với nhau như thế nào.

::: theorem thm:cir-inscribed (Định lý góc nội tiếp)
Cho $A$, $B$ và $C$ là ba điểm của đường tròn tâm $O$, và giả sử $O$ không nằm trên đường thẳng $AB$.

(a) Nếu $C$ và $O$ nằm cùng phía đối với đường thẳng $AB$ thì $\angle ACB = \tfrac{1}{2} \angle AOB$.

(b) Nếu $C$ và $O$ nằm khác phía đối với đường thẳng $AB$ thì $\angle ACB = 180^\circ - \tfrac{1}{2} \angle AOB$.

Trong cả hai trường hợp, góc nội tiếp bằng nửa số đo của cung bị chắn.
:::

Câu cuối suy ra từ (a) và (b). Trong (a), góc chắn cung nằm ở phía không chứa $O$, tức là cung nhỏ, có số đo $\angle AOB$. Trong (b), nó chắn cung lớn, có số đo $360^\circ - \angle AOB$, và nửa số đo này là $180^\circ - \tfrac{1}{2}\angle AOB$.

## Chứng minh

Gọi $D$ là đầu mút thứ hai của đường kính đi qua $C$, sao cho $O$ là trung điểm của $CD$. Ta chứng minh (a) trong ba trường hợp: tâm nằm trên một cạnh của góc $\angle ACB$, nằm trong góc, hoặc nằm ngoài góc (@fig:cir-inscribed).

::: figure fig:cir-inscribed {fig=s16-cir-inscribed width=1.0}
Ba trường hợp của định lý góc nội tiếp. (a) Tâm $O$ nằm trên cạnh $CB$, và $\angle AOB$ là một góc ngoài của tam giác cân $OAC$. (b) Tâm nằm trong góc $\angle ACB$; ba tam giác cân có các góc ở đáy $x$, $y$ và $z$. (c) Tâm nằm ngoài góc; $D$ là đầu mút thứ hai của đường kính đi qua $C$.
:::

*Trường hợp 1: tâm nằm trên một cạnh của góc.* Chẳng hạn $O$ nằm trên tia $CB$. Theo @cor:cir-line-twice, đường thẳng $CB$ chỉ cắt đường tròn tại $C$ và $B$, nên $B = D$ và $O$ nằm giữa $C$ và $B$. Tam giác $OAC$ có $OA = OC$, nên $\angle OAC = \angle OCA$ theo @thm:cgr-base-angles; gọi góc này là $x$. Góc $\angle AOB$ là một góc ngoài của tam giác $OAC$ tại $O$, nên theo @cor:pll-exterior-angle, $\angle AOB = x + x = 2x$. Vì $\angle ACB = \angle ACO = x$, ta được $\angle ACB = \tfrac{1}{2}\angle AOB$.

Trường hợp 1 cho ta một sự kiện mà ta còn dùng hai lần nữa. Với mỗi điểm $X$ của đường tròn khác $C$ và $D$,
$$\angle XCD = \tfrac{1}{2} \angle XOD. \qquad (*)$$

*Trường hợp 2: tâm nằm trong góc.* Theo định nghĩa miền trong của góc, $O$ nằm cùng phía với $B$ đối với $CA$, và cùng phía với $A$ đối với $CB$. Theo giả thiết của (a), $O$ cũng nằm cùng phía với $C$ đối với $AB$. Vậy $O$ nằm trong cả ba góc của tam giác $ABC$, và Tiên đề 4 (c) chia mỗi góc thành hai phần. Các tam giác $OBC$, $OCA$ và $OAB$ là tam giác cân; gọi các góc ở đáy của chúng là $x$, $y$ và $z$, như trong @fig:cir-inscribed (b). Khi đó
$$\angle A = y + z, \qquad \angle B = z + x, \qquad \angle C = x + y.$$
Tổng các góc của tam giác $ABC$ bằng $180^\circ$ (@thm:pll-angle-sum), nên $2x + 2y + 2z = 180^\circ$ và $x + y = 90^\circ - z$. Tổng các góc của tam giác $OAB$ cho $\angle AOB = 180^\circ - 2z$. Vậy
$$\angle ACB = x + y = 90^\circ - z = \tfrac{1}{2}\angle AOB.$$

*Trường hợp 3: tâm nằm ngoài góc.* Trước hết, $A$ và $B$ nằm cùng phía đối với đường thẳng $CD$. Giả sử ngược lại. Khi đó đoạn thẳng $AB$ cắt đường thẳng $CD$ tại một điểm $Y$. Theo @lem:cir-inside, $Y$ nằm bên trong đường tròn, vì nó nằm giữa $A$ và $B$, và khi đó $Y$ nằm giữa $C$ và $D$, cũng theo @lem:cir-inside. Vậy $Y$ nằm trên tia $CO$. Nhưng $Y$ nằm giữa $A$ và $B$, nên theo @lem:prf-ray-one-side nó nằm trong góc $\angle ACB$, và mọi điểm của tia $CY$ khác $C$ cũng vậy, trong đó có điểm $O$. Điều này trái với trường hợp đang xét.

Hai góc $\angle ACD$ và $\angle BCD$ không bằng nhau, vì nếu bằng nhau thì hai tia $CA$ và $CB$ trùng nhau (Tiên đề 4 (b)). Đặt tên các điểm sao cho $\angle BCD < \angle ACD$, như trong @fig:cir-inscribed (c). Hai tia $CA$ và $CB$ nằm cùng phía đối với đường thẳng $CD$, nên theo tiên đề thước đo góc, tia $CB$ nằm trong góc $\angle ACD$, và
$$\angle ACB = \angle ACD - \angle BCD = \tfrac{1}{2}\angle AOD - \tfrac{1}{2}\angle BOD,$$
theo $(*)$. Tương tự, $\angle BOD < \angle AOD$, và $A$, $B$ nằm cùng phía đối với đường thẳng $OD$, chính là đường thẳng $CD$. Vậy tia $OB$ nằm trong góc $\angle AOD$, và $\angle AOD - \angle BOD = \angle AOB$. Điều này cho $\angle ACB = \tfrac{1}{2}\angle AOB$, và (a) đã được chứng minh.

*Phần (b).* Bây giờ $C$ và $O$ nằm khác phía đối với đường thẳng $AB$, như trong @fig:cir-far-side. Theo Tiên đề 3, đoạn thẳng $CO$ cắt đường thẳng $AB$ tại một điểm $X$. Vì $X$ nằm giữa $C$ và $O$ nên $OX < OC = r$, do đó $X$ nằm bên trong đường tròn, và theo @lem:cir-inside nó nằm giữa $A$ và $B$. Vậy $X$ nằm trong góc $\angle ACB$ và trong góc $\angle AOB$. Điểm $D$ nằm trên tia $CX$, chính là tia $CO$, nên $D$ cũng nằm trong $\angle ACB$, và theo $(*)$
$$\angle ACB = \angle ACD + \angle DCB = \tfrac{1}{2}\angle AOD + \tfrac{1}{2}\angle DOB.$$
Tia $OD$ là tia đối của tia $OC$, và $X$ nằm trên $OC$. Vậy $\angle AOD$ và $\angle AOX$ là hai góc kề bù, $\angle DOB$ và $\angle XOB$ cũng vậy. Do đó
$$\angle AOD + \angle DOB = (180^\circ - \angle AOX) + (180^\circ - \angle XOB) = 360^\circ - \angle AOB,$$
và $\angle ACB = 180^\circ - \tfrac{1}{2}\angle AOB$.

::: figure fig:cir-far-side {fig=s16-cir-far-side width=0.42}
Phần (b): $C$ và $O$ nằm khác phía đối với $AB$. Đoạn thẳng $CO$ cắt $AB$ tại $X$, và $\angle ACB = \tfrac{1}{2}\angle AOD + \tfrac{1}{2}\angle DOB$.
:::

::: pitfall pit:cir-one-case (Chứng minh cho một hình vẽ)
Nhiều sách chứng minh định lý góc nội tiếp bằng hình vẽ của Trường hợp 2 rồi dừng ở đó. Các tam giác cân của Trường hợp 2 không dùng được trong Trường hợp 3: tâm không nằm trong tam giác $ABC$, và các góc của tam giác không phải là tổng của các góc ở đáy. Một chứng minh rút ra từ một hình vẽ chỉ bao quát các vị trí của hình vẽ đó. Trước khi kết thúc một chứng minh, hãy tự hỏi các điểm có thể nằm theo một thứ tự khác hay không, như ở @pit:cgr-all-isosceles.
:::

## Hai hệ quả

Khi $O$ nằm trên đường thẳng $AB$, dây cung $AB$ là một đường kính, và định lý không áp dụng được. Trường hợp này có kết quả riêng. Euclid đưa nó vào Quyển III, Mệnh đề 31, và nó thường được gọi là định lý Thales về góc chắn nửa đường tròn.

::: corollary cor:cir-semicircle (Góc nội tiếp chắn nửa đường tròn)
(a) Nếu $AB$ là một đường kính của đường tròn và $C$ là một điểm khác của đường tròn thì $\angle ACB = 90^\circ$.

(b) Ngược lại, nếu $\angle ACB = 90^\circ$ thì $C$ nằm trên đường tròn đường kính $AB$.
:::

@fig:cir-same-arc (b) minh họa phần (a), và @fig:cir-same-arc (a) minh họa hệ quả tiếp theo.

::: figure fig:cir-same-arc {fig=s16-cir-same-arc width=0.85}
(a) Các góc tại $C$ và $D$ cùng chắn cung $AB$, nên chúng bằng nhau. (b) Góc nội tiếp chắn nửa đường tròn: $AB$ là một đường kính, và $\angle ACB = 90^\circ$.
:::

::: proof
(a) Tâm $O$ là trung điểm của $AB$, nên nó nằm trong góc $\angle ACB$, và $\angle ACB = \angle ACO + \angle OCB$ (@fig:cir-same-arc (b)). Các tam giác $OAC$ và $OBC$ là tam giác cân, nên $\angle ACO = \angle A$ và $\angle OCB = \angle B$. Vậy $\angle ACB = \angle A + \angle B$. Cùng với tổng các góc $\angle A + \angle B + \angle ACB = 180^\circ$, ta được $2\angle ACB = 180^\circ$.

(b) Gọi $M$ là trung điểm của $AB$. Theo tiên đề thước thẳng, có một điểm $E$ trên tia đối của tia $MC$ với $ME = MC$. Hai đường chéo $AB$ và $CE$ của tứ giác $ACBE$ cắt nhau tại trung điểm $M$ của mỗi đường, nên nó là hình bình hành theo @thm:pgm-tests (c). Một hình bình hành có một góc vuông thì có bốn góc vuông, theo @thm:pgm-properties, nên $ACBE$ là hình chữ nhật. Theo @thm:pgm-rectangle-rhombus (a), hai đường chéo của nó bằng nhau, $CE = AB$. Vậy $MC = \tfrac{1}{2}CE = \tfrac{1}{2}AB = MA$, và $C$ nằm trên đường tròn tâm $M$ bán kính $MA$.
:::

Phần (b) nói rằng trung điểm cạnh huyền của một tam giác vuông cách đều ba đỉnh. Một người thợ mộc kiểm tra một vết cắt hình bán nguyệt bằng một chiếc ê ke. Góc vuông của ê ke đặt vào vết cắt, với hai cạnh đi qua hai đầu của vết cắt. Theo phần (b), đỉnh góc vuông khi đó nằm trên đường tròn nhận hai đầu vết cắt làm đường kính. Nếu đỉnh góc vuông chạm vào đường cong ở mọi chỗ thì vết cắt đúng là một nửa đường tròn.

::: corollary cor:cir-same-arc (Các góc cùng chắn một cung)
Cho $A$, $B$, $C$ và $D$ là bốn điểm của một đường tròn, với $C$ và $D$ nằm cùng phía đối với đường thẳng $AB$. Khi đó $\angle ACB = \angle ADB$.
:::

::: proof
Nếu $AB$ là một đường kính thì cả hai góc đều bằng $90^\circ$, theo @cor:cir-semicircle. Ngược lại, nếu $C$ và $D$ nằm cùng phía với $O$ thì cả hai góc đều bằng $\tfrac{1}{2}\angle AOB$, theo @thm:cir-inscribed (a). Nếu chúng nằm ở phía kia thì cả hai góc đều bằng $180^\circ - \tfrac{1}{2}\angle AOB$, theo @thm:cir-inscribed (b).
:::

Điều này trả lời câu hỏi ở đầu chương. Trong @fig:cir-opening, các điểm $C_1$, $C_2$ và $C_3$ nằm về một phía của $AB$, nên chúng nhìn $AB$ dưới cùng một góc. Điểm $D$ nằm ở phía kia, và góc của nó bằng $180^\circ$ trừ đi góc của chúng.

::: example ex:cir-angles (Tính góc)
Trong đường tròn tâm $O$, dây cung $AB$ có $\angle AOB = 100^\circ$. Một điểm $C$ trên cung lớn cho $\angle ACB = 50^\circ$, và một điểm $D$ trên cung nhỏ cho $\angle ADB = 180^\circ - 50^\circ = 130^\circ$. Theo chiều ngược lại: nếu một góc nội tiếp có đỉnh trên cung nhỏ của dây cung $PQ$ bằng $35^\circ$ thì góc ở tâm của $PQ$ bằng $70^\circ$.
:::

::: check chk:cir-inscribed
1. Dây cung $AB$ có góc ở tâm $\angle AOB = 140^\circ$. Tính $\angle ACB$ khi $C$ nằm trên cung lớn, và khi $C$ nằm trên cung nhỏ.
2. $AB$ là một đường kính, $C$ nằm trên đường tròn, và $\angle CAB = 34^\circ$. Tính $\angle ABC$.
3. Trong Trường hợp 3 của chứng minh, vì sao ta không dùng được ba tam giác cân của Trường hợp 2?
:::
