---
title: "Bài tập"
source: content/C5-data-analysis/02-linear-models/exercises.md
source_hash: "aee6fed5"
translator: agent
reviewed_by: ""
---

::: exercise exr:linm-spline-dim {level=1}
Một spline hồi quy bậc ba có 5 nút trong. Nó có bao nhiêu hệ số? Hãy viết cơ sở lũy thừa cắt cụt của nó. Một spline tuyến tính với cùng các nút có bao nhiêu hệ số?
:::

::: exercise exr:linm-huber-value {level=1}
Cho $c = 1.5$ và cho các phần dư là $-4$, $-1$, $0.5$ và $3$. Hãy tính $\sum_i \rho_c(r_i)$, các giá trị $\psi_c(r_i)$ và các trọng số IRLS $w_i = \min(1, c/\lvert r_i \rvert)$.
:::

::: exercise exr:linm-median-compute {level=1 compute=true}
Cho $y$ là mức tiết kiệm nhiên liệu của 392 chiếc xe có đủ dữ liệu. Hãy tìm mọi điểm cực tiểu của $\sum_i \lvert y_i - q \rvert$ và giá trị nhỏ nhất, rồi so sánh nó với giá trị tại trung bình. Sau đó tìm điểm cực tiểu của $\sum_i \rho_{0.1}(y_i - q)$ và kiểm tra điều kiện của @thm:linm-quantile-minimizer.
:::

::: exercise exr:linm-centring {level=2}
Hãy chứng minh @thm:linm-centring theo một cách thứ hai. Tính hai trị riêng của $X^{\mathsf T} X$ từ vết và định thức của nó, và viết $\kappa_2(X)$ dưới dạng tường minh. Sau đó cho $x$ đã được quy tâm và co giãn nó theo $s > 0$. Hãy chứng minh rằng $\kappa_2([\mathbf{1} \ s x]) = 1$ khi và chỉ khi $s = 1/\sqrt{v}$, và kiểm tra các số của @sec:linm-computing cho khối lượng tính bằng pound và bằng 1000 pound.
:::

::: exercise exr:linm-huber-convex {level=2}
Hãy chứng minh @prop:linm-huber-convex: chứng minh rằng $\rho_c' = \psi_c$ liên tục và không giảm, suy ra rằng $\rho_c$ và $F$ lồi, và chứng minh rằng một không điểm của gradient của $F$ là một điểm cực tiểu.
:::

::: exercise exr:linm-breakdown-median {level=2}
Hãy chứng minh phần 2 của @thm:linm-breakdown. Chứng minh rằng nếu ít hơn $\lceil n/2 \rceil$ trong $n$ số bị thay thế thì trung vị vẫn nằm giữa số nhỏ nhất và số lớn nhất của các số cũ. Chứng minh rằng $\lceil n/2 \rceil$ số bị thay thế có thể đẩy nó đi xa tùy ý. Với $n$ chẵn, trung vị là trung bình của hai giá trị ở giữa.
:::

::: exercise exr:linm-quantile-lp-write {level=2}
Lấy ba điểm $(0, 1)$, $(1, 0)$ và $(2, 4)$ và $\tau = 1/2$. Hãy viết bài toán @eq:linm-quantile-lp ở dạng chuẩn của @def:lpsx-standard-form, với ma trận, vế phải và chi phí. Sau đó dùng @thm:linm-quantile-lp để tìm đường trung vị trong ba đường đi qua hai điểm, và so sánh tổng các phần dư tuyệt đối của nó với tổng đó của đường bình phương tối thiểu.
:::

::: exercise exr:linm-irls-general {level=3}
Cho $\rho$ chẵn và khả vi, với $\rho(0) = 0$, và giả sử rằng $g(u) = \rho(\sqrt u)$ lõm trên $[0, \infty)$ và $w(r) = \rho'(r)/r$ dương, có giới hạn hữu hạn $w(0)$ tại 0. Cho $X$ có hạng $p$. Hãy chứng minh rằng một bước IRLS (@def:linm-irls) không làm tăng $\sum_i \rho(y_i - x_i^{\mathsf T} \beta)$. Kiểm tra rằng điều kiện này đúng với hàm tổn thất Huber, với $\rho(r) = \sqrt{1 + r^2} - 1$ và với $\rho(r) = \log(1 + r^2)$, và tìm $w$ cho mỗi hàm.
:::

