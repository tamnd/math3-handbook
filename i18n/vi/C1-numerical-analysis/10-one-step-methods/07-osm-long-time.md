---
title: Dáng điệu trên thời gian dài
source: content/C1-numerical-analysis/10-one-step-methods/07-osm-long-time.md
source_hash: "24200a1c"
translator: agent
reviewed_by: ""
---

@thm:osm-convergence chặn sai số trên một khoảng cố định $[t_0, T]$, và cận đó tăng như $e^{\Lambda T}$. Quỹ đạo của các hành tinh, các phân tử trong một mô phỏng và con lắc của @fig:osm-pendulum phải được theo dõi qua hàng nghìn chu kỳ. Trên những khoảng thời gian như vậy, bậc của một phương pháp không phải là câu hỏi duy nhất. Điều quan trọng nữa là phương pháp có giữ được các đại lượng mà phương trình giữ hay không.

## Năng lượng của bộ dao động

Lấy bộ dao động điều hòa $y_1' = y_2$, $y_2' = -y_1$, với năng lượng $E = \frac{1}{2} (y_1^{2} + y_2^{2})$. Các nghiệm của nó là các đường tròn, và $E$ không đổi. Viết $y = y_1 + i y_2$ như một số phức, khi đó phương trình là $y' = -i y$. Mọi phương pháp của chương này trở thành $y_{n + 1} = R(-ih) \, y_n$ với hàm $R$ của phương trình thử $y' = \lambda y$, và năng lượng thay đổi theo thừa số $\lvert R(-ih) \rvert^{2}$ ở mỗi bước.

- *Phương pháp Euler:* $R(z) = 1 + z$, và $\lvert 1 - ih \rvert^{2} = 1 + h^{2}$. Năng lượng tăng theo thừa số $1 + h^{2}$ ở mỗi bước.
- *Phương pháp Runge-Kutta cổ điển:* $R(z) = 1 + z + \frac{1}{2} z^{2} + \frac{1}{6} z^{3} + \frac{1}{24} z^{4}$. Một phép tính cho $\lvert R(-ih) \rvert^{2} = 1 - \frac{1}{72} h^{6} + \frac{1}{576} h^{8}$. Năng lượng giảm chậm.
- *Phương pháp hình thang:* $R(z) = (1 + \frac{1}{2} z) / (1 - \frac{1}{2} z)$, và $\lvert R(-ih) \rvert = 1$, vì tử số và mẫu số là hai số phức liên hợp. Năng lượng giữ đúng không đổi (@exr:osm-trapezoid-energy).

@fig:osm-energy cho thấy sai số tương đối của năng lượng qua 1,000 chu kỳ với 100 bước mỗi chu kỳ, $h = 2\pi/100$. Năng lượng của phương pháp Euler tăng $48$ phần trăm trong chu kỳ đầu tiên và tăng 50 lần sau mười chu kỳ, vì $(1 + h^{2})^{1000} = e^{3.94}$. Sai số của RK4 tăng $8.5 \cdot 10^{-8}$ mỗi chu kỳ, tỉ lệ với thời gian, đến $8.5 \cdot 10^{-5}$ sau 1,000 chu kỳ. Sai số của phương pháp hình thang ở mức làm tròn. Phương pháp thứ tư, Euler symplectic, có một sai số lớn $3$ phần trăm nhưng hoàn toàn không tăng.

::: figure fig:osm-energy {fig=c1-osm-energy width=0.8}
Sai số tương đối lớn nhất của năng lượng $\lvert E_n / E_0 - 1 \rvert$ trong mỗi chu kỳ cho bộ dao động điều hòa, với 100 bước mỗi chu kỳ qua 1,000 chu kỳ, trên các thang lôgarit. Phương pháp Euler ra khỏi đồ thị sau 10 chu kỳ, và sai số của phương pháp Runge-Kutta cổ điển tăng tỉ lệ với thời gian. Phương pháp Euler symplectic giữ gần $0.03$, và phương pháp hình thang ở mức làm tròn.
:::

Sự khác biệt giữa RK4 và phương pháp hình thang là vấn đề cấu trúc, chứ không phải vấn đề bậc: phương pháp hình thang có bậc 2, và năng lượng của nó chính xác.

## Phương pháp Euler symplectic

