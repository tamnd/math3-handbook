---
title: Lời giải
source: content/A2-advanced-linear-algebra/13-matrix-analysis/solutions.md
source_hash: "613e2baf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:man-norms
1. $\lVert x \rVert_1 = 7$, $\lVert x \rVert_2 = 5$ và $\lVert x \rVert_\infty = 4$.
2. Các tổng cột là $4$ và $6$, nên $\lVert A \rVert_1 = 6$. Các tổng hàng là $3$ và $7$, nên $\lVert A \rVert_\infty = 7$. Và $\lVert A \rVert_F = \sqrt{1 + 4 + 9 + 16} = \sqrt{30}$.
3. $\lVert A \rVert = \lVert A^2 \rVert \le \lVert A \rVert^2$, và $\lVert A \rVert > 0$, nên $\lVert A \rVert \ge 1$.
:::

::: answer chk:man-spectral-radius
1. Ma trận thứ nhất là tam giác với trị riêng $1$ hai lần, nên $\rho = 1$. Ma trận thứ hai có các trị riêng $\pm 2$, nên $\rho = 2$.
2. Có. Trị riêng duy nhất là $0.5$, nên $\rho(A) = 0.5 < 1$ và $A^k \to 0$ theo @thm:man-gelfand, mặc dù $\lVert A \rVert_\infty = 100.5$.
3. $\rho(A) = 0.5$, nên tổng là $(I - A)^{-1} = \frac{1}{0.75} \begin{bmatrix} 1 & 0.5 \\ 0.5 & 1 \end{bmatrix} = \begin{bmatrix} 4/3 & 2/3 \\ 2/3 & 4/3 \end{bmatrix}$.
:::

::: answer chk:man-perturbation
1. $\det A = 0.01$ và $A^{-1} = \begin{bmatrix} 101 & -100 \\ -100 & 100 \end{bmatrix}$. Vậy $\lVert A \rVert_\infty = 2.01$, $\lVert A^{-1} \rVert_\infty = 201$ và $\kappa_\infty(A) = 404.01$.
2. Theo @eq:man-residual-bound sai số tương đối nhiều nhất là $10^8 \cdot 10^{-15} = 10^{-7}$, nên khoảng bảy chữ số là đúng.
3. $r = b - y = (0, 1)$ và $\lVert y \rVert_2 = 1$, nên $E = r y^{\mathsf T} = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, với $\lVert E \rVert_2 = 1$.
:::

::: answer chk:man-gershgorin
1. Các đĩa có tâm $4$, $0$ và $-4$ và bán kính $1$, $2$ và $1$. Chúng cắt trục thực theo $[3, 5]$, $[-2, 2]$ và $[-5, -3]$, và chúng rời nhau. Vậy mỗi đĩa chứa một trị riêng, và trị riêng đó là thực, vì ma trận đối xứng.
2. Có. Nó trội đường chéo ngặt: $3 > 2$, $4 > 3$ và $2 > 1$.
3. Theo @prop:man-bauer-fike với $\kappa_2(V) = 1$, mỗi trị riêng nằm trong khoảng cách $0.1$ tới $1$, $2$ hoặc $3$. Ba đĩa rời nhau, và lập luận của @thm:man-gershgorin cho $A + tE$ đặt một trị riêng vào mỗi đĩa.
:::

::: answer chk:man-min-max
1. Theo @cor:man-interlacing, $5 \ge \mu_1 \ge 2 \ge \mu_2 \ge -1$.
2. $E$ đối xứng, nên $\lVert E \rVert_2 = \rho(E) \le \lVert E \rVert_\infty \le 10 \cdot 0.01 = 0.1$. Theo @cor:man-weyl mỗi trị riêng dịch chuyển nhiều nhất $0.1$.
3. $a_{ii} = R_A(e_i) \le \lambda_1(A)$ theo @thm:man-courant-fischer với $k = 1$.
:::

::: answer chk:man-perron-frobenius
1. Ma trận thứ nhất bất khả quy nhưng không nguyên thủy. Ma trận thứ hai không bất khả quy: $a_{21} = 0$, nên đồ thị không có đường đi từ 1 tới 2. Ma trận thứ ba nguyên thủy, vì bình phương của nó $\begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ là dương.
2. Đồ thị có chu trình $1 \to 3 \to 2 \to 1$, nên ma trận bất khả quy. Các tổng hàng là $3$, $4$ và $3$, nên $3 \le r \le 4$ theo @cor:man-collatz-wielandt.
3. Các trị riêng là $0$ và $3$, nên $r = 3$. Từ $x_1 + x_2 = 3x_1$ ta được $x_2 = 2x_1$, và vectơ Perron là $(1, 2)/3$.
:::

