---
title: Tóm tắt
source: content/N2-multivariable-calculus/03-curves/summary.md
source_hash: "e2d0e29c"
translator: agent
reviewed_by: ""
---

- Một đường cong tham số hóa là một ánh xạ liên tục $\boldsymbol{\gamma}$ từ một khoảng vào $\mathbb{R}^n$. Vận tốc $\boldsymbol{\gamma}'$ của nó là đạo hàm theo từng tọa độ, và tốc độ của nó là $\lVert \boldsymbol{\gamma}' \rVert$ (@def:parametrized-curve, @def:cur-velocity). Một đường cong lớp $C^1$ là chính quy nếu vận tốc của nó không bao giờ bằng $\mathbf{0}$ (@def:regular-curve).
- Độ dài cung $L(\boldsymbol{\gamma})$ là cận trên đúng của độ dài các đường gấp khúc nội tiếp (@def:arc-length). Làm mịn phân hoạch làm đường gấp khúc dài hơn, và độ dài cộng được trên các khoảng kề nhau (@prop:cur-length-additive).
- Một đường cong lớp $C^1$ có độ dài $\int_a^b \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ (@thm:arc-length-integral). Chứng minh dùng $\lVert \int \mathbf{f} \rVert \le \int \lVert \mathbf{f} \rVert$ (@lem:cur-integral-norm) và tính liên tục đều của $\boldsymbol{\gamma}'$. Một đường cong liên tục như $(t, t\sin(1/t))$ có thể có độ dài vô hạn (@ex:cur-non-rectifiable).
- Các đường gấp khúc nội tiếp với $m$ bước bằng nhau có sai số cấp $h^2$, và công thức Simpson áp dụng cho tốc độ có sai số cấp $h^4$ (@alg:arc-length).
- Một phép tham số hóa lại không làm thay đổi độ dài (@prop:cur-length-invariant). Mỗi đường cong chính quy có một tham số hóa lại theo độ dài cung, với tốc độ đơn vị (@thm:arc-length-parametrization).
- Độ cong của một đường cong tốc độ đơn vị là $\kappa = \lVert \mathbf{T}' \rVert$ (@def:curvature). Với tham số bất kỳ, $\kappa = \lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert / \lVert \boldsymbol{\gamma}' \rVert^3$, và trong mặt phẳng $\kappa = |x'y'' - y'x''| / (x'^2 + y'^2)^{3/2}$ (@prop:curvature-plane-formula). Một đường tròn bán kính $r$ có độ cong $1/r$.
- Đường tròn mật tiếp có bán kính $1/\kappa$ và tâm nằm trên pháp tuyến, về phía mà đường cong uốn tới (@def:osculating-circle).
- Một đường cong trong không gian với $\kappa > 0$ có hệ khung Frenet $\mathbf{T}, \mathbf{N}, \mathbf{B}$ (@def:frenet-frame) và độ xoắn $\tau$ với $\mathbf{B}' = -\tau\mathbf{N}$ (@def:torsion). Các phương trình Frenet là $\mathbf{T}' = \kappa\mathbf{N}$, $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$ và $\mathbf{B}' = -\tau\mathbf{N}$ (@thm:frenet-equations). Một đường đinh ốc có độ cong và độ xoắn không đổi, và một đường cong với $\tau = 0$ nằm trong một mặt phẳng (@prop:cur-torsion-zero-planar).
- Điểm $(\cos t, \sin t)$ di chuyển với tốc độ đơn vị, nên cung từ $(1, 0)$ đến $(\cos\theta, \sin\theta)$ có độ dài $\theta$, và đường tròn đơn vị có chu vi $2\pi$ (@prop:circle-arc-length).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ell(\boldsymbol{\gamma}, P)$ | độ dài của đường gấp khúc nội tiếp một đường cong có các đỉnh tại các điểm của một phân hoạch $P$ | @sec:cur-arc-length |
| $L(\boldsymbol{\gamma})$ | độ dài cung của một đường cong, cận trên đúng của độ dài các đường gấp khúc nội tiếp nó | @sec:cur-arc-length |
| $\kappa(s)$ | độ cong của một đường cong tại tham số $s$ | @sec:cur-curvature |
| $\mathbf{T}(s)$ | vectơ tiếp tuyến đơn vị của một đường cong chính quy | @sec:cur-frenet |
| $\mathbf{N}(s)$ | vectơ pháp tuyến chính của một đường cong có độ cong dương | @sec:cur-frenet |
| $\mathbf{B}(s)$ | vectơ trùng pháp tuyến của một đường cong trong không gian, tích có hướng của $\mathbf{T}$ và $\mathbf{N}$ | @sec:cur-frenet |
| $\tau(s)$ | độ xoắn của một đường cong trong không gian tại tham số $s$ | @sec:cur-frenet |
