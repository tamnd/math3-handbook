---
title: "Các định lý thuận"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/03-jkbn-jackson.md
source_hash: "46118dcd"
translator: agent
reviewed_by: ""
---

## Xấp xỉ lượng giác

Gọi $\mathcal{T}_n$ là không gian các [[trigonometric-polynomial|đa thức lượng giác]] thực bậc nhiều nhất là $n$. Một hàm trong không gian này có dạng $a_0 + \sum_{k=1}^n (a_k \cos kt + b_k \sin kt)$. Nếu hàm này không đồng nhất bằng 0, nó có nhiều nhất $2n$ không điểm trong $[0, 2\pi)$ kể cả bội, vì tích của $e^{int}$ với nó là một đa thức bậc nhiều nhất là $2n$ theo $e^{it}$. Với một hàm liên tục $f$ có chu kỳ $2\pi$, đặt
$$ E_n^*(f) = \min_{T \in \mathcal{T}_n} \lVert f - T \rVert . $$
Giá trị nhỏ nhất này tồn tại theo @prop:chba-existence. Trong mục này, $\lVert f' \rVert$ là cận trên đúng cốt yếu của $|f'|$ nếu $f'$ chỉ tồn tại hầu khắp nơi.

Ta có thể xấp xỉ $f$ tốt đến đâu nếu $|f'| \le 1$? Một sóng có độ dốc $\pm 1$ phải đi lên và đi xuống. Nếu sóng làm việc này $n + 1$ lần trong một chu kỳ, thì một đa thức bậc $n$ không thể theo kịp, như @fig:jkbn-favard cho thấy. Định lý nói rằng đây là trường hợp xấu nhất.

::: figure fig:jkbn-favard {fig=n23-jkbn-favard width=0.85}
Sóng tam giác có độ dốc $\pm 1$ và chu kỳ $\frac{2\pi}{3}$ trên $[0, 2\pi]$. Sóng này nhận các giá trị $\pm \frac\pi6$ với dấu xen kẽ tại 6 điểm được đánh dấu của $[0, 2\pi)$. Vậy 0 là một xấp xỉ tốt nhất trong $\mathcal{T}_2$, và $E_2^* = \frac\pi6$.
:::

