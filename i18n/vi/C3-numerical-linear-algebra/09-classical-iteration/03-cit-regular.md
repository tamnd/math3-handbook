---
title: Phép tách chính quy
source: content/C3-numerical-linear-algebra/09-classical-iteration/03-cit-regular.md
source_hash: "f3e89e36"
translator: agent
reviewed_by: ""
---

Một phép tách $A = M - N$ cho phép lặp $M x_{k+1} = N x_k + b$ với ma trận $G = M^{-1} N$. Varga đã tìm ra một lớp phép tách mà với chúng dấu của $A^{-1}$ quyết định sự hội tụ.

::: definition def:cit-regular-splitting (Phép tách chính quy)
Một phép tách $A = M - N$ là một **phép tách chính quy** nếu $M$ khả nghịch, $M^{-1} \ge 0$ và $N \ge 0$.
:::

::: lean def:cit-regular-splitting
:::

Nếu $A = D - L - U$ với $D > 0$ là ma trận đường chéo và $L, U \ge 0$, thì Jacobi ($M = D$, $N = L + U$) và Gauss-Seidel ($M = D - L$, $N = U$) là chính quy. Với Gauss-Seidel, $D^{-1} L$ là tam giác dưới ngặt, nên $(D^{-1} L)^{n} = 0$ và
$$ (D - L)^{-1} = \Bigl( \sum_{k=0}^{n-1} (D^{-1} L)^{k} \Bigr) D^{-1} \ge 0 . $$

## Sự hội tụ của một phép tách chính quy

