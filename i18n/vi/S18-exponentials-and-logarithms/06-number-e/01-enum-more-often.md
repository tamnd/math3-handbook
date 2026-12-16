---
title: "Tiền lãi ngày càng dày"
source: content/S18-exponentials-and-logarithms/06-number-e/01-enum-more-often.md
source_hash: "bdb39f16"
translator: agent
reviewed_by: ""
---

Một ngân hàng trả lãi với lãi suất $r$ một năm, viết dưới dạng số thập phân, nên $r = 0.06$ với 6 %. Nhiều ngân hàng không đợi cả năm. Họ chia năm thành $n$ phần bằng nhau, các [[compounding-period|kỳ ghép lãi]], và cộng tiền lãi vào cuối mỗi phần.

## Số tiền với $n$ phần

Trong mỗi phần của năm, ngân hàng trả lãi suất $\frac{r}{n}$. Vậy mỗi phần nhân số tiền với hệ số tăng $1 + \frac{r}{n}$, và sau $n$ phần số tiền là $P\left(1 + \frac{r}{n}\right)^n$.

::: example ex:enum-six-percent (6 % một năm, ngày càng dày)
Một khoản tiền 1000 được hưởng lãi 6 % một năm. Tìm số tiền sau một năm khi tiền lãi được cộng một lần, hai lần, 12 lần và 365 lần.

Một lần: $1000 \cdot 1.06 = 1060$. Hai lần: $1000 \cdot 1.03^2 = 1060.90$. 12 lần: $1000 \cdot 1.005^{12} \approx 1061.68$. 365 lần: $1000 \cdot \left(1 + \frac{0.06}{365}\right)^{365} \approx 1061.83$. Mỗi lần trả thêm đều có ích, nhưng phần lợi thêm khi đi từ 12 lên 365 phần chỉ là 0.15.
:::

Hiệu ứng lớn nhất đến với lãi suất lớn nhất, nên ta lấy $r = 1$, tức là 100 %, và $P = 1$. Khi đó số tiền sau một năm là
$$ a_n = \left(1 + \frac1n\right)^n. $$

| $n$ | 1 | 2 | 4 | 12 | 100 | 365 | 10 000 |
|---|---|---|---|---|---|---|---|
| $a_n$ | 2 | 2.25 | 2.441 | 2.613 | 2.705 | 2.715 | 2.718 |

@fig:enum-steps cho thấy số tiền tăng thế nào trong năm. Với nhiều phần hơn, các bậc nhỏ hơn nhưng đến dày hơn, và số tiền cuối năm lớn hơn.

::: figure fig:enum-steps {fig=s18-enum-steps width=0.85}
Một đồng với lãi suất 100 % một năm. Số tiền trong năm khi tiền lãi được cộng một lần (vào cuối năm), hai lần, bốn lần và 12 lần. Mỗi bậc nhân số tiền với $1 + \frac1n$. Các số tiền cuối cùng là 2, 2.25, 2.441 và 2.613.
:::

## Số tiền tăng

Bảng gợi ý rằng $a_n$ tăng theo $n$. Một bảng không chứng minh được điều đó, nhưng bất đẳng thức Bernoulli thì được. Trong chứng minh của @prop:dbl-bernoulli, bước từ $n$ sang $n + 1$ bỏ đi số hạng $nr^2$. Với $n \ge 1$ và $r \ne 0$ số hạng này dương, nên với $n \ge 2$ bất đẳng thức là chặt:
$$ (1 + r)^n > 1 + nr \quad \text{với } r \ge -1, \ r \ne 0, \ n \ge 2. $$

::: proposition prop:enum-rise (Nhiều phần hơn, nhiều tiền hơn)
Với mọi số tự nhiên $n \ge 2$, $a_{n-1} < a_n$. Vậy $a_1 < a_2 < a_3 < \dots$
:::

::: proof
Ta chỉ ra rằng $\frac{a_n}{a_{n-1}} > 1$. Viết $1 + \frac1n = \frac{n+1}{n}$ và $1 + \frac{1}{n-1} = \frac{n}{n-1}$. Khi đó
$$ \frac{a_n}{a_{n-1}} = \frac{\left(\frac{n+1}{n}\right)^n}{\left(\frac{n}{n-1}\right)^{n-1}} = \frac{n}{n-1} \cdot \left(\frac{n+1}{n} \cdot \frac{n-1}{n}\right)^n = \frac{n}{n-1} \cdot \left(1 - \frac{1}{n^2}\right)^n. $$
Ở bước giữa ta đã nhân cả tử và mẫu với $\frac{n}{n-1}$. Bây giờ dùng bất đẳng thức Bernoulli chặt với $r = -\frac{1}{n^2}$, số này không nhỏ hơn $-1$ và khác 0:
$$ \left(1 - \frac{1}{n^2}\right)^n > 1 - \frac{n}{n^2} = 1 - \frac1n = \frac{n-1}{n}. $$
Vậy $\frac{a_n}{a_{n-1}} > \frac{n}{n-1} \cdot \frac{n-1}{n} = 1$.
:::

Cùng chứng minh đó đúng với mọi lãi suất $r > 0$: số tiền $\left(1 + \frac{r}{n}\right)^n$ tăng theo $n$ (@exr:enum-any-rate). Vậy trả lãi nhiều lần hơn luôn cho nhiều tiền hơn, nhưng bảng cho thấy phần lợi thêm trở nên nhỏ.

## Cơ số gần 1, số mũ lớn dần

::: pitfall pit:enum-one
“Cơ số $1 + \frac1n$ đến ngày càng gần 1, và mọi lũy thừa của 1 đều bằng 1. Vậy $a_n$ đến gần 1.” Điều này sai: $a_n$ tăng lên từ 2. Cơ số đến gần 1, nhưng số mũ $n$ đồng thời lớn dần, và hai hiệu ứng kéo theo hai hướng ngược nhau.
:::

Hiệu ứng nào thắng phụ thuộc vào việc mỗi bên thay đổi nhanh đến đâu. @fig:enum-balance so sánh ba dãy có cùng cơ số $1 + \frac1n$ và ba số mũ khác nhau. Với số mũ $\sqrt{n}$, cơ số thắng và các giá trị giảm về phía 1. Với số mũ $n^2$, số mũ thắng và các giá trị tăng vượt mọi giới hạn. Với số mũ $n$, hai bên cân bằng, và các giá trị dừng lại gần $2.718$.

::: figure fig:enum-balance {fig=s18-enum-balance width=0.85}
Ba dãy với cơ số $1 + \frac1n$, với $n = 1, \dots, 30$. Với số mũ $\sqrt n$ các giá trị giảm về phía 1. Với số mũ $n$ chúng tăng và dừng lại dưới 3. Với số mũ $n^2$ chúng tăng nhanh: tại $n = 10$ giá trị đã là $1.1^{100} \approx 13\,781$, cao hơn hình rất xa.
:::

::: check chk:enum-more-often
1. Tính $a_3 = \left(\frac43\right)^3$ dưới dạng phân số và dưới dạng số thập phân.
2. Một khoản tiền 5000 được hưởng lãi 4 % một năm, cộng mỗi ba tháng. Tìm số tiền sau một năm.
3. Kiểm tra bất đẳng thức Bernoulli chặt với $r = -\frac14$ và $n = 2$.
4. $\left(1 + \frac{1}{100}\right)^{100}$ lớn hơn hay nhỏ hơn $\left(1 + \frac{1}{99}\right)^{99}$? Hãy giải thích mà không dùng máy tính.
:::
