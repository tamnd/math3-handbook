---
title: "Parabol tổng quát"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/03-par-general.md
source_hash: "1c6c871c"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = x^2 - 4x + 3$ là một parabol, nhưng đỉnh của nó ở đâu? Phương trình không ở dạng đỉnh. Chương 7 cho ta biết cách đưa nó về dạng này: hoàn thành bình phương. Sau đó Mục 2 làm phần còn lại.

## Đỉnh của $y = ax^2 + bx + c$

Hoàn thành bình phương: $x^2 - 4x + 3 = (x - 2)^2 - 4 + 3 = (x - 2)^2 - 1$. Vậy đồ thị của $y = x^2 - 4x + 3$ là đồ thị của $y = x^2$ được dịch sang phải 2 đơn vị và xuống dưới 1 đơn vị. Đỉnh của nó là $(2, -1)$, và trục của nó là $x = 2$. Các bước tương tự dùng được cho mọi hàm số bậc hai.

::: theorem thm:par-vertex (Parabol tổng quát)
Cho $a \ne 0$, và cho $D = b^2 - 4ac$. Đồ thị của $y = ax^2 + bx + c$ là đồ thị của $y = ax^2$ sau một phép dịch. Nó là một parabol với

1. đỉnh $\left(-\frac{b}{2a}, -\frac{D}{4a}\right)$ và trục đối xứng $x = -\frac{b}{2a}$;
2. hướng quay lên trên nếu $a > 0$ và quay xuống dưới nếu $a < 0$;
3. giao điểm với trục $y$ là $(0, c)$;
4. hai giao điểm với trục $x$ nếu $D > 0$, một giao điểm nếu $D = 0$, và không có giao điểm nào nếu $D < 0$. Các giao điểm với trục $x$ là các điểm $(r, 0)$ với $r$ là các nghiệm của $ax^2 + bx + c = 0$.
:::

::: proof
Theo @prop:cs-general-form,
$$ ax^2 + bx + c = a(x - h)^2 + k \quad\text{với}\quad h = -\frac{b}{2a}, \quad k = c - \frac{b^2}{4a} = \frac{4ac - b^2}{4a} = -\frac{D}{4a}. $$
Vậy các phần 1 và 2 suy ra từ @prop:par-vertex-form.

3. Tại $x = 0$, giá trị là $a \cdot 0 + b \cdot 0 + c = c$.

4. Một điểm $(r, 0)$ nằm trên đồ thị khi và chỉ khi $ar^2 + br + c = 0$, tức là khi $r$ là một nghiệm. Theo @thm:qf-discriminant, phương trình có hai nghiệm nếu $D > 0$, một nghiệm nếu $D = 0$, và không có nghiệm nếu $D < 0$.
:::

Vậy mọi hàm số bậc hai đều có đồ thị là một parabol, và tất cả các parabol này là bản sao của các đồ thị $y = ax^2$. Hai parabol có cùng $a$ thì bằng nhau: parabol này là parabol kia sau một phép dịch.

::: example ex:par-vertex
Tìm đỉnh, trục và các giao điểm với các trục của $y = -2x^2 + 4x + 6$.

Ở đây $a = -2$, $b = 4$, $c = 6$. Đỉnh có $x = -\frac{4}{2 \cdot (-2)} = 1$. Độ cao của nó là giá trị tại $x = 1$: $-2 + 4 + 6 = 8$. Vậy đỉnh là $(1, 8)$, trục là $x = 1$, và parabol quay xuống dưới. Giao điểm với trục $y$ là $(0, 6)$. Phương trình $-2x^2 + 4x + 6 = 0$ là $x^2 - 2x - 3 = 0$, tức là $(x - 3)(x + 1) = 0$. Vậy các giao điểm với trục $x$ là $(-1, 0)$ và $(3, 0)$.
:::

Trong ví dụ, ta tìm độ cao của đỉnh bằng giá trị $f(1)$, không dùng $-\frac{D}{4a}$. Cả hai cho cùng một số: $D = 16 + 48 = 64$, và $-\frac{64}{-8} = 8$. Giá trị tại $x = -\frac{b}{2a}$ thường là phép tính dễ hơn.

