---
title: "Liên kết: Định lý Wiener"
source: content/T3-analytic-number-theory/03-prime-number-theorem/10-anpt-link-n7.md
source_hash: "2f8a4687"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của N7. Các chương sau không phụ thuộc vào mục này.

## Trung bình với một nhân và với mọi nhân {#sec:anpt-n7-link link=N7}

Chứng minh của @prop:anpt-ikehara-smooth có hai nửa. Nửa thứ nhất chứng tỏ @eq:anpt-mean-limit: với mỗi $\lambda > 0$, trung bình $\int_0^\infty B(u)\, K_\lambda(y - u)\, du$ tiến tới $c \int_{-\infty}^\infty K_\lambda(v)\, dv$ khi $y \to \infty$. Nửa thứ hai chuyển từ các trung bình này sang chính $B$.

Mục 11.7 của N7 phát biểu một định lý của Wiener, có nội dung như sau. Cho $B$ bị chặn, và cho $k$ là một hàm khả tích mà tích phân Fourier của nó khác 0 tại mọi điểm. Nếu các trung bình của $B$ với nhân $k$ tiến tới $c \int k$ thì các trung bình với mọi nhân khả tích $j$ tiến tới $c \int j$. Với các số nguyên tố, $B(u) = \psi(e^u)\, e^{-u}$ bị chặn theo @thm:cheb-bounds. Khi đó, từ một trung bình trên một khoảng ngắn và việc $\psi$ không giảm, ta được $B(y) \to 1$, như trong Bước 4 và Bước 5.

Nhân $K_\lambda$ không thỏa mãn điều kiện của Wiener: tích phân Fourier của nó là một bội của $1 - \frac{\lvert t \rvert}{2\lambda}$ với $\lvert t \rvert < 2\lambda$ và bằng 0 ở ngoài khoảng đó. Nhưng ta biết giới hạn với mọi $\lambda$, và với mỗi điểm $t$ có một $\lambda$ với $2\lambda > \lvert t \rvert$. Họ này không có không điểm chung, và định lý Wiener cũng đúng cho một họ như vậy.
