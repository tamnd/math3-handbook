---
title: Đường ngắn nhất đến một đường thẳng
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/04-iso-shortest.md
source_hash: "be462e22"
translator: agent
reviewed_by: ""
---

Bạn đứng ở một điểm $P$ trên một cánh đồng, và một con đường thẳng $\ell$ chạy ngang qua. Đường nào ngắn nhất để đi đến con đường? Ai cũng đi vuông góc với con đường. Mục này chứng minh rằng lựa chọn đó là đúng, và dùng kết quả này để định nghĩa khoảng cách từ một điểm đến một đường thẳng. Sau đó mục này chứng minh một trường hợp bằng nhau của tam giác vuông mà ta cần trong phần còn lại của chương.

Với một điểm $P$ và một đường thẳng $\ell$, có đúng một đường thẳng qua $P$ vuông góc với $\ell$: theo @thm:pll-perpendicular-exists khi $P$ không nằm trên $\ell$, và theo @thm:prf-perpendicular-unique khi $P$ nằm trên $\ell$.

::: definition def:iso-foot (Chân đường vuông góc)
Cho $P$ là một điểm không nằm trên đường thẳng $\ell$. Đường thẳng qua $P$ vuông góc với $\ell$ cắt $\ell$ tại một điểm $F$, gọi là **chân đường vuông góc** kẻ từ $P$ đến $\ell$. Nếu $P$ nằm trên $\ell$ thì chân đường vuông góc của nó là chính $P$.
:::

Trong @fig:iso-shortest, $F$ là chân đường vuông góc kẻ từ $P$, và $Q$ là một điểm khác của $\ell$.

::: figure fig:iso-shortest {fig=s16-iso-shortest width=0.55}
$F$ là chân đường vuông góc kẻ từ $P$ đến $\ell$. Với mỗi điểm $Q$ khác của $\ell$, tam giác $PFQ$ có một góc vuông tại $F$, nên $PQ > PF$.
:::

::: theorem thm:iso-shortest (Đoạn vuông góc là đoạn ngắn nhất)
Cho $P$ là một điểm không nằm trên đường thẳng $\ell$, và $F$ là chân đường vuông góc kẻ từ $P$ đến $\ell$. Khi đó $PQ > PF$ với mọi điểm $Q \ne F$ của $\ell$.
:::

::: proof
Cho $Q \ne F$ là một điểm của $\ell$, như trong @fig:iso-shortest. Ba điểm $P$, $F$ và $Q$ không thẳng hàng, vì đường thẳng $PF$ chỉ cắt $\ell$ tại $F$ (@thm:prf-lines-meet-once). Trong $\triangle PFQ$, góc tại $F$ là góc vuông, nên $PQ$ là cạnh huyền, và theo @cor:iso-longest-side, $PQ > PF$.
:::

Vậy trong mọi đoạn thẳng nối $P$ với một điểm của $\ell$, đoạn $PF$ là ngắn nhất, và nó là đoạn ngắn nhất duy nhất. Điều này cho phép ta đưa ra một định nghĩa.

::: definition def:iso-distance-to-line (Khoảng cách từ một điểm đến một đường thẳng)
**Khoảng cách từ một điểm đến một đường thẳng**, từ điểm $P$ đến đường thẳng $\ell$, là độ dài $PF$, trong đó $F$ là chân đường vuông góc kẻ từ $P$ đến $\ell$. Ta cũng gọi nó là khoảng cách từ $P$ đến $\ell$. Khoảng cách này bằng 0 khi $P$ nằm trên $\ell$.
:::

::: example ex:iso-road (Con đường và cánh đồng)
Một ngôi nhà $P$ cách một con đường thẳng 120 m, đo dọc theo đường vuông góc $PF$. Theo @thm:iso-shortest, một lối đi từ $P$ đến điểm $Q$ của con đường, cách $F$ 50 m, dài hơn 120 m. Theo định lý Pythagore (S12), nó dài $\sqrt{120^2 + 50^2} = 130$ m. Chương 7 chứng minh định lý Pythagore từ các tiên đề của ta; ở đây ta chỉ cần biết rằng lối đi đó dài hơn.
:::

::: pitfall pit:iso-slanted-distance (Đo dọc theo một đoạn xiên)
Khoảng cách từ một điểm đến một đường thẳng được đo dọc theo đường vuông góc. Một học sinh đo khoảng cách từ $P$ đến $\ell$ dọc theo một đoạn xiên $PQ$ sẽ được một số quá lớn, theo @thm:iso-shortest. Tương tự, khoảng cách giữa hai đường thẳng song song được đo dọc theo một đường vuông góc chung. Chiều cao của một tam giác được đo dọc theo đường vuông góc kẻ từ một đỉnh đến đường thẳng chứa cạnh đối diện, không phải dọc theo một cạnh.
:::

