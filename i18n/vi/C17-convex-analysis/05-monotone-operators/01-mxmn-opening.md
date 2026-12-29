---
title: "Bước lặp xoắn ra xa"
source: content/C17-convex-analysis/05-monotone-operators/01-mxmn-opening.md
source_hash: "57892ce2"
translator: agent
reviewed_by: ""
---

Ta tính hai dãy ở đầu chương, và tìm tính chất của phép quay làm cho bước ẩn hiệu quả.

## Hai loại bước cho phép quay

Cho $A x = (-x_2, x_1)$ trên $\mathbb{R}^2$. Khi đó $\lVert A x \rVert = \lVert x \rVert$ và $\langle x, A x \rangle = 0$ với mỗi $x$. Cố định $\lambda > 0$. Bước hiện là $x \mapsto x - \lambda A x$, và
$$ \lVert x - \lambda A x \rVert^2 = \lVert x \rVert^2 - 2 \lambda \langle x, A x \rangle + \lambda^2 \lVert A x \rVert^2 = (1 + \lambda^2) \lVert x \rVert^2 . $$
Vậy mỗi bước hiện nhân chuẩn với $(1 + \lambda^2)^{1/2}$, và dãy rời xa không điểm $0$ của $A$ với mọi $\lambda > 0$.

Bước ẩn biến $x$ thành nghiệm $y$ của $y + \lambda A y = x$. Cùng phép tính đó cho $\lVert x \rVert^2 = (1 + \lambda^2) \lVert y \rVert^2$. Vậy mỗi bước ẩn chia chuẩn cho $(1 + \lambda^2)^{1/2}$, và dãy dần tới $0$ với mọi $\lambda > 0$. Viết bằng ma trận,
$$ I + \lambda A = \begin{pmatrix} 1 & -\lambda \\ \lambda & 1 \end{pmatrix} , \qquad (I + \lambda A)^{-1} = \frac{1}{1 + \lambda^2} \begin{pmatrix} 1 & \lambda \\ -\lambda & 1 \end{pmatrix} . $$ {#eq:mxmn-rotation-resolvent}
Ma trận nghịch đảo bằng $(1 + \lambda^2)^{-1/2}$ nhân với phép quay góc $-\arctan \lambda$. Các hàm `ExplicitSteps` và `ImplicitEuler` của gói chương trình cho các chuẩn $3.0518$ và $0.3277$ sau mười bước với $\lambda = 0.5$, như trong @fig:mxmn-spiral.

## Điều gì làm cho bước ẩn hiệu quả

Cho $T$ là một ánh xạ bất kỳ từ một không gian Hilbert thực $H$ vào chính nó, với
$$ \langle T x - T x', x - x' \rangle \ge 0 \qquad \text{với mọi } x, x' \in H . $$ {#eq:mxmn-opening-monotone}
Cho $y + \lambda T y = x$ và $y' + \lambda T y' = x'$. Khai triển bình phương của $x - x' = (y - y') + \lambda (T y - T y')$:
$$ \lVert x - x' \rVert^2 = \lVert y - y' \rVert^2 + 2 \lambda \langle y - y', T y - T y' \rangle + \lambda^2 \lVert T y - T y' \rVert^2 \ge \lVert y - y' \rVert^2 . $$
Vậy bước ẩn là không giãn, và nó giữ cố định mỗi không điểm $z$ của $T$. Do đó $\lVert y - z \rVert \le \lVert x - z \rVert$: bước ẩn không bao giờ đưa điểm ra xa một không điểm hơn. Với bước hiện, số hạng ở giữa mang dấu $-$, và với phép quay nó bằng $0$. Vậy số hạng cuối $\lambda^2 \lVert A x - A x' \rVert^2$ làm khoảng cách tăng lên.

Còn lại hai câu hỏi. Thứ nhất, phương trình $y + \lambda T y = x$ phải có nghiệm. Với phép quay, ma trận $I + \lambda A$ khả nghịch, nhưng với một toán tử trên $H$ đây là một định lý: @thm:mxmn-minty. Thứ hai, một bước không giãn không nhất thiết đưa ta tới một không điểm. Lấy các bước ẩn với các cỡ bước $\lambda_k = 1/k$. Vì $\prod_{k \ge 1} (1 + 1/k^2) = \sinh(\pi)/\pi$, các chuẩn giảm về
$$ \prod_{k \ge 1} (1 + k^{-2})^{-1/2} = \Bigl( \frac{\pi}{\sinh \pi} \Bigr)^{1/2} = 0.5216 , $$
chứ không về $0$. Ở đây tổng $\sum \lambda_k^2$ hữu hạn. @thm:mxmn-proximal-point chứng minh rằng $\sum \lambda_k^2 = \infty$ là đủ để dãy hội tụ yếu tới một không điểm.

## Kế hoạch của chương

Điều kiện @eq:mxmn-opening-monotone có nghĩa cho cả các toán tử đa trị. Dưới vi phân $\partial f$ của Chương 3 là một toán tử như vậy, và bước ẩn của nó là [[proximal-operator|toán tử gần kề]] của C4. @sec:mxmn-monotone định nghĩa các toán tử đơn điệu và các toán tử đơn điệu cực đại. @sec:mxmn-resolvents nghiên cứu bước ẩn $(I + \lambda A)^{-1}$, và @sec:mxmn-subdifferential nghiên cứu trường hợp $A = \partial f$. @sec:mxmn-sums và @sec:mxmn-browder-minty trình bày các tổng và các phương trình. @sec:mxmn-fejer và @sec:mxmn-splitting chứng minh sự hội tụ của các phép lặp, và @sec:mxmn-flow cho cỡ bước dần tới $0$.

::: check chk:mxmn-opening
1. Với phép quay và $\lambda = 1$, tính $(I + A)^{-1} (2, 0)$ và chuẩn của nó.
2. Cho $T x = 2x$ trên $\mathbb{R}$. Với những $\lambda > 0$ nào thì bước hiện $x \mapsto x - \lambda T x$ làm giảm $\lvert x \rvert$ với mọi $x \ne 0$?
3. Chứng tỏ rằng bước ẩn cho $T x = 2x$ trên $\mathbb{R}$ chia $\lvert x \rvert$ cho $1 + 2 \lambda$.
:::
