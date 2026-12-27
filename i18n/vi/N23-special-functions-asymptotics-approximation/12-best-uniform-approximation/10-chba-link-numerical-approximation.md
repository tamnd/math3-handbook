---
title: "Liên kết: xấp xỉ trong tính toán số"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/10-chba-link-numerical-approximation.md
source_hash: "e8c2f7e2"
translator: agent
reviewed_by: ""
---

Giải tích số ít khi cần đa thức tốt nhất. Ngành này cần một đa thức tốt và một ước lượng đáng tin cậy cho sai số. Các cận dưới của chương này cho thấy khi nào một ước lượng rẻ gần với giá trị thật.

## Các hệ số và sai số tốt nhất {#sec:chba-link-coefficients link=C1}

C1 tính toán với [[chebyshev-series|chuỗi Chebyshev]] $f = \sum_{k \ge 0} a_k T_k$ (@def:bap-chebyshev-series) và với phép nội suy tại [[chebyshev-points|các điểm Chebyshev]]. Đa thức nội suy bậc $N$ tại các điểm $\eta_j = \cos \frac{j\pi}{N}$ là $\sum_{k=0}^N c_k T_k$, và @eq:bap-coeff-sum cho hệ số cuối cùng của đa thức này:
$$ c_N = \frac1N \Big( \tfrac12 f(\eta_0) - f(\eta_1) + f(\eta_2) - \dots + \tfrac12 (-1)^N f(\eta_N) \Big) . $$
Với $N = n + 1$, đây là tổng trong @eq:chba-chebyshev-bound. Vậy hệ số cuối cùng của đa thức nội suy bậc $n + 1$ là một cận dưới của sai số tốt nhất đối với bậc $n$:
$$ |c_{n+1}| \le E_n(f) . $$ {#eq:chba-link-last}

Các hệ số $a_k$ của chuỗi cho cận từ cả hai phía. Gọi $p$ là đa thức tốt nhất bậc $n$. Hệ số của $T_{n+1}$ trong $p$ bằng 0, nên
$$ |a_{n+1}| = \frac2\pi \Big| \int_0^\pi (f - p)(\cos \theta) \cos (n+1) \theta \, d\theta \Big| \le \frac2\pi \, E_n(f) \int_0^\pi |\cos (n+1) \theta| \, d\theta = \frac4\pi \, E_n(f) . $$
Về cận phía kia, $n + 1$ số hạng đầu của chuỗi lập thành một đa thức bậc nhiều nhất là $n$, và $|T_k| \le 1$. Nếu $\sum |a_k|$ hội tụ, thì
$$ \frac\pi4 \, |a_{n+1}| \le E_n(f) \le \sum_{k > n} |a_k| . $$ {#eq:chba-link-coefficients}
Đối với $f = e^x$, các số như sau.

| $n$ | $\frac\pi4 \lvert a_{n+1} \rvert$ | $\lvert c_{n+1} \rvert$ | $E_n(e^x)$ | $\sum_{k > n} \lvert a_k \rvert$ |
| --- | --- | --- | --- | --- |
| 2 | $0.0348221$ | $0.0443369$ | $0.0450174$ | $0.0504024$ |
| 4 | $4.26413 \cdot 10^{-4}$ | $5.42926 \cdot 10^{-4}$ | $5.46668 \cdot 10^{-4}$ | $5.91313 \cdot 10^{-4}$ |
| 6 | $2.51205 \cdot 10^{-6}$ | $3.19844 \cdot 10^{-6}$ | $3.21088 \cdot 10^{-6}$ | $3.40926 \cdot 10^{-6}$ |
| 8 | $8.66826 \cdot 10^{-9}$ | $1.10368 \cdot 10^{-8}$ | $1.10643 \cdot 10^{-8}$ | $1.16134 \cdot 10^{-8}$ |

Nếu các hệ số giảm nhanh, thì hệ số đầu tiên bị bỏ đi gần bằng sai số tốt nhất. Đây là quy tắc thường dùng để chọn bậc: tính các hệ số với một $N$ nào đó, xem chúng xuống dưới dung sai từ chỗ nào, và ngắt tổng ở đó. Theo @eq:chba-link-coefficients, không có đa thức nào khác cùng bậc tốt hơn nhiều.

*Những hạn chế của quy tắc.* Cận @eq:chba-link-last có thể vô dụng. Đối với một hàm chẵn và $n$ chẵn, số $c_{n+1}$ bằng 0. Đối với $\frac{1}{1 + 25x^2}$ và $n = 10$, phải dùng $E_{10} = E_{11}$ và $|c_{12}| = 0.0364558$, còn giá trị thật là $0.0659229$ (@ex:chba-pole). Nếu các hệ số giảm chậm, thì hai vế của @eq:chba-link-coefficients cách xa nhau. Đối với $|x|$ và $n$ lẻ, vế trái có cỡ $n^{-2}$ và vế phải có cỡ $n^{-1}$.

[[remez-algorithm|Thuật toán Remez]] của C1 là dạng của @alg:chba-exchange thay tất cả các điểm cùng một lúc. Số $\Lambda$ của @eq:chba-near-best là [[lebesgue-constant|hằng số Lebesgue]] của các điểm, và @prop:bap-near-best có một cận của số này tăng như $\ln n$. [[minimax-approximation|Xấp xỉ minimax]] của C1 là đa thức tốt nhất của ta.

Không có gì ở phần sau phụ thuộc vào mục này.

::: check chk:chba-link-numerical-approximation
1. Cho $f = T_{n+1}$. Bốn số trong @eq:chba-link-last và @eq:chba-link-coefficients là gì? Ở đây có cần thừa số $\frac\pi4$ không?
2. Mọi hệ số của $f$ thỏa mãn $|a_k| \le 2 \rho^{-k}$ với $\rho = 1.5$. Bậc nào đủ để có sai số $10^{-6}$?
:::
