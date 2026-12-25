---
title: "Các bất đẳng thức"
source: content/P8-high-dimensional-probability/07-matrix-concentration/06-mci-bernstein.md
source_hash: "a1a45809"
translator: agent
reviewed_by: ""
---

Trong @eq:mci-master-tail, chỉ còn phải chặn các ma trận $\log \mathbb{E} e^{\lambda X_i}$. Mỗi bất đẳng thức cổ điển cho các số đều chặn hàm $e^{\lambda x}$ bằng một hàm đơn giản hơn, và phần 3 của @lem:mci-order-rules chuyển cận này sang ma trận.

::: theorem thm:mci-bernstein (Bất đẳng thức Bernstein cho ma trận) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $X_1, \ldots, X_N$ là các ma trận ngẫu nhiên đối xứng $n \times n$ độc lập sao cho $\mathbb{E} X_i = 0$ và $\lVert X_i \rVert \le M$ hầu chắc chắn. Đặt $S = \sum_i X_i$, và giả sử $\sigma^2 = \lVert \sum_i \mathbb{E} X_i^2 \rVert > 0$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\big( \lambda_{\max}(S) \ge t \big) \le n \exp\Big( - \frac{t^2}{2(\sigma^2 + Mt/3)} \Big) , $$ {#eq:mci-bernstein-one}
và
$$ \mathbb{P}\big( \lVert S \rVert \ge t \big) \le 2n \exp\Big( - \frac{t^2}{2(\sigma^2 + Mt/3)} \Big) . $$ {#eq:mci-bernstein}
:::

Đây là **bất đẳng thức Bernstein cho ma trận**. Nếu $\sigma = 0$ thì $\mathbb{E} \operatorname{tr} X_i^2 = 0$ với mọi $i$, và $S = 0$ hầu chắc chắn. Với $n = 1$, cận @eq:mci-bernstein-one là @thm:sgv-bernstein-bounded.

::: proof
Cho $0 < \lambda < 3/M$ và đặt $g = \frac{\lambda^2/2}{1 - \lambda M/3}$. Vì $k! \ge 2 \cdot 3^{k-2}$ với $k \ge 2$, mọi số $x$ với $\lvert x \rvert \le M$ thỏa mãn
$$ e^{\lambda x} \le 1 + \lambda x + \frac{\lambda^2 x^2}{2} \sum_{k \ge 2} \Big( \frac{\lambda M}{3} \Big)^{k-2} = 1 + \lambda x + g x^2 . $$
Vậy $e^{\lambda X_i} \preceq I + \lambda X_i + g X_i^2$. Thứ tự được định nghĩa bằng các dạng toàn phương, nên phép lấy kỳ vọng giữ nguyên thứ tự. Dùng $1 + x \le e^x$, ta có
$$ \mathbb{E} e^{\lambda X_i} \preceq I + g \, \mathbb{E} X_i^2 \preceq e^{g \mathbb{E} X_i^2} , \qquad \log \mathbb{E} e^{\lambda X_i} \preceq g \, \mathbb{E} X_i^2 , $$
trong đó bước cuối là @thm:mci-log-monotone. Đặt $V = \sum_i \mathbb{E} X_i^2$. Ta cộng theo $i$ và dùng @prop:mci-trace-monotone trong @thm:mci-master:
$$ \mathbb{E} \operatorname{tr} e^{\lambda S} \le \operatorname{tr} e^{gV} \le n e^{g \sigma^2} . $$ {#eq:mci-bernstein-moment}
Với $t > 0$, lấy $\lambda = t/(\sigma^2 + Mt/3)$. Khi đó $1 - \lambda M/3 = \sigma^2/(\sigma^2 + Mt/3)$ và $g \sigma^2 = \lambda t/2$. Vậy @prop:mci-laplace cho cận $n e^{-\lambda t/2}$, và đây là @eq:mci-bernstein-one. Các ma trận $-X_i$ thỏa mãn cùng các giả thiết, và cận hợp (@thm:union-bound) cho @eq:mci-bernstein. Với $t = 0$, cả hai cận đều ít nhất là $1$.
:::

Bây giờ $\sigma^2$ là chuẩn của tổng, chứ không phải tổng của các chuẩn. Trong @ex:mci-aw-loss, số này bằng $1$ chứ không bằng $n$.

::: corollary cor:mci-expectation (Kỳ vọng của chuẩn) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $X_1, \ldots, X_N$ như trong @thm:mci-bernstein, nhưng cho phép cả $\sigma = 0$. Khi đó
$$ \mathbb{E} \lVert S \rVert \le \sigma \sqrt{2 \log(2n)} + \frac M3 \log(2n) . $$ {#eq:mci-expectation}
Đối với $\mathbb{E} \lambda_{\max}(S)$, cùng cận này đúng khi thay $2n$ bằng $n$.
:::

::: corollary cor:mci-rectangular (Ma trận chữ nhật) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $X_1, \ldots, X_N$ là các ma trận ngẫu nhiên $m \times n$ độc lập sao cho $\mathbb{E} X_i = 0$ và $\lVert X_i \rVert \le M$ hầu chắc chắn. Gọi $\sigma^2$ là số lớn hơn trong hai số $\lVert \sum_i \mathbb{E} X_i X_i^{\mathsf T} \rVert$ và $\lVert \sum_i \mathbb{E} X_i^{\mathsf T} X_i \rVert$. Khi đó @eq:mci-bernstein, với $\sigma > 0$, và @eq:mci-expectation đúng cho $S = \sum_i X_i$ khi thay $2n$ bằng $m + n$.
:::

Các chứng minh là @exr:mci-expectation và @exr:mci-rectangular. Chứng minh thứ hai đặt $X$ và $X^{\mathsf T}$ vào một ma trận đối xứng cấp $m + n$ có hai khối chéo bằng $0$. @fig:mci-bernstein so sánh hai cận với một mô phỏng.

::: figure fig:mci-bernstein {fig=p8-mci-bernstein width=0.85}
Tổng của $1000$ ma trận $\pm(e_j e_k^{\mathsf T} + e_k e_j^{\mathsf T})$ với các dấu ngẫu nhiên và các cặp ngẫu nhiên $j \ne k$, với $n = 50$. Đường nét liền là tỉ lệ các lần lấy mẫu có $\lVert S \rVert \ge t$ trong số $2000$ lần, đường nét đứt là @eq:mci-bernstein, bị cắt tại $1$, và đường nét chấm nằm tại cận @eq:mci-expectation.
:::

Với các dấu ngẫu nhiên, không cần số hạng nào chứa $M$.

::: theorem thm:mci-khinchin (Bất đẳng thức Khinchin cho ma trận) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $A_1, \ldots, A_N$ là các ma trận đối xứng $n \times n$, và giả sử $\sigma^2 = \lVert \sum_i A_i^2 \rVert > 0$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\Big( \Big\lVert \sum_i \varepsilon_i A_i \Big\rVert \ge t \Big) \le 2n \, e^{-t^2/(2\sigma^2)} , \qquad \mathbb{E} \Big\lVert \sum_i \varepsilon_i A_i \Big\rVert \le \sigma \sqrt{2 \log(2n)} . $$ {#eq:mci-khinchin}
Kết quả này cũng đúng khi thay các dấu bằng các biến $N(0, 1)$ độc lập.
:::

Đây là **bất đẳng thức Khinchin cho ma trận** đối với chuẩn toán tử. Chứng minh là @exr:mci-khinchin. Với các số hạng nửa xác định dương, một hàm thứ ba cho cận ở cả hai đầu của phổ.

::: theorem thm:mci-chernoff (Bất đẳng thức Chernoff cho ma trận) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $X_1, \ldots, X_N$ là các ma trận ngẫu nhiên nửa xác định dương $n \times n$ độc lập sao cho $\lVert X_i \rVert \le M$ hầu chắc chắn, trong đó $M > 0$. Đặt $S = \sum_i X_i$, và gọi $\mu_+$ và $\mu_-$ là giá trị riêng lớn nhất và giá trị riêng nhỏ nhất của $\mathbb{E} S$. Khi đó
$$ \begin{aligned} \mathbb{P}\big( \lambda_{\max}(S) \ge (1 + \delta) \mu_+ \big) &\le n \Big( \frac{e^{\delta}}{(1 + \delta)^{1 + \delta}} \Big)^{\mu_+/M} & &(\delta > 0) , \\ \mathbb{P}\big( \lambda_{\min}(S) \le (1 - \delta) \mu_- \big) &\le n \Big( \frac{e^{-\delta}}{(1 - \delta)^{1 - \delta}} \Big)^{\mu_-/M} & &(0 < \delta < 1) . \end{aligned} $$ {#eq:mci-chernoff}
:::

Đây là **bất đẳng thức Chernoff cho ma trận**.

::: proof
Cho $\lambda \ne 0$ và đặt $\varphi = (e^{\lambda M} - 1)/M$. Trên $[0, M]$, hàm lồi $e^{\lambda x}$ nằm dưới dây cung của nó, nên $e^{\lambda x} \le 1 + \varphi x$. Như trong chứng minh trước, $\log \mathbb{E} e^{\lambda X_i} \preceq \varphi \, \mathbb{E} X_i$ và $\mathbb{E} \operatorname{tr} e^{\lambda S} \le \operatorname{tr} e^{\varphi \mathbb{E} S}$.

Với $\lambda = \frac1M \log(1 + \delta)$, ta có $\varphi = \delta/M > 0$, và vết không vượt quá $n e^{\varphi \mu_+}$. Theo @prop:mci-laplace, xác suất thứ nhất không vượt quá $n \exp\big( - \lambda (1 + \delta) \mu_+ + \delta \mu_+/M \big)$. Với $\lambda = \frac1M \log(1 - \delta)$, ta có $\varphi = -\delta/M < 0$, và vết không vượt quá $n e^{\varphi \mu_-}$. Áp dụng @prop:mci-laplace cho $-S$, với tham số $-\lambda > 0$ và mức $-(1 - \delta) \mu_-$.
:::

::: example ex:mci-coupons (Sưu tầm phiếu)
Cho $J_1, \ldots, J_N$ độc lập và có phân phối đều trên $\{1, \ldots, n\}$, và đặt $X_i = e_{J_i} e_{J_i}^{\mathsf T}$. Khi đó $S$ là ma trận đường chéo, và phần tử thứ $j$ trên đường chéo đếm số lần rút được phiếu $j$. Ở đây $M = 1$ và $\mathbb{E} S = \frac Nn I$. Bộ sưu tập đầy đủ khi $\lambda_{\min}(S) > 0$. Khi $\delta \to 1$ trong @eq:mci-chernoff, cơ số tiến tới $e^{-1}$, nên
$$ \mathbb{P}\big( \lambda_{\min}(S) = 0 \big) \le n e^{-N/n} . $$
Với $N \ge n (\log n + 3)$, xác suất này không vượt quá $e^{-3} \approx 0.050$. Nếu $\eta > 0$ cố định và chỉ có $N \le (1 - \eta) n \log n$ lần rút thì xác suất để bộ sưu tập không đầy đủ tiến tới $1$ (@exr:mci-coupons).
:::

::: check chk:mci-bernstein
1. Cho mọi $X_i$ có cùng phân phối. Khi đó $\sigma^2$ là gì, và cận @eq:mci-expectation cho $S/N$ là gì?
2. Vì sao cận @eq:mci-bernstein vô ích với $t \le \sigma \sqrt{2 \log(2n)}$?
3. Dòng thứ nhất của @eq:mci-chernoff nói gì nếu mọi $X_i$ đều bằng $0$?
:::