::: exercise exr:linm-quantile-subgradient {level=3}
Cho $F_\tau$ như trong @eq:linm-quantile-objective và $r = y - X\beta$. Dùng các [[subgradient|dưới gradient]] của C4 Chương 2, hãy chứng minh rằng $\beta$ cực tiểu hóa $F_\tau$ khi và chỉ khi có các số $a_i \in [0, 1]$ với $a_i = 1$ khi $r_i > 0$ và $a_i = 0$ khi $r_i < 0$ sao cho $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$. Suy ra lại @eq:linm-quantile-count khi $X$ có một cột toàn số một.
:::

::: exercise exr:linm-quantile-dual {level=3}
Hãy suy ra bài toán đối ngẫu @eq:linm-quantile-dual của dạng chuẩn của @eq:linm-quantile-lp từ @def:lpsx-dual. Chứng minh rằng $a = d + (1 - \tau)\mathbf{1}$ thỏa mãn $0 \le a_i \le 1$ và $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$. Sau đó cho $X = \mathbf{1}$ và cho các $y_i$ đôi một khác nhau, với $y_i$ có hạng $R_i$ trong số chúng. Hãy tìm một $a_i(\tau)$ tối ưu cho mỗi $\tau$ và chứng minh rằng $\int_0^1 a_i(\tau)\, d\tau = (R_i - 1/2)/n$.
:::

::: exercise exr:linm-bases-same {level=3}
Cho $B_{0,k}, \ldots, B_{K+k,k}$ là các B-spline bậc $k$ trên một dãy nút có các nút trong đơn $\xi_1, \ldots, \xi_K$ và hai đầu được lặp lại $k + 1$ lần. Thừa nhận đồng nhất thức của Marsden [@marsden1970]: với mọi số thực $y$ và mọi $x$ trong $[a, b]$,
$$ (x - y)^k = \sum_{j} \psi_j(y)\, B_{j,k}(x) , \qquad \psi_j(y) = (t_{j+1} - y) \cdots (t_{j+k} - y) . $$
Hãy chứng minh rằng $1, x, \ldots, x^k$ và mỗi $(x - \xi_m)_+^k$ là các tổ hợp của các B-spline. Với trường hợp thứ hai, hãy tách tổng tại các B-spline có $\psi_j(\xi_m)$ bằng 0. Suy ra rằng các B-spline độc lập tuyến tính.
:::

::: exercise exr:linm-koenker {level=4 source=koenker1978}
Cho $\hat\beta(\tau; y, X)$ là một điểm cực tiểu bất kỳ của $F_\tau$. Hãy chứng minh rằng có thể chọn các điểm cực tiểu sao cho:

1. $\hat\beta(\tau; \lambda y, X) = \lambda \hat\beta(\tau; y, X)$ với $\lambda > 0$;
2. $\hat\beta(\tau; -y, X) = -\hat\beta(1 - \tau; y, X)$;
3. $\hat\beta(\tau; y + X\gamma, X) = \hat\beta(\tau; y, X) + \gamma$ với mọi $\gamma \in \mathbb{R}^p$;
4. $\hat\beta(\tau; y, XA) = A^{-1} \hat\beta(\tau; y, X)$ với mọi ma trận khả nghịch $A$ cỡ $p \times p$.

Sau đó giả sử rằng $y_i = x_i^{\mathsf T} \beta + e_i$ với các sai số không phụ thuộc vào $x_i$. Hãy giải thích vì sao khi đó các đường phân vị hồi quy của tổng thể với các $\tau$ khác nhau song song với nhau, và các đường của @fig:linm-quantile nói gì về mô hình này cho các xe.
:::

