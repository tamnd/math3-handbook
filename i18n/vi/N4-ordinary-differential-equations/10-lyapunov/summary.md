---
title: "Tóm tắt"
source: content/N4-ordinary-differential-equations/10-lyapunov/summary.md
source_hash: "b2dbc825"
translator: agent
reviewed_by: ""
---

- Một điểm cân bằng $\mathbf{p}$ là ổn định nếu các nghiệm xuất phát gần nó ở lại gần nó với mọi $t \ge 0$ (@def:lyap-stable), và ổn định tiệm cận nếu nó ổn định và các nghiệm ở gần dần tới nó (@def:lyap-asymptotic). Trường hợp còn lại, nó không ổn định. Với một hệ tuyến tính trong mặt phẳng, các trị riêng quyết định (@ex:lyap-linear-cases). Có thể hút mà không ổn định (@ex:lyap-attract).
- Đạo hàm của $V$ dọc theo các nghiệm là $\dot V = \nabla V \cdot \mathbf{f}$ (@eq:lyap-vdot), và nó được tính mà không cần giải phương trình. Một hàm Lyapunov dương trừ tại $\mathbf{p}$ và có $\dot V \le 0$ (@def:lyap-function). Nó làm cho $\mathbf{p}$ ổn định (@thm:lyap-stability). Năng lượng của con lắc là ví dụ đầu tiên (@ex:lyap-pendulum).
- Một hàm Lyapunov chặt, với $\dot V < 0$ ngoài $\mathbf{p}$, làm cho $\mathbf{p}$ ổn định tiệm cận (@thm:lyap-asymptotic). Một tập mức dưới compact $V \le c$ mà trên đó $V$ chặt thì nằm trong miền hút (@def:lyap-basin, @prop:lyap-sublevel). @alg:lyap-basin ước lượng một miền hút trên một lưới.
- Với một ma trận $A$, mọi trị riêng có phần thực âm khi và chỉ khi phương trình Lyapunov $A^{\mathsf T} P + PA = -Q$ có một nghiệm xác định dương với một $Q$ xác định dương (@thm:lyap-equation). Nghiệm ứng với tuyến tính hóa cho một hàm Lyapunov chặt bậc hai gần một điểm cân bằng (@cor:lyap-linearization). @alg:lyap-solve giải phương trình như một hệ tuyến tính.
- Các điểm giới hạn của một nghiệm bị chặn tạo thành một tập bất biến compact khác rỗng (@lem:lyap-limit-set). Nguyên lý bất biến LaSalle: trong một tập compact bất biến dương nơi $\dot V \le 0$, các nghiệm dần tới tập bất biến lớn nhất trong $\{ \dot V = 0 \}$ (@thm:lyap-lasalle). Khi không có quỹ đạo nào khác $\{ \mathbf{p} \}$ nằm trong $\{ \dot V = 0 \}$, điểm cân bằng ổn định tiệm cận (@cor:lyap-lasalle-asymptotic), như với con lắc tắt dần (@ex:lyap-damped-pendulum).
- Trong một hệ gradient $\mathbf{x}' = -\nabla V$, hàm $V$ giảm ngặt dọc theo mỗi nghiệm không phải hằng, không có quỹ đạo tuần hoàn, và một cực tiểu chặt cô lập ổn định tiệm cận (@def:lyap-gradient-system, @prop:lyap-gradient). Trong một hệ Hamilton $\mathbf{x}' = J \nabla H$, hàm $H$ không đổi dọc theo các nghiệm, và một cực trị chặt của $H$ ổn định nhưng không ổn định tiệm cận (@def:lyap-hamiltonian, @prop:lyap-hamiltonian).
- Định lý Chetaev chứng minh tính không ổn định bằng một hàm dương và tăng trên một miền $G$ chạm tới $\mathbf{p}$ và có $V = 0$ trên biên của nó (@thm:lyap-chetaev). Con lắc ngược không ổn định, với $V = uv$ (@ex:lyap-inverted-pendulum).
- Không có phương pháp tổng quát nào tìm được một hàm Lyapunov. Năng lượng, các dạng toàn phương từ phương trình Lyapunov và các miền hút tính bằng máy cho những miền có kích thước khác nhau, và một miền hút tính bằng máy là một ước lượng, không phải một chứng minh.
