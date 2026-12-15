---
title: "Khi hệ số cao nhất khác 1"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/03-cs-leading.md
source_hash: "cbbab51d"
translator: agent
reviewed_by: ""
---

Định lý của Mục 2 bắt đầu với $x^2$. Nhiều đa thức bắt đầu với $2x^2$ hoặc $-x^2$ hoặc $\frac{1}{2}x^2$. Ta có thể hoàn thành bình phương trong $2x^2 + 12x + 5$ không?

## Đặt hệ số cao nhất ra ngoài

Ý tưởng là đặt hệ số cao nhất ra ngoài hai hạng tử đầu tiên. Khi đó biểu thức trong ngoặc bắt đầu với $x^2$, và ta dùng được Mục 2:
$$ 2x^2 + 12x + 5 = 2\left(x^2 + 6x\right) + 5. $$
Hoàn thành bình phương trong ngoặc: $x^2 + 6x = (x + 3)^2 - 9$. Vậy
$$ 2x^2 + 12x + 5 = 2\left[(x + 3)^2 - 9\right] + 5 = 2(x + 3)^2 - 18 + 5 = 2(x + 3)^2 - 13. $$
Hãy cẩn thận với số đi ra khỏi ngoặc. Số $-9$ trong ngoặc được nhân với 2, nên ở ngoài nó là $-18$. @fig:cs-two-squares cho thấy bước này bằng diện tích.

::: figure fig:cs-two-squares {fig=s15-cs-two-squares width=0.85}
Diện tích $2x^2 + 12x$ là hai bản của $x^2 + 6x$. Mỗi bản có một hình vuông cạnh $x$ và hai dải $3$ nhân $x$, với một góc trống $3$ nhân $3$. Hai hình vuông đầy đủ cạnh $x + 3$ cần thêm $2 \cdot 9 = 18$, nên $2x^2 + 12x = 2(x + 3)^2 - 18$.
:::

Trong hình, diện tích $2x^2 + 12x$ là hai bản của $x^2 + 6x$. Mỗi bản thiếu một góc diện tích 9 để thành một hình vuông đầy đủ cạnh $x + 3$. Vậy thiếu hai góc, tổng diện tích là 18.

## Dạng tổng quát

Các bước như vậy dùng được cho mọi đa thức bậc hai. Cho $a \ne 0$. Đặt $a$ ra ngoài hai hạng tử đầu tiên:
$$ ax^2 + bx + c = a\left(x^2 + \frac{b}{a}x\right) + c. $$
Một nửa của $\frac{b}{a}$ là $\frac{b}{2a}$. Hoàn thành bình phương trong ngoặc, rồi nhân ra. Kết quả là mệnh đề sau.

::: proposition prop:cs-general-form (Dạng hoàn thành bình phương của $ax^2 + bx + c$)
Cho $a$, $b$ và $c$ là các số với $a \ne 0$. Đặt
$$ h = -\frac{b}{2a} \quad\text{và}\quad k = c - \frac{b^2}{4a}. $$
Khi đó với mọi số $x$,
$$ ax^2 + bx + c = a(x - h)^2 + k. $$ {#eq:cs-general}
:::

::: proof
| Bước | Lý do |
|---|---|
| $ax^2 + bx + c = a\left(x^2 + \frac{b}{a}x\right) + c$ | tính chất phân phối, $a \cdot \frac{b}{a} = b$ vì $a \ne 0$ |
| $= a\left[\left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a^2}\right] + c$ | @thm:cs-complete với $\frac{b}{a}$ ở chỗ của $b$ |
| $= a\left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a} + c$ | tính chất phân phối, $a \cdot \frac{b^2}{4a^2} = \frac{b^2}{4a}$ |
| $= a(x - h)^2 + k$ | $x + \frac{b}{2a} = x - h$ và $c - \frac{b^2}{4a} = k$ |
:::

Ta gọi $a(x - h)^2 + k$ là *dạng hoàn thành bình phương* của $ax^2 + bx + c$. Ta viết biểu thức trong ngoặc là $x - h$ chứ không phải $x + h$, vì khi đó $h$ là số làm cho biểu thức trong ngoặc bằng 0. Chương 9 dùng dạng này để vẽ đồ thị. Ở đó nó có tên là dạng đỉnh.

Số $k$ có một dạng thứ hai sẽ quan trọng ở Chương 8:
$$ k = c - \frac{b^2}{4a} = \frac{4ac - b^2}{4a} = -\frac{b^2 - 4ac}{4a}. $$
Số $b^2 - 4ac$ còn xuất hiện nhiều lần trong phần còn lại của tập này.

::: example ex:cs-general
(a) $3x^2 - 12x + 7 = 3\left(x^2 - 4x\right) + 7 = 3\left[(x - 2)^2 - 4\right] + 7 = 3(x - 2)^2 - 5$.

