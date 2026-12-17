---
title: "Bất đẳng thức tam giác"
source: content/S24-precalculus/03-inequalities-and-means/03-ieq-triangle.md
source_hash: "71909704"
translator: agent
reviewed_by: ""
---

Đi 3 bước sang phải trên trục số, rồi thêm 2 bước nữa. Bạn dừng lại cách điểm xuất phát 5 bước. Bây giờ đi 3 bước sang phải rồi 5 bước sang trái. Bạn đã đi 8 bước, nhưng chỉ dừng lại cách điểm xuất phát 2 bước. Khoảng cách đến điểm xuất phát không vượt quá số bước đã đi, và nhỏ hơn khi các bước đi ngược chiều nhau.

## Bất đẳng thức

@fig:ieq-triangle-steps vẽ hai lần đi đó. Một bước $a$ tiếp theo là một bước $b$ dừng lại tại $a + b$, nên khoảng cách đến điểm xuất phát là $|a + b|$, còn quãng đường đi có độ dài $|a| + |b|$.

::: figure fig:ieq-triangle-steps {fig=s24-ieq-triangle-steps width=0.9}
Hai lần đi gồm một bước $a$ rồi một bước $b$. Trên: $a = 3$ và $b = 2$ đi cùng chiều, và lần đi dừng tại $|a + b| = 5 = |a| + |b|$. Dưới: $a = 3$ và $b = -5$ đi ngược chiều, bước thứ hai đi lùi lại, và lần đi dừng tại $-2$, nên $|a + b| = 2 < |a| + |b| = 8$.
:::

::: theorem thm:ieq-triangle (Bất đẳng thức tam giác cho giá trị tuyệt đối)
Với mọi số thực $a$ và $b$,
$$ |a + b| \le |a| + |b|. $$
Dấu bằng xảy ra đúng khi $ab \ge 0$, tức là khi $a$ và $b$ không trái dấu.
:::

::: proof
Với mọi số $u$ ta có $-|u| \le u \le |u|$, vì $|u|$ là $u$ hoặc $-u$ và không âm. Vậy
$$ -|a| \le a \le |a|, \qquad -|b| \le b \le |b|. $$
Cộng hai chuỗi này (quy tắc thứ ba của @prop:ieq-rules) cho
$$ -\left(|a| + |b|\right) \le a + b \le |a| + |b|. $$
Theo @prop:ieq-abs-interval với $\le$ và $r = |a| + |b|$, điều này nói rằng $|a + b| \le |a| + |b|$. (Nếu $|a| + |b| = 0$ thì $a = b = 0$, và cả hai vế đều bằng 0.)

Về dấu bằng, cả hai vế đều không âm, nên theo @prop:ieq-squares ta có thể so sánh bình phương của chúng:
$$ |a + b|^2 = a^2 + 2ab + b^2, \qquad \left(|a| + |b|\right)^2 = a^2 + 2|ab| + b^2. $$
Hai biểu thức này bằng nhau đúng khi $ab = |ab|$, tức là khi $ab \ge 0$.
:::

Đây là **bất đẳng thức tam giác cho giá trị tuyệt đối**. Tên gọi đến từ mặt phẳng. S12 đã chỉ ra rằng mỗi cạnh của một tam giác ngắn hơn tổng hai cạnh còn lại, đó là [[triangle-inequality|bất đẳng thức tam giác]] cho các cạnh, và @sec:modulus của S23 đã chỉ ra điều tương tự cho số phức, $|z + w| \le |z| + |w|$. Trên trục số, tam giác bị dẹt: ba đỉnh của nó là 0, $a$ và $a + b$.

Bất đẳng thức mở rộng được cho nhiều số hạng hơn. Với ba số, $|a + b + c| \le |a + b| + |c| \le |a| + |b| + |c|$, theo định lý dùng hai lần, và tương tự cho số số hạng bất kỳ.

## Hai dạng suy ra

::: corollary cor:ieq-distances (Khoảng cách qua một điểm thứ ba)
Với mọi số thực $x$, $y$ và $z$,
$$ |x - z| \le |x - y| + |y - z|. $$
:::

::: proof
Áp dụng @thm:ieq-triangle cho $a = x - y$ và $b = y - z$, có tổng là $x - z$.
:::

Nói bằng lời: khoảng cách từ $x$ đến $z$ không vượt quá khoảng cách từ $x$ đến $y$ cộng với khoảng cách từ $y$ đến $z$. Đi vòng qua $y$ không bao giờ ngắn hơn.

