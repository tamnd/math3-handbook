---
title: "Bốn công thức"
source: content/S19-trigonometry/09-addition-formulas/02-afm-sum.md
source_hash: "279296e3"
translator: agent
reviewed_by: ""
---

Khi đã có công thức cho $\cos(a - b)$, mỗi công thức còn lại chỉ cần vài dòng. Ta thay $b$ bằng $-b$, hoặc thay một góc bằng góc phụ với nó, và dùng các tính chất đối xứng của @prop:afm-even-complement.

## Sin là hàm số lẻ

Trước hết ta cần quy tắc cho $\sin(-x)$. Chương 5 tìm ra nó bằng phép đối xứng qua trục $x$. Ở đây nó được suy ra từ công thức.

::: proposition prop:afm-sine-odd (Sin là hàm số lẻ)
Với mọi góc $x$, $\sin(-x) = -\sin x$.
:::

::: proof
Theo @prop:afm-even-complement (b), khi thay $x$ bằng $-x$, $\sin(-x) = \cos\left(\frac{\pi}{2} + x\right) = \cos\left(x - \left(-\frac{\pi}{2}\right)\right)$. Theo @eq:afm-cos-difference, biểu thức này bằng $\cos x \cos\left(-\frac{\pi}{2}\right) + \sin x \sin\left(-\frac{\pi}{2}\right)$. Góc $-\frac{\pi}{2}$ có điểm $(0, -1)$, nên $\cos\left(-\frac{\pi}{2}\right) = 0$ và $\sin\left(-\frac{\pi}{2}\right) = -1$. Vậy $\sin(-x) = -\sin x$.
:::

## Các công thức

