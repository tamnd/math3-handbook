---
title: "Tóm tắt"
source: content/C4-optimization/07-acceleration/summary.md
source_hash: "83ee4119"
translator: agent
reviewed_by: ""
---

- Phương pháp quả cầu nặng cộng động lượng $\beta (x_k - x_{k-1})$ vào một bước gradient. Trên một hàm bậc hai với các trị riêng trong $[\mu, L]$, các sai số đi theo một hệ thức truy hồi tuyến tính theo từng cặp, và tốc độ là bán kính phổ của một ma trận $2n \times 2n$. Với $\alpha = 4/(\sqrt{L} + \sqrt{\mu})^2$ và $\beta = ((\sqrt{L} - \sqrt{\mu})/(\sqrt{L} + \sqrt{\mu}))^2$, mọi trị riêng đều có môđun $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. Trên một hàm lồi mạnh không phải bậc hai, cùng các tham số đó có thể làm phương pháp đi theo chu trình (@def:nest-heavy-ball, @alg:nest-heavy-ball, @thm:nest-heavy-ball-quadratic, @prop:nest-heavy-ball-fails).
- Một phương pháp bậc nhất đặt $x_k$ trong $x_0$ cộng với không gian sinh bởi các gradient nó đã thấy. Trên hàm xấu nhất ba đường chéo của Nesterov, mỗi gradient làm lộ thêm một tọa độ, nên $x_k$ bằng không sau tọa độ thứ $k$. Không phương pháp bậc nhất nào có thể làm tốt hơn cận $3L \lVert x_0 - x^* \rVert^2 / (32 (k + 1)^2)$ trên các hàm lồi $L$-trơn, hay hệ số $((\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1))^{2k}$ trên các hàm lồi mạnh (@def:nest-first-order-model, @prop:nest-worst-function, @alg:nest-worst, @prop:nest-krylov-zeros, @thm:nest-lower-convex, @thm:nest-lower-strong).
- Phương pháp Nesterov thực hiện bước gradient tại điểm mà động lượng đưa tới, với động lượng $(t_k - 1)/t_{k+1}$ và $t_{k+1} = (1 + \sqrt{1 + 4 t_k^2})/2$. Tốc độ $2L \lVert x_0 - x^* \rVert^2 / (k + 1)^2$ của nó khớp với cận dưới, sai khác một hằng số. Chứng minh chỉ ra rằng một năng lượng không tăng, nhờ đẳng thức $t_{k+1}^2 - t_{k+1} = t_k^2$. Các giá trị $f(x_k)$ không nhất thiết giảm (@def:nest-accelerated, @prop:nest-t-sequence, @alg:nest-agd, @thm:nest-convex-rate, @prop:nest-lyapunov, @prop:nest-not-monotone).
- Với một hàm $\mu$-lồi mạnh, động lượng hằng $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ cho tốc độ $(1 - 1/\sqrt{\kappa})^k$, tức là khoảng $\sqrt{\kappa} \log(1/\varepsilon)$ bước thay vì $\kappa \log(1/\varepsilon)$. (@alg:nest-agd-strong, @thm:nest-strong-rate).
- Khởi động lại động lượng khi $f$ tăng sẽ loại bỏ các gợn sóng của phương pháp. Khởi động lại sau mỗi $K$ bước với $K + 1 \ge \sqrt{8 \kappa}$ làm giảm một nửa khoảng cách giá trị trong mỗi chu kỳ, nên phương pháp cho hàm lồi trở thành tuyến tính. Tăng tốc nhạy với sai số trong gradient, và khi bước tiến về không, phương pháp đi theo $\ddot x + (3/t) \dot x + \nabla f(x) = 0$ (@def:nest-restart, @alg:nest-restart, @prop:nest-restart-linear, @prop:nest-ode).
- Trên một hàm bậc hai, mọi phương pháp bậc nhất áp dụng một đa thức của ma trận lên sai số ban đầu. Đa thức Chebyshev đã co giãn cho hệ số $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ mỗi bước, phép lặp Chebyshev là một quả cầu nặng với các tham số thay đổi, và gradient liên hợp đạt tốc độ này mà không cần biết $\kappa$, nhưng chỉ trên các hàm bậc hai.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\beta$ | hệ số động lượng của phương pháp quả cầu nặng và của phương pháp Nesterov với động lượng hằng | @sec:nest-heavy-ball |
| $t_k$ | dãy của phương pháp Nesterov, $t_0 = 1$ và $t_{k+1} = (1 + \sqrt{1 + 4 t_k^2})/2$ | @sec:nest-method |
