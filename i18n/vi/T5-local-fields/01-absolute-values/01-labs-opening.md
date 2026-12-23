---
title: "Một hàm, bốn cấp"
source: content/T5-local-fields/01-absolute-values/01-labs-opening.md
source_hash: "a77aa516"
translator: agent
reviewed_by: ""
---

## Cấp tại một điểm

Cho $f \neq 0$ là một hàm hữu tỉ trên $\mathbb{C}$, và cho $a \in \mathbb{C}$. Ta tách mọi thừa số $t - a$ ra khỏi tử số và mẫu số:
$$ f = (t - a)^n \cdot \frac gh , \qquad g(a) \neq 0, \quad h(a) \neq 0 . $$ {#eq:labs-order-at-point}
Số mũ $n \in \mathbb{Z}$ là *cấp* của $f$ tại $a$, viết là $\operatorname{ord}_a(f)$. Nó dương tại một không điểm, âm tại một cực điểm, và bằng $0$ tại mọi điểm khác. Tại vô cực, ta đặt $t = \frac 1u$ và lấy cấp tại $u = 0$.

::: example ex:labs-four-orders (Các cấp của $\frac{t^2 - 1}{t^3}$)
Đặt $f = \frac{t^2 - 1}{t^3} = \frac{(t - 1)(t + 1)}{t^3}$. Vậy $\operatorname{ord}_1(f) = \operatorname{ord}_{-1}(f) = 1$ và $\operatorname{ord}_0(f) = -3$. Tại vô cực, $f = (\frac{1}{u^2} - 1)u^3 = u(1 - u^2)$, nên $\operatorname{ord}_\infty(f) = 1$. Tổng của mọi cấp là $1 + 1 - 3 + 1 = 0$.
:::

Nếu $f = \frac gh$ với các đa thức $g$ và $h$ thì phép thế $t = \frac 1u$ cho $\operatorname{ord}_\infty(f) = \deg h - \deg g$. Tổng các cấp tại các điểm hữu hạn là $\deg g - \deg h$, vì một đa thức bậc $n$ trên $\mathbb{C}$ có $n$ nghiệm kể cả bội. Vậy tổng là $0$ với mọi $f \neq 0$.

## Danh sách tương tự cho một số

Với một số hữu tỉ $x \neq 0$, các số nguyên tố đóng vai trò của các điểm. Ta viết $x = p^n\frac ab$ với các số nguyên $a$ và $b$ không chia hết cho $p$, và $n = v_p(x)$ là cấp của $x$ tại $p$. Số $\frac{50}{3}$ có cấp $1$ tại $2$, cấp $2$ tại $5$, và cấp $-1$ tại $3$.

Tổng các cấp của một số không nhất thiết bằng $0$, vì thừa số $5$ làm một số lớn lên nhiều hơn so với thừa số $2$. Với trọng số $\log p$, các cấp cho độ lớn thông thường:
$$ \sum_p v_p(x) \log p = \log \lvert x \rvert_\infty . $$
Với $\lvert x \rvert_p = p^{-v_p(x)}$, đây là công thức tích, $\lvert x \rvert_\infty \prod_p \lvert x \rvert_p = 1$. Với các hàm, ta cũng làm được như vậy. Ta cố định một số $c > 1$ và đặt $\lvert f \rvert_a = c^{-\operatorname{ord}_a(f)}$. Khi đó tích trên mọi điểm, kể cả vô cực, là $1$.

| | các số | các hàm |
| --- | --- | --- |
| trường | $\mathbb{Q}$ | $\mathbb{C}(t)$ |
| vành | $\mathbb{Z}$ | $\mathbb{C}[t]$ |
| chỗ trong vành | số nguyên tố $p$ | điểm $a$, tức là phần tử nguyên tố $t - a$ |
| độ lớn tại chỗ này | $\lvert x \rvert_p = p^{-v_p(x)}$ | $\lvert f \rvert_a = c^{-\operatorname{ord}_a(f)}$ |
| chỗ ngoài vành | $\lvert x \rvert_\infty$ | $\lvert f \rvert_\infty = c^{\deg g - \deg h}$ |
| hệ thức | tích bằng $1$ | tích bằng $1$ |

Bảng này che mất một khác biệt. Phép thế $t \mapsto \frac 1t$ là một tự đẳng cấu của $\mathbb{C}(t)$ hoán đổi hai chỗ $0$ và $\infty$, nên vô cực là một điểm như mọi điểm khác. Với $\mathbb{Q}$ thì không thể đổi như vậy, vì chỗ $\infty$ là Archimedes còn các số nguyên tố thì không.

## Bốn câu hỏi

Danh sách này gợi ra bốn câu hỏi.

1. Chỗ của một trường khác $\mathbb{Q}$ là gì? Xem từ @sec:labs-definition đến @sec:labs-valuation.
2. Công thức tích ràng buộc mọi chỗ với nhau. Giữa hữu hạn chỗ có một hệ thức nào không? @sec:labs-approximation cho thấy là không có.
3. $k(t)$ có những chỗ nào, chẳng hạn trên $\mathbb{F}_2$, nơi $t^2 + t + 1$ không có nghiệm? Xem @sec:labs-rational-functions, và @sec:labs-gauss-norm cho trường hợp chính $k$ có một chỗ.
4. Vì sao từ "Archimedes" chỉ xuất hiện với giá trị tuyệt đối thông thường? Xem @sec:labs-archimedean.

::: check chk:labs-opening
1. Tìm mọi cấp của $\frac{t}{t^2 + 1}$ trên $\mathbb{C}$, và kiểm tra tổng.
2. Trên $\mathbb{R}$, hàm $\frac{1}{t^2 + 1}$ không có cực điểm nào tại một điểm thực. Tổng các cấp của nó tại các điểm thực và tại vô cực là bao nhiêu? Chỗ nào còn thiếu, và với trọng số nào?
3. Tìm một số hữu tỉ với $v_2(x) = 3$, $v_3(x) = -1$ và $v_p(x) = 0$ với mọi số nguyên tố khác. Có bao nhiêu số như vậy?
:::
