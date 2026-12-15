---
title: "Lũy thừa"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/01-exp-powers.md
source_hash: "0599ac27"
translator: agent
reviewed_by: ""
---

Một hình vuông có cạnh 5 cm có diện tích $5 \times 5 = 25$ cm². Một hình lập phương có cạnh 5 cm có thể tích $5 \times 5 \times 5 = 125$ cm³. Trong cả hai trường hợp, ta nhân một số với chính nó lặp đi lặp lại. Những tích như vậy xuất hiện thường xuyên đến mức chúng có một tên gọi ngắn và một cách viết ngắn.

::: definition def:exp-power (Lũy thừa)
Cho $a$ là một số và $n$ là một số tự nhiên với $n \ge 1$. **Lũy thừa** bậc $n$ của $a$ là tích của $n$ thừa số, mỗi thừa số bằng $a$:
$$ a^n = \underbrace{a \cdot a \cdot \ldots \cdot a}_{n \text{ thừa số}}. $$
Số $a$ là **cơ số** của lũy thừa, và số $n$ là **số mũ** của nó.
:::

Vậy $5^3 = 5 \cdot 5 \cdot 5 = 125$, với cơ số 5 và số mũ 3. Lũy thừa bậc một là chính số đó: $a^1 = a$, một tích có một thừa số. Ta đọc $a^n$ là “$a$ mũ $n$” hay “lũy thừa bậc $n$ của $a$”. Lũy thừa bậc hai $a^2$ là bình phương của $a$, và lũy thừa bậc ba $a^3$ là lập phương của $a$. Các tên gọi này đến từ diện tích của một hình vuông và thể tích của một hình lập phương (@fig:exp-square-cube).

::: figure fig:exp-square-cube {fig=s15-exp-square-cube width=0.9}
(a) Một hình vuông cạnh 3 chứa $3^2 = 9$ hình vuông đơn vị. (b) Một hình lập phương cạnh 3 chứa $3^3 = 27$ hình lập phương đơn vị: 3 lớp, mỗi lớp 9 hình.
:::

Số mũ đếm các thừa số, không phải các số hạng. Tổng $a + a + a$ là $3a$, nhưng tích $a \cdot a \cdot a$ là $a^3$.

::: example ex:exp-compute
Tính các lũy thừa.

(a) $2^6 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 64$.

(b) $10^4 = 10 \cdot 10 \cdot 10 \cdot 10 = 10\,000$. Một lũy thừa của 10 với số mũ $n$ là số 1 theo sau bởi $n$ chữ số 0.

(c) $\left(\frac{2}{3}\right)^3 = \frac{2}{3} \cdot \frac{2}{3} \cdot \frac{2}{3} = \frac{8}{27}$.

(d) $(0.1)^3 = 0.1 \cdot 0.1 \cdot 0.1 = 0.001$.

(e) $1^{50} = 1$ và $0^{7} = 0$, vì mỗi thừa số là 1, hay mỗi thừa số là 0.
:::

::: example ex:exp-not-power
Biểu thức $2 \cdot 3 \cdot 3$ không phải là một lũy thừa của một số theo nghĩa của @def:exp-power, vì các thừa số của nó không bằng nhau hết. Ta có thể viết nó thành $2 \cdot 3^2 = 18$. Ngoài ra, $3^4$ và $4^3$ là hai số khác nhau: $3^4 = 81$ và $4^3 = 64$. Cơ số và số mũ không thể đổi chỗ cho nhau.
:::

## Lũy thừa của số âm

Cơ số có thể là số âm. Khi đó dấu của lũy thừa phụ thuộc vào số mũ.

::: example ex:exp-negative-base
(a) $(-2)^2 = (-2)(-2) = 4$.

(b) $(-2)^3 = (-2)(-2)(-2) = 4 \cdot (-2) = -8$.

(c) $(-2)^4 = (-8)(-2) = 16$ và $(-2)^5 = 16 \cdot (-2) = -32$.
:::

Các dấu trong @ex:exp-negative-base xen kẽ nhau: cộng, trừ, cộng, trừ (@fig:exp-signs). Mệnh đề tiếp theo nói rằng điều này luôn xảy ra.

::: figure fig:exp-signs {fig=s15-exp-signs width=0.85}
Các điểm $(n, (-2)^n)$ với $n = 1$ đến $5$. Các số mũ chẵn cho các điểm nằm trên trục, và các số mũ lẻ cho các điểm nằm dưới trục. Độ lớn gấp đôi sau mỗi bước.
:::

::: proposition prop:exp-sign (Dấu của một lũy thừa)
Cho $a > 0$ và $n \ge 1$ là một số tự nhiên. Khi đó $(-a)^n = a^n$ khi $n$ chẵn, và $(-a)^n = -a^n$ khi $n$ lẻ. Nói riêng, lũy thừa của một số âm là số dương với số mũ chẵn và là số âm với số mũ lẻ.
:::

