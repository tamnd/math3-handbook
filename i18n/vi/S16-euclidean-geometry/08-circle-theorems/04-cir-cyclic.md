---
title: "Tứ giác nội tiếp"
source: content/S16-euclidean-geometry/08-circle-theorems/04-cir-cyclic.md
source_hash: "573df91b"
translator: agent
reviewed_by: ""
---

Theo @prop:cir-three-points, ba đỉnh của mỗi tam giác nằm trên một đường tròn. Bốn điểm thì không nhất thiết: đường tròn đi qua ba điểm có thể không đi qua điểm thứ tư. Một tứ giác có bốn đỉnh cùng nằm trên một đường tròn thì có một tính chất đặc biệt.

::: definition def:cir-cyclic (Tứ giác nội tiếp)
Một **tứ giác nội tiếp** là một tứ giác lồi có bốn đỉnh cùng nằm trên một đường tròn.
:::

::: theorem thm:cir-cyclic (Các góc đối của tứ giác nội tiếp)
Trong tứ giác nội tiếp $ABCD$, tổng hai góc đối bằng $180^\circ$:
$$\angle A + \angle C = 180^\circ \quad \text{và} \quad \angle B + \angle D = 180^\circ.$$
:::

@fig:cir-cyclic (a) cho thấy một tứ giác nội tiếp với các góc của nó tại $A$ và $C$.

::: figure fig:cir-cyclic {fig=s16-cir-cyclic width=0.85}
(a) Một tứ giác nội tiếp $ABCD$: $\angle A + \angle C = 180^\circ$. (b) Chứng minh định lý đảo. Đường tròn đi qua $A$, $B$ và $D$ cắt đường thẳng $AC$ tại điểm thứ hai $C'$, và $C$ nằm bên ngoài đường tròn. Khi đó $\angle BC'D > \angle BCD$.
:::

::: proof
Tứ giác là tứ giác lồi, nên theo @lem:pgm-diagonals hai đỉnh $A$ và $C$ nằm khác phía đối với đường thẳng $BD$. Nếu tâm $O$ nằm trên đường thẳng $BD$ thì $BD$ là một đường kính, và $\angle A = \angle C = 90^\circ$ theo @cor:cir-semicircle. Ngược lại, $O$ nằm cùng phía với một trong hai đỉnh; đặt tên các đỉnh sao cho đó là phía của $C$. Theo @thm:cir-inscribed, $\angle C = \angle BCD = \tfrac{1}{2}\angle BOD$ và $\angle A = \angle BAD = 180^\circ - \tfrac{1}{2}\angle BOD$. Vậy $\angle A + \angle C = 180^\circ$. Tổng bốn góc của một tứ giác lồi bằng $360^\circ$ (@thm:pll-polygon-sum), nên ta cũng có $\angle B + \angle D = 180^\circ$.
:::

Chứng minh chỉ dùng một sự kiện về $A$ và $C$: chúng là hai điểm của đường tròn nằm khác phía đối với đường thẳng $BD$. Vậy với hai điểm bất kỳ như thế, $\angle BAD + \angle BCD = 180^\circ$. Một cách phát biểu khác của định lý: góc ngoài của một tứ giác nội tiếp bằng góc trong tại đỉnh đối diện. Thật vậy, góc ngoài tại $A$ bằng $180^\circ - \angle A$, và số đo này bằng $\angle C$.

Định lý đảo là một dấu hiệu để nhận biết bốn điểm cùng nằm trên một đường tròn.

::: theorem thm:cir-cyclic-converse (Dấu hiệu nhận biết tứ giác nội tiếp)
Nếu một tứ giác lồi $ABCD$ có $\angle A + \angle C = 180^\circ$ thì nó là tứ giác nội tiếp.
:::

::: proof
Gọi $O$ là tâm của đường tròn đi qua $A$, $B$ và $D$ (@prop:cir-three-points). Ta chứng minh $C$ nằm trên đường tròn này. Theo @lem:pgm-diagonals, hai đường chéo cắt nhau tại một điểm $M$ nằm giữa $A$ và $C$, và nằm giữa $B$ và $D$. Theo @lem:cir-inside, $M$ nằm bên trong đường tròn. Vậy đường thẳng $AC$ là một cát tuyến (@prop:cir-line-distance), và nó cắt đường tròn tại $A$ và tại một điểm thứ hai $C'$, với $M$ nằm giữa $A$ và $C'$. Hai điểm $C$ và $C'$ cùng nằm trên tia gốc $M$ đối với tia $MA$, nên theo @lem:prf-ray-one-side chúng nằm khác phía với $A$ đối với đường thẳng $BD$.

Hai điểm $A$ và $C'$ nằm trên đường tròn và nằm khác phía đối với đường thẳng $BD$, nên như trong chứng minh của @thm:cir-cyclic, $\angle BC'D = 180^\circ - \angle A = \angle BCD$.