::: answer chk:man-markov
1. Các trị riêng là $1$ và $0.7$, và như trong @exr:man-two-state-rate, $P^k x - q = 0.7^k (x - q)$. Ta cần $0.7^k \le 10^{-6}$, nên $k \ge 6 / \log_{10}(1/0.7) \approx 38.7$, và $39$ bước là đủ.
2. $\gamma = (1 + \cos(\pi/2))/2 = 1/2$. Các trị riêng là $1$, $1/2$, $0$ và $1/2$.
3. Ma trận của nó có trị riêng $\cos \pi = -1$. Xuất phát từ trạng thái 1, bước đi ở một trạng thái lẻ sau một số chẵn bước và ở một trạng thái chẵn sau một số lẻ bước, nên $P^k e_1$ luân phiên giữa hai vectơ.
:::

## Bài tập

::: solution exr:man-norms-compute
1. $\lVert x \rVert_1 = 5$, $\lVert x \rVert_2 = 3$ và $\lVert x \rVert_\infty = 2$, và $2 \le 3 \le 5 \le 3 \cdot 2$.
2. Các tổng cột và các tổng hàng đều bằng $3$, nên $\lVert A \rVert_1 = \lVert A \rVert_\infty = 3$. $A$ đối xứng với các trị riêng $3$ và $1$, nên $\lVert A \rVert_2 = 3$. Và $\lVert A \rVert_F = \sqrt{4 + 1 + 1 + 4} = \sqrt{10} \approx 3.16$.
3. $\rho(A) = 3$. Nó bằng ba chuẩn toán tử, đúng như @prop:man-rho-norm cho phép, và nó nhỏ hơn $\lVert A \rVert_F$.
:::

::: solution exr:man-gershgorin-compute
1. Các đĩa hàng có tâm $4$, $1$ và $0.5$ và bán kính $2$, $0.2$ và $0.2$. Chúng rời nhau, nên mỗi đĩa chứa một trị riêng. Các đĩa cột có bán kính $0.1$, $2.2$ và $0.1$. Đĩa thứ hai chứa đĩa thứ ba, nên các đĩa cột cho một trị riêng trong đĩa tâm $4$ bán kính $0.1$, và hai trị riêng trong hợp của các đĩa còn lại.
2. Ma trận là thực, nên các trị riêng không thực của nó đi theo cặp $\lambda$ và $\overline{\lambda}$. Một đĩa có tâm thực thì đối xứng qua trục thực. Nếu nó chứa một $\lambda$ không thực, nó cũng sẽ chứa $\overline{\lambda}$, tức là hai trị riêng.
3. Phần tử $(i, j)$ của $S^{-1} A S$ là $a_{ij} s_j / s_i$. Các bán kính trở thành $2/10 = 0.2$, $0.1 \cdot 10 + 0.1 = 1.1$ và $0.2$. Đĩa thứ nhất, tâm $4$ bán kính $0.2$, không cắt đĩa nào khác, vì đĩa thứ hai kết thúc tại $2.1$. Vậy trị riêng lớn nhất nằm trong $[3.8, 4.2]$. Nó bằng $4.065$.
:::

::: solution exr:man-cond-compute
1. $\det A = -1$ và $A^{-1} = \begin{bmatrix} -7 & 10 \\ 5 & -7 \end{bmatrix}$. Cả hai đều có tổng hàng lớn nhất là $17$, nên $\kappa_\infty(A) = 289$.
2. $x = (0, 0.1)$ và $x' = (-0.17, 0.22)$.
3. Thay đổi của $x$ là $(-0.17, 0.12)$, có chuẩn max $0.17$, và thay đổi tương đối là $0.17 / 0.1 = 1.7$. Thay đổi tương đối của $b$ là $0.01$. Tỉ số $170$ nhỏ hơn $\kappa_\infty(A) = 289$, và chặn $2.89$ được thỏa.
:::

::: solution exr:man-interlacing-check
1. $A$ có các trị riêng $2 + \sqrt{2} \approx 3.414$, $2$ và $2 - \sqrt{2} \approx 0.586$. Ma trận con đầu cỡ $2 \times 2$ có $3$ và $1$, và ma trận con đầu cỡ $1 \times 1$ có $2$.
2. $3.414 \ge 3 \ge 2 \ge 1 \ge 0.586$, và $3 \ge 2 \ge 1$.
3. Ma trận con là $2I$, với các trị riêng $2$ và $2$, và $3.414 \ge 2 \ge 2 \ge 2 \ge 0.586$.
:::

