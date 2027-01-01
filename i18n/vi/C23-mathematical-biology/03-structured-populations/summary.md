---
title: Tóm tắt
source: content/C23-mathematical-biology/03-structured-populations/summary.md
source_hash: "9cdd769f"
translator: agent
reviewed_by: ""
---

- Một ma trận Leslie @eq:popm-leslie có các độ mắn đẻ $f_i \ge 0$ ở hàng đầu và các tỉ lệ sống sót $s_i \in [0, 1]$ ở ngay dưới đường chéo, và $\ell_i = s_1 \cdots s_{i-1}$ (@def:popm-leslie). Nếu $\ell_i f_i > 0$ với một $i$ nào đó, thì phương trình Euler-Lotka @eq:popm-euler-lotka có đúng một nghiệm $\lambda > 0$. Nghiệm đó là $\rho(L)$ và là một nghiệm đơn của đa thức đặc trưng (@prop:popm-euler-lotka).
- Cho mọi $s_i > 0$ và $f_m > 0$. Khi đó $L$ bất khả quy, và $L$ nguyên thủy khi và chỉ khi các tuổi có sinh đẻ có ước chung lớn nhất bằng 1 (@prop:popm-primitive).
- Cho $A \ge 0$ bất khả quy, với nghiệm Perron $\lambda$ và các vectơ Perron $w, v > 0$ với $v^{\mathsf T} w = 1$. Các trung bình theo thời gian của $\lambda^{-t} A^t$ dần tới $w v^{\mathsf T}$; nếu $A$ nguyên thủy thì chính các lũy thừa cũng dần tới đó, với tốc độ cấp số nhân (@thm:popm-growth). Với một ma trận Leslie, @eq:popm-leslie-vectors cho $w$, $v$ và $\bar T$ (@cor:popm-leslie-vectors).
- Cho $A = F + S$ bất khả quy, với $F \ge 0$, $F \ne 0$, $S \ge 0$ và $\rho(S) < 1$, và đặt $R_0 = \rho(F (I - S)^{-1})$. Khi đó $1 < \lambda \le R_0$, hoặc $\lambda = R_0 = 1$, hoặc $R_0 \le \lambda < 1$. Nếu $S \ne 0$, các bất đẳng thức là ngặt (@thm:popm-r0).
- Cho $F \ge 0$, $F \ne 0$, và cho $V$ khả nghịch với $V_{ij} \le 0$ khi $i \ne j$ và $V^{-1} \ge 0$. Nếu $F - V + cI$ bất khả quy với một $c > 0$ nào đó làm cho nó $\ge 0$, thì $s(F - V)$ cùng dấu với $\rho(F V^{-1}) - 1$ (@thm:popm-metzler).
- Với một trị riêng thực đơn và $v^{\mathsf T} w = 1$, ta có $\partial \lambda / \partial a_{ij} = v_i w_j$, và các độ co giãn có tổng bằng 1 nếu $\lambda \ne 0$ (@thm:popm-sensitivity). Với một ma trận Leslie có mọi $s_a > 0$, độ co giãn $e_a$ theo tỉ lệ sống sót $s_a$ được cho bởi @eq:popm-hamilton. Nó không tăng theo $a$, và nó bằng 0 sau tuổi có sinh đẻ cuối cùng (@thm:popm-hamilton).
- Trong thời gian liên tục, $k = \ell f$ là hàm sinh sản theo tuổi (@def:popm-maternity). Nếu $k \ge 0$ không bằng $0$ hầu khắp nơi, thì $\psi$ giảm ngặt trên khoảng $I$ của nó, và phương trình Euler-Lotka $\psi(r) = 1$ có nhiều nhất một nghiệm. Một nghiệm thì cùng dấu với $R_0 - 1$, nhưng nghiệm có thể không tồn tại (@lem:popm-lotka-root).
- Cho $r$ là một nghiệm với $\kappa < \infty$. Cho $G$ đo được và bị chặn địa phương, với $e^{-rt} G(t)$ khả tích Riemann trực tiếp. Khi đó phương trình đổi mới có đúng một nghiệm bị chặn địa phương $B$, và $e^{-rt} B(t) \to c^*$ của @eq:popm-renewal-limit (@thm:popm-renewal).
- Nếu thêm $W < \infty$ và $n_0 = h \, e^{-rb} \ell$ với $0 \le h \le C$, thì $c^* \in [0, C]$, và $e^{-rt} n(t, \cdot) \to c^* e^{-ra} \ell$ trong $L^1$. Nếu $c^* > 0$, các tỉ phần tuổi dần tới $e^{-ra} \ell(a) / W$ (@cor:popm-stable-age).
- Cho $A$ là một ma trận Metzler với $A + cI$ bất khả quy, và đặt $\lambda = s(A)$, với $w, v$ như trong @eq:popm-entropy-vectors. Với mọi $H$ lồi, entropy tương đối tổng quát $\mathcal{H}(t)$ không tăng (@thm:popm-relative-entropy). Do đó $e^{-\lambda t} n(t) \to m^* w$ (@cor:popm-convergence).
- Cho các hệ số $\lambda_t > 0$ là i.i.d. với $\mathbb{E} \lvert \ln \lambda_1 \rvert < \infty$. Khi đó $\frac1t \ln N_t \to \mathbb{E} \ln \lambda_1$ hầu chắc chắn, trong khi $\mathbb{E} N_t = N_0 (\mathbb{E} \lambda_1)^t$. Vậy trung bình có thể tăng trong khi hầu hết mọi đường đi đều bị tuyệt chủng (@thm:popm-geometric-mean).
- Với các ma trận ngẫu nhiên i.i.d. có $\mathbb{E} \ln^+ \lVert A_1 \rVert < \infty$, ta có $\frac1t \mathbb{E} \ln \lVert P_t \rVert \to \gamma$. Giới hạn hầu chắc chắn chỉ được phát biểu, không được chứng minh (@prop:popm-random-matrices).
- Trong một ngân hàng hạt với tỉ lệ sống sót $\sigma > 0$ và sản lượng $Y \ge 0$, $\mathbb{E} Y < \infty$, tốc độ $\Lambda$ là hàm lõm. Mọi hạt nên nảy mầm khi và chỉ khi $\mathbb{E}(\sigma / Y) \le 1$ (@prop:popm-seed-bank).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | ma trận Leslie | @sec:popm-opening |
| $f_i$ | độ mắn đẻ của lớp tuổi i | @sec:popm-leslie |
| $s_i$ | tỉ lệ sống sót từ lớp i sang lớp i + 1 | @sec:popm-leslie |
| $\ell_i$ | xác suất đạt tới lớp tuổi i | @sec:popm-leslie |
| $\lambda$ | hệ số tăng trưởng, nghiệm Perron | @sec:popm-leslie |
| $w$ | phân bố ổn định, vectơ Perron bên phải | @sec:popm-growth |
| $v$ | các giá trị sinh sản, vectơ Perron bên trái | @sec:popm-growth |
| $\bar T$ | thời gian thế hệ | @sec:popm-growth |
| $F$ | phần sinh của một ma trận dự phóng | @sec:popm-r0 |
| $S$ | phần sống sót của một ma trận dự phóng | @sec:popm-r0 |
| $K$ | ma trận thế hệ kế tiếp $F (I - S)^{-1}$ | @sec:popm-r0 |
| $R_0$ | số sinh sản thuần $\rho(K)$ | @sec:popm-r0 |
| $V$ | các tốc độ chết và tốc độ chuyển trong một mô hình giai đoạn | @sec:popm-r0 |
| $s(A)$ | phần thực lớn nhất của một trị riêng của $A$ | @sec:popm-r0 |
| $e_{ij}$ | độ co giãn của $\lambda$ theo $a_{ij}$ | @sec:popm-sensitivity |
| $\ell$ | hàm sống sót | @sec:popm-renewal |
| $f$ | độ mắn đẻ ở tuổi a trong thời gian liên tục | @sec:popm-renewal |
| $k$ | hàm sinh sản theo tuổi $\ell f$ | @sec:popm-renewal |
| $n(t, a)$ | mật độ các con cái tuổi a tại thời điểm t | @sec:popm-renewal |
| $B$ | tốc độ sinh | @sec:popm-renewal |
| $G$ | số sinh từ các con cái còn sống tại thời điểm 0 | @sec:popm-renewal |
| $\psi$ | biến đổi Laplace của $k$ | @sec:popm-renewal |
| $r$ | tốc độ tăng trưởng, nghiệm của $\psi(r) = 1$ | @sec:popm-renewal |
| $\kappa$ | tuổi trung bình của các con mẹ trong quần thể ổn định | @sec:popm-renewal |
| $W$ | tích phân của $e^{-ra} \ell(a)$ | @sec:popm-renewal |
| $c^*$ | giới hạn của $e^{-rt} B(t)$ | @sec:popm-renewal |
| $\mathcal{H}$ | entropy tương đối tổng quát | @sec:popm-relative-entropy |
| $u_i$ | tỉ số $e^{-\lambda t} n_i(t) / w_i$ | @sec:popm-relative-entropy |
| $m^*$ | số được bảo toàn $v^{\mathsf T} n(0)$ | @sec:popm-relative-entropy |
| $N_t$ | cỡ quần thể tại thời điểm t trong một môi trường ngẫu nhiên | @sec:popm-random-environment |
| $P_t$ | tích $A_t \cdots A_1$ | @sec:popm-random-environment |
| $\gamma$ | tốc độ tăng trưởng ngẫu nhiên | @sec:popm-random-environment |
| $\sigma$ | tỉ lệ sống sót của một hạt trong đất | @sec:popm-random-environment |
| $g$ | tỉ lệ số hạt nảy mầm | @sec:popm-random-environment |
| $Y$ | sản lượng của một hạt nảy mầm | @sec:popm-random-environment |
| $\Lambda$ | tốc độ tăng trưởng của một ngân hàng hạt | @sec:popm-random-environment |
