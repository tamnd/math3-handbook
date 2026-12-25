---
title: "Tóm tắt"
source: content/N12-spectral-theory/09-min-max/summary.md
source_hash: "209af578"
translator: agent
reviewed_by: ""
---

- Với $A$ tự liên hợp và bị chặn dưới, các giá trị min-max $\mu_k(A)$ là các trị riêng ở dưới $\Sigma = \inf \sigma_{ess}(A)$ theo thứ tự, sau đó là $\Sigma$ (@thm:mmax-min-max). Một lõi của dạng cho cùng các giá trị ấy (@prop:mmax-core).
- Một dạng lớn hơn cho các giá trị min-max lớn hơn (@cor:mmax-monotone). $N(\lambda, A)$ là số chiều lớn nhất của một không gian con mà trên đó dạng luôn ở dưới $\lambda$ (@lem:mmax-glazman).
- Các vết cắt Dirichlet làm các trị riêng tăng lên và các vết cắt Neumann làm chúng giảm xuống, nên các hình hộp kẹp hàm đếm (@thm:mmax-bracketing).
- Các giá trị Ritz là các cận trên của các $\mu_k(A)$ (@prop:mmax-ritz); bất đẳng thức Temple cho một cận dưới của $\mu_1(A)$ từ một phần dư và một cận dưới của $\mu_2(A)$ (@thm:mmax-temple).
- Hiđrô có vô hạn trạng thái liên kết (@thm:mmax-coulomb-infinite). Trong một chiều, một giếng yếu $\lambda V$ với $\int V < 0$ có trạng thái liên kết, với năng lượng $-(\lambda^2/4)(\int V)^2 + O(\lambda^3)$ (@prop:mmax-weak-coupling); trong ba chiều, các giếng yếu không có trạng thái liên kết.
- Các phép quay Jacobi cho các giá trị Ritz, và các phần dư Hermite cho cận Temple của $-d^2/dx^2 + x^4$ (@alg:mmax-ritz, @alg:mmax-temple).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_k(A)$ | giá trị min-max thứ $k$ của $A$ | @sec:mmax-principle |
| $\Sigma$ | đáy của phổ cốt yếu của $A$ | @sec:mmax-principle |
| $N(\lambda, A)$ | hàm đếm trị riêng của $A$ | @sec:mmax-consequences |
| $N_D(\lambda)$ | tổng các hàm đếm Dirichlet của các hình hộp | @sec:mmax-bracketing |
| $N_N(\lambda)$ | tổng các hàm đếm Neumann của các hình hộp | @sec:mmax-bracketing |
