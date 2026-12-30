---
title: Tóm tắt
source: content/C24-control-theory/01-feedback/summary.md
source_hash: "2f2adfb7"
translator: agent
reviewed_by: ""
---

- Một sai số ở điểm xuất phát của một cây chổi lớn lên như $e^{\lambda t}$, nên không kế hoạch lập sẵn nào giữ được nó, còn một luật điều khiển dùng góc và tốc độ thay đổi của góc thì giữ được (@sec:fbck-opening).
- Một hệ điều khiển với các điều khiển đo được và bị chặn có đúng một nghiệm cực đại từ mỗi điểm xuất phát, và thời gian sống của nghiệm chỉ kết thúc sớm khi nghiệm thoát ra (@thm:fbck-caratheodory). Phương trình tuyến tính với dữ liệu khả tích có một nghiệm trên toàn bộ khoảng (@prop:fbck-linear).
- Điểm cuối phụ thuộc liên tục vào điểm xuất phát và vào điều khiển trong $L^1$ (@prop:fbck-continuity). Ánh xạ điểm cuối thuộc lớp $C^1$, và đạo hàm của nó đến từ phương trình tuyến tính hóa dọc theo nghiệm (@thm:fbck-variational).
- Tuyến tính hóa cho $x' = A x + B u$, và các điều khiển hằng trên từng bước cho $x_{k+1} = A_d x_k + B_d u_k$ (@prop:fbck-sampling).
- Phản hồi tỉ lệ để lại một sai số khi có một nhiễu tác động hằng, và điều khiển tích phân khử sai số đó khi và chỉ khi $b \kappa > a$ và $b \kappa_I > 0$ (@prop:fbck-integral).
- Các nghiệm của một đa thức di chuyển liên tục, với các nghiệm tại vô cùng cho mỗi bậc bị mất (@lem:fbck-roots). Một bước Routh hạ bậc và giữ nguyên tính chất Hurwitz (@thm:fbck-routh), và các định thức con chính đầu của $H(p)$ quyết định tính chất đó (@cor:fbck-hurwitz-minors).
- Với $|u| \le 1$, hệ $x' = a x + u$ với $a > 0$ giữ được đúng các điểm xuất phát $|x^0| \le 1 / a$ (@prop:fbck-bounded). Với một độ trễ $\tau$, một độ lợi làm mọi nghiệm mũ tắt dần tồn tại khi và chỉ khi $a \tau < 1$ (@prop:fbck-delay).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J_{\max}$ | khoảng của nghiệm cực đại | @sec:fbck-systems |
| $\Phi(t, s)$ | ma trận nghiệm chính của $Y' = A(t) Y$, với $\Phi(s, s) = I$ | @sec:fbck-systems |
| $E_T$ | ánh xạ điểm cuối, từ điểm xuất phát và điều khiển tới $x(T)$ | @sec:fbck-endpoint |
| $A_d$ | ma trận $e^{A h}$ của một hệ lấy mẫu | @sec:fbck-linear |
| $B_d$ | ma trận $\int_0^h e^{A s} \, ds \, B$ của một hệ lấy mẫu | @sec:fbck-linear |
| $\kappa_I$ | độ lợi của số hạng tích phân của một luật điều khiển | @sec:fbck-feedback |
| $H(p)$ | ma trận các hệ số của một đa thức $p$ | @sec:fbck-routh |
| $\Delta_k(p)$ | định thức con chính đầu cấp $k$ của $H(p)$ | @sec:fbck-routh |
