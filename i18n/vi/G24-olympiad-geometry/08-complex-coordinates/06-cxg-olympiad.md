---
title: "Hai bài toán Olympic"
source: content/G24-olympiad-geometry/08-complex-coordinates/06-cxg-olympiad.md
source_hash: "75e64297"
translator: agent
reviewed_by: ""
---

Trong bài toán thứ nhất, số phức biến mười hai điểm thành một phép tính. Trong bài toán thứ hai, số phức không có lợi gì, và ta nói rõ vì sao.

## Mười hai điểm của một hình vuông

::: example ex:cxg-imo1977 (IMO 1977, Bài 1)
Cho hình vuông $ABCD$ và các tam giác đều $ABK$, $BCL$, $CDM$, $DAN$ nằm bên trong hình vuông. Xét trung điểm của bốn đoạn thẳng $KL$, $LM$, $MN$, $NK$ và của tám đoạn thẳng $AK$, $BK$, $BL$, $CL$, $CM$, $DM$, $DN$, $AN$. Chứng minh rằng chúng là mười hai đỉnh của một đa giác đều.

*Từ hình vẽ đến ý tưởng.* Hình vẽ không thay đổi khi ta quay nó một góc $90^\circ$ quanh tâm. Phép quay góc $90^\circ$ là phép nhân với $i$. Vậy nếu ta tìm được ba trong các trung điểm thì các phép quay cho chín điểm còn lại.

::: proof
Một phép tịnh tiến, một phép quay, một phép vị tự và một phép đối xứng không làm thay đổi điều phải chứng minh. Vì vậy ta có thể đặt tâm của hình vuông tại 0 và lấy $a = 1$, $b = i$, $c = -1$, $d = -i$. Khi đó các đỉnh chạy ngược chiều kim đồng hồ, và phần bên trong của hình vuông nằm bên trái đường đi $A \to B$. Vậy $A$, $B$, $K$ chạy ngược chiều kim đồng hồ, và @prop:cxg-equilateral (a) cho $a + \omega b + \omega^2 k = 0$. Nhân với $\omega$ và dùng $\omega^3 = 1$, ta được
$$ k = -\omega a - \omega^2 b = -\omega - \omega^2 i = -t(1 + i), \qquad t = \frac{\sqrt3 - 1}{2} . $$
Áp dụng cũng quy tắc này cho $B$, $C$, $L$, ta được $l = -\omega b - \omega^2 c = i(-\omega a - \omega^2 b) = ik$, vì $b = ia$ và $c = ib$. Theo cùng cách đó, $m = ik\,i = -k$ và $n = -ik$.

Bây giờ xét trung điểm của $KL$, $AK$ và $BK$. Vì $(1 + i)^2 = 2i$ nên
$$ \frac{k + l}{2} = \frac{(1 + i)k}{2} = -ti = t e^{i270^\circ} . $$
Tiếp theo, $(1 + k)/2 = \bigl((3 - \sqrt3) - (\sqrt3 - 1)i\bigr)/4$. Phần thực của nó bằng $\sqrt3$ lần số đối của phần ảo, và bình phương môđun của nó là $(16 - 8\sqrt3)/16 = t^2$. Vậy $(a + k)/2 = te^{-i30^\circ} = te^{i330^\circ}$. Theo cùng cách đó, $(b + k)/2 = \bigl(-(\sqrt3 - 1) + (3 - \sqrt3)i\bigr)/4 = te^{i120^\circ}$.

Phép nhân với $i^j$ cộng thêm $90^\circ j$ vào acgumen. Các trung điểm của $LM$, $MN$, $NK$ lần lượt bằng $i$, $i^2$, $i^3$ nhân với trung điểm của $KL$. Tương tự, các trung điểm của $BL$, $CM$, $DN$ có được từ trung điểm của $AK$, và các trung điểm của $CL$, $DM$, $AN$ có được từ trung điểm của $BK$. Vậy mười hai trung điểm là $t e^{i\varphi}$ với các góc $\varphi$ sau:

