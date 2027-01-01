---
title: Tóm tắt
source: content/C24-control-theory/05-lyapunov-control/summary.md
source_hash: "48360ff9"
translator: agent
reviewed_by: ""
---

- Một thanh trên một chiếc xe với một động cơ yếu có năng lượng $E$ của @eq:lyct-energy (@sec:lyct-opening). Chừng nào $E < 0$, luật điều khiển @eq:lyct-swing-law làm $E$ tăng về $0$, năng lượng của trạng thái đứng yên ở đỉnh.
- Một hàm Lyapunov không bị chặn theo bán kính cho tính ổn định tiệm cận toàn cục, và với $\dot V \le 0$ nguyên lý LaSalle chỉ cần điều kiện không có nghiệm nào khác $0$ giữ $\dot V = 0$ (@thm:lyct-global). Không có tính không bị chặn theo bán kính thì điều này không đúng (@ex:lyct-not-proper). Các hàm so sánh cho cận @eq:lyct-kl (@thm:lyct-kl), và bổ đề Barbalat xử lý các hệ phụ thuộc vào thời gian (@lem:lyct-barbalat).
- Mỗi điểm cân bằng ổn định mũ có một hàm Lyapunov với các cận bậc hai của @eq:lyct-converse (@thm:lyct-converse). Một hàm như vậy chặn ảnh hưởng của một sai số nhỏ của mô hình (@prop:lyct-robust).
- Tính ổn định từ đầu vào tới trạng thái chặn trạng thái bởi điểm xuất phát và độ lớn của đầu vào (@def:lyct-iss). Một hàm Lyapunov ISS suy ra tính chất này (@thm:lyct-iss), và một hệ nối tầng gồm một hệ ISS và một hệ ổn định tiệm cận toàn cục thì ổn định tiệm cận toàn cục (@thm:lyct-cascade).
- Một hàm Lyapunov điều khiển có tính chất điều khiển nhỏ cho một luật điều khiển thuộc lớp $C^1$ ngoài $0$ và liên tục tại $0$, theo công thức Sontag @eq:lyct-sontag (@thm:lyct-sontag).
- Phương pháp cuốn chiếu thêm một bộ tích phân vào một hệ đã biết một luật điều khiển và một hàm Lyapunov (@thm:lyct-backstepping). Luật điều khiển năng lượng đu thanh lên với $\lvert u \rvert < 1.54 k$, và sau đó một luật điều khiển tuyến tính giữ nó ở đỉnh (@thm:lyct-swing-up, @ex:lyct-swing-weak).
- Nếu một trường Lipschitz địa phương làm $0$ ổn định tiệm cận, thì nó ánh xạ mỗi hình cầu nhỏ lên một lân cận của $0$ (@thm:lyct-brockett). Vậy một hệ không có trường trôi và có ít đầu vào hơn số trạng thái thì không có luật điều khiển Lipschitz địa phương nào làm ổn định (@cor:lyct-driftless), và xe một bánh là một ví dụ.
- Một tập $h \ge 0$ với $\nabla h \ne 0$ trên biên của nó bất biến khi và chỉ khi trường không hướng ra ngoài tập đó (@thm:lyct-nagumo). Điều kiện chắn @eq:lyct-barrier suy ra tính bất biến (@prop:lyct-barrier), và bộ lọc an toàn @eq:lyct-filter là điều khiển an toàn gần một luật điều khiển mong muốn nhất, Lipschitz địa phương và an toàn (@thm:lyct-safety-filter).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E$ | năng lượng $\frac12 \theta'^2 + \cos \theta - 1$ của thanh, bằng $0$ tại trạng thái đứng yên ở đỉnh | @sec:lyct-opening |
| $\varphi_t$ | luồng của $x' = f(x)$, với $\varphi_t(\xi)$ là giá trị tại thời điểm $t$ của nghiệm xuất phát từ $\xi$ | @sec:lyct-global |
| $\dot V$ | đạo hàm $\nabla V \cdot f$ của một hàm $V$ dọc theo các nghiệm của $x' = f(x)$ | @sec:lyct-global |
| $\Omega_c$ | tập mức dưới $\{ x : V(x) \le c \}$ của một hàm $V$ | @sec:lyct-global |
| $\mathcal{K}$ | lớp các hàm liên tục tăng ngặt $\alpha$ trên $[0, \infty)$ với $\alpha(0) = 0$ | @sec:lyct-global |
| $\mathcal{K}_\infty$ | lớp các hàm thuộc lớp $\mathcal{K}$ dần tới $\infty$ | @sec:lyct-global |
| $\mathcal{KL}$ | lớp các hàm $\beta(r, t)$ thuộc lớp $\mathcal{K}$ theo $r$, không tăng theo $t$ và dần tới $0$ khi $t \to \infty$ | @sec:lyct-global |
| $\lVert u \rVert_t$ | cận trên đúng cốt yếu của chuẩn của một đầu vào $u$ trên $[0, t]$ | @sec:lyct-iss |
| $a(x)$ | số hạng trường trôi $\nabla V(x) \cdot f(x)$ của đạo hàm của $V$ dọc theo $x' = f(x) + G(x) u$ | @sec:lyct-clf |
| $b(x)$ | hàng $\nabla V(x)^{\mathsf T} G(x)$ nhân với điều khiển trong đạo hàm của $V$ | @sec:lyct-clf |
| $\phi$ | hàm của hai số trong công thức Sontag | @sec:lyct-clf |
| $h$ | hàm có tập $h \ge 0$ là tập an toàn | @sec:lyct-safety |
| $K(x)$ | tập các điều khiển tại $x$ thỏa mãn điều kiện chắn | @sec:lyct-safety |
