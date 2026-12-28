---
title: "Các quy tắc cho hàm số ngược"
source: content/S19-trigonometry/11-inverse-trig/03-atr-rules.md
source_hash: "47aff970"
translator: agent
reviewed_by: ""
---

Các hàm số ngược tuân theo những quy tắc đến từ các quy tắc của sin, côsin và tang. Trong mục này ta chứng minh hai quy tắc như vậy và học cách rút gọn các biểu thức như $\cos(\arcsin x)$.

## Hàm arcsin và hàm arccos cùng nhau

Với $x = \frac12$, ta có $\arcsin\frac12 = \frac{\pi}{6}$ và $\arccos\frac12 = \frac{\pi}{3}$. Tổng bằng $\frac{\pi}{2}$. Điều này đúng với mọi $x$.

::: theorem thm:atr-complement (Hai góc phụ nhau)
Với mọi $x$ trong $[-1, 1]$,
$$ \arcsin x + \arccos x = \frac{\pi}{2} . $$ {#eq:atr-complement}
:::

::: proof
Đặt $a = \arcsin x$, nên $-\frac{\pi}{2} \le a \le \frac{\pi}{2}$ và $\sin a = x$. Khi đó $0 \le \frac{\pi}{2} - a \le \pi$, và $\cos\left(\frac{\pi}{2} - a\right) = \sin a = x$ theo @thm:uci-symmetry. Vậy $\frac{\pi}{2} - a$ là góc trong $[0, \pi]$ có côsin bằng $x$. Tức là $\arccos x = \frac{\pi}{2} - a$.
:::

Với $0 < x < 1$, quy tắc này có một hình ảnh. Trong một tam giác vuông, hai góc nhọn có tổng bằng $\frac{\pi}{2}$. Sin của góc này là côsin của góc kia.

## Một tam giác cho các hàm hợp

Làm sao tìm $\cos(\arcsin x)$? Đặt $\theta = \arcsin x$, nên $\sin\theta = x$. Với $0 < x < 1$, vẽ một tam giác vuông có cạnh huyền 1 và cạnh góc vuông $x$ đối diện góc $\theta$, như trong @fig:atr-triangle. Theo định lý Pythagore, cạnh góc vuông còn lại là $\sqrt{1 - x^2}$.

::: figure fig:atr-triangle {fig=s19-atr-triangle width=0.5}
Góc $\theta = \arcsin x$ trong một tam giác vuông có cạnh huyền 1. Cạnh đối là $x$, và cạnh kề là $\sqrt{1 - x^2}$.
:::

Từ tam giác ta đọc được
$$ \cos(\arcsin x) = \sqrt{1 - x^2} , \qquad \tan(\arcsin x) = \frac{x}{\sqrt{1 - x^2}} . $$ {#eq:atr-cos-arcsin}

Tam giác chỉ cho thấy trường hợp $0 < x < 1$. Quy tắc thứ nhất đúng với mọi $x$ trong $[-1, 1]$. Chứng minh: $\cos^2\theta = 1 - \sin^2\theta = 1 - x^2$ theo quy tắc $\sin^2\theta + \cos^2\theta = 1$ của Chương 8. Vì $\theta$ nằm trong $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ nên $\cos\theta \ge 0$, và do đó ta lấy căn dương. Quy tắc thứ hai đúng với $-1 < x < 1$.

::: proposition prop:atr-compositions (Các hàm hợp)
$$ \begin{aligned} \sin(\arccos x) &= \sqrt{1 - x^2} \quad (-1 \le x \le 1), \\ \cos(\arctan x) &= \frac{1}{\sqrt{1 + x^2}} , \\ \sin(\arctan x) &= \frac{x}{\sqrt{1 + x^2}} . \end{aligned} $$
:::

::: proof
Đặt $\phi = \arccos x$. Khi đó $\sin^2\phi = 1 - x^2$, và $\sin\phi \ge 0$ vì $0 \le \phi \le \pi$. Điều này cho quy tắc thứ nhất.

Đặt $\theta = \arctan x$, với $-\frac{\pi}{2} < \theta < \frac{\pi}{2}$, nên $\cos\theta > 0$. Chia $\sin^2\theta + \cos^2\theta = 1$ cho $\cos^2\theta$ để được $\tan^2\theta + 1 = \frac{1}{\cos^2\theta}$. Vậy $\cos^2\theta = \frac{1}{1 + x^2}$ và $\cos\theta = \frac{1}{\sqrt{1 + x^2}}$. Cuối cùng $\sin\theta = \tan\theta \cos\theta = \frac{x}{\sqrt{1 + x^2}}$.
:::

::: example ex:atr-compose (Hai hàm hợp)
Tìm $\sin\left(\arccos\frac35\right)$ và $\cos\left(2\arcsin\frac13\right)$.

Theo @prop:atr-compositions, $\sin\left(\arccos\frac35\right) = \sqrt{1 - \frac{9}{25}} = \frac45$. Đây là tam giác có các cạnh 3, 4 và 5.

Với biểu thức thứ hai, đặt $a = \arcsin\frac13$. Công thức nhân đôi của Chương 10 (@eq:dha-double) cho $\cos 2a = 1 - 2\sin^2 a = 1 - \frac29 = \frac79$. Ở đây ta không cần $\cos a$.
:::

::: pitfall pit:atr-sign (Dấu của căn)
Trong $\sin(\arccos x) = \sqrt{1 - x^2}$, căn vẫn dương cả khi $x$ âm. Ví dụ, $\sin\left(\arccos\left(-\frac35\right)\right) = \frac45$, vì $\arccos\left(-\frac35\right)$ là một góc thuộc góc phần tư thứ hai. Một tam giác vẽ với một cạnh âm không cho ta biết dấu. Tập giá trị của hàm số ngược mới cho biết điều đó.
:::

## Arctan của một số nghịch đảo

Với $x > 0$, vẽ một tam giác vuông có hai cạnh góc vuông 1 và $x$. Các góc nhọn của nó là $\arctan x$ và $\arctan\frac1x$, và tổng của chúng bằng $\frac{\pi}{2}$. Vậy
$$ \arctan x + \arctan\frac1x = \frac{\pi}{2} \qquad (x > 0) . $$ {#eq:atr-reciprocal}
Với $x < 0$, tổng bằng $-\frac{\pi}{2}$, vì hàm arctan là hàm số lẻ. @exr:atr-reciprocal-pair yêu cầu một chứng minh không dùng tam giác.

::: check chk:atr-rules
1. Tìm $\arcsin\frac{2}{7} + \arccos\frac{2}{7}$ mà không dùng máy tính.
2. Rút gọn $\tan\left(\arccos\frac{5}{13}\right)$ và $\cos\left(\arctan\frac{3}{4}\right)$.
3. Chứng tỏ rằng $\cos(2\arctan x) = \frac{1 - x^2}{1 + x^2}$.
:::
