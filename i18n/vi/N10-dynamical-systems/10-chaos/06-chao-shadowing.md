---
title: Tính bám đuổi
source: content/N10-dynamical-systems/10-chaos/06-chao-shadowing.md
source_hash: "deaf522d"
translator: agent
reviewed_by: ""
---

Một máy tính phạm một sai số cỡ $10^{-16}$ ở mỗi bước, và theo @fig:chao-sensitive, sau khoảng $53$ bước quỹ đạo tính được của $L$ không còn liên quan gì tới quỹ đạo thật của điểm đầu của nó. Các hình như @fig:chao-henon-zoom đến từ hàng triệu bước. Tại sao chúng lại cho thấy điều gì đúng? Câu trả lời là quỹ đạo tính được ở gần một quỹ đạo thật nào đó, xuất phát từ một điểm đầu khác.

::: definition def:chao-pseudo-orbit (Giả quỹ đạo và tính bám đuổi)
Cho $f$ là một ánh xạ của một không gian mêtric và $\delta > 0$. Một dãy hữu hạn hoặc vô hạn $(y_k)$ là một $\delta$-**giả quỹ đạo** nếu $d(f(y_k), y_{k+1}) \le \delta$ với mọi $k$. Một điểm $x$ $\varepsilon$-bám đuổi dãy đó nếu $d(f^k(x), y_k) \le \varepsilon$ với mọi $k$. Ánh xạ $f$ có **tính bám đuổi** nếu với mọi $\varepsilon > 0$ có một $\delta > 0$ sao cho mọi $\delta$-giả quỹ đạo đều được $\varepsilon$-bám đuổi bởi một điểm nào đó.
:::

Với ánh xạ con mèo, có thể viết ra quỹ đạo bám đuổi. Đặt $\lambda = \frac{3 + \sqrt5}{2}$, và cho $e_u$ và $e_s$ là các vectơ riêng đơn vị của ma trận đối xứng $A$ của @eq:sst-cat-matrix ứng với $\lambda$ và $\lambda^{-1}$. Chúng trực giao với nhau.

::: theorem thm:chao-shadowing (Tính bám đuổi của ánh xạ con mèo)
Cho $f_A$ là ánh xạ con mèo trên $T^2$ với khoảng cách của @prop:sst-expansive, và cho $\delta > 0$. Mọi $\delta$-giả quỹ đạo $(y_k)_{0 \le k \le N}$ đều được $\sqrt3\,\delta$-bám đuổi bởi một điểm nào đó. Điều tương tự đúng với các giả quỹ đạo đánh chỉ số theo mọi $k \in \mathbb{Z}$, và khi đó nếu $\sqrt3\,\delta \le \frac18$ thì điểm bám đuổi là duy nhất.
:::

::: proof
Chọn một phép nâng $\tilde y_0 \in \mathbb{R}^2$ của $y_0$, rồi lần lượt chọn các phép nâng $\tilde y_{k+1}$ với $\tilde y_{k+1} = A \tilde y_k + e_k$, trong đó $|e_k| = d(f_A(y_k), y_{k+1}) \le \delta$. Với một giả quỹ đạo đánh chỉ số theo $\mathbb{Z}$, chọn các phép nâng ngược về trước từ $\tilde y_0$ theo cùng cách đó. Với một giả quỹ đạo hữu hạn, đặt $e_k = 0$ với $k < 0$ và $k \ge N$ và mở rộng dãy bằng $\tilde y_{k+1} = A \tilde y_k$. Ta tìm một quỹ đạo thật $\tilde x_k = \tilde y_k + u_k$ với $\tilde x_{k+1} = A \tilde x_k$, tức là
$$ u_{k+1} = A u_k - e_k . $$ {#eq:chao-shadow-u}
Viết $u_k = u_k^u e_u + u_k^s e_s$, và tương tự với $e_k$. Khi đó @eq:chao-shadow-u tách thành $u^u_{k+1} = \lambda u^u_k - e^u_k$ và $u^s_{k+1} = \lambda^{-1} u^s_k - e^s_k$. Phần không ổn định được giải ngược thời gian, từ các sai số về sau, và phần ổn định được giải xuôi thời gian, từ các sai số trước đó:
$$ u^u_k = \sum_{j \ge 0} \lambda^{-(j+1)} e^u_{k+j} , \qquad u^s_k = -\sum_{j \ge 1} \lambda^{-(j-1)} e^s_{k-j} . $$ {#eq:chao-shadow-series}
Cả hai chuỗi đều hội tụ, và thay chúng vào ta kiểm tra được @eq:chao-shadow-u. Vì $|e^u_k|, |e^s_k| \le \delta$,
$$ |u^u_k| \le \frac{\delta}{\lambda - 1} , \qquad |u^s_k| \le \frac{\lambda \delta}{\lambda - 1} , \qquad |u_k| \le \frac{\sqrt{1 + \lambda^2}}{\lambda - 1} \, \delta = \sqrt3 \, \delta , $$
vì $\lambda - 1 = \frac{1 + \sqrt5}{2}$ và $1 + \lambda^2 = 3\lambda = 3 (\lambda - 1)^2$. Điểm $x = \tilde x_0 + \mathbb{Z}^2$ có $f_A^k(x) = \tilde x_k + \mathbb{Z}^2$, nên $d(f_A^k(x), y_k) \le |u_k| \le \sqrt3\,\delta$.

Nếu $x$ và $x'$ cùng bám đuổi một giả quỹ đạo đánh chỉ số theo $\mathbb{Z}$, thì $d(f_A^k(x), f_A^k(x')) \le 2\sqrt3\,\delta \le \frac14$ với mọi $k \in \mathbb{Z}$. Vậy $x = x'$ theo @prop:sst-expansive.
:::

