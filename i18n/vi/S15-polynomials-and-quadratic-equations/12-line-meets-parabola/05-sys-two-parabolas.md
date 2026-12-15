---
title: "Hai parabol"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/05-sys-two-parabolas.md
source_hash: "8888adeb"
translator: agent
reviewed_by: ""
---

Hai parabol $y = f(x)$ và $y = g(x)$ gặp nhau ở chỗ $f(x) = g(x)$. Ta trừ hai phương trình và được một phương trình theo $x$. Bậc của nó có thể là 2, 1 hoặc 0, và trường hợp nào cũng có thể xảy ra.

## Trừ hai phương trình

::: example ex:sys-parabolas-two
Tìm các điểm chung của $y = x^2 - 2x$ và $y = -x^2 + 4x - 4$.

Tại một điểm chung $x^2 - 2x = -x^2 + 4x - 4$, tức là $2x^2 - 6x + 4 = 0$, hay $x^2 - 3x + 2 = 0$. Vậy $(x - 1)(x - 2) = 0$, và $x = 1$ hoặc $x = 2$. Phương trình thứ nhất cho $y = -1$ và $y = 0$. Các điểm chung là $(1, -1)$ và $(2, 0)$ (@fig:sys-two-parabolas).

Kiểm tra trong phương trình thứ hai: $-1 + 4 - 4 = -1$ và $-4 + 8 - 4 = 0$.
:::

::: example ex:sys-parabolas-one
Tìm các điểm chung của $y = x^2 + 2x$ và $y = x^2 - 4x + 6$.

Phương trình $x^2 + 2x = x^2 - 4x + 6$ trở thành $6x = 6$, vì các hạng tử $x^2$ triệt tiêu nhau. Vậy $x = 1$ và $y = 1 + 2 = 3$. Hai parabol có đúng một điểm chung, $(1, 3)$.
:::

Trong @ex:sys-parabolas-one hai parabol có cùng hệ số cao nhất 1. Theo @prop:par-vertex-form, cả hai parabol là parabol $y = x^2$ được dịch chuyển, nên chúng có cùng hình dạng. Chúng cắt nhau và không tiếp xúc: tại $(1, 3)$ parabol thứ nhất có tiếp tuyến với hệ số góc $2 + 2 = 4$ và parabol thứ hai có $2 - 4 = -2$.

::: figure fig:sys-two-parabolas {fig=s15-sys-two-parabolas width=1}
(a) Các parabol $y = x^2 - 2x$ và $y = -x^2 + 4x - 4$ quay về hai hướng ngược nhau và gặp nhau tại $(1, -1)$ và $(2, 0)$. (b) Các parabol $y = x^2 + 2x$ và $y = x^2 - 4x + 6$ có cùng hình dạng và gặp nhau một lần, tại $(1, 3)$.
:::

::: example ex:sys-parabolas-symmetric
Tìm các điểm chung của $y = x^2$ và $y = 4 - x^2$.

Ở đây $x^2 = 4 - x^2$, nên $x^2 = 2$ và $x = \sqrt2$ hoặc $x = -\sqrt2$. Trong cả hai trường hợp $y = 2$. Các điểm chung là $\left(\sqrt2, 2\right)$ và $\left(-\sqrt2, 2\right)$. Cả hai parabol có trục $y$ làm trục đối xứng, nên các điểm chung đối xứng với nhau qua trục đó.
:::

## Nhiều nhất hai điểm chung

::: proposition prop:sys-two-parabolas (Hai parabol)
Cho $y = a_1 x^2 + b_1 x + c_1$ và $y = a_2 x^2 + b_2 x + c_2$ là hai parabol với $(a_1, b_1, c_1) \ne (a_2, b_2, c_2)$. Khi đó chúng có nhiều nhất hai điểm chung.
:::

