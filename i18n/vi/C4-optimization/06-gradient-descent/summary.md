---
title: "Tóm tắt"
source: content/C4-optimization/06-gradient-descent/summary.md
source_hash: "79cdd47a"
translator: agent
reviewed_by: ""
---

- Phương pháp hạ gradient đi theo một hướng giảm, hướng ngược gradient, với một cỡ bước cố định, chính xác hoặc tìm bằng một phép tìm kiếm theo đường. Với một hàm $L$-trơn, một bước cố định $t$ hạ $f$ ít nhất $t(1 - Lt/2) \lVert \nabla f \rVert^2$, nên mọi bước trong $(0, 2/L)$ đều làm $f$ giảm, và $t = 1/L$ cho cận tốt nhất (@def:gdes-descent-direction, @def:gdes-step-size, @prop:gdes-one-step, @alg:gdes-fixed).
- Với một hàm lồi $L$-trơn và bước $1/L$, các điểm lặp không đi ra xa các điểm cực tiểu, và $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2 / (2k)$, một tốc độ dưới tuyến tính. Chứng minh cộng một bất đẳng thức một bước qua các bước, và tổng rút gọn lại. Khi không có tính lồi, bình phương gradient nhỏ nhất giảm như $1/k$ (@prop:gdes-monotone-distance, @thm:gdes-convex-rate, @thm:gdes-nonconvex-rate).
- Khi hàm lồi mạnh, khoảng cách giá trị giảm theo hệ số $1 - \mu/L$ ở mỗi bước. Bước là một ánh xạ co, bước cố định tốt nhất $2/(\mu + L)$ cho hệ số $(\kappa - 1)/(\kappa + 1)$ đối với khoảng cách, và khoảng $\kappa \log(1/\varepsilon)$ bước đạt tới dung sai $\varepsilon$ (@thm:gdes-strong-rate, @prop:gdes-contraction, @prop:gdes-optimal-step, @cor:gdes-iteration-count).
- Với bình phương tối thiểu, $L = \sigma_{\max}^2$ và $\mu = \sigma_{\min}^2$, nên số điều kiện của bài toán là bình phương số điều kiện của ma trận. Phương pháp hạ gradient là phép lặp Landweber, và trên một bài toán có điều kiện xấu với dữ liệu có nhiễu, việc dừng sớm cho một câu trả lời tốt hơn nghiệm đúng (@prop:gdes-least-squares-constants).
- Tìm kiếm theo đường chính xác trên một hàm bậc hai hạ khoảng cách giá trị theo hệ số $((\kappa - 1)/(\kappa + 1))^2$. Tìm kiếm quay lui với điều kiện Armijo tìm được một bước ít nhất $\min(t_0, \beta/L)$ và giữ các tốc độ hội tụ với $L$ thay bằng $L/\beta$, mà không cần biết $L$ (@prop:gdes-exact-line-search, @def:gdes-armijo, @alg:gdes-backtracking, @prop:gdes-armijo-step-bound, @thm:gdes-backtracking).
- Trên một tập lồi đóng, phương pháp gradient chiếu đưa mỗi bước trở lại tập bằng phép chiếu. Ánh xạ gradient thay chỗ cho gradient, và các tốc độ hội tụ của phương pháp không ràng buộc vẫn đúng. Phương pháp Frank-Wolfe chỉ cần cực tiểu hóa tuyến tính trên tập và có tốc độ $2LD^2/(k + 2)$ (@def:gdes-projected-gradient, @alg:gdes-projected, @def:gdes-gradient-mapping, @prop:gdes-gradient-mapping, @thm:gdes-projected-rate, @alg:gdes-frank-wolfe, @prop:gdes-frank-wolfe).
- Một gradient nhỏ chặn khoảng cách giá trị khi hàm lồi mạnh. Phép co giãn thay đổi $\kappa$, và các sai số làm tròn của một ánh xạ co không tích lũy. Phương pháp hạ theo tọa độ ngẫu nhiên trên một hàm bậc hai hạ kỳ vọng của khoảng cách giá trị theo hệ số $1 - \mu/(n L_{\max})$ ở mỗi bước, và một lượt quét tuần hoàn là một bước Gauss-Seidel (@alg:gdes-coordinate, @prop:gdes-coordinate).
- Phương pháp hạ gradient với bước cố định trên một hệ tuyến tính là phép lặp Richardson, và với tìm kiếm theo đường chính xác nó là phương pháp đường dốc nhất của C1. Phương pháp gradient liên hợp đạt hệ số $(\sqrt\kappa - 1)/(\sqrt\kappa + 1)$, hệ số mà Chương 7 đạt được cho các hàm lồi mạnh tổng quát.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa$ | số điều kiện $L/\mu$ của một hàm $L$-trơn, $\mu$-lồi mạnh | @sec:gdes-strong |
| $G_t(x)$ | ánh xạ gradient $(x - P_C(x - t \nabla f(x)))/t$ của phương pháp gradient chiếu | @sec:gdes-projected |
