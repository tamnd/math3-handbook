---
title: "Góc nhân đôi"
source: content/S19-trigonometry/10-double-half-angles/01-dha-double.md
source_hash: "290af0bf"
translator: agent
reviewed_by: ""
---

Công thức cộng đúng với mọi góc $a$ và $b$, kể cả khi $b = a$. Khi đó $a + b = 2a$, và các công thức của $\sin(a + b)$ và $\cos(a + b)$ trở thành các công thức của $\sin 2a$ và $\cos 2a$.

## Các công thức

::: theorem thm:dha-double (Công thức nhân đôi)
Với mọi góc $a$,
$$ \sin 2a = 2\sin a \cos a , \qquad \cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a . $$ {#eq:dha-double}
Nếu cả $\tan a$ và $\tan 2a$ đều tồn tại thì
$$ \tan 2a = \frac{2\tan a}{1 - \tan^2 a} . $$ {#eq:dha-tan-double}
:::

::: proof
Đặt $b = a$ trong @eq:afm-addition:
$$ \begin{gathered} \sin 2a = \sin a \cos a + \cos a \sin a = 2\sin a \cos a , \\ \cos 2a = \cos a \cos a - \sin a \sin a = \cos^2 a - \sin^2 a . \end{gathered} $$
Thay $\sin^2 a$ bằng $1 - \cos^2 a$ để được $2\cos^2 a - 1$, hoặc thay $\cos^2 a$ bằng $1 - \sin^2 a$ để được $1 - 2\sin^2 a$. Với tang, đặt $b = a$ trong công thức của $\tan(a + b)$ ở @thm:afm-tangent.
:::

Đây là các **công thức nhân đôi**. Phần mở đầu của chương đã chứng minh công thức thứ nhất bằng diện tích, nhưng chỉ với $0 < 2a < \pi$. Chứng minh ở đây đúng với mọi góc, kể cả góc âm và góc lớn hơn một vòng quay trọn.

Côsin của góc nhân đôi có ba dạng. Hãy chọn dạng phù hợp với dữ kiện. Nếu bạn chỉ biết $\cos a$, hãy dùng $2\cos^2 a - 1$. Nếu bạn chỉ biết $\sin a$, hãy dùng $1 - 2\sin^2 a$. Bạn không cần hàm số còn lại, và không cần dấu của nó.

::: example ex:dha-from-sine (Từ sin đến góc nhân đôi)
Cho $\sin a = \frac35$ với $\frac{\pi}{2} < a < \pi$. Tìm $\sin 2a$, $\cos 2a$ và $\tan 2a$.

Góc $a$ thuộc góc phần tư thứ hai, nên $\cos a < 0$ và $\cos a = -\sqrt{1 - \frac{9}{25}} = -\frac45$. Khi đó
$$ \sin 2a = 2 \cdot \frac35 \cdot \left(-\frac45\right) = -\frac{24}{25} , \qquad \cos 2a = 1 - 2 \cdot \frac{9}{25} = \frac{7}{25} , \qquad \tan 2a = \frac{\sin 2a}{\cos 2a} = -\frac{24}{7} . $$
Kiểm tra dấu: $\pi < 2a < 2\pi$, nên $\sin 2a$ phải âm. Kiểm tra bằng công thức thứ ba: $\tan a = -\frac34$, và $\frac{2 \cdot (-3/4)}{1 - 9/16} = \frac{-3/2}{7/16} = -\frac{24}{7}$.
:::

::: example ex:dha-square-sum (Bình phương của một tổng)
Với mọi $x$,
$$ (\sin x + \cos x)^2 = \sin^2 x + 2\sin x \cos x + \cos^2 x = 1 + \sin 2x . $$
Vậy nếu $\sin x + \cos x = \frac12$ thì $1 + \sin 2x = \frac14$ và $\sin 2x = -\frac34$. Ta đã tìm được $\sin 2x$ mà không cần tìm $x$.
:::

::: example ex:dha-four (Côsin của bốn lần một góc)
Đặt $c = \cos a$. Dùng công thức nhân đôi hai lần:
$$ \cos 4a = 2\cos^2 2a - 1 = 2\left(2c^2 - 1\right)^2 - 1 = 8c^4 - 8c^2 + 1 . $$
Thử với $a = 60^\circ$: khi đó $c = \frac12$ và $8 \cdot \frac{1}{16} - 8 \cdot \frac14 + 1 = -\frac12$, chính là $\cos 240^\circ$.
:::

Tương tự, $\cos na$ là một đa thức theo $\cos a$ với mọi số tự nhiên $n$. Mục 3 tìm đa thức này với $n = 3$.

::: pitfall pit:dha-double (Nhân đôi góc)
Các quy tắc $\sin 2x = 2\sin x$ và $\cos 2x = 2\cos x$ là sai. Thử với $x = 90^\circ$: $\sin 180^\circ = 0$, nhưng $2\sin 90^\circ = 2$. Thừa số 2 đứng trước tích $\sin x \cos x$, chứ không đứng trước $\sin x$.
:::

::: check chk:dha-double
1. Cho $\cos a = \frac{5}{13}$ với $0 < a < \frac{\pi}{2}$. Tìm $\sin 2a$ và $\cos 2a$.
2. Tìm giá trị của $2\sin 75^\circ \cos 75^\circ$ và $\cos^2 15^\circ - \sin^2 15^\circ$.
3. Chứng tỏ rằng $(\cos x - \sin x)(\cos x + \sin x) = \cos 2x$ với mọi $x$.
:::
