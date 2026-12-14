---
title: Dạng lượng giác
source: content/S23-vectors-and-complex-numbers/08-polar-form/02-the-polar-form.md
source_hash: "fd740ea4"
translator: agent
reviewed_by: ""
---

Cho $z = a + bi \ne 0$, đặt $r = |z|$, và gọi $\theta$ là một acgumen của $z$. Theo @def:polar-argument, $a = r\cos\theta$ và $b = r\sin\theta$. Vậy ta có thể viết $z$ chỉ bằng khoảng cách và hướng của nó.

::: definition def:polar-form (Dạng lượng giác)
Cho $z \ne 0$ là một số phức có môđun $r = |z|$ và một acgumen $\theta$. Ta gọi biểu thức
$$ z = r(\cos\theta + i\sin\theta) $$ {#eq:polar-form}
là một **dạng lượng giác** của $z$.
:::

::: lean def:polar-form
:::

Các số $r$ và $\theta$ là tọa độ cực của điểm $z$. Trong một dạng lượng giác, thừa số $r$ là số dương, và cùng một góc $\theta$ xuất hiện trong côsin và trong sin. Mỗi $z \ne 0$ có nhiều dạng lượng giác, mỗi acgumen cho một dạng. Khi dùng $\theta = \arg z$, ta được một dạng trong số đó, và ta gọi nó là dạng lượng giác với acgumen chính. Số $0$ không có dạng lượng giác, vì nó không có acgumen.

## Đổi từ dạng này sang dạng kia

Để đổi từ dạng lượng giác sang dạng $a + bi$, hãy tính $a = r\cos\theta$ và $b = r\sin\theta$. Để đổi từ $a + bi$ sang dạng lượng giác, hãy tính $r = \sqrt{a^2 + b^2}$, rồi tìm một acgumen từ góc phần tư và @eq:polar-arg-formula.

::: example ex:polar-convert
Viết $z = -\sqrt{3} + i$ dưới dạng lượng giác. Môđun là $r = \sqrt{3 + 1} = 2$. Số này nằm ở góc phần tư thứ hai, với $a < 0$ và $b > 0$. Vậy $\arg z = \arctan(-1/\sqrt{3}) + \pi = -\pi/6 + \pi = 5\pi/6$ (@fig:polar-form-convert). Do đó
$$ -\sqrt{3} + i = 2\left(\cos\frac{5\pi}{6} + i\sin\frac{5\pi}{6}\right). $$

Chiều ngược lại: $4\left(\cos\left(-\frac{2\pi}{3}\right) + i\sin\left(-\frac{2\pi}{3}\right)\right) = 4\left(-\frac{1}{2} - \frac{\sqrt{3}}{2}\,i\right) = -2 - 2\sqrt{3}\,i$.
:::

::: figure fig:polar-form-convert {fig=s23-polar-form-convert width=0.6}
Số $z = -\sqrt{3} + i$. Tam giác vuông có hai cạnh góc vuông $\sqrt{3}$ và $1$ cho góc $\pi/6$ với phần âm của trục thực, nên $\arg z = \pi - \pi/6 = 5\pi/6$. Môđun là $r = 2$.
:::

Với các góc $\pi/6$, $\pi/4$, $\pi/3$ và các bội của chúng, sin và côsin có giá trị đúng. Với các số khác, máy tính cầm tay cho giá trị thập phân: $3 + 4i = 5(\cos\theta + i\sin\theta)$ với $\theta = \arctan(4/3) \approx 0.927$.

## Khi nào hai dạng lượng giác bằng nhau?

Hai dạng lượng giác có thể trông khác nhau mà vẫn cho cùng một số. Mệnh đề sau cho biết chính xác khi nào điều đó xảy ra.

::: proposition prop:polar-equal (Hai dạng lượng giác bằng nhau)
Cho $r > 0$ và $s > 0$. Khi đó $r(\cos\alpha + i\sin\alpha) = s(\cos\beta + i\sin\beta)$ khi và chỉ khi $r = s$ và $\alpha - \beta = 2\pi k$ với một số nguyên $k$.
:::

::: proof
Môđun của $r(\cos\alpha + i\sin\alpha)$ là $\sqrt{r^2\cos^2\alpha + r^2\sin^2\alpha} = r$. Vậy hai số bằng nhau cho $r = s$. Khi đó $\cos\alpha = \cos\beta$ và $\sin\alpha = \sin\beta$, nên $\alpha$ và $\beta$ là acgumen của cùng một số. Theo Mục 1, chúng hơn kém nhau $2\pi k$. Ngược lại, nếu $r = s$ và $\alpha = \beta + 2\pi k$ thì các côsin bằng nhau và các sin bằng nhau.
:::

::: lean prop:polar-equal
:::

Vậy mỗi số có một môđun duy nhất, và các acgumen của nó được xác định sai khác một bội của $2\pi$. Đó là tất cả những gì ta cần cho mục sau.

## Những biểu thức không phải dạng lượng giác

Một biểu thức có thừa số âm, hoặc có dấu trừ trước $i\sin$, không phải là dạng lượng giác. Để viết lại nó, hãy dùng $\cos(\theta + \pi) = -\cos\theta$, $\sin(\theta + \pi) = -\sin\theta$, $\cos(-\theta) = \cos\theta$ và $\sin(-\theta) = -\sin\theta$.

::: example ex:polar-not-polar
Biểu thức $-2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$ có thừa số âm $-2$. Phép quay một góc $\pi$ đổi cả hai dấu, nên biểu thức này bằng $2\left(\cos\frac{7\pi}{6} + i\sin\frac{7\pi}{6}\right)$. Với acgumen chính, nó là $2\left(\cos\left(-\frac{5\pi}{6}\right) + i\sin\left(-\frac{5\pi}{6}\right)\right)$.

Biểu thức $3\left(\cos\frac{\pi}{5} - i\sin\frac{\pi}{5}\right)$ có một dấu trừ. Nó bằng $3\left(\cos\left(-\frac{\pi}{5}\right) + i\sin\left(-\frac{\pi}{5}\right)\right)$.
:::

Ví dụ thứ hai là một số phức liên hợp. Nếu $z = r(\cos\theta + i\sin\theta)$ thì
$$ \overline{z} = r(\cos\theta - i\sin\theta) = r\big(\cos(-\theta) + i\sin(-\theta)\big). $$ {#eq:polar-conjugate}
Phép đối xứng qua trục thực giữ nguyên môđun và đổi dấu acgumen, như ở Chương 7. Tương tự, $-z = r\big(\cos(\theta + \pi) + i\sin(\theta + \pi)\big)$: số đối là ảnh của $z$ qua phép quay nửa vòng.

Với acgumen chính, $\arg \overline{z} = -\arg z$ với mọi $z$ không phải là số thực âm. Với số thực âm $z$, ta có $\overline{z} = z$, và $\arg \overline{z} = \pi$, không phải $-\pi$.

::: check chk:polar-form
1. Viết $1 + i$, $-3$ và $-2i$ dưới dạng lượng giác với acgumen chính.
2. Viết $6\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$ dưới dạng $a + bi$.
3. Biểu thức $3\left(\cos\frac{\pi}{4} - i\sin\frac{\pi}{4}\right)$ có phải là dạng lượng giác không? Nếu không, hãy viết lại nó.
4. Cho $z = 2\left(\cos\frac{\pi}{5} + i\sin\frac{\pi}{5}\right)$. Hãy cho dạng lượng giác của $\overline{z}$ và của $-z$.
:::
