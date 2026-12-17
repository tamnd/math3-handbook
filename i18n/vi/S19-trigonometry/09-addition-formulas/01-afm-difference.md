---
title: "Côsin của một hiệu"
source: content/S19-trigonometry/09-addition-formulas/01-afm-difference.md
source_hash: "2e177b27"
translator: agent
reviewed_by: ""
---

Lấy các góc $a = 90^\circ$ và $b = 30^\circ$. Khi đó $\cos(a - b) = \cos 60^\circ = \frac12$. Nhưng $\cos 90^\circ - \cos 30^\circ = 0 - \frac{\sqrt3}{2}$, là một số âm. Vậy côsin của một hiệu không phải là hiệu các côsin. Trong mục này, ta tìm quy tắc đúng.

## Hai dây cung có cùng độ dài

Cho $a$ và $b$ là hai góc bất kỳ. Trên đường tròn đơn vị, góc $a$ có điểm $P = (\cos a, \sin a)$, và góc $b$ có điểm $Q = (\cos b, \sin b)$. Dây cung $PQ$ nối hai điểm này. Độ dài của nó chỉ phụ thuộc vào góc $a - b$ giữa hai tia $OP$ và $OQ$, chứ không phụ thuộc vào vị trí của hai điểm trên đường tròn. @fig:afm-chords cho thấy ý tưởng này.

::: figure fig:afm-chords {fig=s19-afm-chords width=1}
(a) Điểm $P$ của góc $a$ và điểm $Q$ của góc $b$, cùng với dây cung $PQ$. (b) Phép quay góc $-b$ quanh $O$ biến $Q$ thành $A = (1, 0)$ và biến $P$ thành điểm $P'$ của góc $a - b$. Hai dây cung có cùng độ dài.
:::

Quay toàn bộ hình quanh gốc tọa độ $O$ một góc $-b$. Theo Chương 5, phép quay biến điểm của $b$ thành điểm của $b - b = 0$, tức là $A = (1, 0)$. Nó biến điểm của $a$ thành điểm của $a - b$, tức là $P' = \left(\cos(a - b), \sin(a - b)\right)$. Một phép quay là một phép dời hình, nên nó giữ nguyên khoảng cách (@def:mov-rigid). Vậy dây cung $PQ$ và dây cung $P'A$ có cùng độ dài.

::: theorem thm:afm-cos-difference (Côsin của một hiệu)
Với mọi góc $a$ và $b$,
$$ \cos(a - b) = \cos a \cos b + \sin a \sin b . $$ {#eq:afm-cos-difference}
:::

::: proof
Ta tính $PQ^2$ và $P'A^2$ bằng công thức khoảng cách @eq:pyt-distance. Trước hết,
$$ PQ^2 = (\cos a - \cos b)^2 + (\sin a - \sin b)^2 . $$
Khai triển hai bình phương:
$$ PQ^2 = \cos^2 a + \sin^2 a + \cos^2 b + \sin^2 b - 2\cos a \cos b - 2\sin a \sin b . $$
Theo Chương 8, $\cos^2 a + \sin^2 a = 1$ và $\cos^2 b + \sin^2 b = 1$. Vậy
$$ PQ^2 = 2 - 2(\cos a \cos b + \sin a \sin b) . $$
Tương tự, với $c = a - b$,
$$ P'A^2 = (\cos c - 1)^2 + (\sin c - 0)^2 = \cos^2 c + \sin^2 c - 2\cos c + 1 = 2 - 2\cos c . $$
Hai dây cung có cùng độ dài, nên $PQ^2 = P'A^2$. Điều này cho $2 - 2(\cos a \cos b + \sin a \sin b) = 2 - 2\cos(a - b)$. Trừ hai vế cho 2 rồi chia cho $-2$.
:::

Chứng minh không xét góc phần tư của $a$ và $b$, và không cần $a > b$. Nó đúng với mọi góc, theo độ hay theo radian, vì phép quay và công thức khoảng cách không phụ thuộc vào độ lớn của các góc. Nếu $P = Q$, cả hai dây cung có độ dài 0, và công thức cho $\cos 0 = \cos^2 a + \sin^2 a = 1$, điều này đúng.

## Những ứng dụng đầu tiên

::: example ex:afm-cos-15 (Côsin của $15^\circ$)
Vì $15^\circ = 45^\circ - 30^\circ$, @thm:afm-cos-difference cho
$$ \cos 15^\circ = \cos 45^\circ \cos 30^\circ + \sin 45^\circ \sin 30^\circ = \frac{\sqrt2}{2} \cdot \frac{\sqrt3}{2} + \frac{\sqrt2}{2} \cdot \frac12 = \frac{\sqrt6 + \sqrt2}{4} . $$
Máy tính cầm tay ở chế độ độ cho $\cos 15^\circ \approx 0.9659$, và $\frac{\sqrt6 + \sqrt2}{4} \approx \frac{2.4495 + 1.4142}{4} \approx 0.9659$.
:::

Công thức cũng cho lại các tính chất đối xứng của Chương 5. Ta dùng các giá trị $\cos 0 = 1$, $\sin 0 = 0$, $\cos\frac{\pi}{2} = 0$ và $\sin\frac{\pi}{2} = 1$, có được từ các điểm $(1, 0)$ và $(0, 1)$.

::: proposition prop:afm-even-complement (Hai tính chất đối xứng từ công thức)
Với mọi góc $x$,

(a) $\cos(-x) = \cos x$;

(b) $\cos\left(\frac{\pi}{2} - x\right) = \sin x$ và $\sin\left(\frac{\pi}{2} - x\right) = \cos x$.
:::

::: proof
(a) Đặt $a = 0$ và $b = x$ trong @eq:afm-cos-difference: $\cos(0 - x) = \cos 0 \cos x + \sin 0 \sin x = \cos x$.

(b) Đặt $a = \frac{\pi}{2}$ và $b = x$: $\cos\left(\frac{\pi}{2} - x\right) = 0 \cdot \cos x + 1 \cdot \sin x = \sin x$. Điều này đúng với mọi $x$, nên nó đúng khi thay $x$ bằng $\frac{\pi}{2} - x$: $\cos\left(\frac{\pi}{2} - \left(\frac{\pi}{2} - x\right)\right) = \sin\left(\frac{\pi}{2} - x\right)$. Vế trái là $\cos x$.
:::

Với các góc nhọn, phần (b) là quy tắc của Chương 1: sin của một góc bằng côsin của góc phụ với nó. Bây giờ nó đúng với mọi góc.

::: pitfall pit:afm-open-bracket (Sin không phải là một dấu ngoặc)
Viết $\sin(a + b) = \sin a + \sin b$ hay $\cos(a - b) = \cos a - \cos b$ là sai. Sin và côsin là các hàm số, không phải các số nhân với một dấu ngoặc. Hãy thử mọi quy tắc kiểu này với hai góc mà bạn đã biết giá trị. Với $a = b = 45^\circ$, $\sin(a + b) = \sin 90^\circ = 1$, nhưng $\sin a + \sin b = \sqrt2 \approx 1.41$.
:::

::: check chk:afm-difference
1. Tìm lại $\cos 15^\circ$, lần này từ $15^\circ = 60^\circ - 45^\circ$.
2. Dùng @eq:afm-cos-difference để chứng tỏ rằng $\cos(x - \pi) = -\cos x$ với mọi $x$.
3. Cho $a = 100^\circ$ và $b = 40^\circ$. Kiểm tra @eq:afm-cos-difference bằng máy tính cầm tay.
:::
