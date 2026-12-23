---
title: "Phủ một lớp tập hợp"
source: content/P8-high-dimensional-probability/09-vc-dimension/06-vcu-covering.md
source_hash: "4d118050"
translator: agent
reviewed_by: ""
---

Lôgarit của $N$ trong @eq:vcu-uniform đến từ cận hợp trên tất cả $\Pi(N)$ tổng. Nhưng nhiều tổng trong số đó gần bằng nhau. Bây giờ ta đo xem có bao nhiêu tập khác nhau ở tỉ lệ $\varepsilon$.

Với một phân phối $P$ trên $S$, khoảng cách trong $L^2(P)$ giữa hai tập đo được là
$$ d_P(A, A') = \lVert \mathbf{1}_A - \mathbf{1}_{A'} \rVert_{L^2(P)} = \sqrt{P(A \mathbin{\triangle} A')} . $$ {#eq:vcu-distance}
Hai tập chỉ khác nhau trên một tập có xác suất $0$ thì có khoảng cách $0$. Ta coi các tập như vậy là một điểm. Khi đó $\mathcal{A}$ là một không gian mêtric, và ta dùng các số phủ và số xếp $N(\mathcal{A}, d_P, \varepsilon)$ và $P(\mathcal{A}, d_P, \varepsilon)$ của @def:rmn-covering. Các hình cầu là hình cầu mở và có tâm trong $\mathcal{A}$. Chữ $P$ đứng trước một cặp ngoặc có ba đối số là số xếp, còn chỉ số trong $d_P$ là phân phối.

::: example ex:vcu-half-line-cover (Nửa đường thẳng)
Cho $P$ là một phân phối trên $\mathbb{R}$ có hàm mật độ, và cho $\mathcal{A}$ gồm các nửa đường thẳng $(-\infty, t]$. Khi đó $d_P$ là căn bậc hai của giá trị tuyệt đối của hiệu hai giá trị của hàm phân phối. Một cách xếp với khoảng cách $\varepsilon$ cho các giá trị trong $[0, 1]$ đôi một cách nhau ít nhất $\varepsilon^2$, nên có nhiều nhất $\varepsilon^{-2} + 1$ phần tử. Với $\varepsilon = \frac1{10}$, số này là $101$, dù có vô số nửa đường thẳng. Trong trường hợp này, số xếp tăng như $\varepsilon^{-2d}$ với $d = 1$.
:::

::: theorem thm:vcu-covering (Số phủ của một lớp VC) {lean="none: Mathlib có số phủ, nhưng không có số chiều VC của một lớp vô hạn"}
Cho $\mathcal{A}$ là một lớp gồm các tập đo được, có số chiều VC hữu hạn $d$. Khi đó với mọi phân phối $P$ và mọi $0 < \varepsilon < 1$
$$ N(\mathcal{A}, d_P, \varepsilon) \le P(\mathcal{A}, d_P, \varepsilon) \le \Big( \frac2\varepsilon \Big)^{7d} . $$ {#eq:vcu-covering}
:::

Ta cần một tập điểm hữu hạn mà trên đó nhiều tập khác nhau vẫn khác nhau. Một mẫu ngẫu nhiên có tính chất này, và trên mẫu, hàm tăng trưởng chặn số các tập.

::: proof
Bất đẳng thức thứ nhất là @prop:rmn-packing. Với bất đẳng thức thứ hai, cho $A_1, \ldots, A_k \in \mathcal{A}$ thỏa mãn $P(A_i \mathbin{\triangle} A_j) \ge \varepsilon^2$ với $i \ne j$. Ta chứng tỏ rằng $k \le (2/\varepsilon)^{7d}$. Điều này hiển nhiên khi $k = 1$, nên ta cho $k \ge 2$. Khi đó $d \ge 1$.

*Một mẫu phân biệt mọi tập.* Cho $m$ là số nguyên nhỏ nhất thỏa mãn $m \ge 2 \varepsilon^{-2} \log k$, và lấy $m$ điểm độc lập có phân phối $P$. Xác suất để không có điểm nào trong số đó thuộc $A_i \mathbin{\triangle} A_j$ không vượt quá $(1 - \varepsilon^2)^m \le e^{-\varepsilon^2 m} \le k^{-2}$. Số các cặp nhỏ hơn $k^2/2$. Theo cận hợp (@thm:union-bound), mọi cặp được phân biệt với xác suất ít nhất là $\frac12$. Vậy có $m$ điểm của $S$ mà tại đó các vectơ của $A_1, \ldots, A_k$ đôi một khác nhau, và $k \le \Pi(m)$.

*Một cận cho $k$.* Nếu $m < d$ thì $k \le 2^m < 2^d$, và khẳng định đúng. Cho $m \ge d$. Theo @eq:vcu-sauer, $k \le (em/d)^d$. Vì $2 \varepsilon^{-2} \log k \ge 2 \log 2 > 1$, ta có $m \le 4 \varepsilon^{-2} \log k$. Đặt $u = k^{1/d}$. Khi đó $\log k = d \log u$, và
$$ u \le \frac{em}{d} \le \frac{4e}{\varepsilon^2} \log u \le \frac{4e}{\varepsilon^2} \sqrt u , $$
vì $\log u \le \sqrt u$ với $u \ge 1$. Vậy $u \le (4e)^2 \varepsilon^{-4} \le 2^7 \varepsilon^{-7}$, trong đó $16 e^2 = 118.2\ldots < 2^7$. Do đó $k = u^d \le (2/\varepsilon)^{7d}$.
:::

Cận này cũng đúng với độ đo thực nghiệm $P_N$ của một mẫu. Ta không cần quy tắc về cận trên đúng, vì chứng minh mỗi lần chỉ dùng hữu hạn tập.

Số mũ $7d$ không phải là số mũ tốt nhất. David Haussler đã tìm ra cỡ chính xác cho phân phối đều trên $n$ điểm. Chúng tôi phát biểu kết quả này mà không chứng minh: với các khoảng cách trong @eq:vcu-distance, số xếp không vượt quá
$$ e(d + 1) \Big( \frac{2e}{\varepsilon^2} \Big)^d $$ {#eq:vcu-haussler}
[@haussler1995]. Theo @ex:vcu-half-line-cover, lũy thừa $\varepsilon^{-2d}$ là đúng với $d = 1$. @exr:vcu-haussler chứng minh cận $2(4e/\varepsilon^2)^d$ cho mọi phân phối, với một mẫu chỉ gồm khoảng $4d/\varepsilon^2$ điểm: khi chọn $m$, ta không cần lôgarit của $k$.

Vậy $\log N(\mathcal{A}, d_P, \varepsilon)$ không vượt quá $7d \log(2/\varepsilon)$. Chương 10 dùng các lưới ở mọi tỉ lệ $1, \frac12, \frac14, \ldots$ cùng một lúc, và bỏ được nhân tử $\log N$ trong @thm:vcu-uniform.

::: check chk:vcu-covering
1. Cho $P$ là phân phối đều trên $[0, 1]$. Hãy tìm $P(\mathcal{A}, d_P, \frac12)$ với lớp các nửa đường thẳng.
2. Lớp gồm mọi tập con của $\{1, \ldots, n\}$ có số chiều VC là $n$. Cho $P$ là phân phối đều trên tập này. Giá trị của $P(\mathcal{A}, d_P, \varepsilon)$ với $\varepsilon \le 1/\sqrt n$ là bao nhiêu? Hãy so sánh giá trị này với @eq:vcu-covering.
3. Chứng minh dùng giả thiết rằng chỉ có hữu hạn tập $A_i$ ở chỗ nào?
:::
