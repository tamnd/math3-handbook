---
title: "Liên kết: chuyển động Brown"
source: content/N9-partial-differential-equations/05-heat-equation/10-pht-link-p4.md
source_hash: "4f7d5e7c"
translator: agent
reviewed_by: ""
---

Mục này đọc nhân nhiệt như một mật độ xác suất.

## Hai chiếc đồng hồ {#sec:pht-p4-link link=P4}

Các phân tử nước đẩy một hạt mực theo mọi hướng. Mô hình cho đường đi của hạt là chuyển động Brown (@def:brown-brownian). P3 xây dựng chuyển động này, và P4 nghiên cứu các đường đi của nó. Với $n = 1$, vị trí $B_t$ của một chuyển động Brown xuất phát từ $0$ có phân phối chuẩn với kỳ vọng $0$ và phương sai $t$ (@prop:brown-increments). Vậy theo @def:normal-law, mật độ của nó là
$$ \frac{1}{\sqrt{2\pi t}} \, e^{-x^2/(2t)} = K_{t/2}(x) . $$ {#eq:pht-brownian-density}
Đó là nhân nhiệt tại thời điểm $\frac t2$. Trong giải tích, phương trình là $u_t = \Delta u$, và bình phương khoảng cách trung bình trong một chiều là $2t$ (@prop:pht-kernel). Trong xác suất, phương sai là $t$, và mật độ $p$ của $B_t$ giải $p_t = \frac12 p_{xx}$. Khi chuyển một công thức từ cuốn sách này sang cuốn kia, trước hết hãy nhìn vào chiếc đồng hồ.

Điều tương tự đúng trong $\mathbb{R}^n$, nơi $B_t$ có $n$ tọa độ độc lập, vì nhân là một tích, $K_t(x) = \prod_i K_t(x_i)$ với nhân một chiều ở vế phải. Hạt $x + \sqrt2 \, B_t$ có mật độ $y \mapsto K_t(x - y)$. Vậy nghiệm @eq:pht-solution với dữ kiện bị chặn là một trung bình theo mọi đường đi,
$$ u(x, t) = \mathbb{E} \, g\big( x + \sqrt2 \, B_t \big) . $$ {#eq:pht-mean}

::: example ex:pht-brownian (Ba sự kiện, đọc hai lần)
Quy tắc $K_s * K_t = K_{s+t}$ nói rằng các số gia độc lập của đường đi trên hai khoảng thời gian cộng lại thành số gia trên cả hai khoảng. Kỳ vọng của $|x|^2$ theo $K_t$ là $2nt$, tức là $\mathbb{E}\, |\sqrt2 \, B_t|^2$. Nguyên lý cực đại cho dữ kiện bị chặn, $\inf g \le u \le \sup g$, nói rằng một trung bình nằm giữa các cận của các giá trị.
:::

Năm 1905, Albert Einstein đã suy ra phương trình truyền nhiệt cho mật độ các hạt, từ tính độc lập của các cú đẩy [@einstein1905]. Ông chỉ ra cách bình phương khoảng cách trung bình cho biết số phân tử trong một mol.

::: check chk:pht-p4-link
1. Xác suất để một chuyển động Brown có $|B_1| \le 1$ là bao nhiêu? Hãy viết nó bằng $\operatorname{erf}$.
2. Hãy viết nghiệm của $u_t = \frac12 u_{xx}$ với dữ kiện liên tục bị chặn $g$ dưới dạng một trung bình, và bằng nhân nhiệt.
3. Hãy tính $\mathbb{E} \cos B_t$ nhờ @ex:pht-gaussian.
:::
