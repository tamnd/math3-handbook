---
title: "Liên kết: công thức Poisson trong giải tích Fourier"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/10-anzf-link-n8.md
source_hash: "ea116c10"
translator: agent
reviewed_by: ""
---

Mục này dành cho người đọc của N8 Giải tích Fourier. Các chương sau không cần đến nó.

## Công thức Poisson trong giải tích Fourier {#sec:anzf-n8-link link=N8}

N8, Chương 7 nói về chính công thức Poisson. Nó dùng cùng tích phân $\hat f(\xi) = \int f(x) \, e^{-2\pi i \xi x} \, dx$ như chương này, và gọi tổng của các bản tịnh tiến là tuần hoàn hóa của $f$. Có hai điều khác nhau.

Thứ nhất, các giả thiết yếu hơn. @thm:psum-poisson đòi hỏi $f$ liên tục và cả $f$ lẫn $\hat f$ đều không vượt quá $C (1 + |x|)^{-1 - \delta}$ với một $\delta > 0$ nào đó. Không cần đạo hàm nào. Sự giảm của $\hat f$ thay chỗ cho đạo hàm cấp hai ở Bước 3 trong chứng minh của ta. Phần còn lại của chứng minh giống như ở đây.

Thứ hai, công thức còn đúng trong nhiều chiều hơn. Với một dàn $L$ trong $\mathbb{R}^n$, @thm:psum-lattice nói rằng tổng của $f$ trên $L$ bằng tổng của $\hat f$ trên dàn đối ngẫu $L^*$, chia cho thể tích của một ô của $L$. Với $L = c\mathbb{Z}$, đây là câu hỏi thứ hai trong phần kiểm tra của Mục 2.2. Các hàm theta của các dàn thỏa mãn một quy tắc giống như $\theta(\frac1t) = \sqrt t \, \theta(t)$, và quy tắc này là khởi đầu của lý thuyết các dạng modula.

Bây giờ có thể đọc chứng minh phương trình hàm trong N5 bằng một dòng. Hàm Gauss là biến đổi Fourier của chính nó, công thức Poisson biến điều này thành quy tắc cho $\theta$, và tích phân của $\theta$ nhân với $t^{s/2 - 1}$ biến quy tắc đó thành $\xi(s) = \xi(1 - s)$. Chương 4 làm điều tương tự cho một đặc trưng $\chi$ môđun $q$. Ở đó phép tịnh tiến $a = \frac kq$ trong @cor:anzf-theta-shift xuất hiện, và tổng Gauss có được khi cộng theo $k$ với các trọng số $\chi(k)$.
