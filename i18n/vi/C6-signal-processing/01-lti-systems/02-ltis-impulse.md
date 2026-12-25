---
title: "Đáp ứng xung"
source: content/C6-signal-processing/01-lti-systems/02-ltis-impulse.md
source_hash: "2dfeb1b6"
translator: agent
reviewed_by: ""
---

Ta biết một ánh xạ tuyến tính trên một không gian hữu hạn chiều khi biết nó trên một cơ sở. Với một hệ LTI, chỉ một đầu ra là đủ.

## Một cú gõ

::: definition def:ltis-impulse-response (Xung đơn vị, đáp ứng xung)
**Xung đơn vị** là tín hiệu $\delta$ với $\delta[0] = 1$ và $\delta[n] = 0$ khi $n \ne 0$. **Đáp ứng xung** của một hệ LTI $T$, xác định trên một không gian chứa $\delta$, là tín hiệu $h = T\delta$.
:::

::: lean def:ltis-impulse-response
:::

Trung bình cộng của ba số kề nhau có $h[n] = \frac13$ với $n = -1, 0, 1$ và $h[n] = 0$ với các $n$ khác. Bộ lọc đệ quy xuất phát từ trạng thái nghỉ, nên $h[n] = 0$ khi $n < 0$ và $h[0] = 0.1$. Sau thời điểm $0$ đầu vào bằng $0$, nên $h[n] = 0.1 \cdot 0.9^n$ với $n \ge 0$. Tổng các mẫu này bằng $1$.