## Hai tam giác vuông có cạnh huyền bằng nhau

Hai cạnh và một góc không xen giữa chúng không phải lúc nào cũng xác định một tam giác: c.c.g không phải là một trường hợp bằng nhau (@pit:cgr-ssa). Có một ngoại lệ quan trọng. Khi góc đó là góc vuông, cạnh đối diện với nó là cạnh huyền, và các dữ kiện xác định tam giác.

::: theorem thm:iso-rhs (Góc vuông, cạnh huyền, cạnh góc vuông)
Cho $ABC$ và $DEF$ là hai tam giác có góc vuông tại $C$ và $F$. Nếu $AB = DE$ và $AC = DF$ thì $\triangle ABC \cong \triangle DEF$, với $A \leftrightarrow D$, $B \leftrightarrow E$, $C \leftrightarrow F$.
:::

Trường hợp này gọi là trường hợp cạnh huyền-cạnh góc vuông: một góc vuông, cạnh huyền và một cạnh góc vuông. @fig:iso-rhs cho thấy phép dựng trong chứng minh của nó.

::: figure fig:iso-rhs {fig=s16-iso-rhs width=0.85}
(a) Tam giác vuông $ABC$. (b) Tam giác vuông $DEF$, với $DE = AB$ và $DF = AC$. Điểm $G$ trên tia đối của tia $FE$ có $FG = CB$, nên $\triangle DFG$ là một bản sao của $\triangle ACB$, và $\triangle DEG$ cân.
:::

::: proof
Trên tia đối của tia $FE$, chọn điểm $G$ với $FG = CB$ (Tiên đề 2), như trong @fig:iso-rhs. Hai góc $\angle DFE$ và $\angle DFG$ là hai góc kề bù, và $\angle DFE = 90^\circ$, nên $\angle DFG = 90^\circ$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $DF = AC$, $\angle DFG = \angle ACB$, $FG = CB$ | Giả thiết, cả hai góc đều là góc vuông, và cách chọn $G$ |
| 2. $\triangle DFG \cong \triangle ACB$ | 1, và c.g.c (@def:cgr-axiom-sas) |
| 3. $DG = AB = DE$ | 2, và giả thiết $AB = DE$ |
| 4. $\angle G = \angle E$ | 3, và @thm:cgr-base-angles trong $\triangle DEG$ |
| 5. $\triangle DFG \cong \triangle DFE$ | 4, các góc vuông tại $F$, và $DG = DE$: g.g.c (@thm:pll-aas) |
| 6. $\triangle ABC \cong \triangle DEF$ | 2 và 5, với $A \leftrightarrow D$, $C \leftrightarrow F$, $B \leftrightarrow G \leftrightarrow E$ |
:::

Hàng 5 dùng trường hợp g.g.c của Chương 3: hai góc, $\angle G$ và góc vuông, và cạnh $DG$ đối diện với góc vuông. Khi Chương 7 đã chứng minh định lý Pythagore, ta có một chứng minh thứ hai cho trường hợp cạnh huyền-cạnh góc vuông: hai cạnh thứ ba là $\sqrt{AB^2 - AC^2}$ và $\sqrt{DE^2 - DF^2}$, nên chúng bằng nhau, và c.c.c cho ta hai tam giác bằng nhau.

::: example ex:iso-rhs-use (Hai khoảng cách bằng nhau từ một điểm)
Hai điểm $F$ và $G$ của đường thẳng $\ell$ cách đều một điểm $P$ không nằm trên $\ell$: $PF = PG$. Gọi $H$ là chân đường vuông góc kẻ từ $P$. Khi đó $\triangle PHF$ và $\triangle PHG$ có góc vuông tại $H$, cạnh huyền bằng nhau $PF = PG$, và cạnh chung $PH$. Theo @thm:iso-rhs, chúng bằng nhau, nên $HF = HG$. Chân đường vuông góc là trung điểm của $FG$.
:::

::: check chk:iso-shortest
1. Một điểm $P$ cách đường thẳng $\ell$ 5 cm. Một đoạn thẳng từ $P$ đến một điểm của $\ell$ có thể dài 4 cm không? Có thể có hai đoạn thẳng khác nhau từ $P$ đến $\ell$ cùng dài 5 cm không?
2. Hai tam giác vuông có cạnh huyền 13 cm, và mỗi tam giác có một cạnh góc vuông 5 cm. Chúng có bằng nhau không? Hãy gọi tên trường hợp bằng nhau.
3. Hai tam giác vuông có các cạnh góc vuông 5 cm và 12 cm, và 12 cm và 5 cm. Chúng có bằng nhau không? Hãy gọi tên trường hợp bằng nhau.
:::
