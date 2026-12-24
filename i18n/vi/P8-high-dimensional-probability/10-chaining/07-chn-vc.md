---
title: "Lớp VC và cận không có lôgarit"
source: content/P8-high-dimensional-probability/10-chaining/07-chn-vc.md
source_hash: "58d5d967"
translator: agent
reviewed_by: ""
---

Với một lớp tập hợp, @thm:vcu-uniform chặn sai số lớn nhất bằng một số có cỡ $\sqrt{(d \log N)/N}$. Lôgarit đến từ một cận hợp duy nhất trên tất cả các tập khác nhau trên mẫu. Nhưng phần lớn các tập này gần nhau, nên phương pháp xâu chuỗi cho kết quả tốt hơn.

::: theorem thm:chn-vc (Luật đều cho một lớp VC) {lean="none: dựa trên thm:chn-dudley và thm:vcu-covering"}
Cho $\mathcal{A}$ là một lớp tập hợp có [[vc-dimension|số chiều VC]] $d \ge 1$, $d < \infty$, thỏa mãn quy tắc về cận trên đúng của Chương 9. Khi đó với mọi phân phối $P$ và mọi $N \ge 1$
$$ \mathbb{E} \sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \le 48 \sqrt{\frac dN} . $$ {#eq:chn-vc}
:::

Chuỗi nên dùng khoảng cách nào? Theo chuẩn sup, hai tập khác nhau có khoảng cách $1$, nên không có lưới nào hữu ích. Trước hết, ta chuyển sang các dấu ngẫu nhiên. Với một mẫu cố định, các tổng có dấu có gia số dưới Gauss đối với khoảng cách trong $L^2(P_N)$, và @thm:vcu-covering chặn các số phủ với mọi phân phối, nên cũng với $P_N$.

::: proof
Theo @thm:vcu-symmetrization, vế trái của @eq:chn-vc không vượt quá
$$ \frac{2}{\sqrt N} \, \mathbb{E} \sup_{A \in \mathcal{A}} \lvert Y_A \rvert , \qquad Y_A = \frac{1}{\sqrt N} \sum_{i=1}^N \varepsilon_i \mathbf{1}_A(\xi_i) , $$
với các dấu ngẫu nhiên $\varepsilon_i$ độc lập với mẫu $\xi_1, \ldots, \xi_N$. Cố định mẫu, và chỉ lấy kỳ vọng theo các dấu. Khi đó
$$ \mathbb{E} e^{\lambda(Y_A - Y_{A'})} = \prod_{i=1}^N \cosh\Big( \frac{\lambda}{\sqrt N} ( \mathbf{1}_A - \mathbf{1}_{A'} )(\xi_i) \Big) \le \exp\Big( \frac{\lambda^2}{2N} \sum_{i=1}^N \mathbf{1}_{A \mathbin{\triangle} A'}(\xi_i) \Big) = e^{\lambda^2 d_{P_N}(A, A')^2/2} $$
với khoảng cách @eq:vcu-distance của phân phối $P_N$. Vậy $(Y_A)$ là một quá trình quy tâm thỏa mãn @eq:chn-exponential, trên một tập có đường kính không vượt quá $1$. Quá trình này có nhiều nhất $2^N$ biến khác nhau. Theo @thm:chn-dudley và @thm:vcu-covering
$$ \mathbb{E} \sup_{A \in \mathcal{A}} Y_A \le 4 \sqrt 2 \int_0^{1/2} \sqrt{7 d \log(2/\varepsilon)} \, d\varepsilon = 4 \sqrt{14 d} \int_0^{1/2} \sqrt{\log(2/\varepsilon)} \, d\varepsilon \le 11.4 \sqrt d , $$
vì tích phân cuối bằng $0.7587$. Cố định một tập $B \in \mathcal{A}$. Khi đó
$$ \sup_A \lvert Y_A \rvert \le \lvert Y_B \rvert + \sup_A ( Y_A - Y_B ) + \sup_A ( Y_B - Y_A ) . $$
Các quá trình $(Y_A)$ và $(-Y_A)$ có cùng phân phối, $\mathbb{E} Y_B = 0$ và $\mathbb{E} \lvert Y_B \rvert \le ( \mathbb{E} Y_B^2 )^{1/2} \le 1$. Vậy kỳ vọng của vế trái không vượt quá $1 + 22.8 \sqrt d \le 23.8 \sqrt d$, với mọi mẫu. Lấy kỳ vọng theo mẫu và nhân với $2/\sqrt N$, ta được @eq:chn-vc.
:::

Giả thiết $d \ge 1$ là cần thiết. Một lớp gồm một tập $A$ có số chiều $0$, nhưng kỳ vọng của sai số của lớp này khác $0$ nếu $0 < P(A) < 1$. Theo @exr:vcu-lower, không thể có cỡ nào tốt hơn $\sqrt{d/N}$ khi $d \ge 2$ và $N \ge d$.

::: example ex:chn-vc-half-lines (Nửa đường thẳng và nửa mặt phẳng)
Với các nửa đường thẳng $(-\infty, t]$, ta có $d = 1$, và định lý cho cỡ $1/\sqrt N$. Đây là tốc độ trong định lý của Dvoretzky, Kiefer và Wolfowitz, và dạng chặt của định lý đó cho cận $\sqrt{\pi/(2N)} = 1.25/\sqrt N$ (@eq:vcu-dkw-mean). Với các nửa mặt phẳng, $d = 3$ và cận là $83.1/\sqrt N$. Cận có lôgarit của @ex:vcu-ten-thousand là $12.4/\sqrt N$ với $N = 10000$, nên ở đó cận này tốt hơn. Nhưng nhân tử $12.4$ của cận này tăng theo $N$.
:::

::: check chk:chn-vc
1. Cần tăng $N$ lên bao nhiêu lần để cận @eq:chn-vc giảm một nửa?
2. Vì sao ta không thể bỏ các dấu ngẫu nhiên và dùng bổ đề Hoeffding như trong @ex:chn-processes?
3. Hãy kết hợp @eq:chn-vc và @eq:vcu-tail. Số $N$ bao nhiêu là đủ lớn để sai số lớn nhất không vượt quá $\eta$ với xác suất ít nhất là $1 - \rho$?
:::
