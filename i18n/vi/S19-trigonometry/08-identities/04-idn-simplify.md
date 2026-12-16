---
title: "Sử dụng hằng đẳng thức"
source: content/S19-trigonometry/08-identities/04-idn-simplify.md
source_hash: "f50fa74b"
translator: agent
reviewed_by: ""
---

Hằng đẳng thức là công cụ. Với chúng, ta có thể viết một biểu thức dưới dạng ngắn hơn, và tìm giá trị lớn nhất và giá trị nhỏ nhất của một hàm số. Chúng cũng biến một mô tả của một đường cong bằng tham số thành một phương trình theo $x$ và $y$. Trong mục này, ta làm từng việc đó.

## Rút gọn

Để rút gọn một biểu thức, hãy viết nó với càng ít hàm số lượng giác càng tốt, và dùng các hằng đẳng thức mà ta đã biết. Các quy tắc của @prop:rad-symmetry loại bỏ các số $-x$, $\pi - x$, $\frac{\pi}{2} - x$, v.v. khỏi bên trong các hàm số.

::: example ex:idn-simplify (Ba phép rút gọn)
(a) Với $\cos x \ne 0$: $\dfrac{1 - \sin^2 x}{\cos x} = \dfrac{\cos^2 x}{\cos x} = \cos x$.

(b) Với mọi $x$: $\sin(\pi - x)\sin x + \cos(-x)\cos(2\pi - x) = \sin x \cdot \sin x + \cos x \cdot \cos x = 1$. Ở đây $\sin(\pi - x) = \sin x$, $\cos(-x) = \cos x$ và $\cos(2\pi - x) = \cos(-x) = \cos x$.

(c) Với $\cos x \ne 0$: theo @eq:idn-tangent, $\cos^2 x\,(1 + \tan^2 x) = \cos^2 x \cdot \dfrac{1}{\cos^2 x} = 1$.
:::

## Tập giá trị của một hàm số

::: proposition prop:idn-fourth (Tổng các lũy thừa bậc bốn)
Với mọi $x$,
$$ \sin^4 x + \cos^4 x = 1 - 2\sin^2 x\cos^2 x , $$
và các giá trị của $\sin^4 x + \cos^4 x$ nằm giữa $\frac12$ và 1. Giá trị $\frac12$ đạt được tại $x = \frac{\pi}{4}$ và giá trị 1 đạt được tại $x = 0$.
:::

::: proof
Bình phương hằng đẳng thức Pythagore:
$$ 1 = (\sin^2 x + \cos^2 x)^2 = \sin^4 x + 2\sin^2 x\cos^2 x + \cos^4 x . $$
Điều này cho công thức. Bây giờ đặt $s = \sin^2 x$, để $\cos^2 x = 1 - s$ với $0 \le s \le 1$. Khi đó $\sin^2 x\cos^2 x = s(1 - s)$. Số này không âm, và
$$ \frac14 - s(1 - s) = s^2 - s + \frac14 = \left(s - \frac12\right)^2 \ge 0 . $$
Vậy $0 \le \sin^2 x\cos^2 x \le \frac14$, và $\frac12 \le 1 - 2\sin^2 x\cos^2 x \le 1$. Tại $x = \frac{\pi}{4}$, $s = \frac12$ và giá trị bằng $\frac12$. Tại $x = 0$, $s = 0$ và giá trị bằng 1.
:::

@fig:idn-fourth vẽ đồ thị. Nó là một làn sóng nằm giữa $\frac12$ và 1, với chu kỳ $\frac{\pi}{2}$. Với các công thức của Chương 10, nó trở thành hàm sin tổng quát $\frac34 + \frac14\cos 4x$.

::: figure fig:idn-fourth {fig=s19-idn-fourth width=0.75}
Đồ thị của $y = \sin^4 x + \cos^4 x$. Nó luôn nằm giữa các đường nét đứt $y = \frac12$ và $y = 1$.
:::

## Khử tham số

Một điểm chuyển động trong mặt phẳng có thể được mô tả bằng hai hàm số của thời gian $t$: $x = f(t)$ và $y = g(t)$. Biến $t$ là một tham số. Thường thì một hằng đẳng thức khử được $t$ và cho một phương trình duy nhất theo $x$ và $y$ của quỹ đạo.

::: example ex:idn-ellipse (Một quỹ đạo hình bầu dục)
Một điểm chuyển động sao cho tại thời điểm $t$, nó ở $(3\cos t, 2\sin t)$. Tìm một phương trình của quỹ đạo của nó.

Ta có $\frac{x}{3} = \cos t$ và $\frac{y}{2} = \sin t$. Theo @eq:idn-pythagorean,
$$ \frac{x^2}{9} + \frac{y^2}{4} = \cos^2 t + \sin^2 t = 1 . $$
Ngược lại, cho $(x, y)$ thỏa mãn phương trình này. Khi đó $\left(\frac{x}{3}\right)^2 + \left(\frac{y}{2}\right)^2 = 1$, và @prop:idn-converse cho một số $t$ với $\frac{x}{3} = \cos t$ và $\frac{y}{2} = \sin t$. Vậy quỹ đạo đúng là tập hợp các điểm thỏa mãn $\frac{x^2}{9} + \frac{y^2}{4} = 1$. Nó là đường tròn đơn vị giãn theo hệ số 3 theo phương của trục $x$ và theo hệ số 2 theo phương của trục $y$, như ở @fig:idn-ellipse. Đường cong này là một elip, và bạn sẽ gặp lại nó khi học về các đường conic.
:::

::: figure fig:idn-ellipse {fig=s19-idn-ellipse width=0.55}
Quỹ đạo của điểm $(3\cos t, 2\sin t)$, với đường tròn đơn vị nằm bên trong.
:::

## Một phương trình đầu tiên

Hằng đẳng thức cũng biến một phương trình chứa hai hàm số thành một phương trình chứa một hàm số. Chương 12 nghiên cứu các phương trình lượng giác một cách tổng quát. Sau đây là một ví dụ.

::: example ex:idn-equation (Một hàm số thay cho hai)
Tìm mọi $x$ với $0 \le x < 2\pi$ và $2\sin^2 x + \cos x = 1$.

Thay $\sin^2 x$ bằng $1 - \cos^2 x$: $2 - 2\cos^2 x + \cos x = 1$, tức là $2\cos^2 x - \cos x - 1 = 0$. Với $c = \cos x$, phương trình này là $(2c + 1)(c - 1) = 0$, nên $\cos x = 1$ hoặc $\cos x = -\frac12$. Trong $[0, 2\pi)$, theo @prop:wav-zeros, $\cos x = 1$ chỉ tại $x = 0$. Côsin bằng $-\frac12$ tại hai điểm của đường tròn có tọa độ thứ nhất bằng $-\frac12$: $x = \frac{2\pi}{3}$ và $x = \frac{4\pi}{3}$. Vậy các nghiệm là 0, $\frac{2\pi}{3}$ và $\frac{4\pi}{3}$.
:::

::: check chk:idn-simplify
1. Rút gọn $\dfrac{\sin^2 x}{1 - \cos x}$ với $\cos x \ne 1$.
2. Rút gọn $\cos\left(\frac{\pi}{2} - x\right)\sin x - \cos(\pi - x)\cos x$.
3. Một điểm ở $(\cos t, 5\sin t)$ tại thời điểm $t$. Tìm một phương trình của quỹ đạo của nó.
:::
