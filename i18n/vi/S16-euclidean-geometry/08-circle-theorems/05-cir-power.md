---
title: "Hai dây cung cắt nhau và phương tích của một điểm"
source: content/S16-euclidean-geometry/08-circle-theorems/05-cir-power.md
source_hash: "60bb2c75"
translator: agent
reviewed_by: ""
---

Hai dây cung của một đường tròn cắt nhau tại một điểm $P$. Mỗi dây cung bị chia thành hai đoạn. Hãy đo chúng trên vài hình vẽ: bản thân các đoạn thay đổi, nhưng tích hai đoạn của dây này luôn bằng tích hai đoạn của dây kia. Tam giác đồng dạng (Chương 6) giải thích điều này.

::: theorem thm:cir-intersecting-chords (Hai dây cung cắt nhau)
Cho $AB$ và $CD$ là hai dây cung của một đường tròn cắt nhau tại một điểm $P$, sao cho $P$ nằm giữa $A$ và $B$ và nằm giữa $C$ và $D$. Khi đó
$$PA \cdot PB = PC \cdot PD.$$
:::

@fig:cir-power (a) cho thấy hai dây cung.

::: figure fig:cir-power {fig=s16-cir-power width=1.0}
(a) Hai dây cung cắt nhau: $\triangle PAC \sim \triangle PDB$, nên $PA \cdot PB = PC \cdot PD$. (b) Hai cát tuyến kẻ từ một điểm bên ngoài: $PA \cdot PB = PC \cdot PD$. (c) Một tiếp tuyến và một cát tuyến: $PT^2 = PA \cdot PB$.
:::

::: proof
Xét hai tam giác $PAC$ và $PDB$ trong @fig:cir-power (a). Hai góc $\angle APC$ và $\angle DPB$ là hai góc đối đỉnh, nên chúng bằng nhau (@thm:prf-vertical-angles).

Hai điểm $A$ và $D$ nằm cùng phía đối với đường thẳng $BC$. Thật vậy, $A$ nằm trên tia $BP$, vì $P$ nằm giữa $A$ và $B$, và $D$ nằm trên tia $CP$, vì $P$ nằm giữa $C$ và $D$. Theo @lem:prf-ray-one-side, cả hai điểm nằm cùng phía với $P$. Vậy theo @cor:cir-same-arc, hai góc nội tiếp $\angle BAC$ và $\angle BDC$ chắn dây cung $BC$ bằng nhau, tức là $\angle PAC = \angle PDB$.

Theo trường hợp g.g (@thm:smr-aa), $\triangle PAC \sim \triangle PDB$, với $P \to P$, $A \to D$, $C \to B$. Tỉ số các cạnh tương ứng bằng nhau: $PA : PD = PC : PB$. Nhân chéo ta được $PA \cdot PB = PC \cdot PD$.
:::

::: example ex:cir-arch (Bán kính của một mái vòm)
Một mái vòm bằng đá bắc qua con đường là một phần của đường tròn. Mái vòm rộng 24 m ở mặt đất và cao 4 m ở chính giữa. Tính bán kính của nó. Gọi hai chân mái vòm là $A$ và $B$, và $M$ là trung điểm của $AB$. Đường thẳng qua $M$ vuông góc với $AB$ đi qua tâm (@thm:cir-chord-perp), và nó cắt đường tròn tại đỉnh $T$ của mái vòm và tại một điểm $S$ nằm dưới mặt đường, với $TS = 2r$. Hai dây cung $AB$ và $TS$ cắt nhau tại $M$, nên $MA \cdot MB = MT \cdot MS$, tức là $12 \cdot 12 = 4 \cdot (2r - 4)$. Vậy $2r - 4 = 36$, và $r = 20$ m.
:::

Tích này cũng xuất hiện khi điểm nằm bên ngoài đường tròn.

