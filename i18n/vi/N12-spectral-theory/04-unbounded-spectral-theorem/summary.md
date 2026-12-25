---
title: "Tóm tắt"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/summary.md
source_hash: "c2767909"
translator: agent
reviewed_by: ""
---

- $-\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$ là nhân tử $4\pi^2 \xi^2$ của phép biến đổi. Nó không bị chặn, có phổ $[0, \infty)$ và không có trị riêng, và các phép chiếu phổ của nó là các nhân tử $\chi_\Omega(4\pi^2 \xi^2)$ (@eq:spub-laplacian-projections).
- Một hàm Borel không bị chặn $f$ có một tích phân theo một độ đo giá trị phép chiếu, trên miền xác định trù mật $D_f$ gồm các vectơ với $\int |f|^2 \, d\mu_x < \infty$. Tích phân này đóng và chuẩn tắc, với toán tử liên hợp $\int \bar f \, dE$, và nó tự liên hợp khi $f$ thực (@prop:spub-integral). Nói chung, tổng và tích chỉ cho các mở rộng.
- Định lý phổ: mọi toán tử tự liên hợp $A$ là $\int \lambda \, dE(\lambda)$ với đúng một độ đo giá trị phép chiếu $E$ trên $\mathbb{R}$ (@thm:spub-spectral). Phép chứng minh chuyển độ đo của phép biến đổi Cayley unita từ đường tròn sang đường thẳng, và điểm $1$ không mang khối lượng (@lem:spub-image).
- Phép tính hàm $f(A) = \int f \, dE$ được định nghĩa với mọi hàm Borel $f$ (@def:spub-functional-calculus). Trên một không gian khả li, $A$ tương đương unita với một phép nhân với một hàm thực (@thm:spub-multiplication-form). Phổ là giá của $E$ và là miền giá trị cốt yếu của hàm đó, và các trị riêng là các nguyên tử của $E$ (@prop:spub-spectrum-support).
- Các toán tử tự liên hợp giao hoán mạnh khi các phép chiếu phổ của chúng giao hoán, tương đương với việc các giải thức của chúng giao hoán (@def:spub-strongly-commuting, @prop:spub-commuting-resolvents). Một họ hữu hạn các toán tử như vậy có một độ đo giá trị phép chiếu đồng thời trên $\mathbb{R}^n$ và một dạng nhân đồng thời (@thm:spub-joint). Sự giao hoán trên một lõi bất biến chung là không đủ (@exr:spub-nelson).
- $-\Delta$ trên $\mathbb{R}^n$ có phổ liên tục tuyệt đối thuần túy $[0, \infty)$, và $f(-\Delta)$ là nhân tử $f(4\pi^2 |\xi|^2)$ (@prop:spub-laplacian). Độ đo phổ của $e^{-\pi x^2}$ có mật độ $e^{-\lambda/2\pi}/(2\pi\sqrt\lambda)$ và khối lượng $\frac{1}{\sqrt 2}$ (@ex:spub-gaussian). Phép biến đổi sin chéo hóa toán tử Dirichlet trên nửa đường thẳng, và dao động tử có cơ sở Hermite và các trị riêng $2\pi(2n + 1)$ (@prop:spub-oscillator).
- Một toán tử tự liên hợp có giải thức compact khi và chỉ khi nó có một cơ sở trực chuẩn gồm các vectơ riêng với các trị riêng có bội hữu hạn và dần ra vô cùng (@def:spub-compact-resolvent, @thm:spub-compact-resolvent). Các toán tử Dirichlet và tuần hoàn trên một khoảng là các ví dụ (@ex:spub-dirichlet-interval, @ex:spub-periodic), và nhân nhiệt của toán tử Dirichlet trên $[0, \pi]$ là một chuỗi sin (@ex:spub-heat-interval).
- Trên một hộp tuần hoàn, phép biến đổi Fourier nhanh tính $f(-\frac{d^2}{dx^2})$ (@alg:spub-fft-calculus), và hộp tính sự tuần hoàn hóa của đáp số trên đường thẳng (@eq:spub-periodization). Mở rộng lẻ đưa toán tử Dirichlet trên một khoảng về trường hợp hộp (@alg:spub-sine-calculus).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D_f$ | miền xác định của tích phân của một hàm Borel $f$ theo một độ đo giá trị phép chiếu | @sec:spub-integrals |
| $E(\Omega)$ | phép chiếu phổ của một toán tử tự liên hợp cho tập Borel $\Omega$ | @sec:spub-theorem |
| $f(A)$ | phép tính hàm của một toán tử tự liên hợp $A$ áp dụng cho một hàm Borel $f$ | @sec:spub-multiplication |
| $A_D^{+}$ | toán tử Dirichlet $-\frac{d^2}{dx^2}$ trên nửa đường thẳng, với $u(0) = 0$ | @sec:spub-examples |
| $\Delta_{\mathrm{per}}$ | toán tử Laplace tuần hoàn $\frac{d^2}{dx^2}$ trên $[0, 1]$ | @sec:spub-compact-resolvent |
| $A_L$ | toán tử $-\frac{d^2}{dx^2}$ trên một hộp tuần hoàn có độ dài $L$ | @sec:spub-computing |
