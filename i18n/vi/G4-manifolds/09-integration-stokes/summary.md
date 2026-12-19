---
title: Tóm tắt
source: content/G4-manifolds/09-integration-stokes/summary.md
source_hash: "e252d2a8"
translator: agent
reviewed_by: ""
---

- Một định hướng của đa tạp là một cách chọn liên tục một định hướng của mỗi không gian tiếp xúc (@def:stk-orientation). Một tập bản đồ định hướng có các ánh xạ chuyển với định thức Jacobi dương (@def:stk-oriented-atlas). Các mặt cầu và các mặt xuyến định hướng được, còn dải Möbius mở thì không (@prop:stk-mobius), và $\mathbb{R}P^n$ định hướng được khi và chỉ khi $n$ lẻ (@prop:stk-projective).
- Một đa tạp định hướng được khi và chỉ khi nó có một dạng thể tích, tức là một $n$-dạng không bao giờ bằng $0$ (@thm:stk-volume-form-orientable). Mỗi đa tạp có một phủ kép định hướng $\widetilde{M}$, và phủ này định hướng được (@prop:stk-double-cover). Với $\mathbb{R}P^2$, phủ này là $S^2$. Biên của một đa tạp định hướng nhận định hướng có vectơ hướng ra ngoài đứng đầu (@def:stk-boundary-orientation).
- Một siêu mặt có pháp tuyến đơn vị liên tục là định hướng được, và mọi tập mức chính quy cũng vậy (@prop:stk-level-set-orientable). Mỗi siêu mặt compact của $\mathbb{R}^n$ đều định hướng được (@thm:stk-compact-hypersurface), nên $\mathbb{R}P^2$ và chai Klein không phải là siêu mặt của $\mathbb{R}^3$. Phép đếm $W(x)$ của @eq:stk-winding chứng minh định lý tách Jordan-Brouwer (@thm:stk-jordan-brouwer).
- Tích phân của một $n$-dạng có giá compact trên một đa tạp $n$ chiều định hướng là một tổng các tích phân trong bản đồ với một phân hoạch đơn vị (@def:stk-integral). Nó không phụ thuộc vào các lựa chọn, và đổi dấu khi đổi định hướng (@thm:stk-integral-well-defined). Một bản đồ bỏ sót một tập có độ đo không là đủ (@lem:stk-null-sets). Mặt cầu có diện tích $4\pi$, và mặt xuyến có diện tích $4\pi^2 Rr$.
- Định lý Stokes: $\int_M d\omega = \int_{\partial M} \omega$ với một $(n-1)$-dạng có giá compact trên một đa tạp có biên định hướng (@thm:stk-stokes). Một dạng khớp có tích phân $0$ trên một đa tạp compact không có biên (@prop:stk-exact-zero), và một đa tạp compact không có phép co rút trơn lên biên của nó (@prop:stk-no-retraction).
- Trong $\mathbb{R}^2$ và $\mathbb{R}^3$, định lý Stokes cho định lý Green, định lý divergence và định lý Stokes cổ điển (@prop:stk-green, @prop:stk-gauss, @prop:stk-classical-stokes).
- Một đa tạp Riemann định hướng có dạng thể tích $dV_g$ của @eq:stk-volume-chart. Độ phân kỳ của một trường vectơ được định nghĩa bởi $\mathcal{L}_X dV_g = (\operatorname{div} X) \, dV_g$ (@def:stk-divergence), và định lý divergence đúng (@thm:stk-divergence), cùng với các công thức Green (@prop:stk-green-identities). Nhóm $SO(3)$ có thể tích $16\sqrt{2}\pi^2$ với mêtric bất biến hai phía của nó.
- Trên một mặt, dạng liên thông của một khung thỏa mãn $d\theta = -K \, dA$ (@eq:stk-connection-curvature). Cùng với định lý Stokes, điều này cho định lý Gauss-Bonnet địa phương của G3.
- Trên máy tính, tích phân của các dạng là tổng các tích phân trong bản đồ với các công thức Gauss-Legendre (@alg:stk-integrate), và ta có thể so sánh hai vế của định lý Stokes (@alg:stk-stokes-check).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\widetilde{M}$ | phủ kép định hướng của một đa tạp $M$ | @sec:stk-volume-forms |
| $\int_M \omega$ | tích phân của một $n$-dạng có giá compact trên một đa tạp $n$ chiều định hướng | @sec:stk-integration |
| $dV_g$ | dạng thể tích Riemann của một đa tạp Riemann định hướng | @sec:stk-riemannian |
| $\operatorname{div} X$ | độ phân kỳ của một trường vectơ trên một đa tạp Riemann | @sec:stk-riemannian |