| Từ | $j = 0$ | $j = 1$ | $j = 2$ | $j = 3$ |
|---|---|---|---|---|
| $KL$, $LM$, $MN$, $NK$ | $270^\circ$ | $0^\circ$ | $90^\circ$ | $180^\circ$ |
| $AK$, $BL$, $CM$, $DN$ | $330^\circ$ | $60^\circ$ | $150^\circ$ | $240^\circ$ |
| $BK$, $CL$, $DM$, $AN$ | $120^\circ$ | $210^\circ$ | $300^\circ$ | $30^\circ$ |

Đây là mười hai bội của $30^\circ$, mỗi bội xuất hiện một lần. Vậy các trung điểm là các điểm $t e^{i30^\circ j}$ với $j = 0, 1, \dots, 11$. Theo @eq:uni-polygon với $n = 12$, tâm 0 và đỉnh $t$, chúng là các đỉnh của một đa giác đều mười hai cạnh (@fig:cxg-imo1977).
:::
:::

::: figure fig:cxg-imo1977 {fig=g24-cxg-imo1977 width=0.6}
Hình vuông $ABCD$ với các tam giác đều bên trong và mười hai trung điểm. Chúng là các đỉnh của một đa giác đều có tâm $O$ và bán kính $t = (\sqrt3 - 1)/2$, khi nửa đường chéo của hình vuông bằng 1.
:::

Ở đây tính đối xứng đã làm giúp ta chín trong mười hai trường hợp.

## Tỉ số của các góc

::: example ex:cxg-imo2020 (IMO 2020, Bài 1)
Cho điểm $P$ nằm bên trong tứ giác lồi $ABCD$ với
$$ \angle PAD : \angle PBA : \angle DPA = 1 : 2 : 3 = \angle CBP : \angle BAP : \angle BPC . $$
Chứng minh rằng ba đường thẳng sau cắt nhau tại một điểm: các đường phân giác trong của hai góc $\angle ADP$ và $\angle PCB$, và đường trung trực của đoạn thẳng $AB$.

*Từ hình vẽ đến ý tưởng.* Góc $\angle PBA$ là một góc nội tiếp trong đường tròn ngoại tiếp tam giác $ABP$. Gọi $O$ là tâm của đường tròn này. Hai lần góc $\angle PBA$ bằng góc ở tâm $O$ chắn cùng một cung. Mà $O$ nằm trên đường trung trực của $AB$. Vì vậy ta phỏng đoán rằng $O$ là điểm chung, và $O$ là điểm chính giữa của một cung $AP$ của đường tròn $APD$.

::: proof
Đặt $\alpha = \angle PAD$ và $\beta = \angle CBP$. Khi đó $\angle PBA = 2\alpha$ và $\angle DPA = 3\alpha$, còn $\angle BAP = 2\beta$ và $\angle BPC = 3\beta$. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABP$. Ta chứng minh rằng $O$ nằm trên đường phân giác của $\angle ADP$.

Các góc của tam giác $APD$ là $\alpha$, $3\alpha$ và $\angle ADP = 180^\circ - 4\alpha$. Vậy $4\alpha < 180^\circ$, và $\angle ABP = 2\alpha < 90^\circ$. Nếu $O$ nằm trên $AP$ thì góc tại $B$ bằng $90^\circ$ theo @cor:cir-semicircle. Nếu $O$ và $B$ nằm khác phía đối với $AP$ thì góc này bằng $180^\circ - \frac12\angle AOP > 90^\circ$ theo @thm:cir-inscribed (b). Vậy $O$ và $B$ nằm cùng phía đối với $AP$, và $\angle AOP = 2\angle ABP = 4\alpha$ theo @thm:cir-inscribed (a).

