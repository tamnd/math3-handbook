---
title: "Các dấu ngẫu nhiên"
source: content/N13-harmonic-analysis/05-littlewood-paley/02-hlp-khinchin.md
source_hash: "d6809e74"
translator: agent
reviewed_by: ""
---

Ta cần một dãy các dấu độc lập trên một không gian độ đo cụ thể. Gọi $d_j(t) \in \{0, 1\}$ là các chữ số nhị phân của $t \in [0, 1)$, nên $t = \sum_{j \ge 1} d_j(t) 2^{-j}$ với vô hạn chữ số $0$.

::: definition def:hlp-rademacher (Các hàm Rademacher) {lean="none: Mathlib has independent signs in probability but not these functions"}
Các **hàm Rademacher** là $r_j(t) = (-1)^{d_j(t)}$ với $0 \le t < 1$ và $j \ge 1$.
:::

Vậy $r_j$ bằng $1$ trên nửa đầu của mỗi khoảng nhị phân có độ dài $2^{1-j}$ và bằng $-1$ trên nửa sau. @fig:hlp-rademacher cho thấy bốn hàm đầu tiên. Theo @thm:fub-binary-digits chúng độc lập, và mỗi hàm nhận các giá trị $1$ và $-1$ với độ đo $\frac12$. Do đó với $j_1 < \dots < j_m$, $m \ge 1$, tích phân của $r_{j_1} \cdots r_{j_m}$ là tích của các tích phân, và tích này bằng $0$. Nói riêng các $r_j$ là trực chuẩn trong $L^2(0, 1)$.

::: figure fig:hlp-rademacher {fig=n13-hlp-rademacher width=0.95}
Các hàm Rademacher $r_1, r_2, r_3, r_4$ trên $[0, 1)$. Hàm $r_{j+1}$ đổi dấu ở giữa mỗi khoảng mà trên đó $r_j$ là hằng.
:::

