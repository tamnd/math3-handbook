---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/01-dirichlet/summary.md
source_hash: "a2a55cfb"
translator: agent
reviewed_by: ""
---

- Với một ma trận thực $A$ cỡ $n \times m$ và $Q \geq 1$, có các vectơ nguyên $q \neq 0$ và $p$ với $|q|_\infty \leq Q$ và $|Aq - p|_\infty < Q^{-m/n}$ (@thm:dgeo-dirichlet).
- Nếu $1, \alpha_1, \dots, \alpha_n$ là một cơ sở của một trường số thực, thì không thể cải thiện số mũ $n$ cho dạng $q \cdot \alpha - p$ (@thm:dgeo-perron). Điều này cũng đúng cho số mũ $\frac1n$ của một mẫu số chung (@cor:dgeo-bad-transpose).
- Tích của các cực tiểu liên tiếp và thể tích của vật lồi bằng đối thể tích, sai khác một hằng số chỉ phụ thuộc vào $n$ (@thm:dgeo-second-theorem, @cor:dgeo-second-general).
- Các vectơ đạt các cực tiểu không nhất thiết là một cơ sở (@ex:dgeo-not-a-basis).
- Các cực tiểu của vật đối cực trên dàn đối ngẫu là các nghịch đảo theo thứ tự ngược lại, sai khác một hằng số (@thm:dgeo-dual-minima).
- Các số mũ $\omega$ và $\lambda$ chặn lẫn nhau (@thm:dgeo-khinchin-transference).
- Nếu $1, \alpha_1, \dots, \alpha_n$ độc lập trên $\mathbb{Q}$, thì các bội của $\alpha$ đến gần mọi điểm theo môđun $1$ (@thm:dgeo-kronecker). Trong trường hợp tổng quát, các hệ thức nguyên của $\alpha$ quyết định các bội đến gần những điểm nào (@cor:dgeo-kronecker-relations).
- Thuật toán LLL tìm ra sau ít bước một vectơ có độ dài không quá $2^{(n-1)/2}\lambda_1$ (@thm:dgeo-lll). Nó cho các mẫu số chung và các hệ thức nguyên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert x \rVert$ | khoảng cách từ số thực $x$ đến số nguyên gần nhất | @sec:dgeo-opening |
| $\lvert x \rvert_\infty$ | giá trị tuyệt đối lớn nhất của một tọa độ của vectơ $x$ | @sec:dgeo-opening |
| $\omega(\alpha)$ | số mũ của dạng tuyến tính có các hệ số $\alpha$ | @sec:dgeo-systems |
| $\lambda(\alpha)$ | số mũ của một mẫu số cho các số $\alpha$ | @sec:dgeo-systems |
| $\lvert x \rvert_K$ | chuẩn có hình cầu đơn vị là $K$ | @sec:dgeo-minima |
| $\lambda_i(K, \Lambda)$ | cực tiểu liên tiếp thứ $i$ | @sec:dgeo-minima |
| $K^*$ | vật đối cực của vật lồi $K$ | @sec:dgeo-transference |
| $\Lambda^*$ | dàn đối ngẫu của $\Lambda$ | @sec:dgeo-transference |