::: theorem thm:cit-regular-splitting (Varga) {lean="none: chứng minh dùng một vectơ riêng không âm ứng với bán kính phổ của một ma trận không âm, lem:cit-nonnegative, và Mathlib không có định lý Perron-Frobenius"}
Cho $A = M - N$ là một phép tách chính quy và $G = M^{-1} N$. Khi đó $\rho(G) < 1$ khi và chỉ khi $A$ khả nghịch và $A^{-1} \ge 0$. Trong trường hợp này
$$ \rho(G) = \frac{\tau}{1 + \tau} , \qquad \tau = \rho(A^{-1} N) . $$ {#eq:cit-varga}
:::

::: proof
Giả sử $\rho(G) < 1$. Khi đó $(I - G)^{-1} = \sum_{k \ge 0} G^{k} \ge 0$, vì $G \ge 0$. Từ $A = M(I - G)$ ta được $A$ khả nghịch và $A^{-1} = (I - G)^{-1} M^{-1} \ge 0$.

Ngược lại, giả sử $A^{-1} \ge 0$, nên $A^{-1} N \ge 0$. Theo @lem:cit-nonnegative, $\lambda = \rho(G)$ là một trị riêng của $G$ với một vectơ riêng $w \ge 0$, $w \ne 0$. Từ $N w = \lambda M w = \lambda (A + N) w$ ta được $(1 - \lambda) N w = \lambda A w$. Nếu $\lambda = 1$ thì $A w = 0$, điều này không thể xảy ra. Vậy
$$ A^{-1} N w = \frac{\lambda}{1 - \lambda} \, w . $$
Vế trái $\ge 0$ và $w$ có một phần tử dương, nên $\lambda / (1 - \lambda) \ge 0$. Cùng với $\lambda \ge 0$, điều này cho $\lambda < 1$, và $\lambda / (1 - \lambda) \le \tau$, nên $\lambda \le \tau / (1 + \tau)$.

Với bất đẳng thức kia, @lem:cit-nonnegative cho $v \ge 0$, $v \ne 0$, với $A^{-1} N v = \tau v$. Từ $M = A + N = A(I + A^{-1} N)$ ta được $G = (I + A^{-1} N)^{-1} A^{-1} N$, nên $G v = \frac{\tau}{1 + \tau} v$. Do đó $\rho(G) \ge \tau / (1 + \tau)$.
:::

Hàm $t \mapsto t / (1 + t)$ tăng trên $[0, \infty)$. Vậy một $\tau$ nhỏ hơn cho một phép lặp nhanh hơn, và điều đó cho một cách so sánh hai phép tách.

::: proposition prop:cit-comparison (So sánh các phép tách) {lean="none: kết quả suy ra từ định lý Varga, thm:cit-regular-splitting, và tính đơn điệu của bán kính phổ trong lem:cit-nonnegative, cũng chưa được phát biểu"}
Cho $A = M_1 - N_1 = M_2 - N_2$ là hai phép tách chính quy với $A^{-1} \ge 0$. Nếu $N_1 \le N_2$ thì $\rho(M_1^{-1} N_1) \le \rho(M_2^{-1} N_2) < 1$.
:::

::: proof
Từ $A^{-1} \ge 0$ ta được $0 \le A^{-1} N_1 \le A^{-1} N_2$, nên $\tau_1 \le \tau_2$ theo @lem:cit-nonnegative. Áp dụng @eq:cit-varga cho cả hai phép tách.
:::

Ví dụ: với ma trận 5 điểm, Jacobi có $N = B$ và $A = 4I - B$. Các trị riêng của $A^{-1} B$ là $\beta / (4 - \beta)$ với các trị riêng $\beta$ của $B$, nên $\tau = \cos \pi h / (1 - \cos \pi h)$. Khi đó $\tau / (1 + \tau) = \cos \pi h$, khớp với @eq:cit-jacobi-eig.

## Định lý Stein-Rosenberg

::: theorem thm:cit-stein-rosenberg (Stein-Rosenberg) {lean="none: chứng minh dùng các tính chất Perron-Frobenius của lem:cit-nonnegative, và Mathlib không có định lý Perron-Frobenius"}
Cho $A = D - L - U$ với $D$ là ma trận đường chéo dương, và $L, U \ge 0$ lần lượt là tam giác dưới ngặt và tam giác trên ngặt. Khi đó $\rho(G_J) < 1$ khi và chỉ khi $\rho(G_{GS}) < 1$. Trong trường hợp này $\rho(G_{GS}) \le \rho(G_J)$.
:::

::: proof
Jacobi và Gauss-Seidel là các phép tách chính quy của $A$. Nếu một trong hai hội tụ thì $A^{-1} \ge 0$ theo @thm:cit-regular-splitting. Khi đó cùng định lý đó cho thấy phép tách kia cũng hội tụ. Hai phép tách có $N_{GS} = U \le L + U = N_J$, nên @prop:cit-comparison cho $\rho(G_{GS}) \le \rho(G_J)$.
:::

Ma trận $A$ của định lý là một ma trận Z. Khi hai phương pháp hội tụ, $A^{-1} \ge 0$, nên $A$ là một ma trận M theo @thm:cit-m-matrix. Vậy với một ma trận Z có đường chéo dương, Jacobi hội tụ đúng khi $A$ là một ma trận M. Định lý gốc của Stein và Rosenberg cũng bao gồm trường hợp $\rho(G_J) \ge 1$: khi đó $\rho(G_{GS}) \ge \rho(G_J)$, nên Gauss-Seidel là phương pháp tệ hơn (@exr:cit-stein-rosenberg-pf).

Định lý chỉ so sánh các bán kính phổ. Với ma trận 5 điểm, @sec:cit-young chỉ ra hệ thức chính xác $\rho(G_{GS}) = \rho(G_J)^{2}$. Không có các điều kiện về dấu thì không có phép so sánh tổng quát: với một số ma trận, Jacobi hội tụ còn Gauss-Seidel thì không, và với các ma trận khác thì ngược lại.

::: check chk:cit-regular
1. Với $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, tìm $\tau = \rho(A^{-1} N)$ cho phép tách Jacobi và kiểm tra @eq:cit-varga.
2. Phép tách $M = A$, $N = 0$ là chính quy khi $A^{-1} \ge 0$. @thm:cit-regular-splitting cho gì với nó?
3. Vì sao @thm:cit-stein-rosenberg không áp dụng cho một ma trận đối xứng xác định dương có các phần tử dương ngoài đường chéo?
:::
