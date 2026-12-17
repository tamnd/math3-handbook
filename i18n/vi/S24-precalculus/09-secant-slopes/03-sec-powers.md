---
title: "Hệ số góc của lũy thừa và căn"
source: content/S24-precalculus/09-secant-slopes/03-sec-powers.md
source_hash: "810d9bd0"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = x^3$ dốc đến mức nào tại điểm $(2, 8)$? Hệ số góc của cát tuyến với bước $h \ne 0$ là
$$ \frac{(2 + h)^3 - 8}{h} = \frac{12h + 6h^2 + h^3}{h} = 12 + 6h + h^2. $$
Với $h = 0.1$ nó bằng $12.61$, với $h = -0.1$ nó bằng $11.41$, và với $h = \pm 0.01$ nó bằng $12.0601$ và $11.9401$. Nếu $h_n \to 0$ thì $6h_n \to 0$ và $h_n^2 \to 0$ theo @thm:sql-rules, nên các hệ số góc dần tới 12. Hệ số góc là 12. Các bước tương tự dùng được cho mọi lũy thừa, với định lý nhị thức của S21 thay cho khai triển của $(2 + h)^3$.

## Lũy thừa với số mũ nguyên

::: theorem thm:sec-power (Hệ số góc của một lũy thừa)
Cho $n \ge 1$ là một số tự nhiên. Đồ thị của $y = x^n$ có hệ số góc $n a^{n-1}$ tại điểm $(a, a^n)$.
:::

::: proof
Với $n = 1$, mọi cát tuyến của $y = x$ đều là chính đường thẳng đó, với hệ số góc $1 = 1 \cdot a^0$. Cho $n \ge 2$. Theo [[binomial-theorem-school|định lý nhị thức]],
$$ (a + h)^n = a^n + n a^{n-1} h + \binom{n}{2} a^{n-2} h^2 + \dots + h^n. $$
Trừ đi $a^n$ và chia cho $h \ne 0$:
$$ \frac{(a + h)^n - a^n}{h} = n a^{n-1} + h \left( \binom{n}{2} a^{n-2} + \binom{n}{3} a^{n-3} h + \dots + h^{n-2} \right). $$
Cho $h_k \ne 0$ và $h_k \to 0$ khi $k \to \infty$. Mỗi lũy thừa $h_k^j$ với $j \ge 1$ dần tới 0 theo quy tắc tích, nên biểu thức trong ngoặc dần tới $\binom{n}{2} a^{n-2}$ theo quy tắc tổng. Khi đó $h_k$ nhân với biểu thức trong ngoặc dần tới $0 \cdot \binom{n}{2} a^{n-2} = 0$, và hệ số góc của các cát tuyến dần tới $n a^{n-1}$.
:::

Chứng minh cho thấy nhiều hơn giới hạn. Hệ số góc của cát tuyến là số $n a^{n-1}$ cộng với một số hạng có thừa số $h$, và chính số hạng này bị bước co lại loại bỏ. @fig:sec-powers vẽ các tiếp tuyến tại $(1, 1)$, nơi hệ số góc của $x^n$ là $n$.

::: figure fig:sec-powers {fig=s24-sec-powers width=0.95}
(a) Các đồ thị của $y = x^2$, $y = x^3$ và $y = x^4$ đều đi qua $(1, 1)$. Tiếp tuyến của chúng tại đó, vẽ nét đứt, có hệ số góc 2, 3 và 4. (b) Các đồ thị của $y = \sqrt x$ và $y = \frac1x$ cũng đi qua $(1, 1)$, với tiếp tuyến có hệ số góc $\frac12$ và $-1$.
:::

::: pitfall pit:sec-binomial (Lũy thừa của một tổng)
$(a + h)^n$ không phải là $a^n + h^n$. Với sai lầm này, hệ số góc của cát tuyến của $x^n$ sẽ là $\frac{h^n}{h} = h^{n-1}$, dần tới 0 khi $n \ge 2$, và mọi lũy thừa sẽ nằm ngang ở mọi nơi. Chính các số hạng ở giữa của định lý nhị thức mang hệ số góc.
:::

## Tổng và bội

Một đa thức là tổng các bội của lũy thừa, nên ta cần thêm một quy tắc.

::: proposition prop:sec-sum-rule (Hệ số góc của tổng và bội)
Giả sử các đồ thị của $f$ và $g$ có hệ số góc $p$ và $q$ tại $x = a$, và cho $c$ là một số. Khi đó đồ thị của $f + g$ có hệ số góc $p + q$ tại $a$, và đồ thị của $cf$ có hệ số góc $cp$. Một hàm hằng có hệ số góc 0 ở mọi nơi.
:::

