---
title: "Phép thay thế cho các tổng"
source: content/D9-boolean-functions/09-invariance-principle/05-gsip-sums.md
source_hash: "6f1c0b98"
translator: agent
reviewed_by: ""
---

Trước khi xét các đa thức, ta xét các tổng. Mục này chứng minh một định lý giới hạn trung tâm với sai số tường minh bằng phương pháp của Lindeberg. Ta thay các biến bởi các biến Gauss, từng biến một, và trả giá cho mỗi bước bằng một mômen bậc ba. P3 dùng cùng phương pháp đó dưới điều kiện Lindeberg (@thm:lind-replacement). Ở đây ta đo sai số bằng các mômen bậc ba, vì dạng này chuyển được sang các đa thức trong @sec:gsip-invariance.

Cho $X_1, \dots, X_n$ độc lập với $\mathbb{E}[X_i] = 0$, $\mathbb{E}[X_i^2] = 1$ và $\mathbb{E} \lvert X_i \rvert^3 < \infty$. Các dấu có phân phối đều là trường hợp chính. Cho $a_1, \dots, a_n$ là các số thực với $\sum_i a_i^2 = 1$, và đặt
$$ S = \sum_{i = 1}^n a_i X_i , \qquad \beta = \sum_{i = 1}^n \lvert a_i \rvert^3 \, \mathbb{E} \lvert X_i \rvert^3 . $$
Với các dấu, $\beta = \sum_i \lvert a_i \rvert^3 \le \max_i \lvert a_i \rvert$, nên $\beta$ nhỏ khi mọi độ ảnh hưởng $a_i^2$ đều nhỏ.

