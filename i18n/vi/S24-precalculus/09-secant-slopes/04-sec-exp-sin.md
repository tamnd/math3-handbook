---
title: "Hệ số góc của hàm mũ và của hàm sin"
source: content/S24-precalculus/09-secant-slopes/04-sec-exp-sin.md
source_hash: "3806386d"
translator: agent
reviewed_by: ""
---

Ta trở lại câu hỏi của chương: đồ thị của $y = 2^x$ dốc đến mức nào tại $(0, 1)$? Cát tuyến tới điểm tại $h$ có hệ số góc $\frac{2^h - 1}{h}$. Ở đây không có phép biến đổi đại số nào triệt tiêu được $h$, nên ta bắt đầu với một bảng từ cả hai phía.

| $h$ | 1 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|
| $\frac{2^h - 1}{h}$ | 1 | 0.7177 | 0.6956 | 0.6934 |
| $\frac{2^{-h} - 1}{-h}$ | 0.5 | 0.6697 | 0.6908 | 0.6929 |

Các hệ số góc từ bên phải giảm xuống và các hệ số góc từ bên trái tăng lên, và cả hai đều dừng lại gần $0.693$. Trong S18, @prop:logd-slope đã chứng minh rằng một dãy dây cung cho số $\ln 2 = 0.693\,147\ldots$ Để chứng minh rằng mọi dãy các bước đều cho số đó, trước hết ta xét cơ số $e$.

## Hệ số góc của e mũ x

Các dây cung của @prop:enum-chord trong S18 đến từ hai dãy $\left(1 + \frac1k\right)^k$ và $\left(1 + \frac1k\right)^{k+1}$, dần tới $e$ theo @prop:sql-e-limit. Chúng cho các cận $1 < \frac{e^h - 1}{h} < \frac{1}{1 - h}$ với các bước $h = \frac1k$. Các bước khác nằm giữa hai bước như vậy.

::: lemma lem:sec-exp-bounds (Các cận cho dây cung của e mũ x)
Cho $0 < |h| \le \frac12$, và gọi $k$ là số tự nhiên với $k \le \frac{1}{|h|} < k + 1$. Khi đó $k \ge 2$ và
$$ \frac{k - 1}{k + 1} < \frac{e^h - 1}{h} < \frac{k + 1}{k - 1}. $$
:::

::: proof
Vì $\frac{1}{|h|} \ge 2$ nên $k \ge 2$, và $\frac{1}{k + 1} < |h| \le \frac1k$. Trước hết cho $h > 0$. Theo quy tắc thứ tự @prop:rexp-order-real, $e^{1/(k+1)} < e^h \le e^{1/k}$. @prop:enum-chord với các bước $\frac{1}{k + 1}$ và $\frac1k$ cho
$$ 1 + \frac{1}{k + 1} < e^h < \frac{1}{1 - \frac1k} = \frac{k}{k - 1}, \qquad \text{nên} \qquad \frac{1}{k + 1} < e^h - 1 < \frac{1}{k - 1}. $$
Chia cho $h$, và dùng $k \le \frac1h < k + 1$: thương nằm giữa $\frac{k}{k + 1}$ và $\frac{k + 1}{k - 1}$, và $\frac{k}{k + 1} > \frac{k - 1}{k + 1}$.

Bây giờ cho $h = -u$ với $u > 0$. Khi đó
$$ \frac{e^{-u} - 1}{-u} = \frac{1 - e^{-u}}{u} = e^{-u} \cdot \frac{e^u - 1}{u}. $$
Trường hợp thứ nhất cho $\frac{k}{k + 1} < \frac{e^u - 1}{u} < \frac{k + 1}{k - 1}$ và $1 < e^u < \frac{k}{k - 1}$, nên $\frac{k - 1}{k} < e^{-u} < 1$. Nhân hai cận với nhau: được $\frac{k - 1}{k} \cdot \frac{k}{k + 1} = \frac{k - 1}{k + 1}$ ở dưới và $\frac{k + 1}{k - 1}$ ở trên.
:::

::: theorem thm:sec-exp (Hệ số góc của e mũ x)
Đồ thị của $y = e^x$ có hệ số góc $e^a$ tại điểm $(a, e^a)$. Nói riêng, hệ số góc của nó tại $(0, 1)$ bằng 1.
:::