::: example ex:hlp-fourth-moment (Mômen bậc bốn)
Với các số thực $a_1, \dots, a_N$ đặt $F = \sum_j a_j r_j$ và $\sigma^2 = \sum_j a_j^2$. Theo @exr:hlp-fourth-moment
$$ \int_0^1 F^4 \, dt = 3 \sigma^4 - 2 \sum_{j=1}^N a_j^4 . $$ {#eq:hlp-fourth-moment}
Khi chỉ có một số hạng, giá trị này là $a_1^4$. Với $N$ số hạng bằng nhau và $\sigma = 1$, nó là $3 - \frac2N$ và tiến tới mômen bậc bốn $3$ của phân phối chuẩn.
:::

Theo @eq:hlp-fourth-moment, $\sigma \le \lVert F \rVert_4 \le 3^{1/4} \sigma$, dù $N$ là số nào.

::: theorem thm:hlp-khinchin (Bất đẳng thức Khinchin) {lean="none: new; Mathlib has sub-Gaussian variables but not this inequality"}
Cho $0 < p < \infty$. Có các hằng số $A_p, B_p > 0$ sao cho với mọi $N$ và mọi số phức $a_1, \dots, a_N$
$$ A_p \Big( \sum_{j=1}^N |a_j|^2 \Big)^{1/2} \le \Big( \int_0^1 \Big| \sum_{j=1}^N a_j r_j(t) \Big|^p dt \Big)^{1/p} \le B_p \Big( \sum_{j=1}^N |a_j|^2 \Big)^{1/2} . $$ {#eq:hlp-khinchin}
Ta có thể lấy $B_p = 1$ với $p \le 2$ và $B_p = \big( p \, 2^{p/2} \, \Gamma(\tfrac p2) \big)^{1/p}$ với $p > 2$, cùng với $A_p = 1$ với $p \ge 2$ và $A_p = B_{4-p}^{-(4-p)/p}$ với $p < 2$.
:::

Đây là **bất đẳng thức Khinchin**. Tính độc lập biến tích phân của $e^{\lambda F}$ thành một tích, nên $|F|$ chỉ lớn trên một tập nhỏ. Cận dưới suy ra từ cận trên vì ta đã biết $\lVert F \rVert_2$.

::: proof
Ta có thể giả sử $\sigma^2 = \sum |a_j|^2 = 1$. Đặt $F = \sum a_j r_j$. Với $p = 2$ tính trực chuẩn cho $\lVert F \rVert_2 = 1$. Vì $\lVert F \rVert_p$ tăng theo $p$ trên một không gian có độ đo $1$, ta được $\lVert F \rVert_p \le 1$ với $p \le 2$ và $\lVert F \rVert_p \ge 1$ với $p \ge 2$.

*Cận trên với $a_j$ thực và $p > 2$.* Cho $\lambda > 0$. Các hàm $e^{\lambda a_j r_j}$ độc lập, và $\cosh s \le e^{s^2/2}$, như ta thấy khi so sánh các chuỗi lũy thừa. Vậy
$$ \int_0^1 e^{\lambda F} \, dt = \prod_{j=1}^N \cosh(\lambda a_j) \le e^{\lambda^2 / 2} . $$
Theo bất đẳng thức Markov $|\{F > \alpha\}| \le e^{-\lambda \alpha + \lambda^2/2}$, và với $\lambda = \alpha$ vế phải là $e^{-\alpha^2/2}$. Điều tương tự đúng cho $-F$. Do đó
$$ |\{t : |F(t)| > \alpha\}| \le 2 e^{-\alpha^2/2} \qquad (\alpha > 0) . $$ {#eq:hlp-gauss-tail}
Theo @eq:hmx-power, với phép thế $u = \frac{\alpha^2}{2}$,
$$ \int_0^1 |F|^p \, dt \le 2p \int_0^\infty \alpha^{p-1} e^{-\alpha^2/2} \, d\alpha = p \, 2^{p/2} \, \Gamma(\tfrac p2) = B_p^p . $$

*Trường hợp $a_j$ phức.* Đặt $F = F_1 + i F_2$ với các tổng cho phần thực và phần ảo, và cho $p > 2$. Theo bất đẳng thức Minkowski trong $L^{p/2}$, $\lVert F \rVert_p^2 = \lVert F_1^2 + F_2^2 \rVert_{p/2} \le \lVert F_1 \rVert_p^2 + \lVert F_2 \rVert_p^2 \le B_p^2 \sum |a_j|^2$.

*Cận dưới với $p < 2$.* Khi đó $4 - p > 2$, và theo bất đẳng thức Cauchy-Schwarz và cận trên
$$ 1 = \int_0^1 |F|^{p/2} \, |F|^{(4 - p)/2} \, dt \le \lVert F \rVert_p^{p/2} \, \lVert F \rVert_{4-p}^{(4-p)/2} \le \lVert F \rVert_p^{p/2} \, B_{4-p}^{(4-p)/2} . $$
Vậy $\lVert F \rVert_p \ge B_{4-p}^{-(4-p)/p}$.
:::

Nếu $\sum |a_j|^2 < \infty$, thì @eq:hlp-khinchin cho thấy các tổng riêng của $\sum a_j r_j$ là một dãy Cauchy trong mỗi $L^p(0, 1)$ với $1 \le p < \infty$. Vậy bất đẳng thức cũng đúng cho tổng của chuỗi. @fig:hlp-khinchin so sánh cận @eq:hlp-gauss-tail với hai phân phối chính xác.

::: figure fig:hlp-khinchin {fig=n13-hlp-khinchin width=0.95}
Độ đo của tập mà trên đó $|\sum a_j r_j| > \alpha$, với $12$ số hạng và $\sigma = 1$, cùng với cận $2 e^{-\alpha^2/2}$ (nét đứt). Trái: các hệ số bằng nhau, với mômen bậc bốn $2.8333$. Phải: các $a_j$ tỉ lệ với $\frac1j$, với mômen bậc bốn $2.1163$.
:::

Các hằng số của định lý không phải là các hằng số tốt nhất. Với $p = 1$ hằng số tốt nhất là $A_1 = \frac{1}{\sqrt2}$, và @exr:hlp-best-constant chứng minh điều này cho các hệ số thực và phức.

## Từ một hàm đến nhiều hàm

Một toán tử bị chặn $T$ trên $L^p$ tác động lên mỗi hàm của một danh sách $(f_j)$. Có một cận cho độ lớn $\big( \sum_j |Tf_j|^2 \big)^{1/2}$ của cả danh sách, mà không kém đi khi danh sách dài, hay không? Với các tích phân kỳ dị @ex:hcz-many-functions cho một cận như vậy. Với mọi toán tử tuyến tính các dấu ngẫu nhiên cho cận đó. Theo @eq:hlp-khinchin tổng các bình phương trở thành một trung bình của các chuẩn của những hàm đơn lẻ $\sum_j r_j(t) f_j$, và $T$ bị chặn với mỗi hàm này.

::: proposition prop:hlp-marcinkiewicz-zygmund (Danh sách các hàm) {lean="none: new; Mathlib has no Khinchin inequality"}
Cho $\mu$ và $\nu$ là $\sigma$-hữu hạn, cho $1 \le p < \infty$, và cho $T$ là một ánh xạ tuyến tính từ $L^p(\mu)$ vào $L^p(\nu)$ với $\lVert Tf \rVert_p \le M \lVert f \rVert_p$. Khi đó với mọi dãy $(f_j)$ trong $L^p(\mu)$
$$ \Big\lVert \Big( \sum_j |T f_j|^2 \Big)^{1/2} \Big\rVert_{L^p(\nu)} \le \frac{B_p}{A_p} \, M \, \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_{L^p(\mu)} . $$ {#eq:hlp-marcinkiewicz-zygmund}
:::

@exr:hlp-marcinkiewicz-zygmund cho chứng minh.

::: pitfall
Toán tử phải là tuyến tính. Với hàm cực đại, $M \big( \sum_j r_j(t) f_j \big)$ không phải là $\sum_j r_j(t) M f_j$, và ta cần những công cụ khác (@sec:hlp-vector-maximal).
:::

::: check chk:hlp-khinchin
1. Tính $\int_0^1 |3 r_1 + 4 r_2| \, dt$, và so sánh nó với $\frac{5}{\sqrt2}$.
2. Với những số thực $a_1, \dots, a_N$ nào thì $\lVert \sum a_j r_j \rVert_4 = \big( \sum a_j^2 \big)^{1/2}$?
3. Có một hằng số $B_\infty$ trong @eq:hlp-khinchin hay không?
:::
