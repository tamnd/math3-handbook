---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/06-jordan-form/summary.md
source_hash: "bb0eb534"
translator: agent
reviewed_by: ""
---

- Một vectơ riêng suy rộng ứng với $\lambda$ bị một lũy thừa của $T - \lambda$ triệt tiêu. Các hạt nhân của $(T - \lambda)^k$ lớn dần theo $k$ và dừng tại $k = n$ hoặc sớm hơn, nên không gian riêng suy rộng là $G_\lambda = \ker (T - \lambda)^n$ (@lem:jor-kernel-chain). Nó bất biến dưới $T$, và trên nó $T$ chỉ có trị riêng $\lambda$ (@prop:jor-generalized-invariant).
- Nếu $\chi_T$ tách thành các nhân tử bậc nhất, thì $V$ là tổng trực tiếp của các không gian riêng suy rộng, và $\dim G_\lambda$ là bội đại số của $\lambda$ (@thm:jor-decomposition). Đây là phân tích nguyên sơ của Chương 5 với các nhân tử bậc nhất.
- Một toán tử lũy linh có một cơ sở gồm các xích $N^{k-1} v, \dots, Nv, v$ (@thm:jor-nilpotent-structure). Trong biểu đồ điểm, hàng $k$ có $r_{k-1} - r_k$ điểm, với $r_k = \operatorname{rank} N^k$ (@prop:jor-dot-rows). Vậy hạng của các lũy thừa quyết định độ dài của các xích.
- Mọi toán tử có đa thức đặc trưng tách thành các nhân tử bậc nhất đều có một cơ sở Jordan, trong đó ma trận của nó là tổng các khối Jordan $J_k(\lambda) = \lambda I + N_k$ (@thm:jor-existence). Số khối ứng với $\lambda$ là bội hình học của nó, và cỡ khối lớn nhất là số mũ của $x - \lambda$ trong $m_T$.
- Dạng Jordan là duy nhất nếu không kể thứ tự các khối: số khối $J_k(\lambda)$ là $r_{k-1} - 2r_k + r_{k+1}$, với $r_k = \operatorname{rank}(T - \lambda)^k$ (@thm:jor-uniqueness). Hai ma trận có đa thức đặc trưng tách được đồng dạng đúng khi các hạng này bằng nhau (@thm:jor-similarity).
- Dạng Jordan không liên tục: $N_n + \varepsilon E$ có $n$ trị riêng phân biệt có độ lớn $|\varepsilon|^{1/n}$ (@prop:jor-perturbation). Vậy các chương trình tính nó bằng số học chính xác, còn tính toán số dùng dạng Schur.
- Lũy thừa và hàm mũ của một khối có dạng đóng: các phần tử của $J_k(\lambda)^m$ là $\binom{m}{j} \lambda^{m-j}$, và các phần tử của $e^{t J_k(\lambda)}$ là $t^j e^{\lambda t}/j!$ (@prop:jor-power, @thm:jor-exp-block). Hệ $\mathbf{x}' = A\mathbf{x}$ ổn định đúng khi mọi trị riêng có phần thực âm, với mọi $A$ (@cor:jor-stability).
- Một ma trận thực có một dạng Jordan thực, với các khối $J_k(\lambda)$ cho các trị riêng thực của nó và các khối $C_k(a, b)$ cho mỗi cặp $a \pm bi$ (@thm:jor-real).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G_\lambda(T)$ | không gian riêng suy rộng của $T$ ứng với trị riêng $\lambda$ | @sec:jor-generalized |
| $J_k(\lambda)$ | khối Jordan cỡ $k$ với trị riêng $\lambda$ | @sec:jor-existence |
| $C_k(a, b)$ | khối Jordan thực với $k$ khối chéo cho cặp $a \pm bi$ | @sec:jor-functions |
