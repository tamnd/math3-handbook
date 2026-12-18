---
title: Hai phân thớ trên đường tròn
source: content/G4-manifolds/06-vector-bundles/01-vbd-pictures.md
source_hash: "123f736f"
translator: agent
reviewed_by: ""
---

Trước khi định nghĩa, ta xem xét kỹ hai họ đường thẳng của @fig:vbd-opening. Cả hai đều là đa tạp có số chiều $2$ với một ánh xạ lên đường tròn, và mỗi thớ của ánh xạ là một đường thẳng với các phép toán của một không gian vectơ.

## Mặt trụ và dải Möbius

::: example ex:vbd-cylinder (Mặt trụ)
Cho $E_0 = S^1 \times \mathbb{R}$, với phép chiếu $\pi(p, v) = p$. Thớ $\pi^{-1}(p) = \{ p \} \times \mathbb{R}$ là một đường thẳng, và nó là một không gian vectơ với $(p, v) + (p, w) = (p, v + w)$ và $c(p, v) = (p, cv)$. Ánh xạ $s(p) = (p, 1)$ chọn một điểm trong mỗi thớ, và điểm đó không bao giờ bằng $0$.
:::

Dải Möbius là một không gian thương. Ta mô tả các điểm của nó bằng một góc $t$ và một độ cao $v$, và ta lật ngược độ cao sau một vòng của góc.

