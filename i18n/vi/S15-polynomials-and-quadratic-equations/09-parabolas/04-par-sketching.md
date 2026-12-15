---
title: "Vẽ phác một parabol"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/04-par-sketching.md
source_hash: "daae1cfd"
translator: agent
reviewed_by: ""
---

Một hình vẽ phác không phải là một hình vẽ chính xác. Nó cho thấy hình dạng và các điểm quan trọng: đỉnh, các giao điểm với các trục, và hướng. Với @thm:par-vertex, ta tìm được các điểm này mà không cần một bảng giá trị.

## Một phương pháp

::: example ex:par-sketch
Vẽ phác $y = x^2 - 2x - 3$ (@fig:par-sketch).

1. Hướng: $a = 1 > 0$, nên parabol quay lên trên.
2. Đỉnh: $x = -\frac{-2}{2} = 1$, và $y = 1 - 2 - 3 = -4$. Đỉnh là $(1, -4)$, và trục là $x = 1$.
3. Giao điểm với trục $y$: $(0, -3)$.
4. Giao điểm với trục $x$: $x^2 - 2x - 3 = (x - 3)(x + 1)$, nên các nghiệm là $-1$ và $3$. Các điểm là $(-1, 0)$ và $(3, 0)$.
5. Điểm đối xứng: giao điểm với trục $y$ là $(0, -3)$ nằm ở bên trái trục, cách trục 1 đơn vị. Ảnh đối xứng $(2, -3)$ của nó nằm ở bên phải trục, cách trục 1 đơn vị, và cũng nằm trên đồ thị.
6. Vẽ một đường cong trơn hình chữ U đi qua năm điểm này, đối xứng qua $x = 1$.
:::

::: figure fig:par-sketch {fig=s15-par-sketch width=0.7}
Hình vẽ phác của $y = x^2 - 2x - 3$: đỉnh $(1, -4)$, trục $x = 1$, các giao điểm với các trục $(-1, 0)$, $(3, 0)$ và $(0, -3)$, và điểm đối xứng $(2, -3)$.
:::

Phương pháp tổng quát có các bước như vậy.

1. Tìm hướng từ dấu của $a$.
2. Tìm đỉnh: $h = -\frac{b}{2a}$, và độ cao của nó là giá trị tại $h$. Vẽ trục $x = h$ bằng một đường nét đứt.
3. Đánh dấu giao điểm với trục $y$ là $(0, c)$ và ảnh đối xứng $(2h, c)$ của nó.
4. Tính $D$. Nếu $D \ge 0$, hãy giải phương trình và đánh dấu các giao điểm với trục $x$.
5. Nếu bạn có ít hơn năm điểm, hãy thêm một điểm từ một bảng giá trị, và ảnh đối xứng của nó.
6. Vẽ một đường cong trơn. Gần đỉnh, nó bằng phẳng; ở xa đỉnh, nó dốc.

Ảnh đối xứng của $(0, c)$ là $(2h, c)$, vì trục nằm chính giữa $x = 0$ và $x = 2h$.

::: example ex:par-sketch-surd
Vẽ phác $y = -\frac12 x^2 + 2x + 1$.

Parabol quay xuống dưới. Đỉnh có $x = -\frac{2}{2 \cdot (-1/2)} = 2$ và $y = -2 + 4 + 1 = 3$. Vậy đỉnh là $(2, 3)$. Giao điểm với trục $y$ là $(0, 1)$, và ảnh đối xứng của nó là $(4, 1)$. Để tìm các giao điểm với trục $x$, nhân $-\frac12 x^2 + 2x + 1 = 0$ với $-2$: $x^2 - 4x - 2 = 0$. Công thức thu gọn cho $x = 2 \pm \sqrt{6}$, tức là khoảng $-0.45$ và $4.45$. Đánh dấu năm điểm này và vẽ hình vòm.
:::