Xung đã dời $S^k\delta$ bằng $1$ tại thời điểm $k$ và bằng $0$ ở mọi thời điểm khác. Vậy một tín hiệu hữu hạn là tổng hữu hạn $x = \sum_k x[k]\, S^k\delta$. Tính tuyến tính và tính bất biến theo thời gian cho ta đầu ra, vì $TS = ST$ kéo theo $TS^{-1} = S^{-1}T$:
$$ Tx = \sum_k x[k]\, T S^k \delta = \sum_k x[k]\, S^k h , \qquad (Tx)[n] = \sum_k x[k]\, h[n-k] . $$ {#eq:ltis-sum-of-responses}
Mỗi mẫu đầu vào $x[k]$ khởi động một bản sao của $h$ tại thời điểm $k$, với chiều cao $x[k]$, và đầu ra là tổng các bản sao. Xem @fig:ltis-impulse.

::: figure fig:ltis-impulse {fig=c6-ltis-impulse width=1}
Cột trái: đầu vào $x = (1, 2, -1)$ tại các thời điểm $0, 1, 2$, được tách thành ba xung đã dời. Cột phải: mỗi xung cho một đáp ứng đã dời của bộ lọc đệ quy $y[n] = 0.7\, y[n-1] + x[n]$ với cùng thừa số, và tổng của ba đáp ứng, vẽ ở trên cùng, là đầu ra ứng với $x$.
:::

## Mọi hệ bị chặn trên $\ell^p$ đều là tích chập

Với một tín hiệu vô hạn, tổng theo $k$ là tổng vô hạn. Ta còn đổi chỗ được $T$ với tổng này không? Trong $\ell^p$ với $p < \infty$ thì được, miễn là $T$ bị chặn, tức là $\lVert Tx \rVert_p \le C \lVert x \rVert_p$ với một hằng số $C$. Số $C$ nhỏ nhất như thế là chuẩn $\lVert T \rVert$.

::: theorem thm:ltis-convolution (Các hệ LTI bị chặn là tích chập) {lean="none: Mathlib has lp spaces, but not the duality of l^p and l^q with the norm of the impulse response, nor the convergence of the convolution sum for a bounded system on l^p"}
Cho $1 \le p < \infty$, và cho $T \colon \ell^p \to \ell^p$ tuyến tính, bị chặn và bất biến theo thời gian, với đáp ứng xung $h = T\delta$. Cho $q$ là số mũ liên hợp, $\frac1p + \frac1q = 1$. Khi đó $h \in \ell^p \cap \ell^q$ với $\lVert h \rVert_q \le \lVert T \rVert$. Với mọi $x \in \ell^p$ và mọi $n$, tổng
$$ (Tx)[n] = \sum_{k \in \mathbb{Z}} x[k]\, h[n-k] $$ {#eq:ltis-convolution-sum}
hội tụ tuyệt đối và có giá trị này.
:::

::: proof
Với $x$ hữu hạn, @eq:ltis-convolution-sum chính là @eq:ltis-sum-of-responses. Ngoài ra $h = T\delta \in \ell^p$.

*Cận cho $h$.* Cố định $n$ và đặt $g[k] = h[n-k]$. Với mỗi $x$ hữu hạn,
$$ \Big\lvert \sum_k x[k]\, g[k] \Big\rvert = \lvert (Tx)[n] \rvert \le \lVert Tx \rVert_p \le \lVert T \rVert\, \lVert x \rVert_p . $$ {#eq:ltis-functional-bound}
Với $p = 1$ và $q = \infty$, lấy $x = S^k\delta$ ta được $\lvert g[k] \rvert \le \lVert T \rVert$ với mọi $k$. Với $p > 1$, cho $N \ge 1$ và chọn $x[k] = \overline{g[k]}\, \lvert g[k] \rvert^{q-2}$ với các $k$ mà $\lvert k \rvert \le N$ và $g[k] \ne 0$, và $x[k] = 0$ trong trường hợp còn lại. Đặt $A = \sum_{\lvert k \rvert \le N} \lvert g[k] \rvert^q$. Tổng trong @eq:ltis-functional-bound bằng $A$. Vì $(q-1)p = q$ nên $\lVert x \rVert_p = A^{1/p}$. Vậy $A \le \lVert T \rVert A^{1/p}$, từ đó $A^{1/q} \le \lVert T \rVert$. Cho $N \to \infty$ ta được $\lVert g \rVert_q \le \lVert T \rVert$. Tín hiệu $g$ là $h$ đảo ngược rồi dời đi, nên $\lVert h \rVert_q = \lVert g \rVert_q$.

*Mọi $x \in \ell^p$.* Theo bất đẳng thức Hölder, tổng trong @eq:ltis-convolution-sum hội tụ tuyệt đối. Cho $x_N[k] = x[k]$ khi $\lvert k \rvert \le N$ và $x_N[k] = 0$ trong trường hợp còn lại. Vì $p < \infty$, số $\lVert x - x_N \rVert_p^p = \sum_{\lvert k \rvert > N} \lvert x[k] \rvert^p$ dần tới $0$. Vậy $\lvert (Tx)[n] - (Tx_N)[n] \rvert \le \lVert T \rVert\, \lVert x - x_N \rVert_p \to 0$. Mặt khác, $(Tx_N)[n] = \sum_{\lvert k \rvert \le N} x[k] h[n-k]$ dần tới tổng đầy đủ.
:::

Phần cuối của chứng minh dùng việc các tín hiệu hữu hạn [[dense-subset|trù mật]] trong $\ell^p$.

## Một hệ mà không tích chập nào mô tả

Các tín hiệu hữu hạn không trù mật trong $\ell^\infty$, vì tín hiệu hằng $1$ cách mỗi tín hiệu hữu hạn một khoảng ít nhất là $1$. Khi $p = \infty$, mệnh đề trên sai.

Một [[banach-limit]] $L$ gán cho mỗi dãy số thực bị chặn một số $L(u_1, u_2, \dots)$. Nó tuyến tính, không âm trên các dãy không âm, bằng $1$ trên dãy hằng $1$, và không thay đổi khi ta bỏ số hạng đầu (@def:hahn-banach-limit). Một $L$ như vậy tồn tại, và nó bằng giới hạn của mọi dãy hội tụ (@thm:hahn-banach-limit-exists). Với các dãy số phức, ta áp dụng $L$ cho cả phần thực lẫn phần ảo.

::: proposition prop:ltis-banach-limit (Một hệ có đáp ứng xung bằng 0) {lean="none: Mathlib has no Banach limits, which need the Hahn-Banach theorem with a shift-invariant functional on l^infinity"}
Cho $L$ là một giới hạn Banach. Với $x \in \ell^\infty$, cho $Tx$ là tín hiệu hằng có giá trị $L(x[1], x[2], x[3], \dots)$. Khi đó $T \colon \ell^\infty \to \ell^\infty$ tuyến tính, bị chặn với chuẩn $1$, và bất biến theo thời gian. Đáp ứng xung của nó bằng $0$, nhưng $T$ biến tín hiệu hằng $1$ thành chính nó.
:::

Một giới hạn Banach chỉ nhìn vào tương lai xa của $x$. Đến lúc đó một cú gõ đã qua, và một phép dời không thay đổi tương lai xa. @exr:ltis-banach-limit yêu cầu chứng minh mệnh đề. Vậy trên $\ell^\infty$ đáp ứng xung không xác định hệ. Từ đây trở đi, ta bắt đầu từ đáp ứng $h$ và nghiên cứu hệ mà nó xác định.

::: check chk:ltis-impulse
1. Tìm đáp ứng xung của $y[n] = x[n] - x[n-1]$ và của $y[n] = x[n-3]$.
2. Một hệ trên $\ell^2$ bị chặn và LTI, và đáp ứng của nó với $\delta$ là $h = (1, 1)$ tại các thời điểm $0$ và $1$. Đáp ứng của nó với đầu vào $(2, 0, 5)$ tại các thời điểm $0, 1, 2$ là gì?
3. Cho $T$ là hệ trong @prop:ltis-banach-limit. Tìm $Tx$ với $x[n] = 3 + 2^{-\lvert n \rvert}$. Công thức @eq:ltis-convolution-sum với $h = 0$ cho gì?
:::