::: pitfall pit:par-vertex-sign
Đỉnh có $x = -\frac{b}{2a}$, với một dấu trừ. Với $y = x^2 + 6x + 5$, đỉnh ở $x = -3$, không phải ở $x = 3$. Hãy kiểm tra bằng dạng hoàn thành bình phương: $(x + 3)^2 - 4$.
:::

## Sáu hình

Dấu của $a$ cho biết hướng, và dấu của $D$ cho biết số giao điểm với trục $x$. Kết hợp lại, chúng cho sáu hình (@fig:par-cases-up và @fig:par-cases-down).

::: figure fig:par-cases-up {fig=s15-par-cases-up width=1}
Ba trường hợp khi $a > 0$: (a) $D > 0$, hai giao điểm với trục $x$; (b) $D = 0$, đỉnh nằm trên trục $x$; (c) $D < 0$, toàn bộ parabol nằm ở phía trên trục $x$.
:::

::: figure fig:par-cases-down {fig=s15-par-cases-down width=1}
Ba trường hợp khi $a < 0$: (a) $D > 0$, hai giao điểm với trục $x$; (b) $D = 0$, đỉnh nằm trên trục $x$; (c) $D < 0$, toàn bộ parabol nằm ở phía dưới trục $x$.
:::

Các hình (c) cho biết một điều về các giá trị của đa thức. Nếu $a > 0$ và $D < 0$, đồ thị nằm ở phía trên trục $x$, nên mọi giá trị đều dương. Ta chứng minh điều đó.

::: proposition prop:par-sign (Một đa thức không có nghiệm)
Cho $a \ne 0$ và $D = b^2 - 4ac < 0$. Khi đó với mọi $x$, số $ax^2 + bx + c$ cùng dấu với $a$.
:::

::: proof
Viết $ax^2 + bx + c = a(x - h)^2 + k$ với $k = -\frac{D}{4a}$, như trong chứng minh của @thm:par-vertex. Khi đó
$$ \frac{ax^2 + bx + c}{a} = (x - h)^2 + \frac{k}{a} = (x - h)^2 - \frac{D}{4a^2}. $$
Ở đây $(x - h)^2 \ge 0$, và $-\frac{D}{4a^2} > 0$, vì $D < 0$ và $4a^2 > 0$. Vậy thương dương, và $ax^2 + bx + c$ cùng dấu với $a$.
:::

Ví dụ, $x^2 - x + 1 > 0$ với mọi $x$, vì $a = 1 > 0$ và $D = 1 - 4 = -3 < 0$. Và $-2x^2 + 3x - 5 < 0$ với mọi $x$, vì $a < 0$ và $D = 9 - 40 < 0$.

::: example ex:par-which-picture
Mỗi đồ thị sau là hình nào? Không vẽ.

(a) $y = 3x^2 - x - 2$: $a > 0$, $D = 1 + 24 = 25 > 0$. Quay lên trên, hai giao điểm với trục $x$.

(b) $y = -x^2 + 6x - 9$: $a < 0$, $D = 36 - 36 = 0$. Quay xuống dưới, đỉnh nằm trên trục $x$, tại $(3, 0)$.

(c) $y = -x^2 + 2x - 5$: $a < 0$, $D = 4 - 20 < 0$. Quay xuống dưới, nằm ở phía dưới trục $x$.
:::

::: pitfall pit:par-c-not-vertex
Số $c$ là độ cao tại chỗ parabol gặp trục $y$, không phải độ cao của đỉnh. Chúng chỉ bằng nhau khi $b = 0$. Với $y = x^2 - 4x + 3$, giao điểm với trục $y$ có độ cao 3, nhưng đỉnh có độ cao $-1$.
:::

::: check chk:par-general
1. Tìm đỉnh và trục: (a) $y = x^2 + 8x + 10$ (b) $y = -x^2 + 2x + 3$ (c) $y = 2x^2 - 6x$.
2. Tìm mọi giao điểm với các trục của $y = x^2 - 2x - 8$.
3. $y = 2x^2 + 4x + 5$ là hình nào trong sáu hình? Bạn có thể nói gì về các giá trị của nó?
4. Đỉnh của $y = x^2 + bx + 7$ ở $x = 3$. Tìm $b$ và độ cao của đỉnh.
:::
