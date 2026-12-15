---
title: "Hệ theo x + y và xy"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/04-sys-symmetric.md
source_hash: "9a08d5f1"
translator: agent
reviewed_by: ""
---

Hệ $x + y = 3$, $xy = -10$ của @ex:sys-two-unknowns có các nghiệm $(5, -2)$ và $(-2, 5)$. Nghiệm thứ hai là nghiệm thứ nhất với $x$ và $y$ đổi chỗ cho nhau. Đây không phải là tình cờ: bản thân hệ không thay đổi khi ta đổi chỗ $x$ và $y$. Trong mục này ta giải những hệ như vậy bằng tổng và tích, như ở Chương 11.

## Hệ đối xứng

::: definition def:sys-symmetric (Hệ đối xứng)
Một hệ phương trình theo $x$ và $y$ là một **hệ đối xứng** khi mỗi phương trình của nó không thay đổi nếu ta đổi chỗ $x$ và $y$.
:::

Hệ $x + y = 5$, $xy = 6$ là đối xứng. Hệ $x^2 + y^2 = 13$, $x + y = 5$ cũng vậy. Hệ $x - y = 1$, $xy = 6$ không đối xứng: phép đổi chỗ biến $x - y$ thành $y - x$. Mỗi phương trình của một hệ đối xứng có một biểu thức đối xứng ở vế trái (@def:vieta-symmetric).

::: proposition prop:sys-symmetric-swap (Các nghiệm đổi chỗ)
Nếu $(u, v)$ là một nghiệm của một hệ đối xứng, thì $(v, u)$ cũng là một nghiệm.
:::

::: proof
Mỗi phương trình không thay đổi khi đổi chỗ $x$ và $y$. Vậy phương trình đúng với $x = v$, $y = u$ khi và chỉ khi nó đúng với $x = u$, $y = v$.
:::

## Phương pháp

Đặt $S = x + y$ và $P = xy$. Theo @prop:vieta-symmetric, nhiều biểu thức đối xứng là biểu thức theo $S$ và $P$. Ví dụ, $x^2 + y^2 = S^2 - 2P$ và $x^3 + y^3 = S^3 - 3PS$. Ngoài ra $x^2 y + x y^2 = xy(x + y) = PS$.

1. Viết mỗi phương trình theo $S$ và $P$.
2. Giải hệ mới để tìm $S$ và $P$. Thường thì nó đơn giản hơn hệ cũ.
3. Với mỗi cặp $(S, P)$, tìm $x$ và $y$ là các nghiệm của $t^2 - St + P = 0$ (@prop:vieta-converse). Có các nghiệm thực khi và chỉ khi $S^2 \ge 4P$.
4. Nếu các nghiệm $u$ và $v$ khác nhau, cặp $(S, P)$ cho hai nghiệm $(u, v)$ và $(v, u)$. Nếu $u = v$, nó cho một nghiệm $(u, u)$.

Bước 3 đúng theo cả hai chiều. Nếu $x$ và $y$ có tổng $S$ và tích $P$, thì chúng là các nghiệm của $t^2 - St + P = 0$ theo @prop:vieta-converse. Ngược lại, nếu $u$ và $v$ là các nghiệm, thì $u + v = S$ và $uv = P$ theo hệ thức Vi-ét.

::: example ex:sys-sp
Giải hệ $x + y = 5$, $xy = 6$.

Ở đây $S = 5$ và $P = 6$ đã cho. Phương trình $t^2 - 5t + 6 = 0$ có các nghiệm 2 và 3. Vậy các nghiệm là $(2, 3)$ và $(3, 2)$.
:::

::: example ex:sys-squares
Giải hệ $x^2 + y^2 = 13$, $x + y = 5$.

Viết $x^2 + y^2 = S^2 - 2P$. Với $S = 5$, phương trình thứ nhất trở thành $25 - 2P = 13$, nên $P = 6$. Như trong @ex:sys-sp, các nghiệm là $(2, 3)$ và $(3, 2)$.
:::

Phương pháp thế cũng giải được hệ này: $y = 5 - x$ cho $x^2 + (5 - x)^2 = 13$, tức là $2x^2 - 10x + 12 = 0$. Phương pháp với $S$ và $P$ ngắn hơn, và nó cho thấy ngay rằng các nghiệm đi thành từng cặp đổi chỗ.

::: example ex:sys-rectangle
Đường chéo của một hình chữ nhật là 13 cm, và chu vi của nó là 34 cm. Tìm các cạnh của nó.

Gọi các cạnh là $x$ cm và $y$ cm. Khi đó $x + y = 17$, và theo định lý Pythagoras $x^2 + y^2 = 169$ (@fig:sys-rectangle). Vậy $S = 17$ và $S^2 - 2P = 169$, tức là $289 - 2P = 169$ và $P = 60$. Các cạnh là các nghiệm của $t^2 - 17t + 60 = 0$, tức là 5 và 12. Hình chữ nhật có các cạnh 5 cm và 12 cm.
:::