Với một hình vẽ phác, các giá trị thập phân $-0.45$ và $4.45$ là đủ. Khi trả lời một câu hỏi về các giao điểm với các trục, hãy cho các giá trị đúng $2 \pm \sqrt6$.

::: pitfall pit:par-pointed
Một parabol không có góc nhọn tại đỉnh. Gần đỉnh, đường cong gần như nằm ngang. Một hình vẽ phác có chữ V nhọn tại đỉnh là đồ thị của một hàm số khác.
:::

## Trục từ các nghiệm

Khi đa thức ở dạng tích, trục dễ tìm hơn.

::: proposition prop:par-factored-axis (Trục từ các nghiệm)
Cho $a \ne 0$. Trục đối xứng của $y = a(x - r)(x - s)$ là đường thẳng $x = \frac{r + s}{2}$, nằm chính giữa các nghiệm.
:::

::: proof
Khai triển: $a(x - r)(x - s) = ax^2 - a(r + s)x + ars$. Vậy $b = -a(r + s)$, và theo @thm:par-vertex, trục là
$$ x = -\frac{b}{2a} = \frac{a(r + s)}{2a} = \frac{r + s}{2}. $$
:::

::: example ex:par-factored
Vẽ phác $y = 2(x + 1)(x - 3)$ (@fig:par-factored).

Các nghiệm là $-1$ và $3$, nên trục là $x = \frac{-1 + 3}{2} = 1$. Độ cao của đỉnh là $2(1 + 1)(1 - 3) = -8$. Giao điểm với trục $y$ có độ cao $2 \cdot 1 \cdot (-3) = -6$, và ảnh đối xứng của nó là $(2, -6)$. Parabol quay lên trên, vì $a = 2 > 0$.
:::

::: figure fig:par-factored {fig=s15-par-factored width=0.7}
Parabol $y = 2(x + 1)(x - 3)$. Trục $x = 1$ nằm chính giữa các nghiệm $-1$ và $3$.
:::

@prop:par-factored-axis có một dạng tổng quát hơn. Hai điểm của một parabol ở cùng độ cao là ảnh đối xứng của nhau. Vậy trục nằm chính giữa chúng.

::: proposition prop:par-equal-values (Các giá trị bằng nhau)
Cho $f(x) = ax^2 + bx + c$ với $a \ne 0$, và cho $p \ne q$. Nếu $f(p) = f(q)$, thì trục đối xứng của đồ thị là $x = \frac{p + q}{2}$.
:::

::: proof
Trừ: $f(p) - f(q) = a(p^2 - q^2) + b(p - q) = (p - q)\bigl(a(p + q) + b\bigr)$. Hiệu này bằng 0, và $p - q \ne 0$, nên $a(p + q) + b = 0$ theo @thm:zp-zero-product. Do đó $p + q = -\frac{b}{a}$, và $\frac{p + q}{2} = -\frac{b}{2a}$. Theo @thm:par-vertex, đây là trục.
:::

::: example ex:par-equal-values
Một parabol $y = ax^2 + bx + c$ đi qua $(-2, 5)$ và $(6, 5)$. Khi đó trục của nó là $x = \frac{-2 + 6}{2} = 2$. Ta không biết $a$, $b$ hay $c$, nhưng ta biết trục.
:::

::: pitfall pit:par-mid-not-vertex
Trung điểm của các nghiệm cho hoành độ của đỉnh. Nó không cho độ cao của đỉnh. Để tìm độ cao, hãy thay $x$ này vào đa thức.
:::

::: check chk:par-sketching
1. Vẽ phác $y = x^2 + 4x$ và $y = -x^2 + 4$. Đánh dấu đỉnh và mọi giao điểm với các trục.
2. Tìm ảnh đối xứng của giao điểm với trục $y$ của $y = x^2 - 6x + 2$.
3. Tìm trục và đỉnh của $y = -3(x - 2)(x - 6)$.
4. Một parabol đi qua $(1, 7)$ và $(9, 7)$. Tìm trục của nó.
:::