::: proposition prop:cir-secants (Hai cát tuyến kẻ từ một điểm)
Cho $P$ là một điểm nằm bên ngoài một đường tròn. Một đường thẳng qua $P$ cắt đường tròn tại $A$ và $B$, với $A$ nằm giữa $P$ và $B$. Một đường thẳng thứ hai qua $P$ cắt đường tròn tại $C$ và $D$, với $C$ nằm giữa $P$ và $D$. Khi đó
$$PA \cdot PB = PC \cdot PD.$$
:::

::: proof
Hai tam giác $PAD$ và $PCB$ có chung góc tại $P$. Điểm $B$ nằm khác phía với $P$ đối với đường thẳng $AC$, vì $A$ nằm giữa $P$ và $B$. Tương tự, $D$ nằm khác phía với $P$ đối với đường thẳng $AC$. Vậy $B$ và $D$ nằm cùng phía đối với đường thẳng $AC$, và theo @cor:cir-same-arc, $\angle ABC = \angle ADC$, tức là $\angle PBC = \angle PDA$. Theo trường hợp g.g, $\triangle PAD \sim \triangle PCB$, với $P \to P$, $A \to C$, $D \to B$. Vậy $PA : PC = PD : PB$, và $PA \cdot PB = PC \cdot PD$.
:::

Nếu đường thẳng thứ hai quay cho đến khi nó tiếp xúc với đường tròn thì $C$ và $D$ dồn về tiếp điểm $T$, và tích $PC \cdot PD$ trở thành $PT^2$. Định lý về góc tạo bởi tiếp tuyến và dây cung chứng minh trường hợp giới hạn này.

::: proposition prop:cir-tangent-secant (Một tiếp tuyến và một cát tuyến)
Cho $P$ là một điểm nằm bên ngoài một đường tròn, và tiếp tuyến kẻ từ $P$ tiếp xúc với đường tròn tại $T$. Cho một đường thẳng qua $P$ cắt đường tròn tại $A$ và $B$, với $A$ nằm giữa $P$ và $B$. Khi đó
$$PT^2 = PA \cdot PB.$$
:::

::: proof
Hai điểm $P$ và $B$ nằm khác phía đối với đường thẳng $TA$, vì $A$ nằm giữa chúng. Áp dụng @thm:cir-tangent-chord cho dây cung $TA$ và điểm $P$ của tiếp tuyến, ta có $\angle PTA = \angle TBA$, tức là $\angle PTA = \angle PBT$. Hai tam giác $PTA$ và $PBT$ cũng có chung góc tại $P$. Theo trường hợp g.g, $\triangle PTA \sim \triangle PBT$, với $P \to P$, $T \to B$, $A \to T$. Vậy $PT : PB = PA : PT$, và $PT^2 = PA \cdot PB$.
:::

::: example ex:cir-horizon (Đường chân trời cách bao xa?)
Từ đỉnh một ngọn tháp cao 100 m, ta có thể nhìn xa bao nhiêu trên mặt biển lặng? Coi Trái Đất là một quả cầu bán kính $R = 6371$ km, và cắt nó bằng mặt phẳng đi qua ngọn tháp và tâm. Trong mặt phẳng này, ngọn tháp đứng trên một đường tròn bán kính $R$, và tia nhìn tiếp xúc với đường tròn tại một điểm $T$ của đường chân trời. Đường thẳng đi từ đỉnh tháp $P$ qua tâm cắt đường tròn tại chân tháp $A$ và tại điểm đối diện $B$. Theo @prop:cir-tangent-secant, $PT^2 = PA \cdot PB = 0.1 \cdot (0.1 + 12\,742)$ tính theo kilômét, xấp xỉ $1274.2$. Vậy $PT \approx 35.7$ km.
:::

## Phương tích của một điểm

Trong ba kết quả của mục này, một điểm $P$ và một đường thẳng qua nó cho một tích $PA \cdot PB$, và tích này như nhau với mọi đường thẳng qua $P$. Vậy tích này chỉ phụ thuộc vào điểm và đường tròn. Bây giờ ta tính nó.

