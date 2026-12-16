---
title: "Các góc 30°, 45° và 60°"
source: content/S19-trigonometry/02-special-angles/01-spa-values.md
source_hash: "f7be2b11"
translator: agent
reviewed_by: ""
---

Ở Chương 1, ta đã tìm được $\sin 45^\circ = \frac{\sqrt2}{2}$ mà không cần máy tính (@ex:rtt-forty-five). Hai góc nữa, $30^\circ$ và $60^\circ$, có các giá trị cùng loại. Ta đọc cả ba từ hai tam giác đặc biệt của S16.

## Hai tam giác đã biết các cạnh

Các góc $30^\circ$, $45^\circ$ và $60^\circ$ là các **góc đặc biệt** của chương này. Mỗi góc là một góc của một tam giác vuông mà ta biết chính xác các cạnh. @fig:spa-special cho thấy hai tam giác đó. Ta chọn các độ dài cạnh nhỏ nhất để tránh phân số.

::: figure fig:spa-special {fig=s19-spa-special width=0.9}
(a) Một đường chéo chia một hình vuông cạnh 1 thành hai tam giác vuông. Mỗi tam giác có hai góc $45^\circ$, hai cạnh góc vuông bằng 1 và cạnh huyền $\sqrt2$. (b) Một đường cao chia một tam giác đều cạnh 2 thành hai tam giác vuông. Mỗi tam giác có các góc $30^\circ$ và $60^\circ$, cạnh huyền 2 và các cạnh góc vuông 1 và $\sqrt3$.
:::

Ở (a), định lý Pythagore cho đường chéo $\sqrt{1 + 1} = \sqrt2$. Ở (b), đường cao của một tam giác đều cắt cạnh đáy tại trung điểm của nó (@cor:cgr-isosceles-half), nên cạnh góc vuông ngắn bằng 1. Định lý Pythagore cho chiều cao $\sqrt{4 - 1} = \sqrt3$. Góc ở đỉnh trên của nửa tam giác bằng một nửa của $60^\circ$, và cạnh góc vuông ngắn 1 nằm đối diện với nó. Đây là các kết quả của @prop:pyt-special với $s = 1$.

::: proposition prop:spa-values (Các tỉ số của các góc đặc biệt)
$$ \sin 30^\circ = \frac12, \qquad \cos 30^\circ = \frac{\sqrt3}{2}, \qquad \tan 30^\circ = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}, $$
$$ \sin 45^\circ = \frac{\sqrt2}{2}, \qquad \cos 45^\circ = \frac{\sqrt2}{2}, \qquad \tan 45^\circ = 1, $$
$$ \sin 60^\circ = \frac{\sqrt3}{2}, \qquad \cos 60^\circ = \frac12, \qquad \tan 60^\circ = \sqrt3 . $$
:::

::: proof
Với $45^\circ$, dùng tam giác (a) của @fig:spa-special. Cạnh đối và cạnh kề đều bằng 1, và cạnh huyền là $\sqrt2$. Vậy $\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt2}$ và $\tan 45^\circ = \frac11 = 1$. Nhân cả tử và mẫu của $\frac{1}{\sqrt2}$ với $\sqrt2$ để được $\frac{\sqrt2}{2}$.

Với $30^\circ$, dùng tam giác (b). Cạnh đối của $30^\circ$ bằng 1, cạnh kề bằng $\sqrt3$ và cạnh huyền bằng 2. Vậy $\sin 30^\circ = \frac12$, $\cos 30^\circ = \frac{\sqrt3}{2}$ và $\tan 30^\circ = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}$.

Với $60^\circ$, dùng cùng tam giác đó, nhìn từ góc nhọn còn lại. Bây giờ cạnh đối là $\sqrt3$ và cạnh kề là 1. Vậy $\sin 60^\circ = \frac{\sqrt3}{2}$, $\cos 60^\circ = \frac12$ và $\tan 60^\circ = \sqrt3$.
:::

Các giá trị của $60^\circ$ là các giá trị của $30^\circ$ với sin và côsin đổi chỗ cho nhau. Điều này phù hợp với @prop:rtt-complement, vì $30^\circ$ và $60^\circ$ là hai góc phụ nhau. Bạn có thể kiểm tra các số này bằng bảng của Chương 1: $\frac{\sqrt3}{2} \approx 0.8660$ và $\sqrt3 \approx 1.7321$.

## Bảng cần ghi nhớ

Chín giá trị nằm gọn trong một bảng. Đọc một cột để được ba tỉ số của một góc.

