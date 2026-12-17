---
title: Tóm tắt
source: content/G3-curves-and-surfaces/06-gauss-curvature/summary.md
source_hash: "acbd4507"
translator: agent
reviewed_by: ""
---

- Độ cong Gauss là $K = \det W_{\mathbf{p}} = k_1k_2$ và độ cong trung bình là $H = \frac12\operatorname{tr} W_{\mathbf{p}} = \frac12(k_1 + k_2)$ (@def:gcv-gauss-curvature, @def:gcv-mean-curvature). Trong một bản đồ $K = (eg - f^2)/(EG - F^2)$ và $H = (eG - 2fF + gE)/(2(EG - F^2))$ (@thm:gcv-formulas). Dấu của $K$ không phụ thuộc vào pháp tuyến, và các độ cong chính là $H \pm \sqrt{H^2 - K}$ (@prop:gcv-principal-from-kh).
- Một đồ thị $z = h(u, v)$ có $K = (h_{uu}h_{vv} - h_{uv}^2)/w^4$ (@prop:gcv-graph). Ở nơi $K > 0$ mặt nằm về một phía của mặt phẳng tiếp xúc của nó, và ở nơi $K < 0$ nó cắt qua mặt phẳng đó (@thm:gcv-local-shape).
- Một mặt tròn xoay với đường cong sinh có tốc độ đơn vị có $K = -\varphi''/\varphi$ (@prop:gcv-revolution). Độ cong toàn phần $\iint K\,dA$ (@def:gcv-total-curvature) của một đới là $-2\pi(\varphi'(b) - \varphi'(a))$. Mặt cầu có $4\pi$, còn mặt xuyến có $4\pi$ ở nửa ngoài, $-4\pi$ ở nửa trong và $0$ trên toàn bộ (@prop:gcv-torus-total).
- $\mathbf{N}_u \times \mathbf{N}_v = K\,\mathbf{x}_u \times \mathbf{x}_v$ (@lem:gcv-normal-cross), nên $\lvert K(\mathbf{p}) \rvert$ là giới hạn của tỉ số giữa diện tích ảnh Gauss và diện tích của một miền nhỏ (@thm:gcv-area-ratio). Đây là định nghĩa của Gauss.
- Mỗi mặt compact có một điểm với $K > 0$ (@thm:gcv-compact-elliptic). Vậy không có mặt compact nào có $K \le 0$ tại mọi điểm, và không có mặt compact nào là mặt cực tiểu (@cor:gcv-no-compact-nonpositive, @cor:gcv-no-compact-minimal).
- Mặt song song $\mathbf{x} + t\mathbf{N}$ (@def:gcv-parallel-surface) có phần tử diện tích được nhân với $1 - 2Ht + Kt^2$ và các độ cong chính $k_i/(1 - tk_i)$ (@prop:gcv-parallel). Với một mặt compact, diện tích của mặt song song và thể tích của lớp là các đa thức theo $t$ với các hệ số $A$, $\iint H\,dA$ và $\iint K\,dA$, đó là công thức Steiner (@thm:gcv-steiner).
- Trên một lưới tam giác, khuyết góc $D_i = 2\pi - \sum\theta_j$ chia cho một phần ba diện tích các tam giác tại một đỉnh xấp xỉ $K$ (@def:gcv-angle-defect). Gradient của diện tích là công thức cotang (@prop:gcv-cotangent), và $\mathbf{L}_i/A_i$ xấp xỉ $2H\mathbf{N}$. Trên các lưới đều của mặt xuyến cả hai sai số giảm như $1/n^2$, nhưng trên các lưới không đều chúng không nhất thiết giảm tại từng đỉnh (@alg:gcv-discrete).
