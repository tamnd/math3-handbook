---
title: Tóm tắt
source: content/P4-stochastic-processes/10-brownian-construction/summary.md
source_hash: "7cb57a06"
translator: agent
reviewed_by: ""
---

- Các phân phối hữu hạn chiều không quyết định được các quỹ đạo có liên tục hay không. Một bản sửa đổi trùng với quá trình tại mỗi thời điểm cố định, còn các quá trình không phân biệt được trùng nhau dọc theo cả quỹ đạo. Với các quỹ đạo liên tục phải hầu chắc chắn, hai khái niệm này là một (@prop:bmc-indistinguishable).
- Nếu $\mathbb{E} \lvert X_t - X_s \rvert^\alpha \le C_T \lvert t - s \rvert^{1 + \beta}$ trên mỗi $[0, T]$ với $\beta > 0$, thì $X$ có một bản sửa đổi liên tục, liên tục Hölder trên $[0, T]$ với mỗi bậc nhỏ hơn $\beta/\alpha$ (@thm:bmc-kolmogorov-chentsov). Chứng minh xâu chuỗi qua các lưới nhị phân.
- Chuyển động Brown tồn tại nhờ định lý mở rộng và mômen bậc bốn $3 \lvert t - s \rvert^2$ (@thm:bmc-existence). Các quỹ đạo của nó có mọi bậc Hölder nhỏ hơn $\frac12$ trên $[0, T]$ (@cor:bmc-holder), và trên không khoảng nào có bậc $\frac12$ hay lớn hơn (@prop:bmc-not-holder, @prop:bmc-half).
- Chuỗi Wiener, với các hệ số chuẩn độc lập, hội tụ đều trên $[0, 1]$ hầu chắc chắn, và tổng của nó là một chuyển động Brown (@thm:bmc-wiener-series).
- Một ma trận trực giao biến một chuyển động Brown $d$ chiều thành một chuyển động Brown khác có cùng phân phối (@prop:bmc-rotation).
- Không gian $C[0, \infty)$ là một không gian Ba Lan, và các tọa độ sinh ra các tập Borel của nó (@prop:bmc-borel-cylinder).
- Trên $[0, 1]^d$, số mũ $d + \beta$ thay cho $1 + \beta$ (@thm:bmc-chentsov-fields). Với một trường Gauss quy tâm, nếu phương sai của các số gia không vượt quá $c \lvert t - s \rvert^{2H}$ thì ta có mọi bậc nhỏ hơn $H$ (@cor:bmc-continuous-examples).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B$ | một chuyển động Brown | @sec:bmc-opening |
| $\tilde{X}$ | một bản sửa đổi của quá trình $X$ | @sec:bmc-chentsov |
| $\alpha, \beta$ | các số mũ trong điều kiện mômen | @sec:bmc-chentsov |
| $\gamma$ | một bậc Hölder | @sec:bmc-chentsov |
| $D_n$ | lưới nhị phân có bước lưới $2^{-n}$ | @sec:bmc-chentsov |
| $M_n$ | bước lớn nhất của một quỹ đạo trên $D_n$ | @sec:bmc-chentsov |
| $\xi_k$ | các hệ số chuẩn của chuỗi Wiener | @sec:bmc-wiener-series |
| $\rho$ | mêtric của $C[0, \infty)$ | @sec:bmc-dimensions |
| $\mathcal{C}$ | σ-đại số của các tọa độ trên $C[0, \infty)$ | @sec:bmc-dimensions |
| $H$ | số mũ của một cận cho các số gia | @sec:bmc-fields |
