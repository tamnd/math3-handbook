---
title: Cực trị và cấp tiếp xúc
source: content/N1-calculus/09-taylor/04-tay-extrema.md
source_hash: "c10b893e"
translator: agent
reviewed_by: ""
---

Tại một điểm tới hạn $c$, tiếp tuyến nằm ngang, và @thm:fermat-extremum không cho thêm thông tin nào. Số hạng tiếp theo của đa thức Taylor là $\tfrac12 f''(c)(x - c)^2$. Nếu $f''(c) > 0$, số hạng này là một parabol quay bề lõm lên trên, và ta chờ đợi một cực tiểu địa phương.

::: theorem thm:second-derivative-test (Tiêu chuẩn đạo hàm cấp hai)
Cho $f$ khả vi trên một khoảng mở $I$ chứa $c$, cho $f'(c) = 0$, và giả sử $f''(c)$ tồn tại.

1. Nếu $f''(c) > 0$ thì $f$ có cực tiểu địa phương ngặt tại $c$.
2. Nếu $f''(c) < 0$ thì $f$ có cực đại địa phương ngặt tại $c$.
:::

::: proof
Giả sử $f''(c) > 0$. Vì $f'(c) = 0$,
$$ f''(c) = \lim_{x \to c} \frac{f'(x) - f'(c)}{x - c} = \lim_{x \to c} \frac{f'(x)}{x - c} > 0 . $$
Vậy tồn tại $\delta > 0$ với $(c - \delta, c + \delta) \subseteq I$ sao cho $f'(x)/(x - c) > 0$ khi $0 < |x - c| < \delta$. Khi đó $f'(x) < 0$ với $c - \delta < x < c$, và $f'(x) > 0$ với $c < x < c + \delta$. Theo @prop:derivative-sign-monotone, $f$ giảm ngặt trên khoảng $(c - \delta, c]$ và tăng ngặt trên khoảng $[c, c + \delta)$. Vậy $f(x) > f(c)$ khi $0 < |x - c| < \delta$. Với phần 2, áp dụng phần 1 cho $-f$.
:::

::: lean thm:second-derivative-test
:::

Chứng minh không dùng tính liên tục của $f''$. Nếu $f''$ liên tục, định lý Taylor cho một chứng minh ngắn hơn: $f(x) - f(c) = \tfrac12 f''(\xi)(x - c)^2$ với $\xi$ giữa $c$ và $x$, và $f''(\xi) > 0$ khi $x$ gần $c$.

::: example ex:tay-second-test (Một đa thức bậc ba)
Cho $f(x) = x^3 - 3x$. Khi đó $f'(x) = 3(x - 1)(x + 1)$, với các điểm tới hạn $\pm 1$, và $f''(x) = 6x$. Vì $f''(-1) = -6 < 0$ và $f''(1) = 6 > 0$, có một cực đại địa phương tại $-1$ và một cực tiểu địa phương tại $1$. Hình (a) của @fig:tay-second-derivative-test cho thấy các parabol $T_2$ tại hai điểm đó. Gần mỗi điểm, đồ thị nằm cùng phía với parabol so với tiếp tuyến của nó.
:::

::: figure fig:tay-second-derivative-test {fig=n1-second-derivative-test width=0.9}
(a) Đồ thị của $x^3 - 3x$, màu đen, cùng các đa thức Taylor $T_2$ của nó tại $-1$ và tại $1$, vẽ bằng màu. (b) Các hàm $x^3$, $x^4$ và $-x^4$, cả ba đều có $f'(0) = f''(0) = 0$. Hàm thứ nhất không có cực trị tại 0, hàm thứ hai có cực tiểu và hàm thứ ba có cực đại.
:::

Khi $f''(c) = 0$, tiêu chuẩn không cho biết gì. Hình (b) của @fig:tay-second-derivative-test cho thấy ba trường hợp có thể xảy ra. Khi đó ta xét đạo hàm cấp cao đầu tiên khác 0. @exr:tay-higher-test chứng minh quy tắc tổng quát: nếu $f'(c) = \dots = f^{(n-1)}(c) = 0$ và $f^{(n)}(c) \ne 0$ thì $c$ là một điểm cực trị địa phương khi $n$ chẵn và không phải khi $n$ lẻ.

Cùng ý tưởng đó đo mức độ một đồ thị bám sát tiếp tuyến của nó, hoặc một đường cong bất kỳ khác. Hai hàm $f$ và $g$ **tiếp xúc cấp** $n$ tại $a$ khi $f^{(k)}(a) = g^{(k)}(a)$ với $k = 0, 1, \dots, n$ và $f^{(n+1)}(a) \ne g^{(n+1)}(a)$. **Cấp tiếp xúc** là số $n$ này. Vậy $T_n$ của $f$ tiếp xúc với $f$ với cấp ít nhất $n$, và tiếp tuyến tiếp xúc với cấp ít nhất 1.

::: example ex:tay-order-contact (Tiếp xúc với tiếp tuyến)
Các hàm $x^2$, $x^3$ và $x^4$ tiếp xúc với tiếp tuyến $y = 0$ của chúng tại 0 với các cấp 1, 2 và 3. @fig:tay-order-contact cho thấy cấp càng cao thì đồ thị càng dẹt ở gần 0. Đường cong $x^2$ nằm ở một phía của tiếp tuyến, $x^3$ cắt qua nó, và $x^4$ lại nằm ở một phía.
:::

::: figure fig:tay-order-contact {fig=n1-taylor-order-contact width=0.8}
Các hàm $x^2$, $x^3$ và $x^4$ ở gần 0, cùng tiếp tuyến chung $y = 0$ của chúng. Cấp tiếp xúc là 1, 2 và 3. Một đồ thị cắt qua tiếp tuyến của nó khi cấp là chẵn, và nằm ở một phía khi cấp là lẻ.
:::

Quy tắc chẵn lẻ trong chú thích đúng trong trường hợp tổng quát. Cho $f$ khả vi $n + 1$ lần trên một khoảng mở chứa $a$, với $f^{(n+1)}$ liên tục tại $a$. Gọi $t$ là tiếp tuyến tại $a$, và giả sử $f$ tiếp xúc cấp $n \ge 1$ với $t$. Khi đó $f''(a) = \dots = f^{(n)}(a) = 0$ và $f^{(n+1)}(a) \ne 0$. Theo @thm:taylor-lagrange cấp $n$,
$$ f(x) - t(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!} (x - a)^{n+1} , $$
và $f^{(n+1)}(\xi)$ cùng dấu với $f^{(n+1)}(a)$ khi $x$ gần $a$. Nếu $n$ lẻ thì $n + 1$ chẵn, và $f - t$ có cùng một dấu ở cả hai phía của $a$. Nếu $n$ chẵn thì $f - t$ đổi dấu tại $a$, và đồ thị cắt qua tiếp tuyến. Nói riêng, tại một điểm uốn với $f''(a) = 0$ và $f'''(a) \ne 0$, tiếp xúc có cấp 2, và đồ thị cắt qua tiếp tuyến, như với $x^3$.

::: check chk:tay-extrema
1. Tìm các cực trị địa phương của $x^4 - 2x^2$ bằng tiêu chuẩn đạo hàm cấp hai.
2. $\cos$ tiếp xúc với đường thẳng $y = 1$ tại 0 với cấp bao nhiêu?
3. Tìm một hàm với $f'(0) = f''(0) = 0$ và có cực đại địa phương tại 0.
:::
