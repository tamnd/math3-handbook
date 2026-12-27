---
title: "Liên kết: các tích phân kỳ dị"
source: content/N24-integral-equations/06-cauchy-plemelj/09-plem-link-n13.md
source_hash: "4a054098"
translator: agent
reviewed_by: ""
---

Mục này nối chương này với giải tích điều hòa của N13. Các phần sau không dựa vào mục này.

## Các mật độ trong $L^p$ {#sec:plem-link-lp link=N13}

Theo @prop:plem-line, toán tử $S$ trên đường thẳng là $i$ nhân với biến đổi Hilbert. Vậy @thm:hht-riesz, một kết quả của M. Riesz, là một khẳng định về $S$: với $1 < p < \infty$, toán tử $S$ có một mở rộng bị chặn lên $L^p(\mathbb{R})$, và ở đó $S^2 = i^2 H^2 = I$.

Trên đường tròn, N13 có [[periodic-conjugate-function|hàm liên hợp tuần hoàn]] $\tilde f$ với các thừa số $-i \operatorname{sgn} k$ (@def:hht-conjugate). Theo @eq:plem-circle,
$$ S\varphi = i \tilde \varphi + \hat \varphi(0) . $$ {#eq:plem-conjugate}
Do đó @prop:hht-conjugate cho một mở rộng bị chặn của $S$ lên $L^p(\mathbb{T})$ với $1 < p < \infty$.

Với một đường cong kín thuộc lớp $C^2$, ta dùng @eq:plem-compare. Toán tử tích phân còn lại có nhân liên tục trên một tập bị chặn, nên biến $L^1$ vào các hàm liên tục. Vì vậy $S$ có một mở rộng bị chặn lên $L^p(\Gamma)$ với $1 < p < \infty$. Do tính trù mật, ta lại có $S^2 = I$, nên $P_+$ và $P_-$ là các phép chiếu bị chặn trên $L^p(\Gamma)$, và $\varphi = P_+ \varphi + P_- \varphi$. Đây là khẳng định thứ nhất trong phần cuối của @sec:plem-circle, bây giờ có chứng minh.

## Các đường cong có điểm gãy {#sec:plem-link-lipschitz link=N13}

Cho $g \colon \mathbb{R} \to \mathbb{R}$ thỏa mãn $|g(x) - g(y)| \le N |x - y|$, và cho $\Gamma$ là đồ thị của $g$. Theo tham số $x$, nhân của $S$ là $\frac{1}{\pi i}(1 + i g'(y)) \, K(x, y)$ với
$$ K(x, y) = \frac{1}{y - x + i (g(y) - g(x))} . $$ {#eq:plem-graph-kernel}
Thừa số $1 + i g'(y)$ là một hàm bị chặn của $y$, tồn tại hầu khắp nơi. Vậy câu hỏi là toán tử có nhân $K$ có bị chặn hay không.

Nhân $K$ là một [[calderon-zygmund-kernel|nhân Calderón-Zygmund]] với $\delta = 1$ (@def:hcz-kernel). Thứ nhất, $|K(x, y)| \le \frac{1}{|x - y|}$, vì phần thực của mẫu số là $y - x$. Thứ hai, cho $|x - z| > 2|y - z|$. Khi đó $|x - y| \ge \frac12 |x - z|$, và
$$ |K(x, y) - K(x, z)| = \frac{|z - y + i(g(z) - g(y))|}{|x - y + i(g(x) - g(y))| \, |x - z + i(g(x) - g(z))|} \le \frac{2 (1 + N) |y - z|}{|x - z|^2} . $$
Vì $K(y, x) = -K(x, y)$, điều kiện thứ ba suy ra từ điều kiện thứ hai.

Vậy các phương pháp của N13 áp dụng được. Nếu toán tử bị chặn trên $L^2(\mathbb{R})$, thì @thm:hcz-weak cho tính bị chặn trên $L^p$ với $1 < p < \infty$ và cận yếu với $p = 1$. Nhưng ở đây, tính bị chặn trên $L^2$ là phần khó. Nhân $K$ không phải là hàm của $x - y$, nên không có nhân tử nào, và @thm:hcz-main không giúp được. Tính bị chặn này là định lý của Coifman, McIntosh và Meyer.

## Các giới hạn tại hầu khắp mọi điểm {#sec:plem-link-pointwise link=N13}

Với $\varphi \in L^p(\Gamma)$, toán tử $S$ đã được định nghĩa bằng một mở rộng. Giá trị chính có tồn tại không? Trên đường thẳng, N13 trả lời câu hỏi này bằng biến đổi Hilbert cực đại: với $f \in L^p(\mathbb{R})$ và $1 \le p < \infty$, các tích phân có phần bỏ ra $|x - y| \le \varepsilon$ hội tụ với hầu khắp $x$ (@cor:hht-pointwise).

Từ đó ta được điều tương tự trên một đường cong kín $\Gamma$ thuộc lớp $C^2$. Theo @lem:plem-comparison, nhân $\frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)}$ khác $\frac{1}{\sigma - s}$ một hàm bị chặn khi $|\sigma - s| \le \pi$. Vậy giá trị chính với phần bỏ ra theo tham số tồn tại với hầu khắp $s$. Phần bỏ ra $|\tau - t| \le \varepsilon$ là một khoảng của $\sigma$ có hai đầu mút khác $s \pm \frac{\varepsilon}{|\gamma'(s)|}$ không quá $B \varepsilon^2$. Trên hai đoạn ngắn này, nhân có môđun không vượt quá $\frac{B}{\varepsilon}$. Đặt $f(\sigma) = \varphi(\gamma(\sigma))$. Nếu $s$ là một điểm Lebesgue của $f$, thì tích phân của $|f(\sigma) - f(s)|$ trên cả hai đoạn là $o(\varepsilon)$, và tích phân của $|f(s)|$ là $O(\varepsilon^2)$. Vậy việc thay đổi phần bỏ ra gây một sai số tiến tới 0.

Với $p > 1$, giá trị chính này, chia cho $\pi i$, bằng $S\varphi$ tại hầu khắp mọi điểm. Thật vậy, cận của hàm cực đại trong @cor:hht-pointwise và hiệu bị chặn của hai nhân cho thấy rằng giá trị chính này xác định một toán tử bị chặn trên $L^p(\Gamma)$. Toán tử này trùng với $S$ trên các hàm Hölder, và các hàm đó trù mật trong $L^p(\Gamma)$.