::: exercise exr:linm-huber {level=4 source=huber1964}
Cho $0 < \varepsilon < 1$ và $c > 0$ thỏa mãn $\varepsilon/(1 - \varepsilon) = 2\varphi(c)/c - 2\Phi(-c)$, trong đó $\varphi$ và $\Phi$ là hàm mật độ và hàm phân phối chuẩn tắc. Cho $f_0(x) = (1 - \varepsilon)(2\pi)^{-1/2} e^{-\rho_c(x)}$. Hãy chứng minh rằng $f_0$ là một hàm mật độ và $f_0 = (1 - \varepsilon)\varphi + \varepsilon h$ với một hàm mật độ $h$. Chứng minh rằng ước lượng hợp lý cực đại của một tham số vị trí $\mu$ cho hàm mật độ $f_0(x - \mu)$ là ước lượng của Huber với ngưỡng cắt $c$. Tính $\varepsilon$ với $c = 1.345$. Huber đã chứng minh rằng $f_0$ này là phần tử bất lợi nhất của họ phân phối chuẩn bị nhiễm bẩn.
:::

::: exercise exr:linm-poly-table {level=2 compute=true}
Hãy tính cột RSS và cột số điều kiện sau ánh xạ của bảng trong @sec:linm-basis. Sau đó tính các số điều kiện thô với độ chính xác kép. Từ bậc nào trở đi các giá trị của bạn khác với bảng, và vì sao?
:::

::: exercise exr:linm-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `K` là một không gian con của một không gian tích trong thực `E` có phép chiếu trực giao. Hãy phát biểu và chứng minh rằng với mọi `y`, phần dư `y - K.starProjection y` nằm trong `Kᗮ` và trực giao với mọi `w ∈ K`, đó là sự kiện của @sec:linm-opening. Hãy tìm bổ đề của Mathlib cho ra điều này.
:::

::: lean exr:linm-lean
:::

::: exercise exr:linm-log-log {level=2 compute=true}
Hãy khớp $\log y$ bằng bình phương tối thiểu theo $\log w$ và $\log \text{hp}$, với $w$ là khối lượng tính bằng pound, và theo riêng $\log w$. Báo cáo các hệ số và $R^2$. Mức tiết kiệm nhiên liệu thay đổi bao nhiêu phần trăm khi khối lượng tăng 1 phần trăm?
:::

::: exercise exr:linm-model-year {level=2 compute=true}
Hãy thêm năm sản xuất vào mô hình khớp mức tiết kiệm nhiên liệu theo khối lượng tính bằng 1000 pound và mã lực. Báo cáo các hệ số và $R^2$, rồi bỏ mã lực và khớp lại. Mức tiết kiệm nhiên liệu tại một khối lượng cố định đã cải thiện bao nhiêu mỗi năm? Vì sao con số này khác với sự thay đổi của mức tiết kiệm nhiên liệu trung bình từ 1970 đến 1982?
:::

::: exercise exr:linm-quantile-fuel-use {level=3 compute=true}
Hãy khớp các phân vị hồi quy của mức tiêu thụ nhiên liệu $100/y$ theo khối lượng tính bằng 1000 pound với $\tau = 0.1$, $0.5$ và $0.9$. Báo cáo các đường, số xe nằm dưới mỗi đường, và khoảng cách giữa các đường 0.9 và 0.1 tại 2000 và 5000 pound. So sánh với @fig:linm-quantile và giải thích sự thay đổi.
:::

## Cùng trao đổi

1. Đa thức bậc 10 có $R^2$ cao hơn spline bậc ba. Bạn sẽ báo cáo mô hình nào, và vì sao?
2. Một đồng nghiệp bỏ năm xe có khoảng cách Cook lớn nhất rồi khớp lại. Khi nào việc này là trung thực, và khi nào thì không?
3. Ước lượng của Huber mất 5 phần trăm hiệu quả tại mô hình chuẩn. Khi nào đó là một cái giá đáng trả?
4. Một tạp chí xe hơi muốn nói xe nào "kém so với khối lượng của nó". Tạp chí nên dùng đường bình phương tối thiểu, đường Huber hay phân vị hồi quy 0.1?
5. Xuất xứ của một chiếc xe được lấy từ tên của nó, vì tệp dữ liệu không giải thích các mã của nó. Người đọc nên tin đến đâu một kết quả phụ thuộc vào một bước như vậy?
