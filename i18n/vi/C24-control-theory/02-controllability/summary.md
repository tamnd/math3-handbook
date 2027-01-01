---
title: Tóm tắt
source: content/C24-control-theory/02-controllability/summary.md
source_hash: "9ac3e430"
translator: agent
reviewed_by: ""
---

- Hai con lắc có độ dài khác nhau trên một chiếc xe có thể được điều khiển cùng nhau, còn hai con lắc có độ dài bằng nhau thì không (@sec:ctrb-opening).
- Với mọi $T > 0$, các trạng thái tới được từ $0$ tạo thành ảnh của ma trận Gram $W_T$ và của $\mathcal{C}(A, B) = [B, AB, \dots, A^{n-1} B]$ (@thm:ctrb-image). Điều khiển $u^*$ của @eq:ctrb-least-control có năng lượng nhỏ nhất $d^{\mathsf T} W_T^{-1} d$ (@thm:ctrb-energy).
- Cặp điều khiển được khi và chỉ khi $\operatorname{rank} \mathcal{C}(A, B) = n$, và khi đó điều khiển được trong mọi thời gian $T > 0$ (@thm:ctrb-kalman). Trong thời gian rời rạc, việc tới được mọi trạng thái, việc đưa về $0$ và việc đưa mỗi trạng thái tới mỗi trạng thái trong $n$ bước là khác nhau (@prop:ctrb-discrete).
- Trong những tọa độ thích hợp, cặp tách thành một khối điều khiển được và một khối mà điều khiển không tác động tới (@thm:ctrb-decomposition). Cặp điều khiển được khi và chỉ khi $[\lambda I - A, B]$ có hạng $n$ với mọi $\lambda$ phức (@thm:ctrb-hautus). Tính điều khiển được giữ nguyên khi thêm phản hồi, và các cặp điều khiển được tạo thành một tập mở và trù mật (@prop:ctrb-generic).
- Một cặp điều khiển được với một đầu vào đồng dạng với đúng một dạng điều khiển được, xác định bởi đa thức đặc trưng (@thm:ctrb-companion).
- Một hệ thay đổi theo thời gian điều khiển được trên một khoảng khi và chỉ khi ma trận Gram của nó khả nghịch (@prop:ctrb-interval). Các ma trận $B_{i+1} = A B_i - B_i'$ cho một tiêu chuẩn tại một thời điểm, và tiêu chuẩn này là chính xác với dữ liệu giải tích (@thm:ctrb-silverman). Một hệ tuyến tính hóa điều khiển được cho tính điều khiển được địa phương của một hệ phi tuyến (@cor:ctrb-local).
- Với $|u_i| \le 1$, mọi trạng thái đều đi về $0$ khi và chỉ khi cặp điều khiển được và không có trị riêng nào có phần thực dương (@thm:ctrb-bounded).
- Trị riêng nhỏ nhất của $W_T$ có cấp như $T^{2k+1}$ khi $T$ nhỏ (@prop:ctrb-short-time). Với $A$ ổn định, ma trận Gram trên $[0, \infty)$ là nghiệm duy nhất của $AW + WA^{\mathsf T} + BB^{\mathsf T} = 0$ (@prop:ctrb-infinite-gramian).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_T(x^0)$ | tập tới được tại thời điểm $T$ từ $x^0$ | @sec:ctrb-gramian |
| $W_T$ | ma trận Gram của tính điều khiển được trên $[0, T]$ | @sec:ctrb-gramian |
| $\mathcal{C}(A, B)$ | ma trận $[B, AB, \dots, A^{n-1} B]$ | @sec:ctrb-kalman |
| $A_c$ | ma trận đồng hành của dạng điều khiển được | @sec:ctrb-single-input |
| $W(t_0, t_1)$ | ma trận Gram của một hệ thay đổi theo thời gian trên $[t_0, t_1]$ | @sec:ctrb-time-varying |
| $\mathcal{N}_T$ | các trạng thái mà những điều khiển với $\lvert u_i \rvert \le 1$ đưa về $0$ trong thời gian $T$ | @sec:ctrb-bounded |
| $W_\infty$ | ma trận Gram trên $[0, \infty)$ với một ma trận Hurwitz $A$ | @sec:ctrb-cost |
