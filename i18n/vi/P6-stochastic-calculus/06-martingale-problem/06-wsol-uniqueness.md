---
title: Tính duy nhất
source: content/P6-stochastic-calculus/06-martingale-problem/06-wsol-uniqueness.md
source_hash: "ce957ae0"
translator: agent
reviewed_by: ""
---

Một nghiệm của bài toán martingale là một phân phối trên các quỹ đạo, và hai phân phối trên $C^d$ trùng nhau ngay khi các phân phối hữu hạn chiều của chúng trùng nhau. Các phân phối tại một thời điểm được xác định bởi một phương trình lùi, giống như $\mathbb{E} f(B_t)$ được xác định bởi phương trình truyền nhiệt trong @prop:itof-heat. Sau đó phép lấy điều kiện xác định phần còn lại.

::: theorem thm:wsol-uniqueness (Tính duy nhất từ phương trình lùi)
Cho $a$ bị chặn và $b$ bị chặn trên các tập compact. Giả sử với mỗi $f \in C_c^\infty(\mathbb{R}^d)$ có một hàm bị chặn $u_f \in C^{1, 2}([0, \infty) \times \mathbb{R}^d)$ với
$$ \partial_t u_f = \mathcal{L} u_f \quad \text{trên } (0, \infty) \times \mathbb{R}^d , \qquad u_f(0, \cdot) = f , $$ {#eq:wsol-backward}
trong đó các đạo hàm cấp một và cấp hai của hàm này theo $y$ bị chặn trên $[0, T] \times \mathbb{R}^d$ với mỗi $T$. Khi đó, với mỗi $x$, bài toán martingale cho $(a, b)$ có nhiều nhất một nghiệm xuất phát từ $x$, và mỗi nghiệm $\mathbb{P}$ thỏa mãn
$$ \mathbb{E}^{\mathbb{P}} [ f(X_t) \mid \mathcal{C}_s ] = u_f(t - s, X_s) \qquad \text{với } s \le t . $$ {#eq:wsol-conditional}
:::

::: proof
Giả sử $\mathbb{P}$ giải bài toán martingale xuất phát từ $x$. Theo @thm:wsol-equivalence, phần 2, mà chứng minh chỉ dùng $a$ và $b$, ta có $X = x + M + \int b(X) \, ds$ với một martingale địa phương liên tục $M$ và $\langle M^i, M^j \rangle = \int a_{ij}(X) \, ds$. Cố định $f$ và $t$, và đặt $g(r, y) = u_f(t - r, y)$ với $r \le t$. Theo công thức Itô có thời gian (@cor:itof-time),
$$ g(r, X_r) = g(0, x) + \sum_i \int_0^r \partial_i g(q, X_q) \, dM^i_q + \int_0^r (\partial_q g + \mathcal{L} g)(q, X_q) \, dq . $$
Hàm dưới dấu tích phân cuối cùng là $-\partial_t u_f + \mathcal{L} u_f = 0$. Tích phân ngẫu nhiên có móc $\int_0^r \nabla g^{\mathsf T} a \nabla g \, dq$, bị chặn với $r \le t$, nên nó là một martingale trên $[0, t]$ (@prop:qvs-h2-bracket). Do đó $\mathbb{E}[g(t, X_t) \mid \mathcal{C}_s] = g(s, X_s)$, và đây là @eq:wsol-conditional vì $g(t, \cdot) = f$.

Cho $\mathbb{P}'$ là một nghiệm thứ hai, và cho $0 \le t_1 < \dots < t_n$ và $f_1, \dots, f_n \in C_c^\infty$. Theo @eq:wsol-conditional với $s = t_{n-1}$,
$$ \mathbb{E}^{\mathbb{P}} \prod_{k=1}^n f_k(X_{t_k}) = \mathbb{E}^{\mathbb{P}} \Bigl[ \prod_{k=1}^{n-1} f_k(X_{t_k}) \; u_{f_n}(t_n - t_{n-1}, X_{t_{n-1}}) \Bigr] , $$
và điều tương tự đúng với $\mathbb{P}'$. Hàm ở bên trong bị chặn và liên tục theo $(X_{t_1}, \dots, X_{t_{n-1}})$. Vậy nếu các phân phối của vectơ này dưới $\mathbb{P}$ và dưới $\mathbb{P}'$ trùng nhau, thì các giá trị của hai vế dưới $\mathbb{P}$ và dưới $\mathbb{P}'$ cũng trùng nhau. Với $n = 1$, cả hai vế là $u_{f_1}(t_1, x)$. Hàm chỉ tiêu của một tích các hộp mở là giới hạn tăng của các tích $f_1(y_1) \cdots f_n(y_n)$ với $f_k \in C_c^\infty$, và các hộp này lập thành một π-hệ sinh ra các tập Borel của $(\mathbb{R}^d)^n$. Vậy theo quy nạp theo $n$ và @thm:salg-pi-lambda, $\mathbb{P}$ và $\mathbb{P}'$ có cùng các phân phối hữu hạn chiều. Các phân phối hữu hạn chiều xác định phân phối trên $\mathcal{C}$, vì các tập trụ tạo thành một π-hệ sinh ra $\mathcal{C}$, nên $\mathbb{P} = \mathbb{P}'$.
:::

::: example ex:wsol-ou-backward (Quá trình Ornstein-Uhlenbeck)
Cho $d = m = 1$, $b(y) = -y$ và $a = 1$, nên $\mathcal{L} f = -y f' + \frac12 f''$. Với $f \in C_c^\infty$, đặt $s_t^2 = (1 - e^{-2t})/2$ và
$$ u_f(t, y) = \mathbb{E} f(y e^{-t} + s_t Z) , \qquad Z \sim N(0, 1) . $$
Lấy đạo hàm dưới dấu trung bình cho $\partial_y u_f = e^{-t} \, \mathbb{E} f'(\cdot)$ và $\partial_{yy} u_f = e^{-2t} \, \mathbb{E} f''(\cdot)$, cả hai đều bị chặn. Theo công thức tích phân từng phần cho phân phối chuẩn, $\mathbb{E} [Z \varphi(Z)] = \mathbb{E} \varphi'(Z)$, ta có
$$ \partial_t u_f = -y e^{-t} \, \mathbb{E} f'(\cdot) + s_t s_t' \, \mathbb{E} f''(\cdot) = -y \, \partial_y u_f + \tfrac12 \partial_{yy} u_f , $$
vì $s_t s_t' = \frac12 e^{-2t}$. Dù $s_t'$ không xác định tại $t = 0$, công thức $\partial_t u_f = -y e^{-t} \, \mathbb{E} f'(\cdot) + \frac12 e^{-2t} \, \mathbb{E} f''(\cdot)$ thác triển liên tục tới $t = 0$, nên $u_f \in C^{1, 2}([0, \infty) \times \mathbb{R})$. Vậy @thm:wsol-uniqueness áp dụng được, và cùng với nghiệm của @prop:ssde-ou và phần 1 của @thm:wsol-equivalence, bài toán là đặt chỉnh. Theo @eq:wsol-conditional, khi biết $\mathcal{C}_s$, phân phối của $X_t$ là phân phối chuẩn với trung bình $X_s e^{-(t - s)}$ và phương sai $s_{t-s}^2$. @fig:wsol-marginals vẽ các hàm mật độ khi xuất phát từ $x = 1$. Khi $t \to \infty$, chúng dần tới mật độ của $N(0, \frac12)$, phân phối dừng của @prop:ssde-ou.
:::

::: figure fig:wsol-marginals {fig=p6-wsol-marginals width=0.95}
Các hàm mật độ của $X_t$ với quá trình Ornstein-Uhlenbeck xuất phát từ $1$ của @ex:wsol-ou-backward, tại $t = 0.1$, $0.3$, $1$ và $3$, và mật độ dừng của $N(0, \frac12)$ (nét đứt). Đỉnh hạ từ $1.33$ tại $t = 0.1$ xuống gần $1/\sqrt\pi = 0.564$, và tâm $e^{-t}$ di chuyển về $0$.
:::

Với các hệ số trơn, có thể giải phương trình lùi bằng lý thuyết phương trình parabolic [@stroockvaradhan1979, Chapter 3], và khi đó @thm:wsol-uniqueness áp dụng được. Với các hệ số chỉ đo được, không có sẵn nghiệm cổ điển nào, và các ước lượng của $u$ trong $L^p$ thay thế cho nó. Đây là nội dung của định lý sau, được phát biểu ở đây mà không chứng minh.

::: theorem thm:wsol-stroock-varadhan (Stroock và Varadhan, chỉ phát biểu)
Cho $a$ bị chặn, liên tục và eliptic đều, và cho $b$ là một hàm Borel bị chặn. Khi đó bài toán martingale cho $(a, b)$ là đặt chỉnh. Nguồn là [@stroockvaradhan1969]; định lý được chứng minh trong [@stroockvaradhan1979, Chapter 7].
:::

Đây là **định lý Stroock-Varadhan**. Kết hợp với @thm:wsol-equivalence, định lý cho biết: khi các hệ số như vậy, có một nghiệm yếu xuất phát từ mỗi $x$ và có tính duy nhất theo phân phối. Độ trôi có thể có bước nhảy: $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$ có đúng một phân phối. Trong trường hợp một chiều, còn có một kết quả mạnh hơn. Zvonkin đã chứng minh tính duy nhất theo quỹ đạo cho $dX_t = b(X_t) \, dt + dB_t$ với $b$ là hàm Borel bị chặn [@zvonkin1974], nên theo @thm:wsol-yamada-watanabe, các nghiệm của nó là nghiệm mạnh.

::: check chk:wsol-uniqueness
1. Với $b = 0$ và $a = 1$, $u_f$ là gì, và @eq:wsol-conditional nói gì?
2. Vì sao phép quy nạp không cần tính liên tục của $u_{f_n}(t, \cdot)$, mà chỉ cần tính bị chặn và tính đo được của nó?
:::
