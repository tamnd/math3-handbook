---
title: "Tóm tắt"
source: content/C5-data-analysis/11-kernel-methods/summary.md
source_hash: "8fe52775"
translator: agent
reviewed_by: ""
---

- Một phương pháp chỉ dùng dữ liệu qua các tích trong có thể chạy trong một không gian đặc trưng với hạch $k(x, y) = \langle \varphi(x), \varphi(y) \rangle$ (@sec:krn-opening).
- Một hạch xác định dương là một hàm đối xứng có các ma trận Gram nửa xác định dương (@def:krn-kernel). Tổng, tích và giới hạn của các hạch là hạch (@thm:krn-schur, @prop:krn-closure), và hạch Gauss cũng vậy (@prop:krn-gaussian).
- Mỗi hạch xác định dương có đúng một RKHS, trong đó $f(x) = \langle f, k(\cdot, x) \rangle$ (@def:krn-rkhs, @thm:krn-moore-aronszajn). Phép lấy giá trị bị chặn bởi chuẩn (@prop:krn-evaluation).
- Một mô hình khớp có phạt trong một RKHS có các điểm cực tiểu nằm trong số các tổng $\sum_i \alpha_i k(\cdot, x_i)$ (@thm:krn-representer). Hồi quy ridge hạch có $\alpha = (K + \lambda I)^{-1} y$ (@prop:krn-ridge, @alg:krn-ridge).
- Máy vectơ hỗ trợ lề mềm cực tiểu hóa mất mát bản lề cộng với $\frac12 \lVert f \rVert^2$. Bài toán đối ngẫu của nó là bài toán đối ngẫu của C4 với ma trận Gram thay cho các tích trong (@thm:krn-svm-dual), và SMO giải nó (@alg:krn-svm-smo).
- Các thành phần chính hạch là các vectơ riêng của ma trận Gram đã quy tâm $J K J$ (@def:krn-kpca, @prop:krn-centring).
- Các đặc trưng Fourier ngẫu nhiên cho $\mathbb{E} \langle z(x), z(y) \rangle = k(x, y)$ với hạch Gauss, với cận sai số $2 \exp(-D \varepsilon^2 / 8)$ cho một cặp (@thm:krn-random-features).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi$ | một ánh xạ đặc trưng vào một không gian tích trong | @sec:krn-opening |
| $k(x, y)$ | một hạch xác định dương | @sec:krn-kernels |
| $K$ | ma trận Gram $(k(x_i, x_j))$ của dữ liệu | @sec:krn-kernels |
| $\sigma$ | độ rộng của hạch Gauss | @sec:krn-kernels |
| $\mathcal{H}_k$ | RKHS của hạch $k$ | @sec:krn-rkhs |
| $\lambda$ | mức phạt của hồi quy ridge hạch | @sec:krn-representer |
| $C$ | cận của các nhân tử của máy vectơ hỗ trợ | @sec:krn-svm |
| $K_c$ | ma trận Gram đã quy tâm $J K J$ | @sec:krn-kpca |
| $z(x)$ | các đặc trưng Fourier ngẫu nhiên của $x$ | @sec:krn-random-features |