Các chuỗi @eq:chao-shadow-series cho nghiệm bị chặn duy nhất của @eq:chao-shadow-u. Trong trường hợp tổng quát, ta tìm nghiệm đó như điểm bất động của một ánh xạ co trên không gian các dãy bị chặn, và đó là cách chứng minh mở rộng sang các ánh xạ khác. @fig:chao-shadowing chỉ ra một giả quỹ đạo có sai số lớn và quỹ đạo bám đuổi nó.

::: figure fig:chao-shadowing {fig=n10-chao-shadowing panels=2 width=1.0}
(a) Một $0.03$-giả quỹ đạo $y_0, \ldots, y_8$ của ánh xạ con mèo từ $(0.12, 0.31)$, với các sai số ngẫu nhiên (rỗng), và quỹ đạo thật $x_k$ của @eq:chao-shadow-series bám đuổi nó (màu nhấn), mỗi cặp được nối với nhau. (b) Các khoảng cách $|x_k - y_k|$, dưới cận $\sqrt3\,\delta$ của @thm:chao-shadowing (nét đứt) và $\delta$ (nét chấm).
:::

Do đó một quỹ đạo tính được của ánh xạ con mèo với sai số làm tròn $\delta = 10^{-16}$ nằm trong khoảng $2 \cdot 10^{-16}$ quanh một quỹ đạo thật với mọi số bước. Bowen đã chứng minh bổ đề bám đuổi cho mọi tập hyperbolic, các tập của Chương 9 trên đó một ánh xạ giãn và co đều theo hai hướng bù nhau [@bowen1975]. Hằng số $\sqrt3$ trở thành một hằng số phụ thuộc vào các tốc độ.

::: pitfall pit:chao-shadow-typical
Tính bám đuổi nói rằng một quỹ đạo tính được ở gần một quỹ đạo thật. Nó không nói rằng quỹ đạo thật đó là điển hình. Một máy tính chỉ có hữu hạn số, nên mọi quỹ đạo tính được cuối cùng đều tuần hoàn, và trên một lưới bước $2^{-k}$ ánh xạ con mèo hoán vị các điểm. Các tập hút Lorenz và Hénon không phải là các tập hyperbolic, và với chúng tính bám đuổi chỉ được chứng minh, nếu có, cho các đoạn quỹ đạo hữu hạn và với sự trợ giúp của máy tính.
:::

::: check chk:chao-shadowing
1. Kiểm tra rằng các chuỗi @eq:chao-shadow-series thỏa mãn $u^u_{k+1} = \lambda u^u_k - e^u_k$ và $u^s_{k+1} = \lambda^{-1} u^s_k - e^s_k$.
2. Một $\delta$-giả quỹ đạo của ánh xạ con mèo có $e_k = \delta e_u$ với mọi $k$. Tìm quỹ đạo bám đuổi và $|u_k|$.
3. Tại sao chứng minh giải phần không ổn định ngược thời gian chứ không xuôi thời gian?
:::