Với các hàm thử, ta cần một cận cho sự thay đổi của đạo hàm cấp hai. Nếu $\psi$ có đạo hàm cấp hai liên tục và $\lvert \psi''(v) - \psi''(w) \rvert \le M \lvert v - w \rvert$ với mọi $v, w$, thì công thức Taylor với phần dư dạng tích phân cho
$$ \begin{aligned} \Big\lvert \psi(w + d) - \psi(w) - \psi'(w) \, d - \frac{\psi''(w)}{2} \, d^2 \Big\rvert &= \Big\lvert \int_0^d \big( \psi''(w + u) - \psi''(w) \big) (d - u) \, du \Big\rvert \\ &\le \frac{M \lvert d \rvert^3}{6} . \end{aligned} $$ {#eq:gsip-taylor3}
Nếu $\psi$ có đạo hàm cấp ba bị chặn, thì có thể lấy $M = \lVert \psi''' \rVert_\infty$. Một hàm $\psi$ như vậy tăng không nhanh hơn $\lvert w \rvert^3$, nên mọi trung bình dưới đây đều hữu hạn.

::: proposition prop:gsip-sums (Phép thay thế cho các tổng) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $S$ và $\beta$ như trên, và cho $Z$ là một biến chuẩn tắc.

1. Nếu $\psi : \mathbb{R} \to \mathbb{R}$ có đạo hàm cấp hai liên tục và $\psi''$ Lipschitz với hằng số $M$, thì
$$ \big\lvert \mathbb{E}[\psi(S)] - \mathbb{E}[\psi(Z)] \big\rvert \le K M \beta , \qquad K = \frac{1 + 2 \sqrt{2/\pi}}{6} \le 0.433 . $$
2. Với mọi $u \in \mathbb{R}$, $\lvert \Pr[S \le u] - \Phi(u) \rvert \le 1.99 \, \beta^{1/4}$.
:::

::: proof
Phần 1. Cho $Y_1, \dots, Y_n$ là các biến chuẩn tắc trên một không gian tích, độc lập với nhau và với các $X_i$. Theo phần 2 của @prop:lind-gaussian-linear, $\sum_i a_i Y_i$ có phân phối chuẩn với phương sai $\sum_i a_i^2 = 1$, nên nó có phân phối của $Z$. Với $0 \le t \le n$, đặt
$$ Z^{(t)} = (Y_1, \dots, Y_t, X_{t+1}, \dots, X_n) , \qquad S^{(t)} = \sum_{i \le t} a_i Y_i + \sum_{i > t} a_i X_i . $$
Khi đó $S^{(0)} = S$, và $S^{(n)}$ có phân phối của $Z$. @fig:gsip-replace cho thấy các hàng $Z^{(t)}$. Hai hàng kề nhau khác nhau ở một vị trí. Đặt $A_t = \sum_{i < t} a_i Y_i + \sum_{i > t} a_i X_i$, nên $S^{(t-1)} = A_t + a_t X_t$ và $S^{(t)} = A_t + a_t Y_t$. Áp dụng @eq:gsip-taylor3 với $w = A_t$ và $d = a_t X_t$, rồi lấy trung bình. Biến $X_t$ độc lập với $A_t$, nên
$$ \mathbb{E}[\psi'(A_t) \, a_t X_t] = a_t \, \mathbb{E}[\psi'(A_t)] \, \mathbb{E}[X_t] = 0 , \qquad \mathbb{E}[\psi''(A_t) \, a_t^2 X_t^2] = a_t^2 \, \mathbb{E}[\psi''(A_t)] . $$
Điều tương tự đúng với $Y_t$, một biến có cùng trung bình và phương sai. Trong hiệu của hai trung bình, các số hạng bậc $0$, $1$ và $2$ triệt tiêu nhau, và
$$ \big\lvert \mathbb{E}[\psi(S^{(t-1)})] - \mathbb{E}[\psi(S^{(t)})] \big\rvert \le \frac{M}{6} \lvert a_t \rvert^3 \big( \mathbb{E} \lvert X_t \rvert^3 + \mathbb{E} \lvert Y_t \rvert^3 \big) . $$
Ta có $\mathbb{E} \lvert Y_t \rvert^3 = 2 \sqrt{2/\pi}$, và $\mathbb{E} \lvert X_t \rvert^3 \ge (\mathbb{E}[X_t^2])^{3/2} = 1$ vì $\lVert X_t \rVert_2 \le \lVert X_t \rVert_3$ (@prop:lsp-inclusions). Vậy $\mathbb{E} \lvert X_t \rvert^3 + \mathbb{E} \lvert Y_t \rvert^3 \le (1 + 2 \sqrt{2/\pi}) \, \mathbb{E} \lvert X_t \rvert^3$. Lấy tổng theo $t$ và dùng bất đẳng thức tam giác.

Phần 2. Đặt $q(v) = 1 - 10 v^3 + 15 v^4 - 6 v^5$ với $0 \le v \le 1$, $q = 1$ trên $(-\infty, 0)$ và $q = 0$ trên $(1, \infty)$. Khi đó $q'(v) = -30 v^2 (1 - v)^2$ và $q''(v) = -60 v (1 - v)(1 - 2v)$ trên $[0, 1]$. Cả hai đều bằng không tại $0$ và $1$, nên $q$ có đạo hàm cấp hai liên tục. Trên $[0, 1]$, hàm $q'''(v) = -60 (1 - 6v + 6v^2)$ có giá trị tuyệt đối lớn nhất bằng $60$, đạt tại hai đầu mút. Vậy $q''$ Lipschitz với hằng số $60$. Cho $\eta > 0$ và $\psi(s) = q((s - u)/\eta)$. Khi đó $\psi''$ Lipschitz với hằng số $60/\eta^3$, và $\mathbf{1}\{s \le u\} \le \psi(s) \le \mathbf{1}\{s \le u + \eta\}$. @fig:gsip-step cho thấy hàm bậc thang trơn này. Theo phần 1 và $\Phi' \le 1/\sqrt{2 \pi}$,
$$ \Pr[S \le u] \le \mathbb{E}[\psi(S)] \le \mathbb{E}[\psi(Z)] + \frac{60 K \beta}{\eta^3} \le \Phi(u) + \frac{\eta}{\sqrt{2 \pi}} + \frac{60 K \beta}{\eta^3} . $$
Hàm bậc thang trơn $q((s - u + \eta)/\eta)$ nằm giữa $\mathbf{1}\{s \le u - \eta\}$ và $\mathbf{1}\{s \le u\}$, và nó cho cùng cận đó với $\Phi(u) - \Pr[S \le u]$. Với $a, b > 0$, giá trị nhỏ nhất của $a \eta + b \eta^{-3}$ trên $\eta > 0$ là $\frac{4}{3} a^{3/4} (3b)^{1/4}$, đạt tại $\eta = (3b/a)^{1/4}$. Với $a = 1/\sqrt{2 \pi}$ và $b = 60 K \beta$, giá trị này là $\frac{4}{3} (2 \pi)^{-3/8} (180 K)^{1/4} \beta^{1/4} = 1.9882 \, \beta^{1/4}$.
:::

