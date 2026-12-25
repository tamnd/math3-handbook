---
title: "Công thức tường minh"
source: content/T3-analytic-number-theory/07-explicit-formula/index.md
source_hash: "17e69767"
translator: agent
reviewed_by: ""
---

Định lý số nguyên tố nói rằng $\frac{\psi(x)}{x} \to 1$. Trong @fig:anxf-opening, ta xem hiệu $\psi(x) - x$ với $x \le 100$. Hiệu này nhảy lên tại mỗi lũy thừa nguyên tố và giảm với hệ số góc $-1$ ở giữa chúng. Nó trông giống như nhiễu.

::: figure fig:anxf-opening {fig=t3-anxf-opening width=0.95}
Hiệu $\psi(x) - x$ với $2 \le x \le 100$ (đường mảnh màu đen có các bước nhảy). Đường cong nét đứt màu cam được tạo ra từ 10 cặp không điểm đầu tiên của $\zeta(s)$, và đường cong nét liền màu xanh lam từ 50 cặp đầu tiên. Để vẽ hai đường cong này, ta không dùng số nguyên tố nào.
:::

Hai đường cong trơn bám sát nhiễu này. Chúng xuất phát từ một danh sách không nhắc gì tới các số nguyên tố: các độ cao $14.1347$, $21.0220$, $25.0109, \dots$ của các không điểm của $\zeta(s)$ trong dải tới hạn. Mỗi cặp không điểm cho một sóng, và hai đường cong dùng 10 sóng đầu tiên và 50 sóng đầu tiên. Làm sao các không điểm của một hàm số có thể biết các số nguyên tố?

Năm 1859, Riemann viết ra câu trả lời dưới dạng một công thức, và năm 1895, von Mangoldt chứng minh công thức đó. Trong chương này, ta chứng minh nó, cùng với một số hạng sai số khi ta chỉ lấy tổng theo hữu hạn không điểm. Khi đó các câu hỏi về số nguyên tố trở thành các câu hỏi về vị trí của các không điểm. Một miền không chứa không điểm cho một số hạng sai số trong định lý số nguyên tố, và giả thuyết Riemann tương đương với việc có được sai số tốt nhất mà phương pháp này có thể cho.

## Mục tiêu

Sau chương này bạn có thể:

- viết tổng các hệ số của một chuỗi Dirichlet thành một tích phân chứa chuỗi đó, với một sai số;
- đếm các không điểm của $\zeta(s)$ và của $L(s, \chi)$ tới một độ cao cho trước;
- chứng minh các công thức tường minh cho $\psi(x)$ và $\psi(x, \chi)$, và một dạng trơn;
- biến một miền không chứa không điểm thành một số hạng sai số cho $\psi(x)$ và $\pi(x)$;
- nói giả thuyết Riemann có ý nghĩa gì đối với các số nguyên tố;
- tính $\psi(x)$ từ các không điểm, và nói phần nào của kết quả đã được chứng minh.

## Kiến thức cần có

Chương 2 cho tích theo các không điểm và công thức của $\frac{\zeta'}{\zeta}$ (@cor:anzf-log-derivative), phương trình hàm và công thức Stirling (@thm:anzf-stirling). Chương 4 cho các kết quả tương tự với $L(s, \chi)$. Chương 6 cho miền không chứa không điểm (@thm:anzr-zeta). Từ N5, ta dùng định lý thặng dư (@thm:res-residue-theorem), nguyên lý acgumen (@thm:argp-argument-principle) và công thức Jensen (@thm:ent-jensen).

Ta viết một không điểm không tầm thường là $\rho = \beta_\rho + i\gamma_\rho$, và $\gamma_\rho$ là *độ cao* của nó. Khi không có chỉ số, $\gamma$ là hằng số Euler. Một tổng theo $\rho$ chạy trên các không điểm không tầm thường, và mỗi không điểm được lặp lại theo cấp của nó. Một *cặp* không điểm gồm $\rho$ và $\bar\rho$.
