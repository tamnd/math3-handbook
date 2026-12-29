---
title: "Định lý Ceva dạng sin"
source: content/G24-olympiad-geometry/07-lengths-sines/02-lgt-sine-ceva.md
source_hash: "fbb27948"
translator: agent
reviewed_by: ""
---

Định lý Ceva kiểm tra ba đường cevian bằng ba tỉ số độ dài. Bổ đề tỉ số viết mỗi tỉ số đó qua hai sin và hai cạnh. Trong tích của ba tỉ số, các cạnh được rút gọn, và chỉ còn lại các sin.

## Định lý

::: theorem thm:lgt-sine-ceva (Định lý Ceva dạng sin) {lean="none: G24 không viết Lean; chứng minh dùng bổ đề tỉ số ba lần"}
Cho các điểm $D$, $E$, $F$ lần lượt nằm bên trong các cạnh $BC$, $CA$, $AB$ của tam giác $ABC$. Các đường cevian $AD$, $BE$, $CF$ cùng đi qua một điểm khi và chỉ khi
$$ \frac{\sin \angle BAD}{\sin \angle DAC} \cdot \frac{\sin \angle CBE}{\sin \angle EBA} \cdot \frac{\sin \angle ACF}{\sin \angle FCB} = 1 . $$ {#eq:lgt-sine-ceva}
:::

Đây là *định lý Ceva dạng sin*. Các góc được viết theo một vòng quanh tam giác, giống như các tỉ số trong @eq:cev-ceva: tại mỗi đỉnh, góc nằm về phía đỉnh tiếp theo được viết trước.

::: proof
Gọi $a$, $b$, $c$ là độ dài các cạnh như thường lệ. Theo @lem:lgt-ratio, ta có
$$ \frac{\lvert BD \rvert}{\lvert DC \rvert} = \frac{c \sin \angle BAD}{b \sin \angle DAC} , \quad \frac{\lvert CE \rvert}{\lvert EA \rvert} = \frac{a \sin \angle CBE}{c \sin \angle EBA} , \quad \frac{\lvert AF \rvert}{\lvert FB \rvert} = \frac{b \sin \angle ACF}{a \sin \angle FCB} . $$
Trong tích của chúng, các thừa số $a$, $b$, $c$ được rút gọn, nên tích của ba tỉ số là vế trái của @eq:lgt-sine-ceva. Các chân nằm bên trong các cạnh, nên mỗi tỉ số đại số đều dương và bằng tỉ số độ dài tương ứng (@prop:rax-signed-ratio). Theo @thm:cev-ceva, tích này bằng $1$ khi và chỉ khi ba đường cevian cùng đi qua một điểm hoặc song song với nhau. Nếu ba đường cevian song song với nhau thì đúng một chân nằm bên trong cạnh của tam giác (@ex:cev-positions), còn ở đây cả ba chân đều nằm bên trong. Vậy ba đường cevian không song song.
:::

Với một điểm $P$ nằm bên trong tam giác, các đường cevian đi qua $P$ có chân nằm bên trong các cạnh (@ex:cev-positions). Vậy @eq:lgt-sine-ceva đúng với $\angle BAP$, $\angle PAC$, $\angle CBP$, $\angle PBA$, $\angle ACP$, $\angle PCB$. Bây giờ cho $P$ nằm ngoài tam giác và không nằm trên đường thẳng chứa cạnh nào, và giả sử cả ba đường cevian đi qua $P$ đều có chân. Khi đó hai chân nằm ngoài các cạnh, và hai dấu trừ triệt tiêu nhau. Vậy đẳng thức vẫn đúng trong trường hợp này. Khi có chân nằm ngoài các cạnh, chiều đảo không đúng. Tích các tỉ số của các sin có thể bằng $1$ trong khi tích các tỉ số đại số bằng $-1$, chẳng hạn với ba điểm nằm trên một đường thẳng, theo định lý Menelaus. Khi có chân nằm ngoài các cạnh, hãy kiểm tra các tỉ số đại số bằng @thm:cev-ceva.

## Một phương trình, một góc

Trong bài toán mở đầu, @eq:lgt-sine-ceva cho một phương trình với ẩn $x$. Ta cần biết rằng một nghiệm tìm được là nghiệm duy nhất. Lấy dòng thứ hai của @eq:afm-addition trừ đi dòng thứ nhất, ta được công thức tích trong @exr:afm-products
$$ 2 \sin a \sin b = \cos(a - b) - \cos(a + b) . $$ {#eq:lgt-product}

::: lemma lem:lgt-one-angle (Phương trình với một góc chưa biết) {lean="none: G24 không viết Lean; chứng minh dùng công thức tích"}
Cho $0^\circ < \varphi < 180^\circ$. Trên khoảng $0^\circ < x < \varphi$, hàm số $f(x) = \sin x / \sin(\varphi - x)$ đồng biến. Vì vậy với mọi số $k$, phương trình $f(x) = k$ có nhiều nhất một nghiệm trong khoảng đó.
:::

::: proof
Cho $0^\circ < x < y < \varphi$. Các góc $x$, $y$, $\varphi - x$, $\varphi - y$ nằm giữa $0^\circ$ và $180^\circ$, nên sin của chúng đều dương. Khi đó $f(y) - f(x)$ có mẫu số dương $\sin(\varphi - y) \sin(\varphi - x)$ và tử số $N = \sin y \sin(\varphi - x) - \sin x \sin(\varphi - y)$. Theo @eq:lgt-product, ta có
$$ \begin{aligned} 2N &= \bigl( \cos(\varphi - x - y) - \cos(\varphi - x + y) \bigr) - \bigl( \cos(\varphi - x - y) - \cos(\varphi + x - y) \bigr) \\ &= 2 \sin \varphi \sin(y - x) , \end{aligned} $$
trong đó bước cuối là @eq:lgt-product với $a = \varphi$ và $b = y - x$. Ở đây $\sin \varphi > 0$ và $\sin(y - x) > 0$, nên $N > 0$ và $f(y) > f(x)$.
:::

::: example ex:lgt-opening (Bài toán mở đầu)
Giải bài toán mở đầu: tìm $x = \angle PBC$.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:lgt-opening, ta biết bốn trong sáu góc tại các đỉnh, còn hai góc kia là $x$ và $y = 80^\circ - x$. Định lý Ceva dạng sin cho một phương trình với ẩn $x$. Ta đoán nghiệm của nó từ một bảng giá trị sin, và bổ đề chứng minh rằng nghiệm đoán được là nghiệm duy nhất.

::: proof
Điểm $P$ nằm bên trong tam giác, nên theo @thm:lgt-sine-ceva, ta có
$$ \frac{\sin 10^\circ}{\sin 40^\circ} \cdot \frac{\sin x}{\sin 20^\circ} \cdot \frac{\sin 30^\circ}{\sin(80^\circ - x)} = 1 , \qquad \text{nên} \qquad \frac{\sin x}{\sin(80^\circ - x)} = \frac{\sin 40^\circ \sin 20^\circ}{\sin 10^\circ \sin 30^\circ} . $$
Ta chỉ ra rằng $x = 60^\circ$ là một nghiệm, tức là $\sin 40^\circ \sin^2 20^\circ = \sin 10^\circ \sin 30^\circ \sin 60^\circ$. Theo @eq:lgt-product, $2 \sin 20^\circ \sin 40^\circ = \cos 20^\circ - \tfrac12$. Nhân hai vế với $\sin 20^\circ$ và dùng @thm:dha-double, ta được
$$ \begin{aligned} 2 \sin 40^\circ \sin^2 20^\circ &= \tfrac12 \sin 40^\circ - \tfrac12 \sin 20^\circ \\ &= \tfrac12 \bigl( \sin(30^\circ + 10^\circ) - \sin(30^\circ - 10^\circ) \bigr) = \cos 30^\circ \sin 10^\circ . \end{aligned} $$
Bước cuối là @eq:afm-addition. Vì $\cos 30^\circ = \sin 60^\circ$ và $\tfrac12 = \sin 30^\circ$, đây chính là đẳng thức cần chứng minh. Theo @lem:lgt-one-angle với $\varphi = 80^\circ$, không có nghiệm nào khác. Vậy $\angle PBC = 60^\circ$ và $\angle PCB = 20^\circ$.
:::

Tam giác có các góc $50^\circ$, $80^\circ$ và $50^\circ$, nên $\lvert BA \rvert = \lvert BC \rvert$. Chứng minh bằng sin không cần vẽ thêm điểm nào, mà chỉ cần một đẳng thức giữa các sin.

::: check chk:lgt-sine-ceva
1. Cho tam giác nhọn $ABC$. Dùng @thm:lgt-sine-ceva để chứng minh rằng ba đường cao của nó cắt nhau tại một điểm.
2. Cho điểm $P$ nằm bên trong tam giác $ABC$ với $\angle PAB = \angle PBC = \angle PCA = \theta$. Chỉ ra rằng $\sin^3 \theta = \sin(A - \theta) \sin(B - \theta) \sin(C - \theta)$.
3. Chứng minh của @lem:lgt-one-angle dùng điều kiện $\varphi < 180^\circ$ ở đâu?
:::
