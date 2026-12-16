---
title: "Tâm đường tròn nội tiếp"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/03-ctr-incentre.md
source_hash: "6440b117"
translator: agent
reviewed_by: ""
---

Một bác nông dân có một thửa ruộng hình tam giác và muốn đào trong đó một cái ao tròn lớn nhất có thể. Tâm của một cái ao như vậy phải cách đều ba cạnh. Theo định lý đường phân giác ở Chương 4 (@thm:iso-angle-bisector), một điểm cách đều hai cạnh nằm trên tia phân giác của góc tạo bởi hai cạnh đó. Vậy ta hỏi ba đường phân giác của một tam giác có cùng đi qua một điểm hay không (@fig:ctr-incentre). Chương 4 đã bắt đầu chứng minh này ở @ex:iso-incentre-preview, và còn để ngỏ một bước: điều kiện về chân đường vuông góc ở phần (b) của định lý.

::: theorem thm:ctr-incentre (Ba đường phân giác đồng quy)
Các tia phân giác của ba góc của tam giác $ABC$ cùng đi qua một điểm $I$ nằm bên trong tam giác. Chân $X$, $Y$, $Z$ của các đường vuông góc kẻ từ $I$ đến các đường thẳng $BC$, $CA$, $AB$ nằm trên các cạnh $BC$, $CA$, $AB$, và $IX = IY = IZ$.
:::

::: figure fig:ctr-incentre {fig=s16-ctr-incentre width=0.57}
Các tia phân giác của các góc, vẽ nét đứt, cùng đi qua $I$. Chân $X$, $Y$, $Z$ của các đường vuông góc kẻ từ $I$ nằm trên các cạnh, và đường tròn tâm $I$ đi qua chúng tiếp xúc với mỗi cạnh tại một điểm.
:::

::: proof
Một tam giác có nhiều nhất một góc không nhọn (@cor:pll-one-obtuse). Ta đặt tên các đỉnh sao cho $\angle A < 90^\circ$. Việc này không làm mất tính tổng quát, vì khẳng định như nhau với mọi cách đặt tên.

Tia phân giác của $\angle B$ là một tia nằm trong góc $\angle ABC$, nên nó cắt cạnh $AC$ tại một điểm $D$ nằm giữa $A$ và $C$ (@lem:ctr-crossbar). Tương tự, tia phân giác của $\angle C$ cắt cạnh $AB$ tại một điểm $E$ nằm giữa $A$ và $B$. Theo @lem:ctr-cevians-cross, hai đoạn thẳng $BD$ và $CE$ cắt nhau tại một điểm $I$ nằm trong góc $\angle BAC$, nằm giữa $B$ và $D$ và nằm giữa $C$ và $E$.

Điểm $I$ nằm trên tia phân giác của $\angle B$ và $I \ne B$. Theo @thm:iso-angle-bisector (a), chân $Z$ nằm trên tia $BA$, chân $X$ nằm trên tia $BC$, và $IZ = IX$. Tương tự, tại đỉnh $C$, chân $X$ nằm trên tia $CB$, chân $Y$ nằm trên tia $CA$, và $IX = IY$. Vậy $IY = IZ$.

Bây giờ xét đỉnh $A$. Điểm $I$ nằm trong góc $\angle BAC$, và $\angle BAC < 90^\circ$. Theo @exr:iso-feet-on-arms, các chân $Z$ và $Y$ nằm trên các tia $AB$ và $AC$ và khác $A$. Đây là các điều kiện của @thm:iso-angle-bisector (b), và $IY = IZ$, nên $I$ nằm trên tia phân giác của $\angle A$.

Cuối cùng, $X$ nằm trên tia $BC$ và trên tia $CB$, nên nó nằm trên đoạn thẳng $BC$. Tương tự, $Y$ nằm trên cạnh $CA$ và $Z$ nằm trên cạnh $AB$. Điểm $I$ nằm giữa $B$ và $D$, nên nó nằm cùng phía với $A$ đối với $BC$ (@lem:prf-ray-one-side), và tương tự với hai cạnh còn lại: $I$ nằm bên trong tam giác.
:::

