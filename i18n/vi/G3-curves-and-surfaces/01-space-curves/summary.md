---
title: Tóm tắt
source: content/G3-curves-and-surfaces/01-space-curves/summary.md
source_hash: "c1fb4a39"
translator: agent
reviewed_by: ""
---

- Với một đường cong chính quy có tham số bất kỳ, $\mathbf{T} = \boldsymbol{\gamma}'/v$, $\mathbf{B}$ là vectơ đơn vị của $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$, $\kappa = \lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert/v^3$ và $\tau = \det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''')/\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2$ (@thm:scv-any-parameter, @alg:scv-frame).
- Hệ khung căng ra mặt phẳng mật tiếp, mặt phẳng pháp và mặt phẳng trực đạc (@def:scv-osculating-plane). Gần một điểm, $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)$ có các tọa độ $s - \kappa^2 s^3/6$, $\kappa s^2/2 + \kappa' s^3/6$ và $\kappa\tau s^3/6$ sai khác $O(s^4)$ (@prop:scv-canonical-form). Một đường cong với $\tau \ne 0$ cắt xuyên qua mặt phẳng mật tiếp của nó (@prop:scv-osculating-contact).
- Một phép dời hình là $\mathbf{x} \mapsto Q\mathbf{x} + \mathbf{b}$ với $Q$ trực giao, là phép dời hình thuận khi $\det Q = 1$ (@prop:scv-rigid-form, @def:scv-rigid-motion). Các phép dời hình giữ nguyên độ cong. Các phép dời hình thuận giữ nguyên độ xoắn, còn các phép dời hình nghịch đổi dấu nó (@prop:scv-invariance).
- Một hệ tuyến tính $X' = A(s)X + \mathbf{c}(s)$ với các hệ số liên tục có đúng một nghiệm trên toàn bộ khoảng với mỗi giá trị ban đầu, và các phép lặp Picard hội tụ đến nó (@thm:scv-linear-ode).
- Một hệ phản đối xứng giữ hệ khung trực chuẩn (@lem:scv-skew-orthonormal). Với $\kappa > 0$ thuộc lớp $C^1$ và $\tau$ liên tục, có một đường cong tốc độ đơn vị với độ cong và độ xoắn này, duy nhất sai khác một phép dời hình thuận (@thm:scv-fundamental). $\kappa$ và $\tau$ hằng cho một đường đinh ốc tròn (@cor:scv-helix-unique), còn các hàm tuần hoàn cho một đường cong lặp lại qua một phép dời hình (@cor:scv-periodic).
- Một đường cong với $\tau \ne 0$ nằm trên một mặt cầu đúng khi $\rho\tau + (\rho'\sigma)' = 0$ (@thm:scv-spherical). Nó là một đường đinh ốc tổng quát đúng khi $\tau/\kappa$ là hằng (@thm:scv-lancret). Các đường cong Bertrand có $a\kappa + b\tau = 1$ (@def:scv-bertrand-curve). Đường túc bế của một đường cong phẳng là đường cong gồm các tâm cong của nó, và đường cong ban đầu là một đường thân khai của nó (@prop:scv-evolute-centres).
- Phương pháp Runge-Kutta áp dụng cho điểm và hệ khung dựng lại một đường cong từ $\kappa$ và $\tau$ với sai số bậc $h^4$. Nếu không sửa, hệ khung trôi như $Lh^5$ (@alg:scv-rebuild).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa(s)$ | độ cong của một đường cong tại tham số $s$ | @sec:scv-any-parameter |
| $\tau(s)$ | độ xoắn của một đường cong trong không gian tại tham số $s$ | @sec:scv-any-parameter |
| $\mathbf{T}(s)$ | vectơ tiếp tuyến đơn vị của một đường cong chính quy | @sec:scv-any-parameter |
| $\mathbf{N}(s)$ | vectơ pháp tuyến chính của một đường cong có độ cong dương | @sec:scv-any-parameter |
| $\mathbf{B}(s)$ | vectơ trùng pháp tuyến của một đường cong trong không gian, tích có hướng của $\mathbf{T}$ và $\mathbf{N}$ | @sec:scv-any-parameter |
