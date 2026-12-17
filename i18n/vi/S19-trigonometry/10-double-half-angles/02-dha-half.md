---
title: "Bình phương và góc chia đôi"
source: content/S19-trigonometry/10-double-half-angles/02-dha-half.md
source_hash: "0fb16a11"
translator: agent
reviewed_by: ""
---

Công thức $\cos 2a = 2\cos^2 a - 1$ cho $\cos 2a$ từ $\cos a$. Đọc ngược lại, nó cho $\cos^2 a$ từ $\cos 2a$. Điều này biến một bình phương thành một lũy thừa bậc nhất, và nó cho côsin của một nửa góc.

## Hạ bậc

::: proposition prop:dha-power (Bình phương của sin và côsin)
Với mọi góc $a$,
$$ \cos^2 a = \frac{1 + \cos 2a}{2} , \qquad \sin^2 a = \frac{1 - \cos 2a}{2} . $$ {#eq:dha-power}
:::

::: proof
Giải $\cos 2a = 2\cos^2 a - 1$ theo $\cos^2 a$, và giải $\cos 2a = 1 - 2\sin^2 a$ theo $\sin^2 a$.
:::

Việc thay bình phương của một sin hoặc một côsin bằng côsin của góc nhân đôi được gọi là **công thức hạ bậc**. Nó giúp vẽ đồ thị của $\cos^2 x$ và $\sin^2 x$ dễ dàng. Theo @eq:dha-power, $\cos^2 x$ là làn sóng $\cos 2x$, được thu thấp còn một nửa và nâng lên $\frac12$. Vậy nó là một làn sóng chu kỳ $\pi$ nằm giữa 0 và 1, như @fig:dha-squares cho thấy.

::: figure fig:dha-squares {fig=s19-dha-squares width=1}
Đồ thị của $y = \cos^2 x$ và $y = \sin^2 x$. Cả hai đều là làn sóng chu kỳ $\pi$ quanh đường nét đứt $y = \frac12$. Tổng của chúng bằng 1 với mọi $x$.
:::

::: example ex:dha-fourth (Tổng các lũy thừa bậc bốn)
Tìm giá trị lớn nhất và giá trị nhỏ nhất của $\sin^4 x + \cos^4 x$.

Bình phương của một tổng cho $\left(\sin^2 x + \cos^2 x\right)^2 = \sin^4 x + \cos^4 x + 2\sin^2 x \cos^2 x$. Vế trái bằng 1, và $2\sin^2 x \cos^2 x = \frac12 \sin^2 2x$. Theo @eq:dha-power với $a = 2x$,
$$ \sin^4 x + \cos^4 x = 1 - \frac12 \sin^2 2x = 1 - \frac{1 - \cos 4x}{4} = \frac{3 + \cos 4x}{4} . $$
Giá trị của $\cos 4x$ chạy từ $-1$ đến 1. Vậy biểu thức chạy từ $\frac12$ đến 1. Nó bằng 1 tại $x = 0$ và bằng $\frac12$ tại $x = \frac{\pi}{4}$.
:::

## Góc chia đôi

Bây giờ đặt $a = \frac{x}{2}$ trong @eq:dha-power. Khi đó $\cos^2 \frac{x}{2} = \frac{1 + \cos x}{2}$. Để tìm $\cos\frac{x}{2}$, ta lấy căn bậc hai, và ta phải chọn dấu của nó.

::: theorem thm:dha-half (Công thức góc chia đôi)
Với mọi góc $x$,
$$ \cos\frac{x}{2} = \pm\sqrt{\frac{1 + \cos x}{2}} , \qquad \sin\frac{x}{2} = \pm\sqrt{\frac{1 - \cos x}{2}} . $$ {#eq:dha-half}
Dấu là dấu của $\cos\frac{x}{2}$ hoặc của $\sin\frac{x}{2}$. Nó phụ thuộc vào góc phần tư của đường tròn chứa góc $\frac{x}{2}$.
:::

::: proof
Theo @eq:dha-power với $a = \frac{x}{2}$, bình phương của hai vế bằng nhau. Hai số có bình phương bằng nhau thì bằng nhau hoặc đối nhau.
:::

Đây là các **công thức góc chia đôi**. Chúng cho giá trị chính xác của một nửa mỗi góc mà ta biết côsin.

::: example ex:dha-15 (Lại là côsin của $15^\circ$)
Góc $15^\circ$ là một nửa của $30^\circ$, và nó là góc nhọn, nên côsin của nó dương:
$$ \cos 15^\circ = \sqrt{\frac{1 + \frac{\sqrt3}{2}}{2}} = \sqrt{\frac{2 + \sqrt3}{4}} = \frac{\sqrt{2 + \sqrt3}}{2} . $$
Chương 2 (@prop:spa-fifteen) và Chương 9 (@ex:afm-cos-15) đã tìm được $\cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}$. Hai số này bằng nhau: bình phương của $\frac{\sqrt6 + \sqrt2}{4}$ là $\frac{6 + 2\sqrt{12} + 2}{16} = \frac{2 + \sqrt3}{4}$, và cả hai số đều dương.
:::

::: example ex:dha-sign (Chọn dấu)
Cho $\cos x = -\frac{7}{25}$ với $\pi < x < \frac{3\pi}{2}$. Tìm $\sin\frac{x}{2}$ và $\cos\frac{x}{2}$.

Chia đôi các cận: $\frac{\pi}{2} < \frac{x}{2} < \frac{3\pi}{4}$. Vậy $\frac{x}{2}$ thuộc góc phần tư thứ hai, nơi sin dương và côsin âm:
$$ \sin\frac{x}{2} = \sqrt{\frac{1 + \frac{7}{25}}{2}} = \sqrt{\frac{16}{25}} = \frac45 , \qquad \cos\frac{x}{2} = -\sqrt{\frac{1 - \frac{7}{25}}{2}} = -\sqrt{\frac{9}{25}} = -\frac35 . $$
Kiểm tra: $2\cos^2\frac{x}{2} - 1 = \frac{18}{25} - 1 = -\frac{7}{25}$.
:::

::: pitfall pit:dha-half-sign (Dấu của góc chia đôi)
Giá trị của $\cos x$ không quyết định dấu của $\cos\frac{x}{2}$. Với $x = 60^\circ$ và với $x = 300^\circ$, $\cos x = \frac12$. Nhưng $\cos 30^\circ = \frac{\sqrt3}{2}$ và $\cos 150^\circ = -\frac{\sqrt3}{2}$. Bạn cần biết $x$ nằm ở đâu, chứ không chỉ côsin của nó.
:::

## Tang của góc chia đôi

Với tang của một nửa góc, có một công thức không có căn bậc hai và không phải chọn dấu.

::: proposition prop:dha-tan-half (Tang của góc chia đôi)
Nếu $\cos\frac{x}{2} \ne 0$ thì
$$ \tan\frac{x}{2} = \frac{\sin x}{1 + \cos x} . $$ {#eq:dha-tan-half}
Nếu thêm $\sin x \ne 0$ thì $\tan\frac{x}{2} = \frac{1 - \cos x}{\sin x}$.
:::

::: proof
Đặt $b = \frac{x}{2}$. Theo @eq:dha-double, $\sin x = 2\sin b \cos b$, $1 + \cos x = 2\cos^2 b$ và $1 - \cos x = 2\sin^2 b$. Vậy
$$ \frac{\sin x}{1 + \cos x} = \frac{2\sin b \cos b}{2\cos^2 b} = \frac{\sin b}{\cos b} = \tan b , \qquad \frac{1 - \cos x}{\sin x} = \frac{2\sin^2 b}{2\sin b \cos b} = \tan b . $$
Trong thương thứ nhất $\cos b \ne 0$, và trong thương thứ hai cũng có $\sin b \ne 0$, vì $\sin x \ne 0$.
:::

@fig:dha-half minh họa công thức thứ nhất trên đường tròn đơn vị, với $0 < x < \pi$. Gọi $P$ là điểm của góc $x$ và đặt $A = (-1, 0)$. Tam giác $AOP$ cân, vì $OA = OP = 1$. Góc $x$ tại $O$ là góc ngoài của tam giác này, nên nó bằng tổng của hai góc bằng nhau tại $A$ và $P$. Vậy đoạn thẳng $AP$ tạo với trục $x$ một góc $\frac{x}{2}$. Hệ số góc của nó là độ cao $\sin x$ chia cho độ dài theo phương ngang $1 + \cos x$. Đây là cách dựng của @lem:spa-half ở Chương 2, giờ được đặt trong đường tròn đơn vị, nơi nó cũng áp dụng được cho các góc lớn hơn $90^\circ$.

::: figure fig:dha-half {fig=s19-dha-half width=0.7}
Điểm $P$ của góc $x$ và điểm $A = (-1, 0)$. Đoạn thẳng $AP$ tạo với trục $x$ một góc $\frac{x}{2}$. Trong tam giác vuông $AHP$, các cạnh góc vuông là $AH = 1 + \cos x$ và $PH = \sin x$.
:::

::: example ex:dha-tan-15 (Hai giá trị tang)
Với $x = 30^\circ$ và công thức thứ hai, $\tan 15^\circ = \frac{1 - \frac{\sqrt3}{2}}{\frac12} = 2 - \sqrt3 \approx 0.268$. Với $x = 45^\circ$, $\tan 22.5^\circ = \frac{1 - \frac{\sqrt2}{2}}{\frac{\sqrt2}{2}} = \sqrt2 - 1 \approx 0.414$. Cả hai đều khớp với Chương 2 (@eq:spa-tan-22), và ở đây không cần vẽ tam giác nào.
:::

::: check chk:dha-half
1. Viết $\sin^2 3x$ và $\cos^2\frac{x}{2}$ bằng các lũy thừa bậc nhất của côsin.
2. Tìm chính xác $\sin 22.5^\circ$ và $\cos 22.5^\circ$.
3. Cho $\cos x = \frac{1}{9}$ với $\frac{3\pi}{2} < x < 2\pi$. Tìm $\sin\frac{x}{2}$ và $\cos\frac{x}{2}$.
:::
