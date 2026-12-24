---
title: "Tóm tắt"
source: content/C4-optimization/12-nonconvex/summary.md
source_hash: "11393ee9"
translator: agent
reviewed_by: ""
---

- Không có tính lồi, một điểm tới hạn không nhất thiết là một cực tiểu. Phương pháp hạ gradient với bước $1/L$ trên một hàm L-trơn bị chặn dưới đạt một điểm ε-dừng trong vòng $2L(f(x_0) - f_{\inf})/\varepsilon^2$ bước, và không phương pháp bậc nhất nào cải thiện được bậc $1/\varepsilon^2$. Các điểm giới hạn của các điểm lặp là tới hạn (@def:ncvx-eps-stationary, @thm:ncvx-gd-stationary, @alg:ncvx-gd-stationary, @prop:ncvx-limit-points).
- Bất đẳng thức PL $\frac12 \lVert \nabla f(x) \rVert^2 \ge \mu (f(x) - f_{\inf})$ đúng với các hàm lồi mạnh, với một số hàm không lồi như $x^2 + 3\sin^2 x$, và với bình phương tối thiểu có hạng bất kỳ với $\mu = \sigma_r^2$. Dưới bất đẳng thức này phương pháp hạ gradient hội tụ tuyến tính tới một điểm cực tiểu toàn cục. Bất đẳng thức Łojasiewicz là dạng địa phương của nó cho các hàm giải tích (@def:ncvx-pl, @prop:ncvx-strongly-convex-pl, @prop:ncvx-pl-example, @thm:ncvx-pl-linear, @prop:ncvx-least-squares-pl).
- Một điểm dừng bậc hai có gradient bằng không và ma trận Hesse nửa xác định dương. Tại một điểm yên ngựa ngặt, ma trận Hesse có một trị riêng âm. Trên $\frac12 x^2 - \frac12 y^2 + \frac14 y^4$, đa tạp ổn định của điểm yên ngựa là đường thẳng $y = 0$, và thời gian ở gần điểm yên ngựa tăng như $\log(1/\delta)$ (@def:ncvx-second-order-stationary, @def:ncvx-strict-saddle, @prop:ncvx-saddle-example).
- Phương pháp hạ gradient với bước nhỏ hơn $1/L$ chỉ hội tụ tới một điểm yên ngựa ngặt từ một tập điểm xuất phát có độ đo không. Phương pháp hạ gradient có nhiễu loạn tìm được một điểm ε-dừng bậc hai trong $O(L(f(x_0) - f_{\inf})/\varepsilon^2)$ bước, sai khác các thừa số lôgarit. Phương pháp Newton bị hút về các điểm yên ngựa (@thm:ncvx-saddle-measure-zero, @alg:ncvx-perturbed, @thm:ncvx-perturbed, @prop:ncvx-newton-saddle).
- Quyết định một điểm có phải là điểm cực tiểu địa phương hay không là NP-khó. Tìm cực tiểu toàn cục của một hàm L-Lipschitz với sai số không quá $\varepsilon$ cần ít nhất $L(b - a)/(2\varepsilon)$ lần tính giá trị theo một biến, và thuật toán Piyavskii cần nhiều nhất $L(b - a)/\varepsilon + 1$ lần. Theo $n$ biến, việc này cần khoảng $(L/(2\varepsilon))^n$ lần. Nhánh và cận dùng các nới lỏng làm cận (@thm:ncvx-local-min-hard, @def:ncvx-piyavskii, @alg:ncvx-piyavskii, @prop:ncvx-piyavskii-count, @prop:ncvx-lower-bound-dimension, @alg:ncvx-branch-bound).
- Trên một hàm lành tính, mọi điểm cực tiểu địa phương đều là toàn cục và các điểm tới hạn còn lại là các điểm yên ngựa ngặt. Thương Rayleigh trên mặt cầu là lành tính, phương pháp lũy thừa là phương pháp tăng gradient trên nó, và các thành phần chính và phân tích nhân tử $UV^{\mathsf T}$ không có cực tiểu địa phương xấu (@def:ncvx-benign, @thm:ncvx-rayleigh-landscape, @alg:ncvx-power, @prop:ncvx-baldi-hornik).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varepsilon$ | một dung sai $\varepsilon > 0$, cho chuẩn của gradient hoặc cho giá trị của $f$ | @sec:ncvx-stationary |
| $L$ | một hằng số Lipschitz, của gradient của $f$, hoặc của chính $f$ đối với một phương pháp toàn cục | @sec:ncvx-stationary |
| $\mu$ | hằng số $\mu > 0$ của bất đẳng thức Polyak-Łojasiewicz | @sec:ncvx-pl |
| $\theta$ | số mũ $\theta$ trong $[1/2, 1)$ của bất đẳng thức Łojasiewicz | @sec:ncvx-pl |
| $\lambda_{\min}(\cdot)$ | trị riêng nhỏ nhất của một ma trận đối xứng | @sec:ncvx-saddles |
| $\rho$ | hằng số Lipschitz $\rho$ của ma trận Hesse của $f$ | @sec:ncvx-escape |
| $\ell_k$ | cận dưới răng cưa $\ell_k$ của thuật toán Piyavskii sau $k$ lần tính giá trị | @sec:ncvx-hard |
| $\lambda_i$ | trị riêng lớn thứ $i$ của một ma trận đối xứng | @sec:ncvx-benign |
