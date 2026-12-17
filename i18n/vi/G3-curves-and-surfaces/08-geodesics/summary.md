---
title: Tóm tắt
source: content/G3-curves-and-surfaces/08-geodesics/summary.md
source_hash: "c9d7e04b"
translator: agent
reviewed_by: ""
---

- Đạo hàm hiệp biến $D\mathbf{w}/dt$ của một trường tiếp xúc dọc theo một đường cong là phần tiếp xúc của $\mathbf{w}'$ (@def:geo-covariant-derivative). Trong một bản đồ nó chỉ cần các ký hiệu Christoffel, nên nó là nội tại (@thm:geo-covariant-intrinsic). Một trường có $D\mathbf{w}/dt = \mathbf{0}$ là song song, và phép vận chuyển song song dọc theo một đường cong là một phép đẳng cự tuyến tính giữa các mặt phẳng tiếp xúc (@def:geo-parallel-transport, @thm:geo-transport-isometry). Quanh một vĩ tuyến nó quay mỗi vectơ một góc $-2\pi\sin v_0$ (@ex:geo-transport-latitude).
- Vectơ độ cong của một đường cong tốc độ đơn vị trên một mặt tách thành $\kappa\mathbf{n} = k_n\mathbf{N} + \kappa_g\,\mathbf{N} \times \mathbf{T}$ (@thm:geo-curvature-split). Độ cong trắc địa $\kappa_g$ là nội tại (@def:geo-geodesic-curvature), và trong một bản đồ trực giao công thức Liouville cho giá trị của nó (@thm:geo-liouville).
- Một đường trắc địa là một đường cong có $D\boldsymbol{\gamma}'/dt = \mathbf{0}$ (@def:geo-geodesic). Nó có tốc độ không đổi và $\kappa_g = 0$ (@prop:geo-constant-speed). Trong một bản đồ nó là nghiệm của phương trình đường trắc địa @eq:geo-equations (@prop:geo-equations). Với mỗi điểm và mỗi vận tốc có duy nhất một đường trắc địa cực đại, và nó phụ thuộc trơn vào dữ kiện của nó (@thm:geo-existence). Các đường trắc địa của mặt cầu là các đường tròn lớn, và các đường trắc địa của mặt trụ là các đường đinh ốc, đường tròn và đường thẳng (@prop:geo-sphere, @prop:geo-cylinder).
- Trên một mặt tròn xoay, $r\cos\theta$ không đổi dọc theo mỗi đường trắc địa tốc độ đơn vị (@thm:geo-clairaut). Điều này giữ đường trắc địa trong miền $r \ge \lvert c \rvert$ và đưa phương trình của nó về một cầu phương. Trên mặt xuyến nó chia các đường trắc địa thành những đường quấn qua lỗ và những đường dao động trên phần ngoài.
- Ánh xạ mũ $\exp_{\mathbf{p}}(\mathbf{w}) = \boldsymbol{\gamma}_{\mathbf{w}}(1)$ là một vi phôi từ một đĩa nhỏ của $T_{\mathbf{p}}S$ lên một lân cận chuẩn tắc (@def:geo-exponential-map, @thm:geo-exp-diffeo). Tọa độ cực trắc địa có $E = 1$ và $F = 0$, theo bổ đề Gauss (@def:geo-polar-coordinates, @thm:geo-gauss-lemma).
- Trong một lân cận chuẩn tắc, các đường trắc địa xuyên tâm là những đường cong ngắn nhất duy nhất (@thm:geo-locally-shortest). Biến phân bậc nhất của độ dài cho thấy mỗi đường cong ngắn nhất có tốc độ không đổi là một đường trắc địa (@thm:geo-first-variation, @prop:geo-shortest-is-geodesic).
- Trong tọa độ cực, $g = \sqrt{G}$ là nghiệm của phương trình Jacobi $g_{\rho\rho} + Kg = 0$ với $g(0) = 0$ và $g_\rho(0) = 1$ (@thm:geo-jacobi-polar). Vì vậy đường tròn trắc địa bán kính $r$ có độ dài $2\pi r - \frac{\pi}{3}K(\mathbf{p})r^3 + O(r^4)$ (@thm:geo-circumference), và một mặt có $K = 0$ đẳng cự địa phương với mặt phẳng (@cor:geo-flat).
- Phương pháp Runge-Kutta tính các đường trắc địa và phép vận chuyển song song, và phương pháp Newton áp dụng cho vận tốc ban đầu tìm một đường trắc địa giữa hai điểm (@alg:geo-integrate, @alg:geo-shooting, @alg:geo-transport).