::: solution exr:man-irreducible-check
Ma trận thứ nhất có các cạnh $2 \to 1$, $3 \to 2$ và $1 \to 3$, một chu trình qua mọi đỉnh, nên nó bất khả quy. Các lũy thừa của nó là ma trận hoán vị, nên nó không nguyên thủy. Ma trận thứ hai có thêm cạnh $2 \to 3$, nên nó có các chu trình độ dài 3 và 2. Nó nguyên thủy, và $m$ nhỏ nhất là $5$. Các tổng hàng của nó là $1$, $1$ và $2$, nên $1 \le r \le 2$; thực ra $r \approx 1.325$ là nghiệm thực của $x^3 = x + 1$. Ma trận thứ ba là tam giác trên, nên đồ thị của nó không có cạnh nào từ một chỉ số nhỏ hơn tới một chỉ số lớn hơn, và nó không bất khả quy.
:::

::: solution exr:man-two-state-rate
1. Vết là $2 - a - b$, nên các trị riêng là $1$ và $1 - a - b$. Trạng thái dừng là $q = (b, a)/(a + b)$.
2. Các phần tử của $x - q$ có tổng bằng $0$, nên $x - q = c(1, -1)$. Ngoài ra $P(1, -1) = (1 - a - b)(1, -1)$. Vậy $P^k x - q = P^k (x - q) = (1 - a - b)^k (x - q)$.
3. $P$ nguyên thủy trừ khi $a = b = 1$. Nếu $a, b < 1$ thì $P > 0$; nếu một trong hai bằng $1$ thì $P^2 > 0$. Khi $a = b = 1$, $P$ là phép dịch vòng với trị riêng $-1$, và $P^k x$ luân phiên trừ khi $x = q$.
:::

::: solution exr:man-one-norm
Với mọi $x$, $\lVert Ax \rVert_1 = \sum_i |\sum_j a_{ij} x_j| \le \sum_j |x_j| \sum_i |a_{ij}|$, không vượt quá tổng cột lớn nhất nhân với $\lVert x \rVert_1$. Nếu cột $j$ có tổng lớn nhất, thì $x = e_j$ đạt chặn. Các tổng cột của các $|a_{ji}|$, các phần tử của $A^*$, là các tổng hàng của các $|a_{ij}|$, nên $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$.
:::

::: solution exr:man-frobenius
1. $\lVert A \rVert_F^2 = \operatorname{tr}(A^* A)$ là tổng các trị riêng $\sigma_i^2$ của $A^* A$, trong đó có $r$ trị riêng khác không. Vậy $\sigma_1^2 \le \lVert A \rVert_F^2 \le r \sigma_1^2$, và $\lVert A \rVert_2 = \sigma_1$.
2. Cho $b_j$ là các cột của $B$. Khi đó $\lVert AB \rVert_F^2 = \sum_j \lVert A b_j \rVert_2^2 \le \lVert A \rVert_2^2 \sum_j \lVert b_j \rVert_2^2 = \lVert A \rVert_2^2 \lVert B \rVert_F^2$.
3. Mọi chuẩn toán tử đều có $\lVert I \rVert = 1$, nhưng $\lVert I \rVert_F = \sqrt{n}$.
:::

::: solution exr:man-normal-powers
1. Theo @thm:spec-complex, $A = U \Lambda U^*$ với $U$ unita. Khi đó $\lVert A \rVert_2 = \lVert \Lambda \rVert_2 = \max |\lambda_i| = \rho(A)$. Lũy thừa $A^k = U \Lambda^k U^*$ cũng chuẩn tắc, nên $\lVert A^k \rVert_2 = \rho(A^k) = \rho(A)^k$.
2. $\lVert A \rVert_2 \approx 2.31$ và $A^2 = \begin{bmatrix} 0.81 & 3.4 \\ 0 & 0.64 \end{bmatrix}$ có $\lVert A^2 \rVert_2 \approx 3.55$, trong khi $\rho(A) = 0.9$. Ma trận này không chuẩn tắc: phần tử $(1, 1)$ của $A A^*$ là $4.81$, còn của $A^* A$ là $0.81$.
:::

::: solution exr:man-iteration
1. $D x_{k+1} = b - R x_k$ cho $x_{k+1} = -D^{-1} R x_k + D^{-1} b$, nên $B = -D^{-1} R$ và $c = D^{-1} b$. Một điểm bất động có $Dx + Rx = b$, tức là $Ax = b$.
2. Hàng $i$ của $B$ có các phần tử $-a_{ij}/a_{ii}$ với $j \ne i$ và $0$ trên đường chéo, nên tổng các độ lớn của nó là $R_i / |a_{ii}| < 1$. Vậy $\rho(B) \le \lVert B \rVert_\infty < 1$ theo @prop:man-rho-norm.
3. Nghiệm là $(1, 1)$, và $\lVert B \rVert_\infty = 1/3$. Các bước cho $x_1 = (1.25, 1.333)$, $x_2 = (0.917, 0.917)$ và $x_3 = (1.021, 1.028)$.
:::

