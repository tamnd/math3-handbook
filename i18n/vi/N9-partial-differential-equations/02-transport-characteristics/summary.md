---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/02-transport-characteristics/summary.md
source_hash: "ccad57d4"
translator: agent
reviewed_by: ""
---

- Phương trình $u_t + b \cdot \nabla u = 0$ với $b$ hằng nói rằng một đạo hàm theo hướng bằng $0$. Nghiệm $C^1$ duy nhất của nó với $u(x, 0) = g(x)$ là $g(x - bt)$ (@prop:pfo-constant). Nguồn và tắt dần cho một tích phân dọc theo quỹ đạo (@prop:pfo-source).
- Với một trường $b$ lớp $C^1$ có dòng tồn tại với mọi thời gian, nghiệm là $u(x, t) = g(\varphi_{-t}(x))$ (@thm:pfo-transport). Nghiệm là hằng dọc theo mỗi quỹ đạo của dòng.
- Với $\sum a_i(x, u)u_{x_i} = c(x, u)$, đồ thị của một nghiệm gồm các đường cong đặc trưng. Nếu mặt dữ kiện không đặc trưng tại một điểm thì có đúng một nghiệm gần điểm đó (@thm:pfo-local).
- Phương trình $u_t + a(u)u_x = 0$ mang mỗi giá trị đi với tốc độ $F = a \circ g$. Một nghiệm $C^1$ tồn tại đến $T = -1/\inf F'$, và với mọi thời gian nếu $F' \ge 0$ (@thm:pfo-breaking). Nếu $g$ bị chặn và $0 < T < \infty$ thì $u$ vẫn bị chặn nhưng $u_x$ không bị chặn khi $t \to T$. Với $u_t + uu_x = 0$ và $g = \frac{1}{1 + x^2}$, ta có $T = \frac{8}{3\sqrt3} = 1.5396$.
- Mật độ của một chất di chuyển theo $b$ là $\rho_0(\varphi_{-t}(x)) \det D\varphi_{-t}(x)$, và khối lượng của một tập di chuyển là hằng (@prop:pfo-continuity).
- Trong một quần thể có cấu trúc tuổi, các đường đời là các đường đặc trưng và các lượt sinh là dữ kiện biên. Tốc độ tăng trưởng là nghiệm thực duy nhất của $\int e^{-ra} \beta(a) S(a) \, da = 1$ (@prop:pfo-population).
- Với $g$ khả tích địa phương, $g(x - bt)$ là nghiệm duy nhất của phương trình dạng tích phân, sai khác một tập có độ đo $0$ (@prop:pfo-integrated). Một bước nhảy di chuyển với tốc độ $b$ và không bị làm trơn.
- Lược đồ ngược gió lấy trung bình của các giá trị cũ khi số Courant $\lambda = \frac{b\tau}{h}$ không vượt quá $1$. Khi đó nó tuân theo một nguyên lý cực đại, và sai số của nó không vượt quá $\frac12 (1 - \lambda) btMh$ với dữ kiện có $|g''| \le M$ (@thm:pfo-upwind). Lược đồ hiện trung tâm tăng không bị chặn với mọi $\lambda > 0$ (@prop:pfo-centered).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi_t$ | dòng của trường $b$, tức là $\varphi_t(\xi)$ là vị trí vào thời điểm $t$ của hạt xuất phát tại $\xi$ | @sec:pfo-flow |
| $T$ | thời điểm vỡ, số $T$ lớn nhất sao cho có một nghiệm $C^1$ với $0 \le t < T$ | @sec:pfo-breaking |
| $J_t$ | định thức Jacobi $\det D \varphi_t$ của dòng | @sec:pfo-continuity |
| $S(a)$ | tỉ lệ cá thể mới sinh sống đến tuổi $a$ | @sec:pfo-population |
| $R_0$ | số lượt sinh trung bình của một cá thể mới sinh trong suốt cuộc đời của nó | @sec:pfo-population |
| $\lambda$ | số Courant $b \tau/h$ | @sec:pfo-upwind |
| $U_j^k$ | giá trị mà lược đồ tính được tại $x = jh$ và $t = k \tau$ | @sec:pfo-upwind |
