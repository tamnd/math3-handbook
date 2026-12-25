---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/08-energy-methods/summary.md
source_hash: "ee96369e"
translator: agent
reviewed_by: ""
---

- Nhân phương trình với $u$ hoặc với $u_t$, lấy tích phân từng phần, rồi đọc dấu (@def:pne-energy-method). Với hiệu của hai nghiệm, điều này cho tính duy nhất.
- Nghiệm lớp $C^2$ trên $\bar U$ của $-\Delta u = f$ là duy nhất với điều kiện Dirichlet và điều kiện Robin. Với điều kiện Neumann, nghiệm duy nhất sai khác một hằng số trên mỗi thành phần liên thông (@prop:pne-elliptic).
- Một hàm điều hòa lớp $C^2$ trên $\bar U$ có tích phân Dirichlet nhỏ nhất trong mọi hàm có cùng giá trị biên với nó (@thm:pne-dirichlet). Nhưng có những giá trị biên liên tục mà với chúng mọi tích phân như vậy đều vô hạn (@prop:pne-hadamard).
- Trong không gian năng lượng $V(U)$, năng lượng $\frac12 D(v) - \int_U f v \, dx$ có đúng một điểm cực tiểu với mỗi $f \in L^2(U)$, trên mọi tập mở bị chặn. Điểm đó là nghiệm yếu của $-\Delta u = f$ (@thm:pne-weak).
- Năng lượng của một sóng trên một tập bị chặn với mép cố định hoặc tự do là hằng số, và nghiệm là duy nhất (@thm:pne-wave-uniqueness).
- Năng lượng trong một nón co lại với tốc độ $1$ không tăng (@thm:pne-cone). Vậy sóng có tốc độ hữu hạn trong mọi số chiều. Trong $\mathbb{R}^3$, bài toán Cauchy đặt chỉnh (@cor:pne-wave-r3).
- Với nhiệt và thành lạnh, $\lVert u \rVert^2$ giảm với tốc độ ít nhất là $2\lambda_1$, và $D(u) \le \frac{\lVert g \rVert^2}{2t}$ (@prop:pne-heat-decay). Lôgarit của $\lVert u \rVert$ là hàm lồi, nên quá khứ là duy nhất (@thm:pne-backward).
- Sự tắt dần cho suy giảm theo hàm mũ trên một tập bị chặn, và hệ số tắt dần tốt nhất là $2\sqrt{\lambda_1}$ (@prop:pne-damped). Trên đường thẳng, hai nửa của năng lượng trở nên bằng nhau (@prop:pne-equipartition).
- Lược đồ Crank-Nicolson làm giảm chuẩn sau mỗi bước (@prop:pne-crank). Lược đồ nhảy cóc bảo toàn một năng lượng rời rạc, dương khi $\lambda < 1$ (@prop:pne-leapfrog).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D(v)$ | tích phân Dirichlet của $v$ | @sec:pne-laplace |
| $D(u, v)$ | tích phân của tích các gradient của $u$ và $v$ | @sec:pne-counterexample |
| $J(v)$ | năng lượng của $v$ với nguồn $f$ | @sec:pne-counterexample |
| $E(t)$ | năng lượng của một sóng tại thời điểm $t$ | @sec:pne-waves |
| $e(t)$ | năng lượng trên lát cắt của một nón tại thời điểm $t$ | @sec:pne-cone |
| $\langle V, W \rangle$ | tích trong rời rạc của hai hàng | @sec:pne-schemes |
| $E^{k+1/2}$ | năng lượng rời rạc của các hàng $k$ và $k + 1$ của lược đồ nhảy cóc | @sec:pne-schemes |