::: theorem thm:afm-addition (Các công thức cộng)
Với mọi góc $a$ và $b$,
$$ \begin{aligned} \cos(a + b) &= \cos a \cos b - \sin a \sin b , \\ \cos(a - b) &= \cos a \cos b + \sin a \sin b , \\ \sin(a + b) &= \sin a \cos b + \cos a \sin b , \\ \sin(a - b) &= \sin a \cos b - \cos a \sin b . \end{aligned} $$ {#eq:afm-addition}
:::

::: proof
Dòng thứ hai là @thm:afm-cos-difference. Với dòng thứ nhất, viết $a + b = a - (-b)$ và dùng dòng thứ hai với $-b$:
$$ \cos(a + b) = \cos a \cos(-b) + \sin a \sin(-b) = \cos a \cos b - \sin a \sin b , $$
theo @prop:afm-even-complement (a) và @prop:afm-sine-odd. Với dòng thứ ba, dùng @prop:afm-even-complement (b) hai lần:
$$ \sin(a + b) = \cos\left(\left(\tfrac{\pi}{2} - a\right) - b\right) = \cos\left(\tfrac{\pi}{2} - a\right)\cos b + \sin\left(\tfrac{\pi}{2} - a\right)\sin b = \sin a \cos b + \cos a \sin b . $$
Với dòng cuối, dùng dòng thứ ba khi thay $b$ bằng $-b$, và lại dùng hai tính chất đối xứng.
:::

Bốn công thức này là các **công thức cộng**. Hãy học chúng theo từng cặp. Các công thức côsin để các côsin đi với nhau và các sin đi với nhau, và dấu ở giữa ngược với dấu trong góc. Các công thức sin ghép một sin với một côsin, và dấu ở giữa giống dấu trong góc.

::: example ex:afm-sin-75 (Sin của $75^\circ$)
Theo công thức thứ ba,
$$ \sin 75^\circ = \sin 45^\circ \cos 30^\circ + \cos 45^\circ \sin 30^\circ = \frac{\sqrt2}{2} \cdot \frac{\sqrt3}{2} + \frac{\sqrt2}{2} \cdot \frac12 = \frac{\sqrt6 + \sqrt2}{4} \approx 0.966 . $$
Đây chính là số $\cos 15^\circ$ trong @ex:afm-cos-15, và điều này phải như vậy, vì $75^\circ$ và $15^\circ$ là hai góc phụ nhau. Câu hỏi ở đầu chương đã có lời giải.
:::

::: example ex:afm-shift-pi (Dịch chuyển một đoạn $\pi$ và $\frac{\pi}{2}$)
Với mọi $x$,
$$ \sin(x + \pi) = \sin x \cos\pi + \cos x \sin\pi = -\sin x , \qquad \cos\left(x + \tfrac{\pi}{2}\right) = \cos x \cdot 0 - \sin x \cdot 1 = -\sin x . $$
Quy tắc thứ hai nói rằng đồ thị của côsin, khi dịch sang trái $\frac{\pi}{2}$, là đồ thị của sin lấy đối xứng qua trục $x$. Bạn có thể kiểm tra điều này trên các đồ thị của Chương 7.
:::

::: example ex:afm-from-values (Một tổng từ các giá trị cho trước)
Cho $a$ và $b$ là các góc nhọn với $\sin a = \frac35$ và $\cos b = \frac{5}{13}$. Tìm $\sin(a + b)$ và $\cos(a + b)$.

Với một góc nhọn, sin và côsin đều dương. Vậy $\cos a = \sqrt{1 - \frac{9}{25}} = \frac45$ và $\sin b = \sqrt{1 - \frac{25}{169}} = \frac{12}{13}$. Khi đó
$$ \sin(a + b) = \frac35 \cdot \frac{5}{13} + \frac45 \cdot \frac{12}{13} = \frac{63}{65} , \qquad \cos(a + b) = \frac45 \cdot \frac{5}{13} - \frac35 \cdot \frac{12}{13} = -\frac{16}{65} . $$
Côsin âm, nên $a + b$ lớn hơn $90^\circ$. Kiểm tra: $\left(\frac{63}{65}\right)^2 + \left(\frac{16}{65}\right)^2 = \frac{3969 + 256}{4225} = 1$.
:::

## Một hình vẽ cho các góc nhọn

Chứng minh ở trên đúng với mọi góc. Với hai góc nhọn có tổng là góc nhọn, còn có một hình vẽ cho thấy ngay công thức cho $\sin(a + b)$. Hình đó là @fig:afm-rectangle.

::: figure fig:afm-rectangle {fig=s19-afm-rectangle width=0.8}
Một tam giác vuông $OPQ$ có cạnh huyền $OQ = 1$ và góc $b$ tại $O$ đặt trên một tam giác vuông $ORP$ có góc $a$ tại $O$. Khi đó $OP = \cos b$ và $PQ = \sin b$. Độ cao của $Q$ là $\sin(a + b)$, và nó bằng tổng hai độ cao $\sin a \cos b$ và $\cos a \sin b$.
:::

Trong tam giác $OPQ$, $OP = \cos b$ và $PQ = \sin b$. Điểm $P$ có độ cao $OP \sin a = \sin a \cos b$. Đoạn thẳng $PQ$ tạo với phương thẳng đứng góc $a$, vì $PQ$ vuông góc với $OP$ và phương thẳng đứng vuông góc với trục $x$. Vậy $Q$ cao hơn $P$ một đoạn $PQ \cos a = \cos a \sin b$. Độ cao của $Q$ là $\sin(a + b)$, vì $OQ = 1$ và $OQ$ tạo với trục $x$ góc $a + b$. Điều này lại cho ta công thức.

::: check chk:afm-sum
1. Tìm chính xác $\cos 75^\circ$ và $\sin 15^\circ$.
2. Rút gọn $\sin 50^\circ \cos 10^\circ + \cos 50^\circ \sin 10^\circ$ và $\cos 80^\circ \cos 20^\circ + \sin 80^\circ \sin 20^\circ$.
3. Chứng tỏ rằng $\sin\left(x + \frac{\pi}{2}\right) = \cos x$ và $\cos(x + \pi) = -\cos x$.
:::