Bước đặt tên trong chứng minh là chỗ ta dùng nhận xét của Chương 4 (@rem:iso-feet). Với một góc tù, chân các đường vuông góc kẻ từ một điểm nằm trong góc có thể rơi ra ngoài các cạnh của góc. Trong một tam giác, hai trong ba góc là góc nhọn, và chứng minh chỉ áp dụng phần (b) tại một góc nhọn.

::: definition def:ctr-incentre (Tâm đường tròn nội tiếp và đường tròn nội tiếp)
Điểm $I$ của @thm:ctr-incentre là **tâm đường tròn nội tiếp** của tam giác $ABC$. Đường tròn tâm $I$ bán kính $r = IX$ là **đường tròn nội tiếp** của tam giác, và $r$ là bán kính đường tròn nội tiếp.
:::

Đường tròn nội tiếp tiếp xúc với mỗi cạnh tại một điểm, và phần còn lại của cạnh nằm bên ngoài nó. Xét cạnh $BC$. Điểm $X$ của nó nằm trên đường tròn. Với mọi điểm $P$ khác của đường thẳng $BC$, ta có $IP > IX$ theo @thm:iso-shortest, nên $P$ nằm bên ngoài đường tròn. Vậy đường thẳng $BC$ cắt đường tròn nội tiếp tại đúng một điểm: nó là một tiếp tuyến của đường tròn (@def:cir-tangent). Đường tròn nội tiếp trả lời câu hỏi của bác nông dân: không có đường tròn nào lớn hơn nằm vừa trong tam giác (@exr:ctr-largest-circle).

## Bán kính đường tròn nội tiếp và diện tích

Tâm đường tròn nội tiếp chia tam giác thành ba tam giác $IBC$, $ICA$ và $IAB$. Mỗi tam giác có chiều cao $r$ ứng với một cạnh của $ABC$, vì các chân $X$, $Y$, $Z$ nằm trên các cạnh. Đặt $a = BC$, $b = CA$ và $c = AB$. Diện tích của $ABC$ bằng tổng ba diện tích đó (S7; Chương 10 chứng minh điều này từ các tiên đề diện tích), nên
$$ \operatorname{area}(ABC) = \tfrac{1}{2} a r + \tfrac{1}{2} b r + \tfrac{1}{2} c r = \tfrac{1}{2} (a + b + c)\, r . $$
Với nửa chu vi $s = \tfrac{1}{2}(a + b + c)$, công thức này trở thành $\operatorname{area}(ABC) = r s$.

::: example ex:ctr-inradius (Bán kính đường tròn nội tiếp của một tam giác vuông)
Tam giác có các cạnh 3, 4 và 5 cm có góc vuông xen giữa hai cạnh 3 và 4, nên diện tích của nó là $\tfrac{1}{2} \cdot 3 \cdot 4 = 6\ \text{cm}^2$. Nửa chu vi của nó là $s = 6$ cm, nên $r = 6 / 6 = 1$ cm. Đường tròn nội tiếp có đường kính 2 cm.
:::

::: example ex:ctr-angle-bic (Góc tại tâm đường tròn nội tiếp)
Trong tam giác $ABC$, cho $\angle A = 50^\circ$. Trong tam giác $IBC$, các góc tại $B$ và $C$ là $\tfrac{1}{2} \angle B$ và $\tfrac{1}{2} \angle C$, nên
$$ \angle BIC = 180^\circ - \tfrac{1}{2} (\angle B + \angle C) = 180^\circ - \tfrac{1}{2} (180^\circ - 50^\circ) = 115^\circ . $$
Với mọi tam giác, các bước tương tự cho $\angle BIC = 90^\circ + \tfrac{1}{2} \angle A$.
:::

::: check chk:ctr-incentre
1. Một tam giác có diện tích $30\ \text{cm}^2$ và chu vi 30 cm. Tính bán kính đường tròn nội tiếp của nó.
2. Trong chứng minh của @thm:ctr-incentre, vì sao ta chọn đỉnh $A$ sao cho $\angle A < 90^\circ$?
3. Nếu $\angle A = 80^\circ$, tính $\angle BIC$.
4. Đường tròn nội tiếp và đường tròn ngoại tiếp của một tam giác: đường nào đi qua các đỉnh, và đường nào tiếp xúc với các cạnh?
:::