(b) $-x^2 + 4x + 1 = -\left(x^2 - 4x\right) + 1 = -\left[(x - 2)^2 - 4\right] + 1 = -(x - 2)^2 + 5$.

(c) $2x^2 + 3x - 2 = 2\left(x^2 + \frac{3}{2}x\right) - 2 = 2\left[\left(x + \frac{3}{4}\right)^2 - \frac{9}{16}\right] - 2 = 2\left(x + \frac{3}{4}\right)^2 - \frac{25}{8}$.

Kiểm tra (c) bằng các công thức của @prop:cs-general-form: $h = -\frac{3}{4}$ và $k = -2 - \frac{9}{8} = -\frac{25}{8}$.
:::

Ở (b), hệ số cao nhất là $-1$. Dấu trừ trước ngoặc đổi dấu mọi hạng tử bên trong, nên $-\left[(x - 2)^2 - 4\right] = -(x - 2)^2 + 4$.

::: pitfall pit:cs-forget-a
Sau khi đặt $a$ ra ngoài, số $\left(\frac{b}{2a}\right)^2$ mà ta trừ đi trong ngoặc được nhân với $a$ ở ngoài. Ở (a), $3\left[(x - 2)^2 - 4\right] + 7$ là $3(x - 2)^2 - 12 + 7$, chứ không phải $3(x - 2)^2 - 4 + 7$. Phép thử $x = 0$ tìm ra lỗi: đa thức cho 7, còn dạng sai cho $3 \cdot 4 + 3 = 15$.
:::

## Dạng này là duy nhất

Liệu hai học sinh khác nhau có thể tìm được hai dạng hoàn thành bình phương khác nhau của cùng một đa thức, và cả hai đều đúng không? Không. Các số $h$ và $k$ được xác định bởi đa thức.

::: proposition prop:cs-unique (Dạng hoàn thành bình phương là duy nhất)
Cho $a \ne 0$. Nếu $a(x - h)^2 + k = a(x - h')^2 + k'$ với mọi số $x$, thì $h = h'$ và $k = k'$.
:::

::: proof
Thay $x = h$ vào đẳng thức. Vế trái là $a \cdot 0 + k = k$, nên
$$ k = a(h - h')^2 + k'. $$
Thay $x = h'$. Vế phải là $k'$, nên
$$ a(h' - h)^2 + k = k'. $$
Cộng hai đẳng thức. Vì $(h' - h)^2 = (h - h')^2$, ta được $k + k' = 2a(h - h')^2 + k + k'$, nên $2a(h - h')^2 = 0$. Vì $a \ne 0$, tính chất tích bằng không cho $(h - h')^2 = 0$, nên $h = h'$. Khi đó đẳng thức thứ nhất cho $k = k'$.
:::

Vậy dạng hoàn thành bình phương là một tính chất của đa thức, chứ không phải của cách ta tính nó. Mọi phương pháp kết thúc ở dạng $a(x - h)^2 + k$ đều cho cùng $h$ và $k$ như @prop:cs-general-form.

## Chia cho a trong một phương trình

Trong một phương trình, ta có thêm một lựa chọn. Vì $a \ne 0$, ta có thể chia cả hai vế cho $a$ và được một phương trình bắt đầu với $x^2$. Ví dụ,
$$ 2x^2 + 12x + 5 = 0 \quad\text{và}\quad x^2 + 6x + \frac{5}{2} = 0 $$
có cùng các nghiệm, vì mỗi phương trình nhận được từ phương trình kia khi nhân hoặc chia cả hai vế cho 2.

::: pitfall pit:cs-divide-expression
Chỉ chia cho $a$ trong một phương trình, không bao giờ chia trong một biểu thức. Các đa thức $2x^2 + 12x + 5$ và $x^2 + 6x + \frac{5}{2}$ không bằng nhau: tại $x = 0$, đa thức thứ nhất bằng 5 và đa thức thứ hai bằng $\frac{5}{2}$. Các phương trình có 0 ở vế phải có cùng các nghiệm, nhưng các biểu thức có giá trị khác nhau.
:::

::: check chk:cs-leading
1. Viết dưới dạng $a(x - h)^2 + k$: (a) $2x^2 + 8x + 1$ (b) $-x^2 + 6x$ (c) $3x^2 - 3x + 1$.
2. Dùng @prop:cs-general-form để tìm $h$ và $k$ cho $5x^2 - 20x + 23$.
3. Một học sinh tìm được $2x^2 - 4x + 5 = 2(x - 1)^2 + 4$. Hãy thử với $x = 0$, và sửa lỗi.
4. Với số $c$ nào thì $4x^2 + 12x + c$ bằng $4\left(x + \frac{3}{2}\right)^2$?
:::
