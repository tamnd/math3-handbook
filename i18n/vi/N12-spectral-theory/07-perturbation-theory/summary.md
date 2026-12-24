---
title: "Tóm tắt"
source: content/N12-spectral-theory/07-perturbation-theory/summary.md
source_hash: "c04cba04"
translator: agent
reviewed_by: ""
---

- $B$ là $A$-bị chặn nếu $\lVert B x \rVert \le a \lVert A x \rVert + b \lVert x \rVert$; cận tương đối là giới hạn của $\lVert B (A - i\mu)^{-1} \rVert$ (@prop:krel-relative-resolvent).
- Kato-Rellich: một nhiễu loạn đối xứng có cận tương đối nhỏ hơn $1$ giữ nguyên tính tự liên hợp, miền xác định, các lõi và tính bị chặn dưới (@thm:krel-kato-rellich). Vậy $-\Delta + V$ với $V \in L^2(\mathbb{R}^3) + L^\infty(\mathbb{R}^3)$, trong đó có hiđrô, tự liên hợp trên $H^2$ (@thm:krel-kato).
- KLMN: một cận theo dạng nhỏ hơn $1$ cho một toán tử tự liên hợp bị chặn dưới (@thm:krel-klmn). Cùng với bất đẳng thức Hardy, nó định nghĩa $-\Delta - c/|x|^2$ với $c < \frac14$ (@thm:krel-hardy); tương tác điểm là một tổng dạng (@prop:krel-delta).
- Các phép chiếu Riesz tách riêng phần phổ nằm bên trong một đường tròn (@prop:krel-riesz-projection), và các trị riêng cô lập có bội hữu hạn là ổn định (@thm:krel-stability).
- Trong một họ giải tích kiểu (A), các trị riêng đơn cô lập là giải tích (@thm:krel-rellich), với các hệ số Rayleigh-Schrödinger của @prop:krel-rayleigh-schrodinger và đạo hàm của @prop:krel-hellmann-feynman. Sự ghép cặp làm các trị riêng tránh cắt nhau (@ex:krel-crossing).
- Chuỗi của dao động tử phi điều hòa có bán kính $0$ nhưng là tiệm cận (@eq:krel-anharmonic-series, @eq:krel-bender-wu).
- Giới hạn mạnh của giải thức không thể thêm phổ, giới hạn theo chuẩn của giải thức cũng không thể bớt phổ (@thm:krel-spectral-continuity); hội tụ trên một lõi cho hội tụ mạnh của giải thức (@eq:krel-core-test, @ex:krel-boxes).
- Cơ sở Hermite cho các ma trận chính xác và các trạng thái cơ bản; công thức truy hồi Bender-Wu cho chuỗi một cách chính xác (@alg:krel-hermite-matrix, @alg:krel-bender-wu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c(\mu)$ | chuẩn của $B (A - i \mu)^{-1}$ | @sec:krel-relative |
| $H_\alpha$ | tương tác điểm $-\frac{d^2}{dx^2} + \alpha \delta$ | @sec:krel-klmn |
| $P_\Gamma$ | phép chiếu Riesz của một đường tròn $\Gamma$ | @sec:krel-riesz |
| $T(\beta)$ | một họ giải tích kiểu (A) | @sec:krel-analytic |
| $E_k$ | hệ số thứ $k$ của chuỗi Rayleigh-Schrödinger | @sec:krel-analytic |
| $H_{osc}$ | dao động tử $-\frac{d^2}{dx^2} + x^2$ | @sec:krel-anharmonic |
| $H(\beta)$ | dao động tử phi điều hòa $-\frac{d^2}{dx^2} + x^2 + \beta x^4$ | @sec:krel-anharmonic |
| $H_L$ | toán tử Laplace Dirichlet của $(-L, L)$ cộng với $-1$ ở ngoài | @sec:krel-convergence |
