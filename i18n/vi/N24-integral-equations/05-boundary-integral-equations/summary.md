---
title: "Tóm tắt"
source: content/N24-integral-equations/05-boundary-integral-equations/summary.md
source_hash: "7e4566ed"
translator: agent
reviewed_by: ""
---

Trong mọi khẳng định, $\Gamma$ là một đường cong kín lớp $C^2$ trong mặt phẳng, $n$ là pháp tuyến của đường cong, hướng ra khỏi miền trong $\Omega$, và $\Omega'$ là miền ngoài.

- Một hàm điều hòa trong $\Omega$ có đạo hàm theo pháp tuyến từ phía trong thì bằng $u = S_0(\partial_n u) - D(u|_\Gamma)$ trong $\Omega$, và vế phải bằng 0 trong $\Omega'$ (@thm:layr-representation).
- Tích phân của $\frac{\partial \Phi(x - y)}{\partial n(y)}$ theo $y \in \Gamma$ bằng $-1$ ở miền trong, $-\frac12$ trên $\Gamma$ và 0 ở miền ngoài (@lem:layr-gauss). Vậy $K1 = -\frac12$.
- Nhân $k(x, y)$ của $K$ liên tục trên $\Gamma \times \Gamma$ và có giá trị $-\frac{\kappa(x)}{4\pi}$ trên đường chéo (@lem:layr-kernel). Vậy $K$ là toán tử compact.
- Với $\varphi, \psi \in C(\Gamma)$, các giới hạn của $D\varphi$ tại $\Gamma$ là $K\varphi - \frac12\varphi$ từ phía trong và $K\varphi + \frac12\varphi$ từ phía ngoài (@thm:layr-double-jump). Với đạo hàm theo pháp tuyến của $S_0\psi$, các giới hạn là $K'\psi + \frac12\psi$ và $K'\psi - \frac12\psi$, còn bản thân $S_0\psi$ thì liên tục (@thm:layr-single-jump).
- Phương trình $(K - \frac12)\varphi = f$ có đúng một nghiệm với mỗi $f \in C(\Gamma)$, và $D\varphi$ giải bài toán Dirichlet trong $\Omega$ (@thm:layr-dirichlet). Với $N$ nút, phương trình này trở thành một hệ phương trình tuyến tính (@alg:layr-dirichlet).
- Phương trình $(K' + \frac12)\psi = g$ có nghiệm khi và chỉ khi $\int_\Gamma g \, ds = 0$, và $S_0\psi$ giải bài toán Neumann (@thm:layr-neumann).
- Nghiệm bị chặn của bài toán Dirichlet ngoài là $D\varphi + \int_\Gamma \varphi \, ds$, trong đó $(K + \frac12)\varphi + \int_\Gamma \varphi \, ds = f$ (@thm:layr-exterior). Bài toán Neumann ngoài có nghiệm bị chặn khi và chỉ khi $\int_\Gamma g \, ds = 0$ (@prop:layr-outer-neumann).
- Có đúng một mật độ $\psi_0$ có tổng điện tích 1 và có thế vị không đổi $V = \frac{1}{2\pi} \log \frac{1}{c(\Gamma)}$ trên $\Gamma$, và mật độ này dương. Phương trình $S_0\psi = 0$ trên $\Gamma$ chỉ có nghiệm 0 khi và chỉ khi $c(\Gamma) \ne 1$ (@thm:layr-equilibrium). Một đường tròn có $c(\Gamma) = r$, và một elip có $c(\Gamma) = \frac{a + b}{2}$ (@ex:layr-capacity-ellipse).
- Ta có $S_0K' = KS_0$, và $K'$ đối xứng đối với tích vô hướng $\int_\Gamma \varphi \, \overline{S_0\psi} \, ds$ trên các mật độ có tích phân bằng 0 (@thm:layr-symmetrization).
- Các trị riêng của $K$ là số thực và thuộc $[-\frac12, \frac12)$, và $-\frac12$ là trị riêng đơn (@thm:layr-spectrum). Với một elip, các trị riêng là $-\frac12$ và $\pm\frac12 \big( \frac{a - b}{a + b} \big)^n$, $n \ge 1$, và thêm 0 nếu $a = b$ (@prop:layr-ellipse).
- Với $m(f) = \int_\Gamma f\psi_0 \, ds$, nghiệm là $\varphi = -m(f) - 2\sum_{j \ge 0} (2K)^j (f - m(f))$, và chuỗi hội tụ như một chuỗi hình học (@thm:layr-neumann-series).
- Trên một mặt kín lớp $C^2$ trong $\mathbb{R}^3$, các phương trình ấy vẫn đúng với $\frac{1}{4\pi|x|}$, và không có ngoại lệ nào cho dung lượng (@thm:layr-surface). Tại một điểm gãy của đường cong, $K$ không compact, nhưng với một hình vuông, $\frac12 - \widetilde K$ vẫn là một toán tử Fredholm và khả nghịch (@prop:layr-square).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma$, $\Omega$, $\Omega'$ | đường cong $\gamma$, miền trong và miền ngoài của đường cong | @sec:layr-green |
| $n$, $T$, $\kappa$ | vectơ pháp tuyến đơn vị hướng ra ngoài, vectơ tiếp tuyến đơn vị và độ cong của $\Gamma$ | @sec:layr-green |
| $\Gamma_s$, $\Omega_s$ | đường song song ở khoảng cách $\lvert s \rvert$ và miền trong của đường này | @sec:layr-green |
| $\Phi$ | nghiệm cơ bản, $\frac{1}{2\pi} \log \frac{1}{\lvert x \rvert}$ trong mặt phẳng và $\frac{1}{4\pi \lvert x \rvert}$ trong không gian | @sec:layr-green |
| $\partial_n^{\mathrm{in}} v$, $\partial_n^{\mathrm{ex}} v$ | đạo hàm theo pháp tuyến của $v$ trên $\Gamma$ từ phía trong và từ phía ngoài | @sec:layr-green |
| $D\varphi$ | thế vị lớp kép có mật độ $\varphi$ | @sec:layr-double |
| $k$, $K$ | nhân $\frac{(x - y) \cdot n(y)}{2\pi \lvert x - y \rvert^2}$ trên $\Gamma$ và toán tử của nhân này | @sec:layr-double |
| $S_0\psi$ | thế vị lớp đơn có mật độ $\psi$, trong mặt phẳng và trên $\Gamma$ | @sec:layr-single |
| $K'$ | toán tử có nhân $k(y, x)$ | @sec:layr-single |
| $\psi_0$, $V$ | mật độ cân bằng và thế vị của mật độ này trên $\Gamma$ | @sec:layr-capacity |
| $c(\Gamma)$ | dung lượng lôgarit $e^{-2\pi V}$ | @sec:layr-capacity |
| $\langle \varphi, \psi \rangle$ | tích vô hướng $\int_\Gamma \varphi \, \overline{S_0\psi} \, ds$ của các mật độ có tích phân bằng 0 | @sec:layr-neumann-poincare |
| $m(f)$ | trung bình $\int_\Gamma f \psi_0 \, ds$, giá trị ở vô cực của nghiệm bị chặn ở miền ngoài | @sec:layr-neumann-poincare |
| $q_\Gamma$ | giá trị lớn nhất của $2 \lvert \lambda \rvert$ trên các trị riêng $\lambda \ne -\frac12$ của $K$ | @sec:layr-neumann-poincare |
| $\widetilde K$ | toán tử $K$ có giá trị được sửa tại các điểm gãy | @sec:layr-surfaces |