::: proof
Các điểm chung có hoành độ là nghiệm của
$$ (a_1 - a_2)x^2 + (b_1 - b_2)x + (c_1 - c_2) = 0, $$
và mỗi $x$ như vậy cho đúng một điểm. Đặt $A = a_1 - a_2$, $B = b_1 - b_2$ và $C = c_1 - c_2$. Ba số này không đồng thời bằng 0. Nếu $A \ne 0$, phương trình là phương trình bậc hai và có nhiều nhất hai nghiệm (@prop:zp-at-most-two). Nếu $A = 0$ và $B \ne 0$, phương trình $Bx + C = 0$ có đúng một nghiệm. Nếu $A = B = 0$, thì $C \ne 0$, và phương trình $C = 0$ không có nghiệm. Trong mọi trường hợp có nhiều nhất hai nghiệm.
:::

Chứng minh cho ta nhiều hơn thế. Nếu hai parabol có cùng hệ số cao nhất và các hệ số của $x$ khác nhau, thì chúng gặp nhau tại đúng một điểm. Nếu chúng chỉ khác nhau ở hạng tử tự do, thì parabol này là parabol kia được dịch lên hoặc xuống, và chúng không gặp nhau.

Trong Chương 9, ba điểm có hoành độ khác nhau xác định đúng một hàm số $ax^2 + bx + c$ (@prop:par-three-points). Mệnh đề cho lại một phần của kết quả đó: hai parabol có ba điểm chung là cùng một parabol.

## Hai đồ thị tiếp xúc ở đâu?

Hai parabol cũng có thể tiếp xúc với nhau, giống như một parabol và một tiếp tuyến. Khi đó phương trình của các điểm chung có một nghiệm kép.

::: example ex:sys-parabolas-touch
Với những số $n$ nào thì các parabol $y = x^2$ và $y = -x^2 + 4x + n$ có đúng một điểm chung?

Phương trình là $x^2 = -x^2 + 4x + n$, tức là $2x^2 - 4x - n = 0$. Biệt thức thu gọn của nó là $D' = 4 + 2n$. Có đúng một điểm chung khi $D' = 0$, tức là $n = -2$. Khi đó nghiệm kép là $x = 1$, và điểm chung là $(1, 1)$.

Tại điểm này cả hai parabol có cùng một tiếp tuyến. Tiếp tuyến của $y = x^2$ tại $(1, 1)$ là $y = 2x - 1$. Tiếp tuyến của $y = -x^2 + 4x - 2$ có hệ số góc $-2 + 4 = 2$, và nó đi qua $(1, 1)$, nên nó cũng là $y = 2x - 1$. Parabol thứ nhất nằm phía trên đường thẳng này, và parabol thứ hai nằm phía dưới nó.
:::

## Một bài toán với hai đường cong

::: example ex:sys-bridge
Trong bản vẽ một cây cầu, một dây cáp treo theo đường $y = 0.02x^2 + 2$, và một vòm cầu theo đường $y = -0.03x^2 + 12$. Ở đây $x$ và $y$ tính bằng mét, và $x = 0$ là điểm giữa cầu. Ở giữa cầu vòm cao 12 m và dây cáp cao 2 m. Vòm cầu gặp dây cáp ở đâu?

Phương trình $0.02x^2 + 2 = -0.03x^2 + 12$ cho $0.05x^2 = 10$, nên $x^2 = 200$ và $x = \pm 10\sqrt2 \approx \pm 14.1$. Độ cao ở đó là $0.02 \cdot 200 + 2 = 6$. Vậy vòm cầu gặp dây cáp tại hai điểm $\left(\pm 10\sqrt2, 6\right)$, cách điểm giữa cầu khoảng 14.1 m về mỗi phía.
:::

::: check chk:sys-two-parabolas
1. Tìm các điểm chung của $y = x^2 - 3$ và $y = 2x^2 - 7$.
2. Tìm các điểm chung của $y = x^2 + 4x$ và $y = x^2 + 2x + 6$.
3. Chứng tỏ rằng các parabol $y = x^2 + 1$ và $y = x^2 - 1$ không có điểm chung.
4. Với những số $n$ nào thì các parabol $y = x^2$ và $y = -x^2 + n$ có hai điểm chung?
:::
