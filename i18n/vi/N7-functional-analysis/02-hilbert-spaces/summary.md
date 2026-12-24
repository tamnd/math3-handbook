---
title: Tóm tắt
source: content/N7-functional-analysis/02-hilbert-spaces/summary.md
source_hash: "a3a57abc"
translator: agent
reviewed_by: ""
---

- Các không gian $\mathbb{K}^n$, $\ell^2$, $L^2(\mu)$ và $H_0^1$ là các không gian Hilbert. Trong $H_0^1$, $|f(a)| \le \sqrt{a (1 - a)} \, \lVert f \rVert$ (@prop:hilb-h01).
- Một chuẩn đến từ một tích trong đúng khi nó thỏa mãn đẳng thức hình bình hành (@thm:hilb-jordan-von-neumann). Các chuẩn của $\ell^p$ với $p \ne 2$, của $c_0$ và của $C[0, 1]$ không thỏa mãn đẳng thức này (@ex:hilb-law-fails).
- Mỗi không gian con đóng $M$ cho $H = M \oplus M^\perp$, và $P_M x$ là điểm của $M$ gần $x$ nhất (@thm:hilb-decomposition). Với mỗi không gian con, $(M^\perp)^\perp = \overline M$ (@prop:hilb-perp-perp). Trên một hệ hữu hạn, phép chiếu giải hệ phương trình chuẩn (@alg:hilb-best).
- Theo định lý Riesz-Fréchet, mỗi phiếm hàm tuyến tính bị chặn có dạng $f(x) = \langle y, x \rangle$ với đúng một $y$, và $\lVert f \rVert = \lVert y \rVert$ (@thm:hilb-riesz-frechet). Trên $H_0^1$, giá trị tại điểm $a$ có hàm lều $G_a$ làm vectơ biểu diễn (@ex:hilb-green).
- Một hệ trực chuẩn đầy đủ cho $x = \sum \langle e_i, x \rangle e_i$ và đẳng thức Parseval (@thm:hilb-parseval). Mỗi không gian Hilbert đều có một hệ như vậy (@prop:hilb-zorn), và một không gian Hilbert khả li là một bản sao của $\mathbb{K}^n$ hoặc $\ell^2$ (@thm:hilb-separable).
- Các đa thức Legendre, các hàm $e^{i n x}$ và các hàm Haar tạo thành các hệ đầy đủ (@prop:hilb-legendre, @thm:hilb-trig-complete, @prop:hilb-haar-complete). Đẳng thức Parseval cho $x$ cho $\sum 1/n^2 = \pi^2/6$ (@prop:hilb-basel).
- Theo định lý Lax-Milgram, $-u'' + u = f$ với $u(0) = u(1) = 0$ có đúng một nghiệm yếu trong $H_0^1$ (@thm:hilb-lax-milgram). Sai số Galerkin không vượt quá $C / \alpha$ lần sai số tốt nhất (@prop:hilb-galerkin).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H_0^1$ | không gian các hàm liên tục tuyệt đối $f$ trên $[0, 1]$ với $f' \in L^2$ và $f(0) = f(1) = 0$, với tích trong của các đạo hàm | @sec:hilb-examples |
| $M^\perp$ | phần bù trực giao của một không gian con $M$, tập các vectơ trực giao với mọi vectơ của $M$ | @sec:hilb-projection |
| $P_M$ | phép chiếu trực giao lên một không gian con đóng $M$, ánh xạ $x$ thành điểm gần nhất của nó trong $M$ | @sec:hilb-projection |
| $P_n$ | đa thức Legendre bậc $n$, với $P_n(1) = 1$ | @sec:hilb-orthonormal |
| $\psi_{j,k}$ | hàm Haar mức $j$ và vị trí $k$, bằng $2^{j/2}$ và $-2^{j/2}$ trên hai nửa của $[k 2^{-j}, (k + 1) 2^{-j})$ | @sec:hilb-fourier |
