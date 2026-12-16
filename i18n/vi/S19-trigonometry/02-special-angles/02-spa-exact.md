---
title: "Tính toán với giá trị chính xác"
source: content/S19-trigonometry/02-special-angles/02-spa-exact.md
source_hash: "8a99ae0e"
translator: agent
reviewed_by: ""
---

Một số như $\frac{\sqrt3}{2}$ là chính xác, còn một số như 0,8660 là đã làm tròn. Trong mục này, ta tính toán với các giá trị chính xác của Mục 1. Ta rút gọn biểu thức, giải tam giác và kiểm tra công thức.

## Giá trị chính xác và giá trị gần đúng

Một **giá trị chính xác** là một số được viết bằng số nguyên, phân số và căn, không làm tròn. Các số $\frac12$, $\sqrt3$ và $\frac{\sqrt2}{2}$ là các giá trị chính xác. Một số thập phân như 0,8660 là một giá trị gần đúng của $\frac{\sqrt3}{2}$: nó trùng với giá trị chính xác tới bốn chữ số, và sai số nhỏ hơn 0,00005.

Các giá trị chính xác tuân theo các quy tắc về căn bậc hai của S15. Ví dụ, $\left(\frac{\sqrt3}{2}\right)^2 = \frac{3}{4}$ một cách chính xác, nhưng $0.8660^2 = 0.74995600$, không phải $\frac34$. Sai số làm tròn tăng lên khi ta tính toán với các giá trị gần đúng. Với các giá trị chính xác thì không có sai số như vậy, và ta chỉ làm tròn một lần, ở bước cuối, nếu cần một số thập phân.

::: example ex:spa-expressions (Ba biểu thức)
Tìm các giá trị chính xác.

(a) $\sin 30^\circ \cos 60^\circ + \cos 30^\circ \sin 60^\circ = \frac12 \cdot \frac12 + \frac{\sqrt3}{2} \cdot \frac{\sqrt3}{2} = \frac14 + \frac34 = 1$.

(b) $\tan^2 60^\circ - 2 \sin^2 45^\circ = (\sqrt3)^2 - 2 \cdot \left(\frac{\sqrt2}{2}\right)^2 = 3 - 2 \cdot \frac24 = 2$.

(c) $\dfrac{\sin 60^\circ}{1 + \cos 60^\circ} = \dfrac{\sqrt3 / 2}{3/2} = \dfrac{\sqrt3}{3}$.

Đáp số của (c) là $\tan 30^\circ$. Đây là quy tắc của @exr:rtt-half-tangent, $\tan \frac{A}{2} = \frac{\sin A}{1 + \cos A}$, với $A = 60^\circ$.
:::

Như ở (a) và (c), đáp số thường đơn giản hơn câu hỏi. Chương 9 giải thích vì sao (a) cho 1.

## Trục căn thức ở mẫu

Tang của $30^\circ$ ra kết quả $\frac{1}{\sqrt3}$. Ta thích viết $\frac{\sqrt3}{3}$ hơn, không có căn ở mẫu số, như trong S15 (@def:surd-rationalize). Hai số đó bằng nhau, và số thứ hai dễ so sánh và dễ cộng hơn. Để bỏ một tổng như $a + \sqrt b$ khỏi mẫu số, hãy nhân cả tử và mẫu với $a - \sqrt b$ (@prop:surd-conjugate-product).

::: example ex:spa-rationalize (Căn nằm trong một tổng)
Tìm $\dfrac{1}{1 + \tan 30^\circ}$ với mẫu số hữu tỉ.

Trước hết, $1 + \tan 30^\circ = 1 + \frac{\sqrt3}{3} = \frac{3 + \sqrt3}{3}$. Vậy
$$ \frac{1}{1 + \tan 30^\circ} = \frac{3}{3 + \sqrt3} = \frac{3(3 - \sqrt3)}{(3 + \sqrt3)(3 - \sqrt3)} = \frac{3(3 - \sqrt3)}{9 - 3} = \frac{3 - \sqrt3}{2} . $$
Kiểm tra bằng máy tính cầm tay: cả hai vế đều xấp xỉ 0,6340.
:::

## Giải tam giác một cách chính xác

Khi các góc của một tam giác vuông là góc đặc biệt, các cạnh của nó là các giá trị chính xác. Các quy tắc của Chương 1 vẫn đúng: các cạnh góc vuông là $c \sin A$ và $c \cos A$, và cạnh đối bằng cạnh kề nhân với $\tan A$.

