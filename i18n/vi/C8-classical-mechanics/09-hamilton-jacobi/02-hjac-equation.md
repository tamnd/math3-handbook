---
title: "Phương trình Hamilton-Jacobi"
source: content/C8-classical-mechanics/09-hamilton-jacobi/02-hjac-equation.md
source_hash: "b9ed638c"
translator: agent
reviewed_by: ""
---

Ta muốn một hàm $S(q, P)$ biến $H$ thành một hàm $K(P)$. Vì $p = \partial S/\partial q$, đây là một phương trình đạo hàm riêng cho $S$ [@arnold1989, §47], [@landau1976, Chapter VII].

## Phương trình

::: definition def:hjac-equation (Phương trình Hamilton-Jacobi)
Cho $H(q, p, t)$ là một hàm Hamilton. **Phương trình Hamilton-Jacobi** cho một hàm $S(q, t)$ là
$$ \frac{\partial S}{\partial t} + H\Bigl( q, \frac{\partial S}{\partial q}, t \Bigr) = 0 . $$ {#eq:hjac-time}
Nếu $H$ không phụ thuộc $t$, phương trình dừng cho một hàm $S(q)$ và một số $E$ là
$$ H\Bigl( q, \frac{\partial S}{\partial q} \Bigr) = E . $$ {#eq:hjac-stationary}
:::

::: lean def:hjac-equation
:::

Nếu $S(q)$ là nghiệm của @eq:hjac-stationary, thì $S(q) - Et$ là nghiệm của @eq:hjac-time. Trong cơ học các động lượng thường xuất hiện trong $H$ dưới dạng bình phương, và khi đó phương trình không tuyến tính. Chỉ các đạo hàm của $S$ xuất hiện. Vậy cùng với $S$, hàm $S + c$ cũng là một nghiệm với mỗi hằng số $c$.

Với $H = \frac1{2m}\lvert p \rvert^2 + U(q)$ trong $\mathbb{R}^3$, phương trình dừng nói rằng $\lvert \nabla S \rvert^2 = 2m(E - U)$.

## Các tích phân đầy đủ

::: definition def:hjac-complete-integral (Tích phân đầy đủ)
Một **tích phân đầy đủ** của @eq:hjac-time là một hàm trơn $S(q, P, t)$ trên một tập mở của $\mathbb{R}^n \times \mathbb{R}^n \times \mathbb{R}$ là nghiệm của @eq:hjac-time với mỗi $P$ cố định và thỏa mãn
$$ \det\Bigl( \frac{\partial^2S}{\partial q^i\,\partial P_j} \Bigr) \ne 0 . $$ {#eq:hjac-complete}
Một tích phân đầy đủ của phương trình dừng là một hàm trơn $S(q, P)$ với @eq:hjac-complete và với một hàm $K$ sao cho
$$ H\Bigl( q, \frac{\partial S}{\partial q}(q, P) \Bigr) = K(P) . $$ {#eq:hjac-kp}
:::

::: lean def:hjac-complete-integral
:::

- Hằng số cộng không phải là một trong $n$ tham số. Nếu $S = S_0 + P_n$, trong đó $S_0$ không phụ thuộc $P_n$, thì một cột của ma trận là $0$.
- Trong @eq:hjac-kp năng lượng $E = K(P)$ là một hàm của các tham số. Thường thì chính $E$ là một trong các tham số, chẳng hạn $P_1 = E$. Khi đó $K(P) = P_1$.
- Nếu $S(q, P)$ là một tích phân đầy đủ của phương trình dừng, thì $S(q, P) - K(P)t$ là một tích phân đầy đủ của @eq:hjac-time. Hai hàm này có cùng ma trận @eq:hjac-complete.

Một tích phân đầy đủ không phải là nghiệm tổng quát. Nghiệm tổng quát phụ thuộc vào một hàm, chứ không chỉ vào $n$ số. Nhưng với cơ học, $n$ số là đủ.

## Định lý Jacobi

::: theorem thm:hjac-jacobi (Định lý Jacobi)
1. Cho $S(q, P, t)$ là một tích phân đầy đủ của @eq:hjac-time. Cho $P$ và $Q$ không đổi, và cho $q(t)$ là một đường cong lớp $C^1$ với
$$ \frac{\partial S}{\partial P_i}(q(t), P, t) = Q^i , \qquad i = 1, \dots, n . $$ {#eq:hjac-jacobi}
Khi đó $q(t)$ và $p(t) = \frac{\partial S}{\partial q}(q(t), P, t)$ là nghiệm của các phương trình Hamilton.
2. Cho $(q_0, P, t_0)$ là một điểm mà $S$ xác định, và cho $p_0 = \frac{\partial S}{\partial q}(q_0, P, t_0)$. Khi đó chuyển động với $q(t_0) = q_0$ và $p(t_0) = p_0$ thỏa mãn @eq:hjac-jacobi với $t$ gần $t_0$, với các hằng số $Q^i$.
3. Cho $S(q, P)$ là một tích phân đầy đủ của phương trình dừng với $K(P)$. Khi đó các ánh xạ chính tắc do $S$ sinh ra mang $H$ tới $K(P)$. Dọc theo mỗi chuyển động $P$ không đổi, và
$$ \frac{\partial S}{\partial P_i}(q(t), P) = Q^i(0) + \frac{\partial K}{\partial P_i}(P)\,t . $$ {#eq:hjac-jacobi-stationary}
:::

::: lean thm:hjac-jacobi
:::

Bạn chứng minh điều này trong @exr:hjac-jacobi. Ý tưởng là @prop:hjac-time: hàm Hamilton mới là $H + \partial S/\partial t = 0$, nên mọi tọa độ mới đều không đổi. Trong phần 3 nó là $K(P)$. Khi đó các phương trình mới là $P' = 0$ và $Q' = \partial K/\partial P$.

Vậy một tích phân đầy đủ chứa mọi chuyển động xuất phát với một động lượng có dạng $\partial S/\partial q$. Hệ $n$ phương trình @eq:hjac-jacobi xác định $q(t)$ gần mỗi điểm của nó, nhờ @eq:hjac-complete.

::: example ex:hjac-free (Hạt tự do)
Với $H = \frac1{2m}\lvert p \rvert^2$ trên $\mathbb{R}^n$ hàm $S = q \cdot P - \frac1{2m}\lvert P \rvert^2t$ là một tích phân đầy đủ, và ma trận của nó là $I$. Phương trình @eq:hjac-jacobi là $q - \frac1mPt = Q$. Vậy $q(t) = Q + \frac1mPt$: tham số $P$ là động lượng, và $Q$ là vị trí tại $t = 0$.
:::

## Một bậc tự do

Với $n = 1$ và $H = \frac12p^2 + U(q)$ phương trình dừng là $\frac12S'(q)^2 + U(q) = E$. Nghiệm của nó là một tích phân:
$$ S(q, E) = \int_{q_0}^q\sqrt{2(E - U(s))}\,ds , \qquad \frac{\partial S}{\partial E} = \int_{q_0}^q\frac{ds}{\sqrt{2(E - U(s))}} . $$ {#eq:hjac-one-degree}
Ở đây $U < E$ trên toàn bộ khoảng lấy tích phân, và $q_0$ không phụ thuộc $E$. Đạo hàm của $S$ theo $q$ là định lý cơ bản của giải tích (@exr:hjac-lean). Đạo hàm hỗn hợp là $1/\sqrt{2(E - U)} \ne 0$. Với $P = E$ và $K(E) = E$, @eq:hjac-jacobi-stationary nói rằng $\partial S/\partial E = t + \text{const}$, công thức cho thời gian đã dẫn đến @prop:nwtn-period.

::: example ex:hjac-oscillator (Dao động tử)
Cho $H = \frac12(p^2 + \nu^2q^2)$ với $\nu > 0$. Với $p > 0$ và $\nu\lvert q \rvert < \sqrt{2E}$,
$$ S(q, E) = \int_0^q\sqrt{2E - \nu^2s^2}\,ds , \qquad \frac{\partial S}{\partial E} = \int_0^q\frac{ds}{\sqrt{2E - \nu^2s^2}} = \frac1\nu\arcsin\frac{\nu q}{\sqrt{2E}} . $$
Theo @eq:hjac-jacobi-stationary giá trị cuối là $t - t_0$ với một hằng số $t_0$. Vậy
$$ q(t) = \frac{\sqrt{2E}}{\nu}\sin\nu(t - t_0) , \qquad p(t) = \sqrt{2E}\cos\nu(t - t_0) . $$
Phép dẫn này gồm nửa chuyển động có $p > 0$. Nửa kia dùng $-S$. Trong @exr:hjac-oscillator một tham số khác thay cho $E$ cho cặp $(\varphi, I)$ của @ex:cano-polar.
:::

::: example ex:hjac-falling (Vật rơi)
Một khối lượng đơn vị ở độ cao $q$ có $U = bq$ với một hằng số $b > 0$. Trong khi nó đi lên, $S(q, E) = -(2(E - bq))^{3/2}/(3b)$, và $\partial S/\partial E = -\sqrt{2(E - bq)}/b = t - t_0$ với $t < t_0$. Ta giải để được $q$ và tìm thấy $q(t) = \frac Eb - \frac b2(t - t_0)^2$. Vật đến điểm cao nhất $E/b$ của nó tại thời điểm $t_0$. Với $t > t_0$ hàm $-S$ cho cùng công thức.
:::

::: pitfall pit:hjac-branch (Dấu của căn bậc hai)
Phương trình xác định $p^2$, chứ không phải $p$. Mỗi cách chọn dấu cho một nghiệm $S$ riêng, trên miền $U < E$. Tại một điểm quay lại $U = E$ hai nghiệm gặp nhau, và ở đó không nghiệm nào trơn như một hàm của $q$.
:::

Nói chung, giải các phương trình Hamilton dễ hơn giải một phương trình đạo hàm riêng. Phương trình Hamilton-Jacobi giúp ích khi ta có thể tìm một tích phân đầy đủ bằng tay, như trong @sec:hjac-separation.

::: check chk:hjac-equation
1. Viết phương trình Hamilton-Jacobi dừng cho một khối lượng đơn vị trong mặt phẳng với $U = -1/r$, trong các tọa độ $x$, $y$.
2. Hàm $S(q, P) = P_1q^1 + P_1q^2$, với các tham số $P_1$ và $P_2$, có phải là một tích phân đầy đủ cho hạt tự do trong mặt phẳng không?
3. Cho $H = \frac12p^2$ và $n = 1$. Tìm các tích phân đầy đủ với $K(P) = P$ và với $K(P) = \frac12P^2$. Trong mỗi trường hợp $Q$ có nghĩa gì?
:::