::: figure fig:sys-rectangle {fig=s15-sys-rectangle width=0.6}
Một hình chữ nhật có các cạnh $x$ và $y$ và đường chéo 13. Chu vi cho $x + y = 17$, và định lý Pythagoras cho $x^2 + y^2 = 169$. Đáp số là $x = 12$, $y = 5$, hoặc cùng hình chữ nhật đó được xoay đi.
:::

::: example ex:sys-two-values
Giải hệ $x^2 + y^2 + x + y = 18$, $xy = 6$.

Theo $S$ và $P$ hệ là $S^2 - 2P + S = 18$, $P = 6$. Vậy $S^2 + S - 30 = 0$, tức là $(S - 5)(S + 6) = 0$. Có hai trường hợp.

Nếu $S = 5$ và $P = 6$: ở đây $S^2 = 25 \ge 24 = 4P$, và $t^2 - 5t + 6 = 0$ cho 2 và 3.

Nếu $S = -6$ và $P = 6$: ở đây $S^2 = 36 \ge 24$, và $t^2 + 6t + 6 = 0$ cho $-3 + \sqrt3$ và $-3 - \sqrt3$.

Hệ có bốn nghiệm: $(2, 3)$, $(3, 2)$, $\left(-3 + \sqrt3, -3 - \sqrt3\right)$ và $\left(-3 - \sqrt3, -3 + \sqrt3\right)$.
:::

## Một đường thẳng và một đường tròn

Đường tròn $x^2 + y^2 = r^2$ có tâm $(0, 0)$ và bán kính $r$ không thay đổi khi đổi chỗ $x$ và $y$. Với một đường thẳng $x + y = S$ nó cho một hệ đối xứng.

::: example ex:sys-circle-lines
Tìm các điểm chung của đường tròn $x^2 + y^2 = 25$ với các đường thẳng $x + y = 7$, $x + y = 1$ và $x + y = 8$ (@fig:sys-circle).

Trong mỗi trường hợp $x^2 + y^2 = S^2 - 2P = 25$, nên $P = \frac{S^2 - 25}{2}$.

Với $S = 7$: $P = 12$, và $t^2 - 7t + 12 = 0$ cho 3 và 4. Các điểm chung là $(3, 4)$ và $(4, 3)$.

Với $S = 1$: $P = -12$, và $t^2 - t - 12 = 0$ cho 4 và $-3$. Các điểm chung là $(4, -3)$ và $(-3, 4)$.

Với $S = 8$: $P = \frac{39}{2}$, và $S^2 - 4P = 64 - 78 < 0$. Không có điểm chung. Đường thẳng đi qua bên ngoài đường tròn.
:::

::: figure fig:sys-circle {fig=s15-sys-circle width=0.6}
Đường tròn $x^2 + y^2 = 25$ và ba đường thẳng song song. Đường thẳng $x + y = 7$ cắt nó tại $(3, 4)$ và $(4, 3)$. Đường thẳng $x + y = 1$ cắt nó tại $(4, -3)$ và $(-3, 4)$. Đường thẳng $x + y = 8$ không gặp nó.
:::

Một đường thẳng và một đường tròn cũng gặp nhau tại hai điểm, tại một điểm hoặc không gặp nhau. Một đường thẳng có đúng một điểm chung với đường tròn là tiếp tuyến của đường tròn; S16 nghiên cứu những tiếp tuyến như vậy bằng hình học. @exr:sys-circle-tangent tìm các số $S$ để đường thẳng $x + y = S$ tiếp xúc với đường tròn.

::: pitfall pit:sys-forgot-swap (Nghiệm bị mất và cặp không thể có)
Có hai lỗi thường gặp với các hệ đối xứng. Thứ nhất, một học sinh giải $t^2 - 5t + 6 = 0$ và viết một nghiệm $x = 2$, $y = 3$. Nhưng $(3, 2)$ cũng là một nghiệm. Thứ hai, một học sinh giải $x + y = 2$, $xy = 5$ và viết “$x$ và $y$ là các nghiệm của $t^2 - 2t + 5 = 0$” mà không kiểm tra. Ở đây $S^2 = 4 < 20 = 4P$, nên không có nghiệm thực, và hệ không có nghiệm.
:::

::: check chk:sys-symmetric
1. Những hệ nào là đối xứng? (a) $x + y = 4$, $x^2 + y^2 = 10$ (b) $x - y = 4$, $xy = 5$ (c) $x^2 y + x y^2 = 6$, $x + y = 3$
2. Giải hệ $x + y = 4$, $x^2 + y^2 = 10$.
3. Giải hệ $x + y = 3$, $x^2 y + x y^2 = 6$.
4. Tìm các điểm chung của đường tròn $x^2 + y^2 = 5$ và đường thẳng $x + y = 3$.
:::