Viết một hệ cơ học dưới dạng $q' = p$, $p' = F(q)$, với vị trí $q$ và động lượng $p$; với bộ dao động, $F(q) = -q$. [Phương pháp Euler symplectic]{.idx} cập nhật hai phần lần lượt, mỗi phần dùng các giá trị mới nhất:
$$ p_{n + 1} = p_n + h F(q_n) , \qquad q_{n + 1} = q_n + h p_{n + 1} . $$ {#eq:osm-symplectic-euler}
Phương pháp này hiện, tốn một lần tính $F$ mỗi bước, và có bậc 1, giống phương pháp Euler.

```go file=examples/C1/ode/ode.go region=symplectic-euler
p1 := axpy(p, h, force(q)) // p_{n+1} = p_n + h F(q_n)
q1 := axpy(q, h, p1)       // q_{n+1} = q_n + h p_{n+1}
return q1, p1
```

Với bộ dao động, nó giữ chính xác một năng lượng ở gần. Đặt $\tilde E = \frac{1}{2} (p^{2} + q^{2} - h p q)$. Từ $p_n = p_{n + 1} + h q_n$ và $q_{n + 1} = q_n + h p_{n + 1}$,
$$ p_n^{2} + q_n^{2} - h p_n q_n = p_{n + 1}^{2} + h p_{n + 1} q_n + q_n^{2} = p_{n + 1}^{2} + q_{n + 1}^{2} - h p_{n + 1} q_{n + 1} , $$
trong đó bước cuối dùng $q_{n + 1} (q_{n + 1} - h p_{n + 1}) = q_{n + 1} q_n = q_n^{2} + h p_{n + 1} q_n$. Vậy $\tilde E$ không đổi dọc theo các điểm tính được. Vì $\lvert pq \rvert \le E$, năng lượng thật thỏa $\lvert E_n - \tilde E \rvert \le \frac{1}{2} h E_n$. Ở đây $E_0 = \tilde E$, vì $p_0 = 0$, nên $E_n (1 - \frac{1}{2} h) \le E_0$, và sai số tương đối của năng lượng luôn dưới $h / (2 - h) = 0.032$ với mọi thời gian, như @fig:osm-energy cho thấy. Các điểm tính được nằm trên một elip gần đường tròn, và chúng không bao giờ rời khỏi elip đó.

Điều này không riêng gì cho bộ dao động. Một phương pháp là [symplectic]{.idx} nếu mỗi bước bảo toàn diện tích trong mặt phẳng pha, và tổng quát hơn, bảo toàn dạng symplectic của một hệ Hamilton. Với các phương pháp như vậy và một bước cố định, lý thuyết phân tích sai số ngược cho thấy các điểm tính được gần với nghiệm chính xác của một hệ Hamilton đã được sửa đổi. Khi đó sai số năng lượng giữ ở cỡ $h^{p}$ trong những khoảng thời gian tăng theo hàm mũ của $1/h$ [@hairer2006]. Ngành nghiên cứu các phương pháp giữ các cấu trúc như vậy được gọi là [tích phân hình học]{.idx}. Phương pháp Euler symplectic, phương pháp Störmer-Verlet bậc 2 và một số phương pháp Runge-Kutta ẩn là symplectic; các phương pháp Runge-Kutta hiện như RK4 thì không.

::: pitfall pit:osm-adaptive-structure
Điều khiển cỡ bước như trong @sec:osm-step-control phá hỏng dáng điệu trên thời gian dài của một phương pháp symplectic: với các bước thay đổi theo nghiệm, sai số năng lượng lại trôi dần. Với các mô phỏng dài của hệ cơ học, các chương trình dùng một phương pháp symplectic với bước cố định, hoặc các kỹ thuật bước biến thiên đặc biệt [@hairer2006].
:::

::: check chk:osm-long-time
1. Phương pháp Euler với $h = 0.01$ làm năng lượng của bộ dao động thay đổi theo thừa số nào sau 1,000 bước?
2. Tính $\lvert R(-ih) \rvert$ cho phương pháp Euler ẩn. Năng lượng của nó tăng hay giảm?
3. Với phương pháp Euler symplectic trên bộ dao động, chứng minh rằng nói chung $p_{n + 1}^{2} + q_{n + 1}^{2} \ne p_n^{2} + q_n^{2}$, khi xuất phát từ $(q_0, p_0) = (1, 0)$.
:::
