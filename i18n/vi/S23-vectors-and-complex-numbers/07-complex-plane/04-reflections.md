---
title: Số phức liên hợp là một phép đối xứng, và phép quay đầu tiên
source: content/S23-vectors-and-complex-numbers/07-complex-plane/04-reflections.md
source_hash: "382fd6c2"
translator: agent
reviewed_by: ""
---

## Ba ảnh của một số

Số phức liên hợp của $z = a + bi$ là $\overline{z} = a - bi$. Điểm $(a, b)$ được biến thành điểm $(a, -b)$, nên $\overline{z}$ là ảnh đối xứng của $z$ qua trục thực. Tương tự, $-z = -a - bi$ là điểm $(-a, -b)$, ảnh của $z$ qua phép quay nửa vòng quanh 0. Còn $-\overline{z} = -a + bi$ là ảnh đối xứng của $z$ qua trục ảo (@fig:plane-reflections).

::: figure fig:plane-reflections {fig=s23-plane-reflections width=0.62}
Số $z = 3 + 2i$ và ba ảnh của nó. Số liên hợp $\overline{z}$ là ảnh đối xứng qua trục thực, $-\overline{z}$ là ảnh đối xứng qua trục ảo, và $-z$ là ảnh qua phép quay nửa vòng quanh 0. Bốn điểm này là bốn đỉnh của một hình chữ nhật có tâm 0.
:::

Hình vẽ giải thích các quy tắc của số phức liên hợp ở Chương 6. Phép đối xứng giữ nguyên khoảng cách, nên $|\overline{z}| = |z|$. Các điểm đứng yên qua phép đối xứng là các điểm nằm trên trục đối xứng: $\overline{z} = z$ khi và chỉ khi $z$ là số thực (@prop:cx-conj-rules (d)). Tương tự, $\overline{z} = -z$ khi và chỉ khi $z$ nằm trên trục ảo. Trung điểm của $z$ và $\overline{z}$ là $\frac{z + \overline{z}}{2} = \operatorname{Re} z$, một điểm nằm trên trục đối xứng.

## Các cặp số liên hợp

Theo @thm:cx-quadratic, một phương trình bậc hai với hệ số thực và $D < 0$ có hai nghiệm là hai số phức liên hợp. Trong mặt phẳng, hai nghiệm này đối xứng với nhau qua trục thực. @fig:plane-root-pairs theo dõi các nghiệm của $z^2 - 2z + c = 0$ khi $c$ tăng dần. Tổng hai nghiệm luôn bằng 2, nên trung điểm của chúng luôn là 1. Với $c < 1$, hai nghiệm là $1 \pm \sqrt{1 - c}$ nằm trên trục thực, và chúng tiến lại gần nhau. Với $c = 1$, chúng gặp nhau tại 1. Với $c > 1$, chúng là $1 \pm i\sqrt{c - 1}$, và chúng rời trục thực, một đi lên và một đi xuống, thành một cặp điểm đối xứng.

::: figure fig:plane-root-pairs {fig=s23-plane-root-pairs width=0.5}
Hai nghiệm của $z^2 - 2z + c = 0$ với $c = -3, 0, 1, 2, 5, 10$. Với $c < 1$, chúng nằm trên trục thực; với $c = 1$, chúng gặp nhau tại 1; với $c > 1$, chúng là hai số liên hợp nằm trên đường thẳng $\operatorname{Re} z = 1$. Các nhãn ghi ở các nghiệm phía trên; mỗi nghiệm phía dưới là ảnh đối xứng của nghiệm phía trên tương ứng.
:::

## Phép nhân với $i$ là phép quay một phần tư vòng

Nhân $z = a + bi$ với $i$:
$$ iz = ai + bi^2 = -b + ai. $$
Điểm $(a, b)$ được biến thành điểm $(-b, a)$. Ở Chương 3 ta đã thấy vectơ $(-b, a)$ là vectơ $(a, b)$ quay một góc $90^\circ$ ngược chiều kim đồng hồ.

