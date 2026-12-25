---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/06-wave-equation/summary.md
source_hash: "c0d94e02"
translator: agent
reviewed_by: ""
---

- Trên một đường thẳng, mỗi nghiệm lớp $C^2$ là một tổng $F(x + ct) + G(x - ct)$. Công thức d'Alembert cho nghiệm duy nhất ứng với dữ kiện, và trên $[0, T]$ nghiệm phụ thuộc ổn định vào dữ kiện (@thm:pwv-dalembert). Với dữ kiện liên tục, công thức là giới hạn của các nghiệm (@prop:pwv-generalized).
- Giá trị tại $(x, t)$ chỉ dùng dữ kiện trong $[x - ct, x + ct]$ (@def:pwv-domains). Quy tắc hình bình hành là phương trình không có đạo hàm (@prop:pwv-parallelogram).
- Một đầu cố định đòi hỏi $g = h = g'' = 0$ tại đó. Nghiệm có được từ thác triển lẻ, và trên $[0, L]$ nghiệm tuần hoàn với chu kỳ $\frac{2L}{c}$ (@prop:pwv-reflection).
- Trung bình cầu biến phương trình sóng thành một phương trình theo $r$ và $t$, đúng cả tại $r = 0$ (@prop:pwv-epd). Khi $n = 3$, hàm $rM_u$ chuyển động như một dây (@cor:pwv-string).
- Với $g \in C^3$ và $h \in C^2$, công thức Kirchhoff cho nghiệm duy nhất trong $\mathbb{R}^3$ (@thm:pwv-kirchhoff). Bằng phương pháp hạ chiều, công thức Poisson cho nghiệm duy nhất trong $\mathbb{R}^2$ (@thm:pwv-poisson). Không cần điều kiện nào về sự tăng.
- Trong $\mathbb{R}^3$, dữ kiện chỉ tác động trên mặt cầu $|y - x| = t$, và một âm thanh có điểm kết thúc rõ ràng. Trong $\mathbb{R}^2$, một sóng có một cái đuôi, và trong cả hai trường hợp không tín hiệu nào nhanh hơn tốc độ $c$ (@prop:pwv-huygens).
- Tại một tiêu điểm, một nghiệm có thể mất một đạo hàm (@prop:pwv-focus). Với dữ kiện bằng $0$ bên ngoài một hình cầu, nghiệm trong $\mathbb{R}^3$ không vượt quá một hằng số nhân với $\frac1t$ (@prop:pwv-decay).
- Một nguồn lớp $C^2$ cho thế trễ: một điểm $y$ tác động lên $x$ với độ trễ $|y - x|$ (@thm:pwv-retarded).
- Lược đồ nhảy cóc chính xác với số Courant $\lambda = 1$, ổn định khi $\lambda \le 1$, và không ổn định khi $\lambda > 1$ với tốc độ tăng $\big( \lambda + \sqrt{\lambda^2 - 1} \, \big)^2$ (@prop:pwv-leapfrog).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_u(x, r, t)$ | trung bình của $u$ tại thời điểm $t$ trên mặt cầu bán kính $r$ tâm $x$, cả khi $r$ không quá 0 | @sec:pwv-spherical-means |
| $\gamma$ | giá trị ban đầu của một sóng xuyên tâm, như một hàm chẵn của khoảng cách đến gốc tọa độ | @sec:pwv-focus |
| $\eta$ | vận tốc ban đầu của một sóng xuyên tâm, như một hàm chẵn của khoảng cách đến gốc tọa độ | @sec:pwv-focus |
| $\delta$ | bước không gian của một lưới trên đường thẳng | @sec:pwv-leapfrog |
| $U_j^k$ | giá trị mà một lược đồ tính được tại $x = j\delta$ ở thời điểm bằng $k$ lần bước thời gian | @sec:pwv-leapfrog |
| $\lambda$ | số Courant của lược đồ nhảy cóc | @sec:pwv-leapfrog |
| $q$ | tốc độ tăng của lược đồ nhảy cóc | @sec:pwv-leapfrog |
