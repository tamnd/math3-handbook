---
title: "Tóm tắt"
source: content/C1-numerical-analysis/11-multistep-methods/summary.md
source_hash: "45e4065e"
translator: agent
reviewed_by: ""
---

- *Các phương pháp Adams.* Lấy tích phân trên bước cuối của một đa thức nội suy các giá trị trước đó của $f$. Phương pháp Adams-Bashforth hiện $k$ bước có bậc $k$, và phương pháp Adams-Moulton ẩn với cùng các giá trị trước đó có bậc $k + 1$ và hằng số sai số nhỏ hơn (@prop:lmm-adams-coefficients). Một cặp dự báo và hiệu chỉnh tốn hai lần tính cho mỗi bước và ước lượng sai số của nó bằng mẹo Milne @eq:lmm-milne.
- *Dạng tổng quát.* Một phương pháp tuyến tính $k$ bước được cho bởi các đa thức đặc trưng $\rho$ và $\sigma$ của nó (@def:lmm-method, @def:lmm-characteristic). Nó có bậc $p$ khi các hằng số $C_0, \dots, C_p$ triệt tiêu (@thm:lmm-order-conditions), và hằng số sai số của nó là $C_{p + 1}/\sigma(1)$ (@def:lmm-error-constant). Các công thức vi phân lùi nội suy $y$ thay cho $f$ và có bậc $k$.
- *Tính nhất quán.* Phương pháp là nhất quán khi $\rho(1) = 0$ và $\rho'(1) = \sigma(1)$, tức là khi nó có bậc ít nhất 1 (@prop:lmm-consistency). Khi đó sai số địa phương là $o(h)$.
- *Tính ổn định không.* Phương pháp trên $y' = 0$ là một phương trình sai phân tuyến tính, có các nghiệm được dựng từ $n^{l} \zeta^{n}$ với các nghiệm $\zeta$ của $\rho$ (@thm:lmm-difference-equation). Điều kiện nghiệm đòi hỏi mọi nghiệm nằm trong đĩa đơn vị đóng và các nghiệm trên đường tròn là nghiệm đơn (@def:lmm-root-condition). Nó đúng khi và chỉ khi các lũy thừa của ma trận đồng hành bị chặn (@lem:lmm-companion-norm).
- *Định lý tương đương của Dahlquist.* Một phương pháp hội tụ khi và chỉ khi nó nhất quán và có tính ổn định không (@thm:lmm-equivalence). Một phương pháp bậc $p$ có tính ổn định không, với các sai số khởi đầu $O(h^{p})$, có sai số toàn cục $O(h^{p})$ (@thm:lmm-order-convergence).
- *Rào cản thứ nhất.* Một phương pháp $k$ bước có tính ổn định không thì có bậc không quá $k + 2$ khi $k$ chẵn, $k + 1$ khi $k$ lẻ, và $k$ nếu nó là phương pháp hiện (@thm:lmm-first-barrier). Các phương pháp nằm trên rào cản, như Milne-Simpson, bất ổn định yếu. BDF$k$ chỉ có tính ổn định không khi $k \le 6$ (@prop:lmm-bdf-zero-stable).
- *Thực hành.* Các phương pháp đa bước cần các giá trị khởi đầu, và việc đổi bước hoặc đổi bậc cần cẩn thận. Chúng có lợi khi các lần tính $f$ đắt và bài toán trơn. Trên bài toán Kepler với tâm sai nhỏ, một cặp PECE bậc 6 thắng một cặp Runge-Kutta có bước thích nghi, và với tâm sai lớn hơn thì cặp thích nghi thắng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho(\zeta)$ | đa thức đặc trưng thứ nhất của một phương pháp đa bước tuyến tính | @sec:lmm-general |
| $\sigma(\zeta)$ | đa thức đặc trưng thứ hai của một phương pháp đa bước tuyến tính | @sec:lmm-general |
| $C_q$ | hằng số thứ $q$ của một phương pháp đa bước tuyến tính, hệ số của $h^q y^{(q)}(t)$ trong sai số địa phương của nó | @sec:lmm-general |
| $\tau_{n + k}$ | sai số chặt cụt địa phương của một phương pháp đa bước tuyến tính tại bước $n$ | @sec:lmm-general |