::: proof
Trước hết cho $a = 0$, và cho $h_n \ne 0$ với $h_n \to 0$. Từ một chỉ số nào đó trở đi, $|h_n| \le \frac12$. Gọi $k_n$ là số tự nhiên của @lem:sec-exp-bounds. Khi đó $k_n + 1 > \frac{1}{|h_n|}$, và $\frac{1}{|h_n|} \to \infty$ theo @prop:sql-reciprocal, nên $k_n \to \infty$. Các cận của bổ đề là
$$ \frac{k_n - 1}{k_n + 1} = 1 - \frac{2}{k_n + 1} \qquad \text{và} \qquad \frac{k_n + 1}{k_n - 1} = 1 + \frac{2}{k_n - 1}, $$
và cả hai đều dần tới 1. Định lý kẹp @thm:sql-squeeze cho $\frac{e^{h_n} - 1}{h_n} \to 1$.

Với $a$ bất kỳ, quy tắc tính lũy thừa cho $e^{a + h} - e^a = e^a\left(e^h - 1\right)$. Vậy hệ số góc của cát tuyến tại $a$ bằng $e^a$ nhân với hệ số góc của cát tuyến tại 0, và nó dần tới $e^a \cdot 1$ theo quy tắc cho bội.
:::

Vậy đồ thị của $e^x$ tại mỗi điểm dốc đúng bằng độ cao của nó. Các cơ số khác suy ra được nhờ lôgarit tự nhiên.

::: corollary cor:sec-base (Hệ số góc của b mũ x)
Cho $b > 0$. Đồ thị của $y = b^x$ có hệ số góc $(\ln b)\, b^a$ tại điểm $(a, b^a)$. Với $b = 2$, hệ số góc tại $(0, 1)$ là $\ln 2 = 0.693\,147\ldots$
:::

::: proof
Đặt $c = \ln b$, khi đó $b = e^c$ và $b^x = e^{cx}$. Nếu $c = 0$ thì $b = 1$, hàm số là hằng, và hệ số góc của nó là $0 = (\ln 1) \cdot 1$. Cho $c \ne 0$, và cho $h_n \ne 0$ với $h_n \to 0$. Đặt $u_n = c h_n$, số này khác 0 và dần tới 0. Khi đó
$$ \frac{b^{h_n} - 1}{h_n} = c \cdot \frac{e^{u_n} - 1}{u_n} \to c \cdot 1 = c $$
theo @thm:sec-exp. Tại một điểm $a$, thừa số $b^a$ được đưa ra ngoài như trong chứng minh của định lý.
:::

Điều này trả lời câu hỏi ở đầu chương. Đồ thị của $2^x$ có hệ số góc $\ln 2 \approx 0.693$ tại $(0, 1)$, và tiếp tuyến tại đó là $y = 1 + 0.693\,147\ldots \cdot x$. @fig:sec-exp-slopes vẽ hệ số góc các cát tuyến của ba hàm mũ theo bước. Mỗi đường cong có một lỗ hổng tại $h = 0$, và độ cao của lỗ hổng là hệ số góc: $\ln 2$, 1 và $\ln 3$.

::: figure fig:sec-exp-slopes {fig=s24-sec-exp-slopes width=0.8}
Hệ số góc các cát tuyến $\frac{b^h - 1}{h}$ tại $(0, 1)$ theo bước $h$, với $b = 2$, $e$ và $3$. Mỗi đường cong có một lỗ hổng tại $h = 0$, ở các độ cao $\ln 2 = 0.693$, $1$ và $\ln 3 = 1.099$.
:::

## Hệ số góc của hàm sin

Với hàm sin tại 0, hệ số góc của cát tuyến là $\frac{\sin h - 0}{h} = \frac{\sin h}{h}$, thương của @thm:nfo-sinc. Với hàm côsin tại 0, nó là $\frac{\cos h - 1}{h}$.

::: lemma lem:sec-sin-zero (Sin và côsin tại 0)
Cho $h_n \ne 0$ với $h_n \to 0$. Khi đó $\frac{\sin h_n}{h_n} \to 1$ và $\frac{\cos h_n - 1}{h_n} \to 0$.
:::