::: theorem thm:jkbn-favard (Bất đẳng thức Favard) {lean="none: Mathlib không có bất đẳng thức như vậy; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục tuyệt đối có chu kỳ $2\pi$ với đạo hàm bị chặn, và cho $n \ge 0$.

1. Ta có $E_n^*(f) \le \dfrac{\pi}{2(n+1)} \, \lVert f' \rVert$.
2. Ta có $E_n^*(f) \le \dfrac{\pi}{2(n+1)} \, \lVert f' - T \rVert$ với mỗi $T \in \mathcal{T}_n$. Nếu $f'$ liên tục, thì
   $$ E_n^*(f) \le \frac{\pi}{2 (n + 1)} \, E_n^*(f') . $$ {#eq:jkbn-favard-step}
3. Trong phần 1, dấu bằng xảy ra đối với sóng tam giác có chu kỳ $\frac{2\pi}{n+1}$ và độ dốc $\pm 1$.
:::

Đây là **bất đẳng thức Favard**. Bất đẳng thức này không liên quan gì đến định lý Favard về các đa thức trực giao trong Chương 8.

*Kế hoạch chứng minh.*

1. Ta viết $f$ thành trung bình của nó cộng với tích chập của $f'$ với một nhân cố định $B$.
2. Ta thay $B$ bằng một đa thức $\tau \in \mathcal{T}_n$. Kết quả là một đa thức trong $\mathcal{T}_n$, và sai số không vượt quá $\frac1\pi \lVert f' \rVert \int |B - \tau|$.
3. Ta chọn $\tau$ bằng phép nội suy, sao cho $B - \tau$ đổi dấu đúng ở những chỗ $\sin (n+1) t$ đổi dấu.
4. Khi đó có thể tính tích phân của $|B - \tau|$ mà không cần $\tau$.

## Nhân

Cho $B$ có chu kỳ $2\pi$, với $B(t) = \frac{\pi - t}{2}$ khi $0 < t < 2\pi$ và $B(0) = 0$. Đây là tổng của chuỗi $\sum_{k \ge 1} \frac{\sin kt}{k}$, nhưng chứng minh không dùng chuỗi này.

::: lemma lem:jkbn-kernel (Xấp xỉ trung bình của nhân) {lean="none: Mathlib không có bổ đề như vậy; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $n \ge 0$ và $N = n + 1$. Có một $\tau \in \mathcal{T}_n$ sao cho
$$ \int_0^{2\pi} |B(t) - \tau(t)| \, dt = \frac{\pi^2}{2N} . $$
:::

::: proof
*Một hàm mà $\mathcal{T}_n$ không nhìn thấy.* Đặt $s(t) = \operatorname{sgn} \sin Nt$. Khi đó $s(t + \frac\pi N) = -s(t)$. Vậy với $|k| \le n$, số $I = \int_0^{2\pi} s(t) e^{ikt} \, dt$ thỏa mãn $I = -e^{ik\pi/N} I$. Vì $|k| < N$ nên thừa số này khác 1, và $I = 0$. Vậy $\int s \, T = 0$ với mọi $T \in \mathcal{T}_n$.

*Tích phân với $B$.* Dấu $s$ là $1$ trên $(\frac{2j\pi}{N}, \frac{(2j+1)\pi}{N})$ và là $-1$ trên khoảng tiếp theo có cùng độ dài. Ở khoảng sau, $B$ nhỏ hơn một lượng $\frac{\pi}{2N}$. Ta cộng theo $0 \le j < N$:
$$ \int_0^{2\pi} B(t) \, s(t) \, dt = N \cdot \frac{\pi}{2N} \cdot \frac{\pi}{N} = \frac{\pi^2}{2N} . $$

*Cách chọn $\tau$.* Ta tìm $\tau(t) = \sum_{k=1}^n b_k \sin kt$ với $\tau = B$ tại $\frac{j\pi}{N}$ với $1 \le j \le n$. Thương $\tau(t) / \sin t$ có thể là một đa thức bất kỳ bậc nhiều nhất là $n - 1$ theo $\cos t$. Vậy đây là một phép nội suy tại $n$ điểm khác nhau $\cos \frac{j\pi}{N}$, và $\tau$ tồn tại. Với $n = 0$ ta lấy $\tau = 0$.

*Các dấu.* Đặt $g = B - \tau$ trên $(0, 2\pi)$. Vì $g(2\pi - t) = -g(t)$, hàm $g$ bằng 0 tại $2n + 1$ điểm $\frac{j\pi}{N}$ với $1 \le j \le 2n + 1$. Giả sử $g$ có một không điểm khác, hoặc một trong các không điểm này không phải là không điểm đơn. Khi đó $g'$ có ít nhất $2n + 1$ không điểm trong $(0, 2\pi)$ theo định lý Rolle. Nhưng $g' = -\frac12 - \tau'$ thuộc $\mathcal{T}_n$, và trung bình của nó là $-\frac12$. Vậy $g'$ không đồng nhất bằng 0 và có nhiều nhất $2n$ không điểm, một mâu thuẫn.

Vậy $g$ đổi dấu đúng ở những chỗ $s$ đổi dấu, và $|g| = \pm g s$ với cùng một dấu trên $(0, 2\pi)$. Do đó $\int |g| = \big| \int g s \big| = \big| \int B s \big| = \frac{\pi^2}{2N}$.
:::

@fig:jkbn-kernel cho thấy $B$ và $\tau$. Nói theo cách của @thm:chba-duality, $\tau$ là một xấp xỉ trung bình tốt nhất của $B$. Chứng minh không cần điều này.

::: figure fig:jkbn-kernel {fig=n23-jkbn-kernel width=1}
(a) Nhân $B(t) = \frac{\pi - t}{2}$ (nét mảnh) và đa thức $\tau(t) = 0.9069 \sin t + 0.3023 \sin 2t$ của bổ đề với $n = 2$ (nét đậm). (b) Hiệu $B - \tau$ đổi dấu tại các điểm được đánh dấu $\frac{j\pi}{3}$ và tại bước nhảy. Miền tô màu có diện tích $\frac{\pi^2}{6} = 1.6449$.
:::

::: proof (của @thm:jkbn-favard)
*Biểu diễn.* Hàm $t \mapsto f(x - t)$ liên tục tuyệt đối với đạo hàm $-f'(x - t)$. Ta lấy tích phân từng phần trên $(0, 2\pi)$, ở đó $B' = -\frac12$. Các số hạng biên cho $\frac\pi2 f(x) + \frac\pi2 f(x)$. Vậy
$$ \frac1\pi \int_0^{2\pi} f'(x - t) \, B(t) \, dt = f(x) - \frac{1}{2\pi} \int_0^{2\pi} f(t) \, dt . $$

*Phần 1 và phần 2.* Cho $T \in \mathcal{T}_n$, và lấy $\tau$ từ @lem:jkbn-kernel. Ta tách $f'(x - t) B(t)$ thành ba số hạng:
$$ (f' - T)(x - t) \, (B - \tau)(t) \; + \; (f' - T)(x - t) \, \tau(t) \; + \; T(x - t) \, B(t) . $$
Tích chập của một hàm khả tích với một hàm của $\mathcal{T}_n$ thuộc $\mathcal{T}_n$, vì $\sin k(x - t)$ và $\cos k(x - t)$ là các tổ hợp của $\sin kx$ và $\cos kx$. Vậy hai số hạng cuối và trung bình của $f$ cho một hàm của $\mathcal{T}_n$. Số hạng thứ nhất là sai số. Số hạng này không vượt quá
$$ \frac1\pi \, \lVert f' - T \rVert \int_0^{2\pi} |B - \tau| = \frac{\pi}{2(n+1)} \, \lVert f' - T \rVert . $$
Phần 1 là trường hợp $T = 0$. Trong phần 2 ta lấy $T$ tốt nhất đối với $f'$.

*Phần 3.* Sóng này có độ cao $\frac{\pi}{2(n+1)}$, vì nó đi lên trên một đoạn dài $\frac{\pi}{n+1}$ với độ dốc 1, bắt đầu từ $-\frac{\pi}{2(n+1)}$. Sóng nhận các giá trị cực trị với dấu xen kẽ tại $2n + 2$ điểm của $[0, 2\pi)$. Theo @prop:chba-lower-bound, khoảng cách từ sóng này đến $\mathcal{T}_n$ ít nhất là $\frac{\pi}{2(n+1)}$.
:::

::: pitfall pit:jkbn-integrate (Đừng lấy tích phân của đa thức tốt nhất)
Ta dễ muốn chứng minh @eq:jkbn-favard-step như sau: lấy $T$ tốt nhất đối với $f'$ rồi lấy tích phân của $T$. Nhưng $T$ có thể có một số hạng hằng $c \ne 0$, và tích phân của $c$ là $ct$, một hàm không tuần hoàn. Chứng minh ở trên không bao giờ lấy tích phân của $T$.
:::

::: example ex:jkbn-abs-periodic (Hàm $|t|$)
Cho $f(t) = |t|$ trên $[-\pi, \pi]$, với chu kỳ $2\pi$. Ở đây $\lVert f' \rVert = 1$. Ta đã tính các sai số tốt nhất bằng phương pháp thay điểm của @alg:chba-exchange, dùng theo cùng cách trên đường tròn.

| $n$ | $1$ | $3$ | $5$ | $10$ |
| --- | --- | --- | --- | --- |
| $E_n^*(f)$ | $0.190746$ | $0.086089$ | $0.054209$ | $0.030794$ |
| $\frac{\pi}{2(n+1)}$ | $0.785398$ | $0.392699$ | $0.261799$ | $0.142800$ |

Cả hai hàng đều giảm như $\frac1n$. Cận này lớn hơn từ 4 đến 5 lần, vì nó phải đúng cả đối với sóng tam giác, và sóng ấy thay đổi theo $n$.
:::

## Định lý Jackson

Đối với một hàm không có đạo hàm, trước hết ta lấy một trung bình Steklov.

::: theorem thm:jkbn-jackson (Định lý Jackson) {lean="none: Mathlib không có tốc độ xấp xỉ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$, và cho $n \ge 0$. Khi đó
$$ E_n^*(f) \le 2 \, \omega \Big( f, \frac{\pi}{2(n+1)} \Big) . $$
:::

::: proof
Đặt $h = \frac{\pi}{2(n+1)}$. Theo @lem:jkbn-steklov và @thm:jkbn-favard,
$$ E_n^*(f) \le \lVert f - f_h \rVert + E_n^*(f_h) \le \omega \Big( f, \frac h2 \Big) + h \cdot \frac{\omega(f, h)}{h} \le 2 \, \omega(f, h) . $$
:::

Đây là **định lý Jackson**. Jackson đã dùng một phương pháp xấp xỉ khác [@jackson1912]. Các đa thức Bernstein cho $\omega(f, n^{-1/2})$, còn các đa thức tốt nhất cho $\omega(f, \frac1n)$, sai khác một thừa số hằng.

Trên một đoạn, ta dùng $x = \cos \theta$, như đối với các [[chebyshev-polynomial|đa thức Chebyshev]]. Gọi $E_n(f)$ là khoảng cách từ $f$ đến $\mathcal{P}_n$ trên $[-1, 1]$ như trong Chương 12.

::: corollary cor:jkbn-jackson-interval (Định lý Jackson trên một đoạn) {lean="none: Mathlib không có tốc độ xấp xỉ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f \in C[-1, 1]$ và $g(\theta) = f(\cos \theta)$, và cho $n \ge 0$.

1. Ta có $E_n(f) = E_n^*(g)$.
2. Ta có $E_n(f) \le 2 \, \omega \big( f, \frac{\pi}{2(n+1)} \big)$.
3. Nếu $f$ liên tục tuyệt đối với đạo hàm bị chặn, thì $E_n(f) \le \frac{\pi}{2(n+1)} \, \lVert f' \rVert$.
:::

::: proof
1. Nếu $p \in \mathcal{P}_n$, thì $p(\cos \theta)$ thuộc $\mathcal{T}_n$, nên $E_n^*(g) \le E_n(f)$. Ngược lại, cho $T \in \mathcal{T}_n$ là một xấp xỉ tốt nhất của $g$. Vì $g$ là hàm chẵn nên $T(-\theta)$ cũng là một xấp xỉ tốt nhất, và $\frac12 (T(\theta) + T(-\theta))$ cũng vậy. Hàm này chỉ có các côsin, nên nó là $p(\cos \theta)$ với một $p \in \mathcal{P}_n$. Do đó $E_n(f) \le E_n^*(g)$.
2. Vì $|\cos \theta - \cos \theta'| \le |\theta - \theta'|$ nên $\omega(g, \delta) \le \omega(f, \delta)$. Bây giờ @thm:jkbn-jackson, áp dụng cho $g$, cho ta cận này.
3. Ở đây $f$ là một hàm Lipschitz với hằng số $\lVert f' \rVert$. Vậy $g$ cũng thế, và $g$ liên tục tuyệt đối với $\lVert g' \rVert \le \lVert f' \rVert$. Ta dùng phần 1 của @thm:jkbn-favard cho $g$.
:::

::: check chk:jkbn-jackson
1. Trong chứng minh của bất đẳng thức Favard, nhân $B$ không nhìn thấy phần nào của $f$?
2. Cho $|f(x) - f(y)| \le |x - y|^{1/2}$ trên đường tròn. Định lý Jackson cho tốc độ nào?
3. Vì sao không có hằng số nào tốt hơn $\frac{\pi}{2(n+1)}$ trong phần 1 của @thm:jkbn-favard?
:::