::: definition def:cir-power (Phương tích của một điểm)
Cho một đường tròn tâm $O$ bán kính $r$, và một điểm $P$. Số $OP^2 - r^2$ là **phương tích của một điểm** $P$ đối với đường tròn.
:::

Phương tích âm khi $P$ nằm bên trong đường tròn, bằng không khi $P$ nằm trên đường tròn, và dương khi $P$ nằm bên ngoài đường tròn.

::: proposition prop:cir-power (Tích chính là phương tích)
Cho $P$ là một điểm không nằm trên đường tròn tâm $O$ bán kính $r$. Nếu một đường thẳng qua $P$ cắt đường tròn tại $A$ và $B$ thì
$$PA \cdot PB = |OP^2 - r^2|.$$
Nếu $P$ nằm bên ngoài đường tròn và tiếp tuyến kẻ từ $P$ tiếp xúc với đường tròn tại $T$ thì $PT^2 = OP^2 - r^2$.
:::

::: proof
Nếu $P = O$ thì mọi dây cung qua $P$ đều là đường kính, và $PA \cdot PB = r \cdot r = r^2 = |0 - r^2|$. Ngược lại, theo tiên đề thước thẳng, đường thẳng $OP$ cắt đường tròn tại hai điểm $E$ và $F$ với $OE = OF = r$, mỗi điểm nằm về một phía của $O$. Đặt một cây thước dọc theo đường thẳng này với $O$ ở vạch 0 và $P$ ở vạch $p = OP > 0$; khi đó $E$ và $F$ ở các vạch $-r$ và $r$. Vậy
$$PE \cdot PF = |p + r| \cdot |p - r| = |p^2 - r^2| = |OP^2 - r^2|.$$
Nếu $P$ nằm bên trong đường tròn, @thm:cir-intersecting-chords cho $PA \cdot PB = PE \cdot PF$ với mọi dây cung $AB$ đi qua $P$. Nếu $P$ nằm bên ngoài, @prop:cir-secants cho kết quả như vậy với mọi cát tuyến đi qua $P$, và @prop:cir-tangent-secant cho $PT^2 = PE \cdot PF$.
:::

Với tiếp tuyến, định lý Pythagore cho một chứng minh thứ hai: tam giác $OTP$ vuông tại $T$, nên $PT^2 = OP^2 - r^2$.

::: pitfall pit:cir-power-pieces (Nhân nhầm đoạn)
Với hai cát tuyến kẻ từ một điểm $P$ bên ngoài, quy tắc nhân các khoảng cách từ $P$ đến hai điểm trên mỗi đường thẳng: $PA \cdot PB$, trong đó $PB$ là toàn bộ đoạn cát tuyến. Một lỗi hay gặp là nhân đoạn ngoài với đoạn trong, $PA \cdot AB$. Với $PA = 4$, $AB = 5$ và $PC = 3$, quy tắc đúng cho $4 \cdot 9 = 3 \cdot PD$, nên $PD = 12$ và $CD = 9$. Quy tắc sai cho $4 \cdot 5 = 3 \cdot CD$ và $CD = 20/3$, một kết quả sai. Với hai dây cung cắt nhau, cả hai đoạn đều được đo từ $P$, nên ở đó tích các đoạn là đúng.
:::

::: check chk:cir-power
1. Hai dây cung cắt nhau tại $P$, với $PA = 6$, $PB = 4$ và $PC = 3$. Tính $PD$.
2. Một cát tuyến kẻ từ $P$ cắt đường tròn tại $A$ và $B$, với $PA = 5$ và $PB = 20$. Đoạn tiếp tuyến kẻ từ $P$ dài bao nhiêu?
3. Một đường tròn có bán kính 5, và $OP = 3$. Tính phương tích của $P$, và tích $PA \cdot PB$ với một dây cung $AB$ đi qua $P$.
:::