::: proposition prop:plane-i-turn (Phép nhân với $i$)
Với mỗi số phức $z$, điểm $iz$ là ảnh của điểm $z$ qua phép quay quanh 0 một góc $90^\circ$ ngược chiều kim đồng hồ. Điểm $-z$ là ảnh của $z$ qua phép quay một góc $180^\circ$, còn $-iz$ là ảnh của $z$ qua phép quay một góc $90^\circ$ cùng chiều kim đồng hồ.
:::

::: proof
Với $z = a + bi$, ta có $iz = -b + ai$, tức là điểm $(-b, a)$. @sec:angle cho thấy $(-b, a)$ là $(a, b)$ quay một góc $90^\circ$ ngược chiều kim đồng hồ. Khi đó $-z = i(iz)$ là $z$ quay hai lần, mỗi lần $90^\circ$, tức là quay $180^\circ$, còn $-iz = i(-z)$ là $z$ quay $270^\circ$ ngược chiều kim đồng hồ, tức là quay $90^\circ$ cùng chiều kim đồng hồ.
:::

::: lean prop:plane-i-turn
:::

Kiểm tra bằng @rem:plane-dot: $\overline{z} \cdot iz = i|z|^2$ là số thuần ảo, nên mũi tên của $z$ và mũi tên của $iz$ vuông góc với nhau (@fig:plane-turn (a)), và $|iz| = |i|\,|z| = |z|$.

::: figure fig:plane-turn {fig=s23-plane-turn width=0.85}
(a) Mũi tên của $iz = -b + ai$ là mũi tên của $z = a + bi$ quay một góc $90^\circ$ quanh 0. (b) Nhân mỗi điểm của hình $H$ với $i$: hình quay một góc $90^\circ$. Bốn phép quay một phần tư vòng đưa hình về chỗ cũ, vì $i^4 = 1$.
:::

Bây giờ quy tắc $i^2 = -1$ đã có một hình ảnh. Phép nhân với $-1$ là phép quay nửa vòng của mặt phẳng, và phép nhân với $i$ là phép quay một phần tư vòng. Hai phép quay một phần tư vòng cho một phép quay nửa vòng (@fig:plane-opening). Điều bí ẩn ở Chương 6 là một số trên trục số có bình phương bằng $-1$. Trên trục số không có số như vậy, nhưng trong mặt phẳng thì có, chỉ cách trục số một bước.

Nếu ta nhân mỗi điểm của một hình với $i$, cả hình quay một góc $90^\circ$ quanh 0 (@fig:plane-turn (b)). Phép quay quanh một điểm $c$ khác cũng dễ: điểm $z$ được biến thành $c + i(z - c)$, vì $z - c$ là mũi tên từ $c$ đến $z$.

::: example ex:plane-square
Các điểm $A = 1 + i$ và $B = 4 + 2i$ là hai đỉnh kề nhau của hình vuông $ABCD$, các đỉnh theo thứ tự ngược chiều kim đồng hồ. Tìm $C$ và $D$.

Mũi tên từ $A$ đến $B$ là $B - A = 3 + i$. Mũi tên từ $B$ đến $C$ là mũi tên này quay một góc $90^\circ$ ngược chiều kim đồng hồ, tức là $i(3 + i) = -1 + 3i$. Vậy
$$ C = B + (-1 + 3i) = 3 + 5i, \qquad D = A + (-1 + 3i) = 4i. $$
Kiểm tra: $|C - B| = |-1 + 3i| = \sqrt{10} = |B - A|$, và trung điểm của hai đường chéo đều là $\frac{A + C}{2} = 2 + 3i = \frac{B + D}{2}$.
:::

Chương 8 cho thấy phép nhân với một số phức bất kỳ khác 0 vừa quay vừa co giãn mặt phẳng. Góc quay là [[argument>|acgumen]] của số đó, và hệ số co giãn là môđun của nó. Từ đó ta đi đến [[polar-form>|dạng lượng giác]] của một số phức.

::: check chk:plane-reflections
1. Cho $z = -2 + 5i$. Tìm $\overline{z}$, $-z$, $iz$, và ảnh đối xứng của $z$ qua trục ảo.
2. Nhân các đỉnh $0$, $1$, $1 + i$ và $i$ của một hình vuông với $i$. Vẽ hình vuông và ảnh của nó.
3. Quay $5$ quanh $2$ một góc $90^\circ$ ngược chiều kim đồng hồ, bạn được điểm nào?
:::
