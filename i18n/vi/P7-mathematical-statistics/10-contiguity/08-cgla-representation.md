---
title: "Thí nghiệm giới hạn"
source: content/P7-mathematical-statistics/10-contiguity/08-cgla-representation.md
source_hash: "c2f84759"
translator: agent
reviewed_by: ""
---

Theo @eq:cgla-lan, mọi tỉ số hợp lý ở gần $\theta_0$ đều là hàm của cùng một vectơ $\Delta_n$. Điều này nói gì về các thống kê không phải là hàm của $\Delta_n$?

Cho $I$ là một ma trận đối xứng cỡ $k \times k$ có các trị riêng dương. **Thí nghiệm dịch chuyển Gauss** là họ các phân phối $N(h, I^{-1})$, $h \in \mathbb{R}^k$: ta quan sát một vectơ $X$, và chỉ có kỳ vọng của nó là chưa biết. Các tỉ số hợp lý của thí nghiệm này là
$$ \frac{dN(h, I^{-1})}{dN(0, I^{-1})}(x) = \exp \big( h^{\mathsf T} I x - \tfrac12 h^{\mathsf T} I h \big) . $$ {#eq:cgla-gauss-ratio}
Đây là @eq:cgla-lan với $I X$ thay cho $\Delta_n$, và không có sai số.

Các thí nghiệm $(P_{n,h} : h \in H)$ *hội tụ* tới $(P_h : h \in H)$ nếu điều sau đúng với mọi $h_0, \ldots, h_J$ trong $H$. Vectơ gồm các tỉ số $dP_{n, h_j}/dP_{n, h_0}$ dưới $P_{n, h_0}$ hội tụ theo phân phối tới vectơ gồm các tỉ số $dP_{h_j}/dP_{h_0}$ dưới $P_{h_0}$. Khi đó $(P_h)$ được gọi là **thí nghiệm giới hạn**.

Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$ với $I$ khả nghịch. Khi đó các thí nghiệm $(P^n_{\theta_0 + h/\sqrt n} : h \in \mathbb{R}^k)$ hội tụ tới thí nghiệm dịch chuyển Gauss. @fig:cgla-limit-experiment minh họa điều này với đồng xu. Để chứng minh, ta chia hai tỉ số có dạng @eq:cgla-lan cho nhau. Sai số vẫn là $o_P(1)$ dưới $\theta_0 + h_0/\sqrt n$, vì các phân phối liền kề. Ngoài ra, dưới các tham số này $\Delta_n \Rightarrow N(I h_0, I)$, theo @cor:cgla-linear. Đó là phân phối của $I X$ với $X \sim N(h_0, I^{-1})$.

::: figure fig:cgla-limit-experiment {fig=p7-cgla-limit-experiment width=0.98 panels=3}
Các phân phối của $\sqrt n \, (\frac Sn - \frac12)$, trong đó $S$ là số mặt ngửa trong $n$ lần tung với xác suất ngửa $\frac12 + \frac{h}{\sqrt n}$, với $h = 0$ (đường liền) và $h = 1$ (đường nét đứt). Độ cao là xác suất chia cho khoảng cách $1/\sqrt n$ giữa các điểm. (a) $n = 10$. (b) $n = 100$. (c) Giới hạn: một quan sát từ $N(h, \frac14)$. Thông tin của một lần tung tại $\frac12$ là $4$.
:::

## Mỗi giới hạn là một quy tắc trong thí nghiệm giới hạn

Một *thống kê ngẫu nhiên hóa* của $X$ là một [[probability-kernel|hạch xác suất]] $\kappa(x, dt)$ từ $\mathbb{R}^k$ đến $\mathbb{R}^m$, như trong Mục 2.2: ta quan sát $X = x$ và rút $T$ từ phân phối $\kappa(x, \cdot)$. Kết quả tiếp theo là **định lý biểu diễn tiệm cận**.

::: theorem thm:cgla-representation (Biểu diễn tiệm cận) {lean="none: không có trong Mathlib"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$, một điểm trong của $\Theta \subseteq \mathbb{R}^k$, với $I$ khả nghịch. Cho $T_n$ là các thống kê nhận giá trị trong $\mathbb{R}^m$. Giả sử với mọi $h \in \mathbb{R}^k$ ta có $T_n \Rightarrow L_h$ dưới $\theta_0 + h/\sqrt n$. Khi đó có một hạch xác suất chung $\kappa$ từ $\mathbb{R}^k$ đến $\mathbb{R}^m$ thỏa mãn
$$ L_h(B) = E \, \kappa(X, B) , \quad X \sim N(h, I^{-1}) , $$ {#eq:cgla-representation}
với mọi $h \in \mathbb{R}^k$ và mọi tập Borel $B$.
:::

::: proof
*Một giới hạn đồng thời.* Dưới $\theta_0$, cả $T_n$ và $\Delta_n$ đều hội tụ theo phân phối. Vậy các phân phối của mỗi dãy là chặt theo @thm:wconv-prokhorov, và các phân phối của các cặp $(T_n, \Delta_n)$ cũng vậy. Theo cùng định lý đó, có một dãy con mà dọc theo đó $(T_n, \Delta_n) \Rightarrow (S, \Delta)$ dưới $\theta_0$. Ở đây $\Delta \sim N(0, I)$.

*Chuyển sang $h$.* Cố định $h$. Theo @eq:cgla-lan và định lý ánh xạ, dọc theo dãy con,
$$ \Big( T_n , \frac{dP^n_{\theta_0 + h/\sqrt n}}{dP^n_{\theta_0}} \Big) \Rightarrow \big( S , \, e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} \big) \quad \text{dưới } \theta_0 . $$
Các phân phối liền kề theo @cor:cgla-linear. Vậy @thm:cgla-third-lemma cho ta phân phối giới hạn của $T_n$ dưới $\theta_0 + h/\sqrt n$ dọc theo dãy con. Phân phối đó phải là $L_h$:
$$ L_h(B) = E \big[ \mathbf{1}_B(S) \, e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} \big] . $$ {#eq:cgla-all-h}
Dãy con và cặp $(S, \Delta)$ không phụ thuộc vào $h$.

*Hạch.* Đặt $X = I^{-1} \Delta$. Khi đó $X \sim N(0, I^{-1})$ và $h^{\mathsf T} \Delta = h^{\mathsf T} I X$. Cho $\kappa$ là một phân phối có điều kiện chính quy của $S$ khi biết $X$ (@lem:smod-regular-vector). Theo @thm:cexp-disintegration, $L_h(B)$ là kỳ vọng của $\kappa(X, B) \, e^{h^{\mathsf T} I X - \frac12 h^{\mathsf T} I h}$. Theo @eq:cgla-gauss-ratio, số này là $\int \kappa(x, B) \, N(h, I^{-1})(dx)$.
:::

::: example ex:cgla-median (Trung vị là quan sát cộng với nhiễu)
Lấy $N(\theta, 1)$ với $\theta_0 = 0$, và cho $T_n$ là $\sqrt n$ lần trung vị mẫu. Sai số của trung vị giữ nguyên phân phối khi dữ liệu dịch chuyển. Vậy theo @prop:sdist-quantile-asymptotic, $T_n \Rightarrow N(h, \frac\pi2)$ dưới $h/\sqrt n$. Ở đây $X \sim N(h, 1)$, và hạch $\kappa(x, \cdot) = N(x, \frac\pi2 - 1)$ cho các phân phối này. Trong giới hạn, trung vị là trung bình $X$ của dữ liệu cộng với một sai số độc lập có phương sai $0.571$.
:::

::: example ex:cgla-threshold (Một ước lượng làm tròn về không)
Trong cùng mô hình đó, đặt $\hat\theta_n = \bar X$ nếu $\lvert \bar X \rvert \ge n^{-1/4}$, và $\hat\theta_n = 0$ trong trường hợp còn lại. Với mọi $h$, thống kê $\sqrt n \, \hat\theta_n$ tiến tới $0$ theo xác suất dưới $h/\sqrt n$. Vậy $L_h$ và $\kappa(x, \cdot)$ là khối lượng $1$ tại $0$. Sai số bình phương là $h^2$. Số này nhỏ hơn $1$, tức là nhỏ hơn sai số bình phương trung bình của $X$, chỉ khi $\lvert h \rvert < 1$.
:::

*Định lý cho ta điều gì.* Cho $\hat\theta_n$ là các ước lượng mà $T_n = \sqrt n \, (\hat\theta_n - \theta_0)$ hội tụ theo phân phối dưới mọi $\theta_0 + h/\sqrt n$. Cho $\ell$ là một hàm tổn thất bị chặn và liên tục trên $\mathbb{R}^k$. Khi đó với mọi $h$, rủi ro $E_{\theta_0 + h/\sqrt n} \, \ell(T_n - h)$ tiến tới $\int \ell(t - h) \, L_h(dt)$. Giới hạn này là rủi ro của một quy tắc ngẫu nhiên hóa chung $\kappa$ cho một quan sát chuẩn, cùng lúc với mọi $h$. Định lý không nói gì về các dãy không có phân phối giới hạn với một $h$ nào đó.

::: check chk:cgla-representation
1. Trong mô hình $N(\theta, 1)$ với $\theta_0 = 0$ và $n$ chẵn, cho $T_n$ là $\sqrt n$ lần trung bình của $\frac n2$ dữ liệu đầu tiên. Tìm $L_h$ và một hạch.
2. Cho $L_h = N(0, 1)$ với mọi $h$. Đưa ra một hạch. Trong giới hạn, $T_n$ nói gì về $h$?
3. Chứng minh dùng giả thiết $I$ khả nghịch ở chỗ nào?
:::