::: proof
Với $h \ne 0$, hệ số góc của cát tuyến của $f + g$ là
$$ \frac{f(a + h) + g(a + h) - f(a) - g(a)}{h} = \frac{f(a + h) - f(a)}{h} + \frac{g(a + h) - g(a)}{h}, $$
tổng các hệ số góc của cát tuyến của $f$ và $g$. Với một dãy $h_n \to 0$ các bước khác 0, hai phần dần tới $p$ và $q$, và quy tắc tổng của @thm:sql-rules cho $p + q$. Với $cf$, hệ số góc của cát tuyến bằng $c$ nhân với hệ số góc của cát tuyến của $f$, và quy tắc cho bội cho $cp$. Với một hàm hằng, mọi cát tuyến đều nằm ngang, với hệ số góc 0.
:::

::: example ex:sec-cubic (Một tiếp tuyến của hàm bậc ba)
Cho $f(x) = x^3 - 3x$. Theo @thm:sec-power và @prop:sec-sum-rule, đồ thị của nó có hệ số góc $3a^2 - 3$ tại $x = a$. Tại điểm $(2, 2)$ hệ số góc là $3 \cdot 4 - 3 = 9$, và tiếp tuyến là $y = 2 + 9(x - 2)$, tức là $y = 9x - 16$. Tại $x = 1$ và $x = -1$ hệ số góc bằng 0, và các tiếp tuyến tại đó nằm ngang.
:::

## Hàm nghịch đảo và căn bậc hai

Với $\frac1x$ và $\sqrt x$, S21 không có định lý nhị thức nào, nhưng hệ số góc của cát tuyến rút gọn được theo một cách khác.

::: proposition prop:sec-reciprocal (Hệ số góc của 1 chia x)
Cho $a \ne 0$. Đồ thị của $y = \frac1x$ có hệ số góc $-\frac{1}{a^2}$ tại điểm $\left(a, \frac1a\right)$.
:::

::: proof
Lấy một khoảng mở quanh $a$ không chứa 0. Với một bước $h \ne 0$ sao cho $a + h$ nằm trong khoảng này, quy đồng mẫu số các phân số:
$$ \frac{1}{h}\left(\frac{1}{a + h} - \frac{1}{a}\right) = \frac{1}{h} \cdot \frac{a - (a + h)}{a(a + h)} = -\frac{1}{a(a + h)}. $$
Nếu $h_n \to 0$ thì $a(a + h_n) \to a^2 \ne 0$, và quy tắc thương của @thm:sql-rules cho $-\frac{1}{a(a + h_n)} \to -\frac{1}{a^2}$.
:::

::: proposition prop:sec-root (Hệ số góc của căn bậc hai)
Cho $a > 0$. Đồ thị của $y = \sqrt x$ có hệ số góc $\frac{1}{2\sqrt a}$ tại điểm $(a, \sqrt a)$.
:::

::: proof
Với một bước $h \ne 0$ sao cho $a + h > 0$, nhân cả tử và mẫu của hệ số góc của cát tuyến với biểu thức liên hợp $\sqrt{a + h} + \sqrt a$. [[difference-of-squares|Hiệu hai bình phương]] cho
$$ \frac{\sqrt{a + h} - \sqrt a}{h} = \frac{(a + h) - a}{h\left(\sqrt{a + h} + \sqrt a\right)} = \frac{1}{\sqrt{a + h} + \sqrt a}. $$
Nếu $h_n \to 0$ thì $a + h_n \to a$, và $\sqrt{a + h_n} \to \sqrt a$ theo @prop:sql-inside. Mẫu số dần tới $2\sqrt a > 0$, và quy tắc thương cho hệ số góc $\frac{1}{2\sqrt a}$.
:::

Hai kết quả này khớp với quy tắc của @thm:sec-power. Với $n = -1$, quy tắc $n a^{n-1}$ cho $-a^{-2} = -\frac{1}{a^2}$, và với $n = \frac12$ nó cho $\frac12 a^{-1/2} = \frac{1}{2\sqrt a}$. N1 chứng minh quy tắc này với mọi số mũ thực.

Tại $a = 0$, căn bậc hai không có hệ số góc. Hệ số góc các cát tuyến của nó là $\frac{\sqrt h}{h} = \frac{1}{\sqrt h}$ với $h > 0$, và chúng tăng không giới hạn khi $h$ co lại: đồ thị rời gốc tọa độ đi thẳng lên, dọc theo trục $y$. Tiếp tuyến tại đó thẳng đứng, và một đường thẳng đứng không có hệ số góc.

::: check chk:sec-powers
1. Tìm hệ số góc của $y = x^5$ tại $(-1, -1)$ và tại $(2, 32)$.
2. Tìm tiếp tuyến của $y = x^3 - 2x^2 + 4$ tại điểm có $x = 2$.
3. Tìm hệ số góc của $y = \frac1x$ tại $\left(2, \frac12\right)$ và của $y = \sqrt x$ tại $(9, 3)$.
4. Đồ thị của $y = x^3 - 12x$ có tiếp tuyến nằm ngang ở đâu?
:::
