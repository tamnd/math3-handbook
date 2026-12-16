---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/01-first-order/summary.md
source_hash: "5e10ac22"
translator: agent
reviewed_by: ""
---

- Làm nguội, pha trộn, rơi có lực cản và tăng trưởng quần thể dẫn tới các phương trình cấp một $y' = f(t, y)$ (@sec:foe-models). Một nghiệm tổng quát với một hằng số có thể bỏ sót nghiệm, và mỗi nghiệm sống trên một khoảng (@pit:foe-general-solution).
- Đường đẳng tà có hệ số góc $c$ là tập nơi $f = c$ (@def:foe-isocline). Một hàng rào dưới và một hàng rào trên giữ các nghiệm ở giữa (@prop:foe-fences). Trong một phễu các nghiệm sát lại gần nhau, và trong một phản phễu có ít nhất một nghiệm ở lại mãi mãi (@ex:foe-funnel, @ex:foe-antifunnel).
- Phương trình $M + N y' = 0$ là toàn phần khi $(M, N)$ là gradient của một hàm thế $F$, và khi đó các nghiệm của nó nằm trên các đường mức của $F$ (@def:foe-exact, @prop:foe-exact-levels). Trên một tập hình sao, tiêu chuẩn $M_y = N_t$ quyết định, và trên một hình chữ nhật, @eq:foe-rectangle-potential cho $F$ (@thm:foe-exact-test). Một thừa số tích phân chỉ phụ thuộc vào $t$ hoặc chỉ phụ thuộc vào $y$ được tìm bằng một phép lấy tích phân (@prop:foe-integrating-factor).
- Phép đổi biến $v = y/t$ làm cho một phương trình đẳng cấp trở thành tách biến (@prop:foe-homogeneous), và $w = y^{1 - n}$ làm cho một phương trình Bernoulli trở thành tuyến tính (@prop:foe-bernoulli). Một nghiệm đã biết của một phương trình Riccati cho mọi nghiệm khác qua một phương trình tuyến tính cấp một, và $y = -u'/(q_2 u)$ biến nó thành một phương trình tuyến tính cấp hai (@thm:foe-riccati-linear). Với $y' = y^2 - t$, đây là phương trình Airy, và nghiệm phân tách là $-\mathrm{Ai}'/\mathrm{Ai}$ (@ex:foe-airy).
- Các nghiệm của một phương trình ôtônôm $y' = f(y)$ là hằng tại các điểm cân bằng và đơn điệu ngặt ở những nơi khác, và giữa hai điểm cân bằng chúng chạy từ điểm này tới điểm kia (@def:foe-autonomous, @def:foe-equilibrium, @thm:foe-phase-line). Dấu của $f'(c)$, khi nó khác $0$, quyết định $c$ là một điểm hút hay một điểm đẩy (@prop:foe-sign-test). Mô hình đánh bắt mất các điểm cân bằng của nó khi lượng đánh bắt vượt quá $\tfrac14$ (@eq:foe-harvest).
- Một rẽ nhánh làm thay đổi đường pha khi một tham số đi qua một giá trị, và nó cần $f = f_y = 0$ (@def:foe-bifurcation, @lem:foe-no-bifurcation). Với $f_{yy} \ne 0$ và $f_r \ne 0$, đó là một rẽ nhánh yên-nút (@prop:foe-saddle-node). Một tính đối xứng cho một rẽ nhánh chĩa ba (@eq:foe-pitchfork), và hai nếp gấp cho hiện tượng trễ (@eq:foe-hysteresis).
- Phương pháp Runge-Kutta cổ điển lấy bốn hệ số góc trong một bước và có cấp $4$ (@alg:foe-rk4). Trên $y' = y$, sai số của các phương pháp Euler, Heun và Runge-Kutta giảm như $h$, $h^2$ và $h^4$ (@fig:foe-rk-errors). Một chương trình cho các giá trị hữu hạn sau điểm bùng nổ, nên một kết quả phải được so sánh với một lần chạy với bước bằng một nửa (@pit:foe-blow-up-numerics).