::: figure fig:gsip-replace {fig=d9-gsip-replace width=0.6}
Các hàng từ $Z^{(0)} = X$ đến $Z^{(5)} = Y$ với $n = 5$. Hàng $t$ lấy $t$ biến đầu tiên từ $Y$ và các biến còn lại từ $X$. Khung đậm đánh dấu vị trí duy nhất mà ở đó hàng $t$ khác hàng $t - 1$.
:::

::: figure fig:gsip-step {fig=d9-gsip-step width=0.75}
Hàm chỉ thị của $(-\infty, u]$, hàm chỉ thị của $(-\infty, u + \eta]$ (nét đứt), và hai hàm bậc thang trơn nằm giữa chúng: hàm $q$, có đạo hàm cấp hai liên tục, và hàm $r$ của @sec:gsip-tests, có đạo hàm cấp ba liên tục.
:::

Việc dùng hàm bậc thang trơn phải trả giá đắt. Với $n$ dấu có phân phối đều và các hệ số bằng nhau $a_i = 1/\sqrt{n}$, ta có $\beta = n^{-1/2}$, và phần 2 cho $1.99 \, n^{-1/8}$, bằng $0.354$ khi $n = 10^6$. Cỡ thật sự là $1/\sqrt{n}$. Định lý Berry-Esseen (@thm:lind-berry-esseen), được chứng minh trong P3 cho các số hạng có cùng phân phối, ở đây cho $3/\sqrt{n} = 0.003$. Với $n$ chẵn, tổng có một nguyên tử tại $0$ với khối lượng khoảng $0.798/\sqrt{n}$, nên không thể có cận nào nhỏ hơn khoảng $0.399/\sqrt{n}$.

Với các số hạng có các phân phối khác nhau, ta phát biểu định lý theo dạng của [@odonnell2014, Section 5.2], và ta không chứng minh nó. Cho $X_1, \dots, X_n$ độc lập với $\mathbb{E}[X_i] = 0$ và $\sum_i \operatorname{Var}(X_i) = 1$, và đặt $S = \sum_i X_i$. Khi đó $\lvert \Pr[S \le u] - \Phi(u) \rvert \le c \sum_i \mathbb{E} \lvert X_i \rvert^3$ với mọi $u$, trong đó $c$ là một hằng số tuyệt đối, và có thể lấy $c = 0.56$. Các ghi chú của cuốn sách đó ghi công định lý này cho Berry [@berry1941] và Esseen [@esseen1942], hai người làm việc một cách độc lập. Với $X_i = a_i x_i$, vế phải là $c \beta$. Ta giữ phần 2 vì chứng minh của nó chuyển được sang các đa thức, nơi các hàm đặc trưng không giúp được gì.

::: check chk:gsip-sums

1. Tính $\beta$ với $a = (\frac{3}{5}, \frac{4}{5})$ và các dấu có phân phối đều. Phần 2 của @prop:gsip-sums có ích ở đây không?
2. Vì sao trong chứng minh của phần 1, $X_t$ và $Y_t$ phải có cùng trung bình và cùng phương sai?
3. Khi $\beta = 10^{-4}$, cận trong chứng minh của phần 2 nhỏ nhất với $\eta$ nào?
:::