::: corollary cor:ieq-reverse (Bất đẳng thức tam giác ngược)
Với mọi số thực $a$ và $b$,
$$ \big| |a| - |b| \big| \le |a - b|. $$
:::

::: proof
Viết $a = (a - b) + b$. Theo @thm:ieq-triangle, $|a| \le |a - b| + |b|$, nên $|a| - |b| \le |a - b|$. Đổi chỗ $a$ và $b$ cho $|b| - |a| \le |b - a| = |a - b|$. Vậy số $|a| - |b|$ và số đối của nó đều không vượt quá $|a - b|$, và đó chính là khẳng định.
:::

Dạng ngược cho một cận dưới. Nếu $|x| \le 1$ thì $|x^2 - 4| \ge 4 - |x|^2 \ge 4 - 1 = 3$. Một cận dưới cho mẫu số của một phân thức là một cận trên cho phân thức: với $|x| \le 1$,
$$ \left|\frac{1}{x^2 - 4}\right| \le \frac{1}{3}. $$

::: pitfall pit:ieq-minus (Sai dấu)
Ta dễ muốn viết $|a - b| \le |a| - |b|$. Điều này sai: với $a = 1$ và $b = -1$, vế trái là 2 còn vế phải là 0. Cận trên đúng là $|a - b| \le |a| + |b|$, từ @thm:ieq-triangle với $-b$ thay cho $b$. Một dấu trừ bên trong dấu giá trị tuyệt đối trở thành dấu cộng bên ngoài.
:::

## Gần đến mức nào là đủ gần?

Giả sử $x$ gần 2. Khi đó $x^2$ gần 4 đến mức nào? Câu hỏi này là bước đầu tiên hướng tới giới hạn của Chương 8 và N1.

::: example ex:ieq-bound-square (Một cận ở gần một điểm)
Cho $|x - 2| < 0.1$. Phân tích hiệu thành nhân tử: $|x^2 - 4| = |x - 2|\,|x + 2|$. Thừa số thứ nhất nhỏ hơn 0.1. Với thừa số thứ hai, viết $x + 2 = (x - 2) + 4$ và dùng bất đẳng thức tam giác:
$$ |x + 2| \le |x - 2| + 4 < 0.1 + 4 = 4.1. $$
Vậy $|x^2 - 4| < 0.1 \cdot 4.1 = 0.41$. Khi $x$ cách 2 không quá 0.1, bình phương $x^2$ cách 4 không quá 0.41.
:::

@fig:ieq-window biểu diễn điều này như một ô cửa sổ trên đồ thị. Cận này gần với giá trị thật: tại $x = 2.1$ bình phương là $4.41$. Các bước tương tự dùng được cho mọi khoảng cách. Nếu $|x - 2| < d$ với $d \le 1$ thì $|x + 2| < 5$, và $|x^2 - 4| < 5d$. Để $x^2$ cách 4 không quá 0.001, chỉ cần $x$ cách 2 không quá 0.0002.

::: figure fig:ieq-window {fig=s24-ieq-window width=0.9}
Trái: đồ thị của $y = x^2$, với một ô nhỏ quanh điểm $(2, 4)$. Phải: ô đó được phóng to. Với $1.9 < x < 2.1$, các giá trị của $x^2$ nằm giữa 3.61 và 4.41, bên trong dải từ 3.59 đến 4.41 mà ước lượng $|x^2 - 4| < 0.41$ cho.
:::

::: example ex:ieq-bound-poly (Một cận trên một đoạn)
$|x^3 - 2x + 1|$ có thể lớn đến mức nào khi $-2 \le x \le 2$? Theo bất đẳng thức tam giác với ba số hạng,
$$ |x^3 - 2x + 1| \le |x|^3 + 2|x| + 1 \le 8 + 4 + 1 = 13. $$
Cận này tìm được nhanh, nhưng nó có thể lớn hơn giá trị lớn nhất thật sự. Ở đây giá trị tại $x = 2$ là 5 và giá trị tại $x = -2$ là $-3$. Một cận không cần là cận tốt nhất mới hữu ích.
:::

::: check chk:ieq-triangle
1. Tìm các số $a$ và $b$ với $|a + b| < |a| + |b|$, và các số với $|a + b| = |a| + |b|$.
2. Cho $|x - 3| < 0.01$. Chứng minh rằng $|x^2 - 9| < 0.0601$.
3. Chứng minh rằng $|x| \le 2$ kéo theo $|x^2 + x - 1| \le 7$.
4. Dùng @cor:ieq-reverse để chỉ ra rằng $|x - 5| < 1$ kéo theo $|x| > 4$.
:::