::: solution exr:man-diag-dominant
Các trị riêng là thực theo @thm:cip-self-adjoint-real. Theo @thm:man-gershgorin mỗi trị riêng nằm trong một đĩa $|z - a_{ii}| \le R_i$ với $R_i < a_{ii}$, nên mỗi trị riêng đều dương, và $A$ xác định dương. Điều ngược lại sai: $\begin{bmatrix} 2 & 2 \\ 2 & 3 \end{bmatrix}$ có các trị riêng $(5 \pm \sqrt{17})/2 > 0$, nhưng hàng đầu tiên của nó không trội.
:::

::: solution exr:man-row-sums
1. $A \mathbf{1} = c \mathbf{1}$ với $\mathbf{1} > 0$, nên theo phần 3 của @thm:man-perron-frobenius, $\mathbf{1}$ là một bội của vectơ Perron và $c = r$. Vectơ Perron là $\mathbf{1}/n$.
2. Các tổng hàng của $P^{\mathsf T}$ là các tổng cột của $P$, đều bằng $1$, và $P^{\mathsf T}$ bất khả quy. Vậy $\rho(P) = \rho(P^{\mathsf T}) = 1$.
3. Đồ thị có các cạnh $2 \to 1$, $1 \to 2$, $3 \to 2$ và $2 \to 3$, nên ma trận bất khả quy. Mọi tổng hàng đều bằng $4$, nên $r = 4$.
:::

::: solution exr:man-steady-exists
1. Theo @exr:man-row-sums, $\rho(P) = 1$, và @thm:man-perron-frobenius cho một vectơ riêng $x > 0$ ứng với $1$. Chuẩn hóa nó để có tổng $1$, ta được một trạng thái dừng $q > 0$. Mọi trạng thái dừng là một vectơ riêng $y \ge 0$ ứng với $1$, nên theo phần 3 nó là một bội của $x$, và tổng $1$ xác định bội đó.
2. $q = (1, 1, 1, 1)/4$. Khi đó $P e_1 = (e_2 + e_4)/2$ và $P^2 e_1 = (e_1 + e_3)/2$, và từ đó hai vectơ luân phiên nhau.
:::

::: solution exr:man-hilbert-digits
Trên một máy thử, các ước lượng là $2.84 \times 10^4$, $3.39 \times 10^{10}$ và $3.9 \times 10^{16}$. Các sai số lớn nhất là $5 \times 10^{-13}$, $7 \times 10^{-7}$ và $2.5 \times 10^{-2}$, so với $\kappa_1 u \approx 3 \times 10^{-12}$, $4 \times 10^{-6}$ và $4$. Vậy $y$ có khoảng 12, 6 và 1 chữ số đúng. Với $n = 12$ chặn không hứa hẹn gì cả, và kết quả vẫn tốt hơn chặn một chút, như trong @fig:man-error-bound. Các chữ số cuối có thể khác trên một máy khác.
:::

::: hint exr:man-weyl-general
Lấy bao tuyến tính của các vectơ riêng của $A$ ứng với $\lambda_i, \dots, \lambda_n$, bao tuyến tính của các vectơ riêng của $B$ ứng với $\lambda_j, \dots, \lambda_n$, và bao tuyến tính của các vectơ riêng của $A + B$ ứng với $\lambda_1, \dots, \lambda_{i+j-1}$. Đếm số chiều để tìm một vectơ $x \ne 0$ nằm trong cả ba, và so sánh các thương Rayleigh tại $x$.
:::

::: hint exr:man-jordan-split
Vectơ $(1, \lambda, \dots, \lambda^{n-1})$ là một vectơ riêng với mỗi căn bậc $n$ (gọi là $\lambda$) của $\varepsilon$. Vậy $V = DF$ với $D = \operatorname{diag}(1, \delta, \dots, \delta^{n-1})$, $\delta = |\varepsilon|^{1/n}$, và $F$ có các cột trực giao cùng độ dài. Trong phần 2 chặn là $\kappa_2(V) |\varepsilon|$.
:::

::: hint exr:man-periodic
Cho $Aw = \lambda w$. Bước 5 của chứng minh @thm:man-perron-frobenius cho $|w| = x > 0$ sau khi chuẩn hóa, nên $w = Dx$ với $D$ chéo và $|d_{ii}| = 1$. Cho $C = e^{-i\theta} D^{-1} A D$. Khi đó $Cx = rx$ và $|c_{ij}| = a_{ij}$; hãy chứng minh rằng $C = A$. Khi đó các số $e^{i\theta}$ lập thành một nhóm hữu hạn với phép nhân.
:::