::: proof
Từ một chỉ số nào đó trở đi, $|h_n| < \frac{\pi}{2}$, và @thm:nfo-sinc cho $\cos h_n < \frac{\sin h_n}{h_n} < 1$. Theo @prop:sql-inside, $\cos h_n \to \cos 0 = 1$, và định lý kẹp cho giới hạn thứ nhất. Với giới hạn thứ hai, công thức góc nhân đôi $\cos 2v = 1 - 2\sin^2 v$ với $v = \frac{h}{2}$ cho
$$ \frac{\cos h - 1}{h} = \frac{-2\sin^2 \frac{h}{2}}{h} = -\sin\frac{h}{2} \cdot \frac{\sin \frac{h}{2}}{\frac{h}{2}}. $$
Với $h = h_n$, thừa số thứ nhất dần tới $\sin 0 = 0$ theo @prop:sql-inside. Thừa số thứ hai dần tới 1 theo phần thứ nhất, áp dụng với các bước $\frac{h_n}{2} \to 0$. Tích dần tới 0.
:::

::: theorem thm:sec-sin (Hệ số góc của sin và côsin)
Tại $x = a$, đồ thị của $y = \sin x$ có hệ số góc $\cos a$, và đồ thị của $y = \cos x$ có hệ số góc $-\sin a$.
:::

::: proof
Theo [[addition-formulas|công thức cộng]], $\sin(a + h) = \sin a \cos h + \cos a \sin h$. Vậy
$$ \frac{\sin(a + h) - \sin a}{h} = \sin a \cdot \frac{\cos h - 1}{h} + \cos a \cdot \frac{\sin h}{h}. $$
Với các bước $h_n \to 0$, @lem:sec-sin-zero và @thm:sql-rules cho giới hạn $\sin a \cdot 0 + \cos a \cdot 1 = \cos a$. Tương tự, $\cos(a + h) = \cos a \cos h - \sin a \sin h$ cho
$$ \frac{\cos(a + h) - \cos a}{h} = \cos a \cdot \frac{\cos h - 1}{h} - \sin a \cdot \frac{\sin h}{h} \to -\sin a. $$
:::

@fig:sec-sin-slopes vẽ các tiếp tuyến của hàm sin tại năm điểm. Tại $0$ và $2\pi$ hệ số góc là $\cos 0 = 1$, và tiếp tuyến là đường thẳng $y = x$ gần gốc tọa độ. Tại $\frac{\pi}{2}$ và $\frac{3\pi}{2}$ hệ số góc bằng 0, và tại $\pi$ nó bằng $-1$.

::: figure fig:sec-sin-slopes {fig=s24-sec-sin-slopes width=0.9}
Đồ thị của $y = \sin x$ với $0 \le x \le 2\pi$, cùng các đoạn tiếp tuyến ngắn tại $x = 0$, $\frac{\pi}{2}$, $\pi$, $\frac{3\pi}{2}$ và $2\pi$. Hệ số góc của chúng là $1$, $0$, $-1$, $0$ và $1$, các giá trị của $\cos x$ tại đó.
:::

::: pitfall pit:sec-degrees (Hệ số góc của hàm sin cần radian)
Nếu $x$ được đo bằng độ, hàm số là $\sin\left(\frac{\pi x}{180}\right)$ theo radian, và hệ số góc của nó tại 0 là $\frac{\pi}{180} \approx 0.017\,45$, chứ không phải 1. Một máy tính để ở chế độ độ cho $\frac{\sin 1^\circ}{1} = 0.017\,45$. Các kết quả gọn gàng $\sin \to \cos$ và $\cos \to -\sin$ chỉ đúng với radian, và đó là lý do giải tích đo góc bằng radian.
:::

::: check chk:sec-exp-sin
1. Tìm hệ số góc của $y = e^x$ tại $x = 2$ và tại $x = \ln 5$.
2. Tìm hệ số góc của $y = 3^x$ tại $(0, 1)$ chính xác đến ba chữ số thập phân, và của $y = \left(\frac12\right)^x$ tại $(0, 1)$.
3. Tìm tiếp tuyến của $y = \sin x$ tại $(\pi, 0)$ và của $y = \cos x$ tại $\left(\frac{\pi}{2}, 0\right)$.
4. Tại những điểm nào của $[0, 2\pi]$ đồ thị của $\cos x$ có hệ số góc $-1$?
:::
