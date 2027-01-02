---
title: Tóm tắt
source: content/C23-mathematical-biology/05-stochastic-epidemics/summary.md
source_hash: "14ea747c"
translator: agent
reviewed_by: ""
---

- Trong mô hình dịch bệnh ngẫu nhiên chuẩn, $n$ người dễ nhiễm và $m$ người đã nhiễm trộn lẫn đồng đều, mỗi cặp tiếp xúc với tốc độ $\lambda/n$, và các thời gian lây nhiễm độc lập với một phân phối $L$ trên $[0, \infty)$ (@def:epst-standard). Cách dựng của Sellke, với các ngưỡng có phân phối mũ trung bình 1 và áp lực $(\lambda/n) \int I$, cho cùng phân phối của các sự kiện và của quy mô cuối cùng (@thm:epst-sellke).
- Quy mô cuối cùng có phân phối của $\min\{ k \ge 0 : Q_{(k+1)} > (\lambda/n) W_{k+m} \}$, với $W_k = I_1 + \dots + I_k$. Vậy nó chỉ phụ thuộc vào $\lambda$ và $L$ qua phân phối của $\lambda I$, và một thời gian tiềm ẩn không làm nó thay đổi (@cor:epst-final-index).
- Với các ngưỡng có phân phối bất kỳ, độc lập với các $I_j$, và với $\theta \ge 0$, ta có $E[e^{-\theta W_{T'+m}} \varphi(\theta)^{-(T'+m)}] = 1$ (@lem:epst-wald). Các số $P_k = P(T = k)$ là nghiệm của hệ tam giác @eq:epst-final-law, và hệ này xác định chúng (@thm:epst-final-law). Với số dấu phẩy động độ chính xác kép, cách tính này thất bại: với $R_0 = 2$ và phân phối mũ, một xác suất bị âm tại $n = 60$, và tại $n = 100$ các số đạt tới độ lớn $10^9$.
- Cho $m$ cố định, $0 < E I < \infty$ và $n \to \infty$. Khi đó $P(T_n = k) \to P(N_m = k + m)$ với quá trình phân nhánh có phân phối số con là phân phối Poisson hỗn hợp có trung bình $R_0$. Nếu $R_0 \le 1$, $T_n$ hội tụ theo phân phối và bị chặn theo xác suất. Nếu $R_0 > 1$, thì với $0 < \varepsilon < z$, $P(T_n \le \varepsilon n) \to q^m$ và $P(|T_n/n - z| < \varepsilon) \to 1 - q^m$ (@thm:epst-threshold).
- Với $R_0 > 1$, $q$ là nghiệm nhỏ nhất của $\varphi(\lambda (1 - s)) = s$. Nó bằng $1/R_0$ với một phân phối mũ và bằng $1 - z$ với một phân phối hằng số, và phân phối hằng số cho $q$ nhỏ nhất trong mọi phân phối có cùng $R_0$ (@cor:epst-extinction).
- Cho $\lambda > 0$, $0 < E I < \infty$ và $m_n/n \to \mu > 0$. Khi đó $T_n/n \to z$ theo xác suất, trong đó $z$ là nghiệm của @eq:epst-final-mu (@thm:epst-lln). Nếu thêm $\operatorname{Var} I < \infty$ và $\sqrt n (m_n/n - \mu) \to 0$, thì $\sqrt n (T_n/n - z)$ hội tụ theo phân phối tới $N(0, \sigma^2)$ với $\sigma^2$ của @eq:epst-clt-variance (@thm:epst-clt).
- Với một xích tối tiểu trên một tập hữu hạn và một hàm $f$ nhận giá trị trong $\mathbb{R}^d$, $f(X_t) - f(X_0) - \int_0^t Q f(X_s) \, ds$ là một martingale, với $E \sup_{s \le t} |M_s|^2 \le 4 t \max_x a(x)$, trong đó $a(x) = \sum_{y \ne x} Q(x, y) |f(y) - f(x)|^2$ (@lem:epst-chain-martingale).
- Cho $X_n$ là các xích phụ thuộc mật độ (@def:epst-density-dependent), và cho $x$ là nghiệm của $x' = b(x)$ trên $[0, t_1]$. Nếu $b$ liên tục Lipschitz trên các tập con compact của một tập mở chứa quỹ đạo, các tốc độ bị chặn trên các tập compact, $b^{(n)} \to b$ đều trên các tập compact và $x_n(0) \to x_0$ theo xác suất, thì $\sup_{t \le t_1} |x_n(t) - x(t)| \to 0$ theo xác suất. Với các cận toàn cục $L$, $B$ và $\Lambda_n$ trên một tập $D$, cận @eq:epst-kurtz-bound đúng (@thm:epst-kurtz).
- Trong xích SIS với các tốc độ $\lambda i (n - i)/n$ và $i$, thời gian trung bình đến khi sự lây nhiễm biến mất, xuất phát từ $k$ người, là $D_1 + \dots + D_k$, và xuất phát từ một người thì nó là @eq:epst-sis-mean (@prop:epst-sis-exact).
- Với $0 < \lambda < 1$, $E_1 \tau_n \to \lambda^{-1} \ln(1/(1 - \lambda))$. Với $\lambda > 1$, $\frac1n \ln E_1 \tau_n \to \kappa(\lambda) = \ln \lambda - 1 + 1/\lambda > 0$ (@thm:epst-sis).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n$ | số người dễ nhiễm lúc đầu | @sec:epst-sellke |
| $m$ | số người đã nhiễm lúc đầu | @sec:epst-sellke |
| $\lambda$ | $n$ lần tốc độ tiếp xúc của mỗi cặp; trong @sec:epst-sis là tốc độ của xích SIS | @sec:epst-sellke |
| $L$ | phân phối của thời gian lây nhiễm; trong @sec:epst-kurtz là một tập các bước nhảy và một hằng số Lipschitz | @sec:epst-sellke |
| $I$ | một thời gian lây nhiễm, và số $I(t)$ người đang lây nhiễm | @sec:epst-sellke |
| $\varphi$ | biến đổi Laplace $\theta \mapsto E e^{-\theta I}$ | @sec:epst-sellke |
| $R_0$ | số sinh sản cơ bản $\lambda E I$ | @sec:epst-sellke |
| $\tau$ | khi có chỉ số, một thời điểm ngẫu nhiên | @sec:epst-sellke |
| $T$ | quy mô cuối cùng, không kể các ca đầu tiên | @sec:epst-sellke |
| $Q_{(k)}$ | các ngưỡng theo thứ tự tăng | @sec:epst-sellke |
| $W_k$ | tổng $I_1 + \dots + I_k$ | @sec:epst-sellke |
| $A$ | áp lực | @sec:epst-sellke |
| $P_k$ | xác suất $P(T = k)$ | @sec:epst-exact-law |
| $\theta_\ell$ | điểm $\lambda (n - \ell)/n$ | @sec:epst-exact-law |
| $\xi$ | một biến có phân phối số con, Poisson hỗn hợp với trung bình $\lambda I$ | @sec:epst-threshold |
| $N_m$ | tổng số con cháu của quá trình phân nhánh có $m$ cá thể gốc | @sec:epst-threshold |
| $q$ | xác suất tuyệt chủng của quá trình phân nhánh | @sec:epst-threshold |
| $z$ | tỉ phần cuối cùng của một đợt bùng phát lớn | @sec:epst-threshold |
| $C_n(a)$ | số ngưỡng nhiều nhất bằng $a$ | @sec:epst-threshold |
| $\mu$ | giới hạn của $m_n/n$ | @sec:epst-final-size-clt |
| $\rho$ | tỉ phần $1 - z$ thoát được | @sec:epst-final-size-clt |
| $F$ | hàm $1 - e^{-a}$; trong @sec:epst-kurtz là một tập hữu hạn | @sec:epst-final-size-clt |
| $\sigma^2$ | phương sai của giới hạn chuẩn | @sec:epst-final-size-clt |
| $X_n$, $x_n$ | một xích phụ thuộc mật độ và mật độ $X_n/n$ của nó | @sec:epst-kurtz |
| $\beta_\ell$ | tốc độ của bước nhảy $\ell$, chia cho $n$ | @sec:epst-kurtz |
| $b$ | độ trôi; trong @sec:epst-sis, khi có chỉ số, là một tốc độ lây nhiễm | @sec:epst-kurtz |
| $\Delta_n(t)$ | khoảng cách $\lvert x_n(t) - x(t) \rvert$ | @sec:epst-kurtz |
| $E_k$ | trung bình khi xuất phát từ $I(0) = k$ | @sec:epst-sis |
| $D_i$ | một số hạng của thời gian trung bình trong @prop:epst-sis-exact | @sec:epst-sis |
| $\kappa(\lambda)$ | giới hạn $\ln \lambda - 1 + 1/\lambda$ | @sec:epst-sis |