Giả sử $C \ne C'$. Hai điểm cùng nằm trên một tia gốc $M$, nên một trong hai điểm nằm giữa $M$ và điểm kia. Chẳng hạn $C'$ nằm giữa $M$ và $C$, như trong @fig:cir-cyclic (b). Góc $\angle BC'M$ là một góc ngoài của tam giác $BC'C$, nên theo @thm:pll-exterior-inequality nó lớn hơn góc trong không kề với nó là $\angle BCC'$. Tương tự, $\angle DC'M > \angle DCC'$. Điểm $M$ nằm giữa $B$ và $D$, nên nó nằm trong cả hai góc $\angle BC'D$ và $\angle BCD$. Cộng lại ta được
$$\angle BC'D = \angle BC'M + \angle MC'D > \angle BCM + \angle MCD = \angle BCD.$$
Điều này mâu thuẫn với $\angle BC'D = \angle BCD$. Nếu $C$ nằm giữa $M$ và $C'$ thì lập luận tương tự, với $C$ và $C'$ đổi chỗ cho nhau, cho $\angle BCD > \angle BC'D$, cũng là một mâu thuẫn. Vậy $C = C'$, và $C$ nằm trên đường tròn.
:::

::: example ex:cir-rectangle-cyclic (Những tứ giác nào là tứ giác nội tiếp)
Hình chữ nhật có $\angle A + \angle C = 90^\circ + 90^\circ = 180^\circ$, nên theo @thm:cir-cyclic-converse nó là tứ giác nội tiếp. Đường tròn của nó có tâm là giao điểm của hai đường chéo. Một hình thoi không phải hình vuông có $\angle A = \angle C \ne 90^\circ$, nên $\angle A + \angle C \ne 180^\circ$, và theo @thm:cir-cyclic nó không phải là tứ giác nội tiếp. Một hình bình hành là tứ giác nội tiếp chỉ khi nó là hình chữ nhật (@exr:cir-parallelogram).
:::

## Góc tạo bởi tiếp tuyến và dây cung

Cho một điểm $B$ của đường tròn di chuyển dần về một điểm cố định $A$. Đường thẳng $AB$ quay, và nó tiến dần đến tiếp tuyến tại $A$. Vậy ta có thể đoán rằng góc giữa tiếp tuyến tại $A$ và dây cung $AB$ cũng giống như một góc nội tiếp chắn $AB$. Dự đoán này đúng.

::: theorem thm:cir-tangent-chord (Góc tạo bởi tiếp tuyến và dây cung)
Cho $AB$ là một dây cung của một đường tròn và $T$ là một điểm của tiếp tuyến tại $A$ khác $A$. Cho $C$ là một điểm của đường tròn nằm khác phía với $T$ đối với đường thẳng $AB$. Khi đó $\angle TAB = \angle ACB$.
:::

@fig:cir-tangent-chord cho thấy hai góc bằng nhau.

::: figure fig:cir-tangent-chord {fig=s16-cir-tangent-chord width=0.5}
Tiếp tuyến tại $A$ và dây cung $AB$ tạo thành góc $\angle TAB$. Góc này bằng góc nội tiếp $\angle ACB$ ở phía bên kia của $AB$. Cả hai đều bằng $90^\circ - z$, với $z$ là một góc ở đáy của tam giác cân $OAB$.
:::

::: proof
Theo @thm:cir-tangent-radius, $\angle TAO = 90^\circ$. Theo @rem:cir-one-side, $B$ và $O$ nằm cùng phía đối với tiếp tuyến.

Nếu $AB$ là một đường kính thì $\angle TAB = 90^\circ$, và $\angle ACB = 90^\circ$ theo @cor:cir-semicircle.

Ngược lại, tam giác $OAB$ là tam giác cân; gọi $z$ là góc ở đáy của nó, sao cho $\angle OAB = z$ và $\angle AOB = 180^\circ - 2z$.

Giả sử $O$ nằm cùng phía với $C$ đối với $AB$, như trong @fig:cir-tangent-chord. Hai tia $AB$ và $AO$ nằm cùng phía đối với tiếp tuyến, nên một trong hai tia nằm trong góc mà tia kia tạo với $AT$. Nếu tia $AO$ nằm trong $\angle TAB$ thì $O$ sẽ nằm cùng phía với $T$ đối với $AB$. Vậy tia $AB$ nằm trong $\angle TAO$, và $\angle TAB = 90^\circ - z$. Theo @thm:cir-inscribed (a), $\angle ACB = \tfrac{1}{2}(180^\circ - 2z) = 90^\circ - z$.

Giả sử $O$ nằm cùng phía với $T$ đối với $AB$. Khi đó $O$ nằm trong góc $\angle TAB$: nó nằm cùng phía với $T$ đối với $AB$, và cùng phía với $B$ đối với tiếp tuyến. Vậy $\angle TAB = 90^\circ + z$. Theo @thm:cir-inscribed (b), $\angle ACB = 180^\circ - \tfrac{1}{2}(180^\circ - 2z) = 90^\circ + z$.

Trong mỗi trường hợp, $\angle TAB = \angle ACB$.
:::

Euclid chứng minh định lý này ở Quyển III, Mệnh đề 32. Nói theo ngôn ngữ cung: góc tạo bởi tiếp tuyến và dây cung bằng nửa số đo của cung bị chắn.

::: check chk:cir-cyclic
1. Trong tứ giác nội tiếp $ABCD$, $\angle A = 75^\circ$ và $\angle B = 110^\circ$. Tính $\angle C$ và $\angle D$.
2. Một hình cánh diều $ABCD$ có $AB = AD$, $CB = CD$, và các góc vuông tại $B$ và $D$. Nó có phải là tứ giác nội tiếp không?
3. Tiếp tuyến tại $A$ tạo với dây cung $AB$ một góc $40^\circ$. Tính góc nội tiếp chắn $AB$ có đỉnh ở phía bên kia của dây cung so với góc này, và góc nội tiếp có đỉnh ở cùng phía.
:::
