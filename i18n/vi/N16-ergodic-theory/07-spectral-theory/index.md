---
title: "Lý thuyết phổ của các hệ bảo toàn độ đo"
source: content/N16-ergodic-theory/07-spectral-theory/index.md
source_hash: "aba58f7a"
translator: agent
reviewed_by: ""
---

Lấy ba dãy gồm các số $1$ và $-1$. Dãy thứ nhất đi theo một phép quay của đường tròn: $s_k = 1$ nếu $k\alpha \bmod 1$ nằm trong $[0, \frac12)$, và $s_k = -1$ nếu không. Dãy thứ hai đến từ các lần tung một đồng xu. Trong dãy thứ ba $s_k = 1$ nếu $k$ có một số chẵn các chữ số một trong cơ số $2$. @fig:kpm-opening cho thấy các trung bình của các tích $s_{k+n}s_k$. Một lý thuyết duy nhất có thể giải thích cả ba đồ thị này không?

::: figure fig:kpm-opening {fig=n16-kpm-opening width=0.95}
Các tương quan $\gamma(n)$ của ba dãy với $0 \le n \le 64$. Trái: phép quay theo $\alpha = \frac12(\sqrt5 - 1)$. Giữa: các lần tung đồng xu. Phải: tính chẵn lẻ của số các chữ số một trong cơ số $2$.
:::

Danh sách thứ nhất cứ quay lại gần $1$ hết lần này đến lần khác. Danh sách thứ hai bằng $0$ kể từ $n = 1$. Danh sách thứ ba không có tính chất nào trong hai tính chất đó. Mỗi danh sách gồm các hệ số Fourier của một độ đo trên đường tròn, và ba độ đo này thuộc ba loại khác nhau. Chương này tìm độ đo ấy cho mỗi hàm trên một hệ, và hỏi các độ đo này biết gì về hệ.

## Mục tiêu

Sau chương này bạn có thể:

- tìm độ đo phổ của một hàm từ các tương quan của nó;
- viết một toán tử unita thành phép nhân với $e^{2\pi i x}$ trên các không gian $L^2(\sigma_n)$;
- đọc ra tính ergodic, tính trộn yếu và tính trộn từ các độ đo phổ;
- chứng minh rằng một hệ ergodic có một cơ sở gồm các hàm riêng là một phép quay của một nhóm compact;
- tìm nhân tử lớn nhất của một hệ trong số các nhân tử là phép quay như vậy;
- chứng minh rằng mọi phép dịch Bernoulli hai phía có cùng một toán tử;
- chứng minh rằng độ đo của dãy Thue-Morse không có nguyên tử và không có mật độ.

## Kiến thức cần có

Bạn cần toán tử Koopman và các nhân tử (@prop:mps-koopman, @def:mps-factor), định lý ergodic trung bình (@thm:bkh-von-neumann), cùng tính trộn, tính trộn yếu và các hàm riêng (@def:wmx-mixing, @thm:wmx-forms, @thm:wmx-eigenfunctions). @sec:kpm-discrete dùng các phép quay của các nhóm compact (@thm:uqe-group-rotation), và @sec:kpm-morse dùng hệ của một phép thế (@thm:uqe-substitution). Từ N6 và N7 bạn cần các độ đo của các phiếm hàm dương (@thm:rmk-riesz), phân tích Lebesgue (@thm:radn-lebesgue-decomposition), các giới hạn yếu-sao (@prop:wtop-sequential) và các phép chiếu trực giao (@thm:hilb-decomposition).

Trong chương này $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ là đường tròn, $m$ là độ đo Lebesgue trên nó, và $e_n(x) = e^{2\pi i n x}$. Mọi độ đo trên $\mathbb{T}$ là các độ đo Borel hữu hạn. Ta viết $U$ cho toán tử $U_T$, và viết $\sigma$ cho các độ đo trên đường tròn. Vậy ở đây một phép dịch được viết là $T$. Ánh xạ $T$ không cần khả nghịch, trừ khi ta nói rõ như vậy.