Điểm $P$ nằm bên trong tứ giác lồi, nên nó nằm bên trong góc $\angle DAB$. Vậy $B$ và $D$ nằm khác phía đối với đường thẳng $AP$, và $O$ và $D$ cũng vậy. Theo @lem:dan-orientation (b), hai bộ ba $A, O, P$ và $A, D, P$ chạy ngược chiều nhau. Đặt $s = 1$ nếu $A$, $O$, $P$ chạy theo chiều kim đồng hồ, và $s = -1$ nếu không. Theo @prop:dan-signed, ta có
$$ \measuredangle AOP \equiv 4s\alpha, \qquad \measuredangle ADP \equiv -s(180^\circ - 4\alpha) \equiv 4s\alpha . $$
Cả $O$ và $D$ đều không nằm trên đường thẳng $AP$, nên $A$, $O$, $P$, $D$ cùng nằm trên một đường tròn theo @thm:dan-concyclic. Trên đường tròn này, $O$ nằm trên đường trung trực của $AP$, vì $\lvert OA \rvert = \lvert OP \rvert$. Hơn nữa, $O$ nằm khác phía với $D$ đối với $AP$. Theo @thm:cyq-arc-midpoint cho tam giác $DAP$, điểm $O$ nằm trên đường phân giác của góc tại $D$.

Ta lặp lại lập luận này sau khi đổi vai trò của $A$ và $B$ và lấy $C$ thay cho $D$. Khi đó ta dùng tam giác $BPC$ với các góc $\beta$, $3\beta$ và $180^\circ - 4\beta$, và góc nhọn $\angle BAP = 2\beta$. Kết quả là $O$ nằm trên đường phân giác của $\angle PCB$. Cuối cùng, $\lvert OA \rvert = \lvert OB \rvert$, nên $O$ nằm trên đường trung trực của $AB$. Vậy cả ba đường thẳng đều đi qua $O$.
:::
:::

Bây giờ hãy thử giải lại bài toán này bằng số phức. Lấy đường tròn $ABP$ làm đường tròn đơn vị, nên $o = 0$, và sau một phép quay và, nếu cần, một phép đối xứng, ta đặt $a = e^{-2i\alpha}$ và $p = e^{2i\alpha}$. Khi đó đường thẳng $AP$ là đường thẳng đứng $x = \cos 2\alpha$. Điểm $B$ nằm trên cung ở bên trái đường thẳng này, và $D$ nằm ở bên phải. Tia từ $A$ đến $D$ là ảnh của tia $AP$ qua phép quay góc $\alpha$ theo chiều kim đồng hồ, và tia từ $P$ đến $D$ là ảnh của tia $PA$ qua phép quay góc $3\alpha$ ngược chiều kim đồng hồ. Vậy $d - a = s\,ie^{-i\alpha}$ và $d - p = -r\,ie^{3i\alpha}$ với $r, s > 0$ nào đó. Với các điểm $A$, $P$, $O$, $D$, số trong @thm:cxg-concyclic là
$$ k = \frac{(o - a)(d - p)}{(o - p)(d - a)} = \frac{a}{p}\cdot\frac{-r\,ie^{3i\alpha}}{s\,ie^{-i\alpha}} = e^{-4i\alpha}\Bigl(-\frac{r}{s}\Bigr)e^{4i\alpha} = -\frac{r}{s} . $$
Đây là số thực, nên bốn điểm cùng nằm trên một đường tròn, và phần còn lại như trước.

Cách này dùng được, nhưng để đặt $a$ và $p$, ta đã cần góc ở tâm $4\alpha$ và phía của $B$, và để viết $d$, ta đã cần phía của $D$. Đó chính là công việc của đoạn thứ hai trong chứng minh bằng góc và của phần đầu đoạn thứ ba. Số $k$ chỉ phát biểu lại dòng có $\measuredangle AOP$ và $\measuredangle ADP$. Cách đặt này cũng chỉ hợp với đường phân giác tại $D$, và đường phân giác tại $C$ cần một cách đặt thứ hai. Tỉ số của các góc là dấu hiệu cho thấy không nên dùng số phức (@sec:cxg-choice), và bài toán này cho thấy điều đó.

::: check chk:cxg-olympiad
1. Trong @ex:cxg-imo1977, tìm bán kính $t$ khi hình vuông có cạnh bằng 2.
2. Trong @ex:cxg-imo2020, vì sao góc $\angle PAD$ không thể bằng $50^\circ$?
:::
