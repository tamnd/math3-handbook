---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/summary.md
source_hash: "53a5ef1c"
translator: agent
reviewed_by: ""
---

- Một hệ $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ với $\mathbf{x}(t_0) = \mathbf{x}_0$ tương đương với phương trình tích phân @eq:exu-integral. Một trường là Lipschitz địa phương nếu mỗi điểm có một lân cận với một hằng số Lipschitz (@def:exu-locally-lipschitz). Các trường thuộc lớp $C^1$ là Lipschitz địa phương, và một trường Lipschitz địa phương có một hằng số trên mỗi tập compact (@prop:exu-c1-lipschitz, @lem:exu-compact-lipschitz).
- Trên một hộp với cận $M$, định lý Picard và Lindelöf cho một nghiệm duy nhất trên $[t_0 - h, t_0 + h]$ với $h = \min(a, r/M)$ (@thm:exu-picard-lindelof). Hai nghiệm trùng nhau tại một thời điểm thì trùng nhau trên khoảng chung của chúng (@lem:exu-uniqueness).
- Các nghiệm dán được với nhau, và mỗi bài toán giá trị ban đầu có đúng một nghiệm cực đại, trên một khoảng mở $(\omega_-, \omega_+)$ (@lem:exu-gluing, @thm:exu-maximal). Công thức của một nghiệm có thể che giấu nơi nghiệm dừng lại (@ex:exu-quadratic-maximal).
- Một nghiệm cực đại rời khỏi mọi tập con compact của $U$ (@thm:exu-blowup). Trên một dải, một nghiệm với $\omega_+ < \beta$ có $\lVert \mathbf{x}(t) \rVert \to \infty$, một sự bùng nổ trong thời gian hữu hạn (@cor:exu-blowup-strip). Các trường tăng trưởng tuyến tính không bùng nổ (@prop:exu-linear-growth), và ví dụ xuyên suốt $y' = y^2 - t$ bùng nổ khi $y(0) \ge 1$ (@ex:exu-riccati-blowup).
- Một trường liên tục có nghiệm, nhưng nghiệm không nhất thiết duy nhất: $y' = 3y^{2/3}$ có vô hạn nghiệm đi qua $(0, 0)$ (@ex:exu-cube-root), và một chương trình chỉ cho thấy một trong số đó (@pit:exu-numerics-nonunique). Điều kiện Osgood với $\int_0^1 dr/\omega(r) = \infty$ cho tính duy nhất (@def:exu-osgood-condition, @thm:exu-osgood).
- Một hệ ôtônôm có một dòng $\varphi_t$ với $\varphi_t \circ \varphi_s = \varphi_{t + s}$ (@def:exu-flow, @thm:exu-flow). Các quỹ đạo hoặc bằng nhau hoặc rời nhau, nên chúng không cắt nhau, và một nghiệm không thể tới một điểm cân bằng trong thời gian hữu hạn (@def:exu-orbit, @prop:exu-orbits-disjoint). Các tập bất biến là hợp của các quỹ đạo (@def:exu-invariant).
- Nhân trường với một hàm dương làm thay đổi tốc độ nhưng không thay đổi các quỹ đạo (@prop:exu-time-change), và mỗi trường có một phép đổi thời gian mà các nghiệm của nó tồn tại với mọi thời gian (@ex:exu-bounded-speed). Một tích phân đầu không đổi dọc theo các nghiệm, nên mỗi quỹ đạo nằm trong một tập mức (@def:exu-first-integral). Năng lượng của con lắc và hàm $x - \log x + y - \log y$ của mô hình vật săn mồi và con mồi là các ví dụ (@ex:exu-pendulum-energy, @ex:exu-lotka-volterra-time-change).
