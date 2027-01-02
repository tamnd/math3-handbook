---
title: "Bộ điều chỉnh tuyến tính bậc hai và phương trình Riccati"
source: content/C24-control-theory/06-linear-quadratic-regulator/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chương 4 đã đặt các nghiệm của một vòng kín vào nơi ta muốn, nhưng chương đó không nói ta nên muốn đặt chúng ở đâu. Các nghiệm nhanh đưa trạng thái trở về nhanh và cần các lực lớn. Chương này đặt một chi phí cho cả hai điều, và tìm luật điều khiển có tổng chi phí nhỏ nhất. Với một hệ tuyến tính và một chi phí bậc hai, luật điều khiển tốt nhất là một phản hồi tuyến tính $u = Kx$, và $K$ đến từ một phương trình ma trận của Riccati.

::: figure fig:lqrg-tradeoff {fig=c24-lqrg-tradeoff width=0.95}
Bộ tích phân kép $x'' = u$ xuất phát từ $x(0) = 1$ ở trạng thái đứng yên, với luật điều khiển tối ưu cho chi phí $\int_0^\infty (x^2 + \rho u^2) \, dt$. (a) Vị trí $x(t)$ với $\rho = 100$, $1$ và $0.01$. (b) Lực $u(t)$ với cùng ba chi phí đó. Một lực rẻ hơn đưa vật về vị trí gốc sớm hơn và đẩy mạnh hơn nhiều lúc đầu. Trong (b), đường nét đứt cho $\rho = 100$ bắt đầu tại $-0.1$ và nằm gần như trên trục.
:::

Trước hết chương này giải bài toán trên một khoảng hữu hạn bằng cách đưa về bình phương đủ, và chỉ ra rằng phương trình Riccati thực chất là một hệ tuyến tính được che giấu. Trên một khoảng vô hạn, chương tìm ra phương trình Riccati đại số, nghiệm nhỏ nhất và nghiệm ổn định hóa của nó, và ma trận Hamilton cho nghiệm thứ hai bằng đại số tuyến tính. Phương pháp Kleinman giải phương trình này bằng một dãy các phương trình Lyapunov, và nó hội tụ như phương pháp Newton. Luật điều khiển tối ưu chịu được một sai số lớn trong độ lợi. Chương kết thúc với thời gian rời rạc, với ánh xạ Riccati và với phương pháp hạ gradient trên chính độ lợi, tức là phương pháp học một luật điều khiển từ dữ liệu.

## Mục tiêu

Sau chương này bạn có thể:

- giải một bài toán tuyến tính bậc hai trên một khoảng hữu hạn bằng phương trình Riccati ma trận, và chứng minh rằng luật điều khiển phản hồi là điều khiển tối ưu duy nhất;
- tìm luật điều khiển tối ưu trên một khoảng vô hạn, và quyết định bằng tính ổn định hóa được và tính phát hiện được xem nó có làm ổn định hay không;
- tính nghiệm ổn định hóa của phương trình Riccati đại số từ không gian con ổn định của ma trận Hamilton, và bằng phương pháp Kleinman;
- chứng minh rằng luật điều khiển tối ưu giữ vòng kín ổn định khi độ lợi được nhân với một hệ số bất kỳ lớn hơn $\tfrac12$;
- giải bài toán rời rạc bằng ánh xạ Riccati, và giải thích vì sao phương pháp hạ gradient trên độ lợi hội tụ mặc dù chi phí không lồi.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ điều khiển, các điều khiển chấp nhận được và nghiệm của chúng (@def:fbck-admissible, @def:fbck-solution, @thm:fbck-caratheodory), các hệ tuyến tính với hệ số khả tích (@prop:fbck-linear), phép lấy mẫu (@prop:fbck-sampling), ma trận Hurwitz (@def:fbck-hurwitz) và tiêu chuẩn Routh-Hurwitz (@thm:fbck-routh). Từ Chương 3 bạn cần tính quan sát được (@def:obsv-observable, @thm:obsv-kalman), hạt nhân của các ma trận quan sát (@eq:obsv-kernels) và tính phát hiện được (@def:obsv-detectable, @thm:obsv-detectable). Từ Chương 4 bạn cần tính ổn định hóa được (@def:stbz-stabilizable, @thm:stbz-stabilizable), bộ tích phân kép (@ex:stbz-double-integrator), công thức Ackermann (@thm:stbz-ackermann) và cây chổi trên chiếc xe (@eq:stbz-cart, @ex:stbz-cart-gains). Từ N4 bạn cần nghiệm cực đại và hiện tượng bùng nổ (@thm:exu-maximal, @thm:exu-blowup, @prop:exu-c1-lipschitz) và phương trình Lyapunov (@thm:lyap-equation). Từ A2 bạn cần các không gian riêng suy rộng (@def:jor-generalized-eigenspace, @thm:jor-decomposition), hàm mũ của một ma trận và giới hạn của nó (@cor:jor-stability), phương trình Sylvester (@cor:tp-sylvester) và căn bậc hai của các toán tử dương (@thm:spec-square-root). Bạn cũng cần công thức Gelfand cho bán kính phổ (@thm:man-gelfand). Từ C4 bạn cần bất đẳng thức Polyak-Łojasiewicz ([[polyak-lojasiewicz-inequality|bất đẳng thức Polyak-Łojasiewicz]]).