::: example ex:spa-hypotenuse-ten (Cạnh huyền 10 và góc 60°)
Một tam giác vuông có cạnh huyền 10 và một góc $60^\circ$. Cạnh đối của $60^\circ$ là $10 \sin 60^\circ = 5\sqrt3$, và cạnh kề của nó là $10 \cos 60^\circ = 5$. Diện tích là $\frac12 \cdot 5 \cdot 5\sqrt3 = \frac{25\sqrt3}{2}$.
:::

::: example ex:spa-hexagon (Lục giác đều)
Một lục giác đều có cạnh 2. Tìm khoảng cách giữa hai cạnh đối diện, và diện tích.

Các đoạn thẳng nối tâm với sáu đỉnh chia lục giác thành sáu tam giác. Mỗi tam giác có góc $\frac{360^\circ}{6} = 60^\circ$ ở tâm và hai cạnh bằng nhau, nên hai góc còn lại của nó cũng bằng $60^\circ$ (@thm:cgr-base-angles và @thm:pll-angle-sum). Vậy sáu tam giác đó là tam giác đều cạnh 2. Chiều cao của mỗi tam giác là $2 \sin 60^\circ = \sqrt3$. Khoảng cách giữa hai cạnh đối diện bằng hai chiều cao như vậy, $2\sqrt3$. Diện tích là $6 \cdot \frac12 \cdot 2 \cdot \sqrt3 = 6\sqrt3 \approx 10.39$.
:::

Ví dụ sau dùng một tam giác cân theo một cách mới. Mục 3 dùng cùng ý tưởng đó để chia đôi một góc.

::: example ex:spa-two-angles (Hai góc, một độ dài)
Một tam giác $ABC$ vuông tại $C$ và có $\angle A = 30^\circ$. Một điểm $D$ trên cạnh góc vuông $CA$ có $\angle BDC = 60^\circ$ và $AD = 20$. Tìm $BC$.

Góc $ADB$ bằng $180^\circ - 60^\circ = 120^\circ$. Tổng các góc của tam giác $ABD$ bằng $180^\circ$, nên $\angle ABD = 180^\circ - 30^\circ - 120^\circ = 30^\circ$. Tam giác $ABD$ có hai góc $30^\circ$, nên $BD = AD = 20$ (@thm:iso-converse). Trong tam giác vuông $BCD$, cạnh đối của $60^\circ$ là $BC = 20 \sin 60^\circ = 10\sqrt3 \approx 17.32$.
:::

Ở Chương 3, $A$ và $D$ là hai vị trí trên mặt đất, còn $B$ là đỉnh của một tòa tháp. Khi đó ví dụ này đo chiều cao của tòa tháp.

## Kiểm tra một công thức

Giá trị chính xác là một phép thử tốt cho một công thức. Hãy thay một góc đặc biệt vào cả hai vế. Nếu hai vế không bằng nhau thì công thức sai. Nếu chúng bằng nhau thì công thức có thể đúng, nhưng một góc không chứng minh được nó.

::: pitfall pit:spa-add (Các tỉ số không cộng được)
Có phải $\sin(A + B) = \sin A + \sin B$ không? Hãy thử $A = B = 30^\circ$. Vế trái là $\sin 60^\circ = \frac{\sqrt3}{2} \approx 0.866$, và vế phải là $\frac12 + \frac12 = 1$. Vậy quy tắc đó sai. Tương tự, $\tan(30^\circ + 30^\circ) = \sqrt3$, nhưng $2 \tan 30^\circ = \frac{2\sqrt3}{3} \approx 1.155$. Chương 9 cho các quy tắc đúng của $\sin(A + B)$ và $\tan(A + B)$.
:::

::: example ex:spa-test (Một công thức vượt qua phép thử)
Kiểm tra công thức $\sin 2A = 2 \sin A \cos A$ với $A = 30^\circ$. Vế trái là $\sin 60^\circ = \frac{\sqrt3}{2}$. Vế phải là $2 \cdot \frac12 \cdot \frac{\sqrt3}{2} = \frac{\sqrt3}{2}$. Hai vế bằng nhau. Công thức cũng vượt qua phép thử với $A = 15^\circ$ và với $A = 22.5^\circ$ khi dùng các giá trị của Mục 3, và Chương 10 chứng minh nó với mọi góc.
:::

::: check chk:spa-exact
1. Tìm giá trị chính xác của $\sin^2 60^\circ + \cos^2 45^\circ - \tan 45^\circ$.
2. Viết $\dfrac{2}{\sqrt3 - 1}$ với mẫu số hữu tỉ.
3. Một tam giác vuông có cạnh huyền 8 và một góc $45^\circ$. Tìm chính xác các cạnh góc vuông và diện tích của nó.
4. Kiểm tra công thức $\cos 2A = 2 \cos A - 1$ với $A = 30^\circ$. Nó có đúng không?
:::