::: example ex:vbd-mobius-band (Dải Möbius)
Trên $\mathbb{R} \times \mathbb{R}$, đồng nhất $(t, v)$ với $(t + 2\pi, -v)$, và do đó với $(t + 2\pi m, (-1)^m v)$ với mỗi số nguyên $m$. Gọi $E_1$ là tập các lớp $[t, v]$, với tôpô thương, và đặt $\pi[t, v] = (\cos t, \sin t)$. Ánh xạ này xác định tốt, vì các góc $t$ và $t + 2\pi m$ cho cùng một điểm của $S^1$. Thớ trên $p = (\cos t, \sin t)$ là tập các lớp $[t, v]$ với $v \in \mathbb{R}$, một đường thẳng. Các phép toán của nó là
$$ [t, v] + [t, w] = [t, v + w] , \qquad c[t, v] = [t, cv] . $$ {#eq:vbd-mobius-operations}
Chúng không phụ thuộc vào góc $t$ được dùng để chỉ điểm $p$: góc $t + 2\pi$ lật ngược cả ba độ cao, và $-v - w = -(v + w)$.
:::

$E_1$ là dải Möbius mở. Nó là dải của G1 (@fig:spq-mobius) với độ cao được kéo dài vô hạn, tức là dải $[0, 2\pi] \times \mathbb{R}$ với hai đầu được dán với nhau sau khi lật. Nó cũng là [[mobius-band|dải Möbius]] của N2 khi bỏ đi biên.

Gần mỗi điểm, $E_1$ là một tích. Cố định một góc $t_0$, và gọi $J$ là cung gồm các điểm $(\cos t, \sin t)$ với $t_0 < t < t_0 + 2\pi$, tức là đường tròn bỏ đi một điểm. Mỗi lớp $[t, v]$ trên $J$ có đúng một đại diện có góc nằm trong khoảng $(t_0, t_0 + 2\pi)$. Vậy
$$ \Phi_J[t, v] = \big( (\cos t, \sin t), \, v \big) , \qquad t_0 < t < t_0 + 2\pi , $$ {#eq:vbd-mobius-chart}
là một song ánh từ $\pi^{-1}(J)$ lên $J \times \mathbb{R}$. Theo @eq:vbd-mobius-operations, nó tuyến tính trên mỗi thớ, và nó là một phép đồng phôi, vì ánh xạ thương là ánh xạ mở trên dải $(t_0, t_0 + 2\pi) \times \mathbb{R}$. Trên $J$, dải Möbius là tích $J \times \mathbb{R}$, giống như mặt trụ.

## Lát cắt

Một lát cắt của $E_0$ hay $E_1$ là một ánh xạ $s \colon S^1 \to E$ với $\pi(s(p)) = p$ với mọi $p$, tức là một cách chọn một điểm trong mỗi thớ. Mặt trụ có lát cắt $p \mapsto (p, 1)$, và lát cắt này không có không điểm. Dải Möbius không có lát cắt nào như vậy.

::: example ex:vbd-mobius-section (Mọi lát cắt của dải Möbius đều triệt tiêu)
Cho $s \colon S^1 \to E_1$ là một lát cắt liên tục. Với mỗi $t$, viết $s(\cos t, \sin t) = [t, f(t)]$, với độ cao $f(t)$ lấy tại góc $t$. Gần mỗi $t$, hàm $f$ là thành phần thứ hai của $\Phi_J \circ s$ với một cung $J$, nên $f$ liên tục. Góc $t + 2\pi$ chỉ cùng một điểm, nên $[t + 2\pi, f(t + 2\pi)] = [t, f(t)] = [t + 2\pi, -f(t)]$, và
$$ f(t + 2\pi) = -f(t) . $$
Nếu $f(0) = 0$ thì $s$ triệt tiêu tại $(1, 0)$. Nếu không, $f(0)$ và $f(2\pi)$ trái dấu, và theo định lý giá trị trung gian, $f$ có một không điểm trong $(0, 2\pi)$. Trong cả hai trường hợp, $s(p) = 0$ tại một điểm $p$ nào đó. Trong hình (b) của @fig:vbd-opening, $f(t) = 0.8\cos(t/2)$, hàm này triệt tiêu tại $t = \pi$.
:::

Vậy mặt trụ và dải Möbius khác nhau, mặc dù chúng giống nhau gần mỗi điểm. Một ánh xạ $F \colon E_0 \to E_1$ với $\pi \circ F = \pi$ là đẳng cấu tuyến tính trên mỗi thớ sẽ biến lát cắt $(p, 1)$ thành một lát cắt của $E_1$ không có không điểm. Vậy không có ánh xạ nào như thế, kể cả một ánh xạ chỉ liên tục.

## Phân thớ tiếp xúc của đường tròn

Phân thớ tiếp xúc $TS^1$ của Chương 2 là một họ các đường thẳng trên đường tròn. Theo @ex:tgt-circle-bundle, ánh xạ $(p, c) \mapsto (p, c \, \partial_\theta|_p)$ là một vi phôi từ $S^1 \times \mathbb{R}$ lên $TS^1$, và nó tuyến tính trên mỗi thớ. Vậy $TS^1$ là mặt trụ chứ không phải dải Möbius. Xem như một tập các vectơ của mặt phẳng, $T_pS^1$ là đường thẳng đi qua $p$ và trực giao với $p$, và $\partial_\theta|_p$ là vectơ $(-y, x)$ tại $p = (x, y)$.

Các ví dụ này cho thấy những đặc điểm của định nghĩa tổng quát. Một phân thớ vectơ hạng $k$ trên $M$ là một họ các không gian vectơ $E_p$ có số chiều $k$, mỗi không gian ứng với một $p \in M$, được gộp thành một đa tạp $E$. Trên một tập mở nhỏ $U$, nó là một tích $U \times \mathbb{R}^k$ qua một ánh xạ tuyến tính trên mỗi thớ. Trên toàn cục, nó có thể bị xoắn, và có thể không tồn tại các lát cắt tạo thành một cơ sở tại mỗi điểm.

::: check chk:vbd-pictures
1. Trong $E_1$, có $[\pi, 2] = [-\pi, -2]$ không? Có $[\pi, 2] = [3\pi, 2]$ không?
2. Hàm nào trong hai hàm $f(t) = \sin(t/2)$ và $f(t) = \sin t$ cho một lát cắt $[t, f(t)]$ của $E_1$? Lát cắt đó triệt tiêu ở đâu?
3. Tại $p = (0, 1)$, số $c$ nào cho vectơ $(-3, 0)$ của $T_pS^1$ dưới dạng $c \, \partial_\theta|_p$?
:::