::: proof
Lũy thừa $(-a)^n$ là một tích của $n$ thừa số $-a$. Mỗi thừa số là $(-1) \cdot a$. Ta đổi thứ tự các thừa số, điều này được phép theo tính chất giao hoán và kết hợp:
$$ (-a)^n = \underbrace{(-1) \cdot \ldots \cdot (-1)}_{n \text{ thừa số}} \cdot \underbrace{a \cdot \ldots \cdot a}_{n \text{ thừa số}} = (-1)^n a^n. $$
Bây giờ ta tìm $(-1)^n$. Nhóm các thừa số $-1$ thành từng cặp. Mỗi cặp cho $(-1)(-1) = 1$. Nếu $n$ chẵn, mọi thừa số đều nằm trong các cặp, nên $(-1)^n = 1$. Nếu $n$ lẻ, còn thừa lại một thừa số $-1$, nên $(-1)^n = 1 \cdot (-1) = -1$. Do đó $(-a)^n = a^n$ với $n$ chẵn và $(-a)^n = -a^n$ với $n$ lẻ. Vì $a^n > 0$ là một tích của các số dương, câu cuối của mệnh đề suy ra.
:::

Chứng minh cũng cho thấy bình phương của một số bất kỳ không bao giờ âm. Nếu $a > 0$ thì $a^2 > 0$; nếu $a < 0$ thì $a^2 = (-a)^2 > 0$; và $0^2 = 0$. Vậy $x^2 \ge 0$ với mọi số $x$, và $x^2 = 0$ chỉ khi $x = 0$. Ta dùng sự thật này nhiều lần trong cuốn sách.

## Lũy thừa và thứ tự thực hiện các phép tính

Trong một biểu thức, ta tính lũy thừa trước các phép nhân và phép cộng. Số mũ chỉ thuộc về ký hiệu đứng ngay trước nó, trừ khi dấu ngoặc nói khác đi. Vậy $2 \cdot 3^2 = 2 \cdot 9 = 18$, nhưng $(2 \cdot 3)^2 = 6^2 = 36$.

::: pitfall pit:exp-minus-square ($-3^2$ có bằng 9 không?)
Không. Trong $-3^2$, số mũ chỉ thuộc về số 3. Bình phương trước, rồi lấy số đối: $-3^2 = -(3^2) = -9$. Với dấu ngoặc, $(-3)^2 = (-3)(-3) = 9$. Tương tự, $-x^2$ có nghĩa là $-(x^2)$. Với $x = -3$, nó có giá trị $-(-3)^2 = -9$, không phải 9. Khi bạn thay một chữ bằng một số âm, hãy viết số đó trong dấu ngoặc.
:::

::: example ex:exp-order
Tìm giá trị của mỗi biểu thức với $x = -2$.

(a) $x^2 + 3x = (-2)^2 + 3(-2) = 4 - 6 = -2$.

(b) $-x^3 = -\left((-2)^3\right) = -(-8) = 8$.

(c) $(3x)^2 = (-6)^2 = 36$, nhưng $3x^2 = 3 \cdot 4 = 12$.

(d) $2x^4 - x = 2 \cdot 16 - (-2) = 34$.
:::

## So sánh các lũy thừa

Với cơ số lớn hơn 1, các lũy thừa tăng khi số mũ tăng: $2 < 4 < 8 < 16$. Với cơ số nằm giữa 0 và 1, chúng nhỏ đi: $\frac{1}{2} > \frac{1}{4} > \frac{1}{8}$. Lí do là $a^{n+1} = a^n \cdot a$. Nếu $a > 1$, số dương $a^n$ được nhân với một số lớn hơn 1, nên nó lớn lên. Nếu $0 < a < 1$, nó được nhân với một số nhỏ hơn 1, nên nó nhỏ đi.

Các lũy thừa có cùng số mũ theo thứ tự của các cơ số của chúng: nếu $0 \le x < y$ thì $x^n < y^n$ với mỗi số tự nhiên $n \ge 1$. Ta chứng minh điều này với $n = 2$ ở đây, và bạn chứng minh trường hợp tổng quát trong @exr:exp-compare-powers. Nếu $0 \le x < y$ thì $x \cdot x \le x \cdot y < y \cdot y$. Bước thứ nhất đúng vì $x \le y$ và $x \ge 0$, và bước thứ hai đúng vì $x < y$ và $y > 0$. Vậy $x^2 < y^2$.

::: example ex:exp-compare
Số nào lớn hơn, $2^{10}$ hay $10^3$? Ta có $2^{10} = 1024$ và $10^3 = 1000$, nên $2^{10}$ lớn hơn một chút. Đây là lí do một kilobyte bộ nhớ máy tính từng là 1024 byte chứ không phải 1000: 1024 là một lũy thừa của 2 gần với 1000.
:::

::: check chk:exp-powers
1. Tính $3^5$, $(-1)^{9}$, $\left(-\frac{1}{2}\right)^4$ và $(0.2)^3$.
2. Tìm giá trị của $-x^2 + x^3$ với $x = -1$ và với $x = 2$.
3. $(-5)^{6}$ là số dương hay số âm? Còn $-5^{6}$ thì sao? Hãy nêu lí do.
4. Số nào lớn hơn, $3^4$ hay $4^3$?
:::