| | $30^\circ$ | $45^\circ$ | $60^\circ$ |
|---|---|---|---|
| $\sin$ | $\frac12$ | $\frac{\sqrt2}{2}$ | $\frac{\sqrt3}{2}$ |
| $\cos$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ |
| $\tan$ | $\frac{\sqrt3}{3}$ | 1 | $\sqrt3$ |

Bạn có thể dựng lại bảng trong vài giây khi quên. Hãy viết các giá trị sin như sau
$$ \sin 30^\circ = \frac{\sqrt1}{2}, \qquad \sin 45^\circ = \frac{\sqrt2}{2}, \qquad \sin 60^\circ = \frac{\sqrt3}{2} . $$ {#eq:spa-pattern}
Các số dưới dấu căn đếm lên 1, 2, 3. Các giá trị côsin là ba số đó theo thứ tự ngược lại, theo @prop:rtt-complement. Tang là sin chia cho côsin (@prop:rtt-basic).

@fig:spa-quarter cho thấy quy luật này trong một hình. Đặt ba tam giác có cạnh huyền 1 chồng lên nhau, với góc tại cùng một điểm $O$. Các đầu mút của các cạnh huyền nằm trên một đường tròn bán kính 1. Các chiều cao là các giá trị sin, và chúng tăng theo góc, như @prop:rtt-increasing khẳng định.

::: figure fig:spa-quarter {fig=s19-spa-quarter width=0.55}
Một phần tư đường tròn có bán kính 1 và tâm $O$. Các bán kính ở $30^\circ$, $45^\circ$ và $60^\circ$ là các cạnh huyền của ba tam giác vuông. Các chiều cao của chúng là $\frac{\sqrt1}{2}$, $\frac{\sqrt2}{2}$ và $\frac{\sqrt3}{2}$, sin của ba góc đó.
:::

Quy luật này không tiếp tục một cách đơn giản cho các góc khác. Góc $75^\circ$ không có sin bằng $\frac{\sqrt4}{2} = 1$. Mục 3 tìm giá trị thật của nó.

::: pitfall pit:spa-half-root (Tỉ số nào bằng một nửa)
Học sinh hay nhầm $\sin 30^\circ$ với $\cos 30^\circ$. Hãy dùng hình vẽ, đừng dùng trí nhớ: trong nửa tam giác đều, cạnh ngắn nhất đối diện với góc nhỏ nhất (@thm:iso-larger-side). Vì vậy cạnh đối của $30^\circ$ là cạnh góc vuông ngắn 1, và $\sin 30^\circ = \frac12$. Một giá trị sin nhỏ hơn $\frac12$ thuộc về một góc nhỏ hơn $30^\circ$.
:::

## Từ một giá trị chính xác quay về góc

Theo @cor:rtt-one-angle, một góc nhọn được xác định bởi bất kỳ tỉ số nào trong ba tỉ số của nó. Vì vậy khi một tỉ số có một trong các giá trị của bảng, ta biết chính xác góc đó.

::: example ex:spa-reverse (Góc từ các tỉ số chính xác)
Tìm góc nhọn $A$ trong mỗi trường hợp.

(a) $\tan A = \sqrt3$. Bảng cho $\tan 60^\circ = \sqrt3$, nên $A = 60^\circ$.

(b) $2 \cos A = \sqrt2$. Khi đó $\cos A = \frac{\sqrt2}{2} = \cos 45^\circ$, nên $A = 45^\circ$.

(c) $\sin A = \frac{1}{\sqrt{4}}$. Số này là $\frac12 = \sin 30^\circ$, nên $A = 30^\circ$.

(d) $\sqrt3 \tan A = 1$. Khi đó $\tan A = \frac{1}{\sqrt3} = \tan 30^\circ$, nên $A = 30^\circ$.
:::

::: example ex:spa-roof (Mái nhà có góc chính xác)
Một mái nhà cao lên 3 m trên quãng nằm ngang dài $3\sqrt3$ m. Góc $A$ giữa mái nhà và phương ngang có $\tan A = \frac{3}{3\sqrt3} = \frac{1}{\sqrt3}$. Vậy $A = 30^\circ$ một cách chính xác. Phần mái dốc là cạnh huyền, và nó dài $\frac{3}{\sin 30^\circ} = 6$ m.
:::

::: check chk:spa-values
1. Viết bảng chín giá trị theo trí nhớ. Sau đó kiểm tra nó bằng @fig:spa-special.
2. Tìm góc nhọn $A$ có $\sqrt2 \sin A = 1$, và góc nhọn $B$ có $\tan B = \frac{\sqrt3}{3}$.
3. Số nào lớn hơn, $\sin 30^\circ$ hay $\cos 30^\circ$? Trả lời bằng bảng và bằng @prop:rtt-increasing.
:::
