---
title: "Tóm tắt"
source: content/N24-integral-equations/09-wiener-hopf/summary.md
source_hash: "86ee563b"
translator: agent
reviewed_by: ""
---

- Một phương trình Wiener-Hopf là $u(x) - \int_0^\infty k(x - y) \, u(y) \, dy = g(x)$ với $x > 0$, trong đó $k \in L^1(\mathbb{R})$. Ký hiệu của nó là $\sigma(\omega) = 1 - \int k(x) \, e^{i\omega x} \, dx$, một hàm liên tục trên đường thẳng, có giới hạn 1 ở cả hai đầu (@def:whop-operator).
- Nếu $\sigma$ không có không điểm, thì $\frac1\sigma - 1$ lại là biến đổi của một hàm khả tích (@thm:whop-wiener). Vậy phương trình trên cả đường thẳng giải được với mỗi $g$ trong $L^p(\mathbb{R})$ khi và chỉ khi $\sigma$ không có không điểm (@prop:whop-line).
- Một phân tích Wiener-Hopf là $\sigma = \sigma_- \sigma_+$. Nhân tử $\sigma_+$ và nghịch đảo của nó chỉnh hình trong nửa mặt phẳng trên và ứng với các hàm trên $(0, \infty)$, còn $\sigma_-$ có cùng các tính chất đó ở phía dưới. Các nhân tử là duy nhất (@prop:whop-unique-factors). Với một nhân chẵn, $\sigma_-(\omega) = \sigma_+(-\omega)$ (@cor:whop-even).
- Số vòng quấn $\kappa$ của $\sigma$ đếm số vòng mà $\sigma(\omega)$ quay quanh 0 khi $\omega$ đi từ $-\infty$ đến $\infty$. Một ký hiệu không có không điểm có phân tích Wiener-Hopf khi và chỉ khi $\kappa = 0$. Trong trường hợp tổng quát, có thêm nhân tử thứ ba $\big( \frac{\omega - i}{\omega + i} \big)^\kappa$ (@thm:whop-factorization). Ta tìm các nhân tử từ các không điểm và cực điểm, hoặc từ hai nửa của hàm có biến đổi $\log \sigma$.
- Định lý Krein: với $\kappa = 0$, toán tử $W_\sigma$ là song ánh trên mỗi $L^p(0, \infty)$, $1 \le p \le \infty$, với nghịch đảo $W_{1/\sigma_+} W_{1/\sigma_-}$. Với $\kappa < 0$, nó là toàn ánh và có hạt nhân với số chiều $|\kappa|$. Với $\kappa > 0$, nó là đơn ánh, và $g$ phải thỏa mãn $\kappa$ điều kiện. Chỉ số là $-\kappa$ (@thm:whop-krein).
- Thứ tự của các nhân tử là quan trọng: đẳng thức $W_\sigma W_\tau = W_{\sigma\tau}$ đúng nếu $\sigma$ ứng với một nhân trên $(-\infty, 0)$ hoặc $\tau$ ứng với một nhân trên $(0, \infty)$ (@lem:whop-product).
- Với $\kappa = 0$, nhân giải có công thức tường minh (@cor:whop-resolvent). Khi $g = 1$, nghiệm đi từ $\frac{1}{\sigma_-(0)}$ tại mép đến $\frac{1}{\sigma(0)}$ tại $\infty$. Với một nhân thực và chẵn, giá trị tại mép là căn bậc hai của giới hạn (@prop:whop-constant).
- Với $k(x) = \lambda e^{-|x|}$ và $\lambda < \frac12$, mọi công thức đều ngắn (@prop:whop-exponential). Với $\lambda \ge \frac12$, ký hiệu có một không điểm thực, và $W_\sigma$ không phải là toán tử Fredholm (@prop:whop-critical). Một phương trình có ký hiệu hữu tỉ là một bài toán biên cho một phương trình vi phân.
- Kỹ thuật Wiener-Hopf: hai hàm chưa biết trên hai nửa của một đường thẳng, một phương trình giữa các biến đổi của chúng, một phép phân tích thành nhân tử, và định lý Liouville. Đối với bài toán hỗn hợp trong nửa mặt phẳng, kỹ thuật này cho thông lượng $\sqrt{\frac{2}{\pi x}} \, e^{-x}$ (@thm:whop-mixed-problem). Nếu không chọn một lớp nghiệm, câu trả lời không duy nhất (@pit:whop-energy).
- Phương trình Milne có một ký hiệu với một không điểm kép tại 0. Ta chia bỏ không điểm này. Trong lớp $|J| \le c(1 + x)$, có một nghiệm duy nhất sai khác một thừa số hằng, với $J(0) = \frac{1}{\sqrt3}$ và $J(x) = x + q + o(1)$, trong đó $q = 0.7104\ldots$ là hằng số Hopf (@thm:whop-milne).
- Với $\kappa = 0$, các phương trình trên $(0, T)$ có nghiệm duy nhất với mọi $T$ đủ lớn, và các nghiệm này tiến tới nghiệm trên nửa đường thẳng (@thm:whop-finite-section). Với $\kappa \ne 0$, điều này sai (@prop:whop-cut-converse).
- Đối với một bước đi ngẫu nhiên, ta biết các nhân tử của $1 - \zeta\varphi$: nhân tử $\sigma_+$ ứng với điểm đầu tiên ở phía trên điểm xuất phát (@prop:whop-walk).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat f(\omega)$ | biến đổi $\int f(x) \, e^{i\omega x} \, dx$ của chương này | @sec:whop-symbol |
| $W_\sigma$ | toán tử Wiener-Hopf có ký hiệu $\sigma$, trên $L^p(0, \infty)$ | @sec:whop-symbol |
| $\sigma(\omega)$ | ký hiệu $1 - \hat k(\omega)$ | @sec:whop-symbol |
| $C_\sigma$ | toán tử tích chập $u - k * u$ trên cả đường thẳng | @sec:whop-symbol |
| $\mathcal{W}$ | đại số của mọi hàm $\alpha + \hat f$ với $f \in L^1(\mathbb{R})$ | @sec:whop-symbol |
| $\mathcal{W}_+$, $\mathcal{W}_-$ | các hàm thuộc $\mathcal{W}$ có $f = 0$ trên $(-\infty, 0)$, và có $f = 0$ trên $(0, \infty)$ | @sec:whop-factorization |
| $\sigma_+$, $\sigma_-$ | các nhân tử của ký hiệu | @sec:whop-factorization |
| $t(\omega)$ | hàm $\frac{\omega - i}{\omega + i}$, ánh xạ đường thẳng thực vào đường tròn đơn vị | @sec:whop-factorization |
| $\kappa$ | số vòng quấn của ký hiệu | @sec:whop-factorization |
| $S$, $S'$ | các toán tử $W_t$ và $W_{1/t}$, với $S'S = I$ | @sec:whop-krein |
| $N_n$ | không gian các hàm $P(x)e^{-x}$ với các đa thức $P$ có bậc nhỏ hơn $n$ | @sec:whop-krein |
| $\gamma_+$, $\gamma_-$ | các hàm trên $(0, \infty)$ ứng với $\frac{1}{\sigma_+}$ và $\frac{1}{\sigma_-}$ | @sec:whop-krein |
| $r(x, y)$ | nhân giải | @sec:whop-krein |
| $m(\omega)$ | căn bậc hai $\sqrt{\omega^2 + 1}$ | @sec:whop-technique |
| $E_n(x)$ | tích phân mũ $\int_1^\infty e^{-xs} s^{-n} \, ds$ | @sec:whop-milne |
| $J(x)$ | nghiệm của phương trình Milne có $J(x) - x \to q$ | @sec:whop-milne |
| $q$ | hằng số Hopf $0.7104\ldots$ | @sec:whop-milne |
| $\sigma_1$, $\tau_+$, $\tau_-$ | ký hiệu của phương trình Milne sau khi chia bỏ không điểm, và các nhân tử của nó | @sec:whop-milne |
| $P_T$ | phép cắt tại $T$: $P_T u = u$ trên $(0, T)$ và bằng 0 trên $(T, \infty)$ | @sec:whop-finite-section |
| $u_T$ | nghiệm của phương trình trên $(0, T)$ | @sec:whop-finite-section |
