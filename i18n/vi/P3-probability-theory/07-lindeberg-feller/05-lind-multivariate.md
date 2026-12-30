---
title: Vectơ Gauss và định lý giới hạn trung tâm trong R^d
source: content/P3-probability-theory/07-lindeberg-feller/05-lind-multivariate.md
source_hash: "70d15075"
translator: agent
reviewed_by: ""
---

Định lý giới hạn trung tâm cho vectơ ngẫu nhiên cần một phân phối chuẩn trên $\mathbb{R}^d$. Hàm mật độ không phải là công cụ phù hợp cho việc này, vì giới hạn có thể nằm trên một không gian con. Hàm đặc trưng thì phù hợp, và chúng làm cho toàn bộ lý thuyết trở nên ngắn gọn.

## Vectơ Gauss

::: example ex:lind-correlated-pair (Một cặp tương quan)
Cho $Z_1, Z_2$ độc lập và chuẩn tắc, và đặt $X = (Z_1, \ 0.8 Z_1 + 0.6 Z_2)$. Mỗi tọa độ đều chuẩn tắc, vì $0.8^2 + 0.6^2 = 1$, và $\operatorname{Cov}(X_1, X_2) = 0.8$. Với $t = (t_1, t_2)$, tính độc lập và @prop:chf-table cho
$$ \varphi_X(t) = \mathbb{E} e^{i (t_1 + 0.8 t_2) Z_1 + i \, 0.6 t_2 Z_2} = e^{-(t_1 + 0.8 t_2)^2/2 - 0.36 t_2^2/2} = e^{-(t_1^2 + 1.6 t_1 t_2 + t_2^2)/2} . $$
Số mũ là $-\frac12 \langle t, \Sigma t \rangle$ với $\Sigma = \begin{pmatrix} 1 & 0.8 \\ 0.8 & 1 \end{pmatrix}$, ma trận các hiệp phương sai. Vectơ này có phân phối chuẩn hai chiều của @def:bivariate-normal với $\rho = 0.8$. Mỗi hình chiếu $\langle a, X \rangle$ đều chuẩn: với $a = (1, 1)$ nó là $1.8 Z_1 + 0.6 Z_2$, với phương sai $3.6 = \langle a, \Sigma a \rangle$. @fig:lind-gaussian-vector vẽ một mẫu của cặp này và của một hình chiếu.
:::

::: figure fig:lind-gaussian-vector {fig=p3-lind-gaussian-vector width=1.0 panels=2}
(a) $1000$ trong $2000$ giá trị của cặp trong @ex:lind-correlated-pair, với các elip $\langle x, \Sigma^{-1} x \rangle = c$ chứa $50\%$ và $95\%$ của phân phối, và hướng $a = (1, 1)/\sqrt{2}$. (b) Biểu đồ tần suất của $2000$ hình chiếu $\langle a, X \rangle$, so với hàm mật độ chuẩn có phương sai $\langle a, \Sigma a \rangle = 1.8$.
:::

::: definition def:lind-gaussian-vector (Vectơ Gauss)
Cho $\mu \in \mathbb{R}^d$, và cho $\Sigma$ là một ma trận $d \times d$ đối xứng nửa xác định dương (@def:positive-semidefinite). Một vectơ ngẫu nhiên $X$ trong $\mathbb{R}^d$ là một **vectơ Gauss** với trung bình $\mu$ và hiệp phương sai $\Sigma$ khi
$$ \varphi_X(t) = \mathbb{E} e^{i \langle t, X \rangle} = \exp\Big( i \langle t, \mu \rangle - \frac12 \langle t, \Sigma t \rangle \Big) \qquad \text{với mọi } t \in \mathbb{R}^d . $$ {#eq:lind-gaussian-chf}
Ta viết $X \sim N(\mu, \Sigma)$. Theo @prop:chf-vector-uniqueness, phân phối được xác định bởi $\mu$ và $\Sigma$.
:::

::: lean def:lind-gaussian-vector
:::

Ma trận $\Sigma$ có thể suy biến. Với $d = 1$ và $\Sigma = 0$, phân phối là khối lượng điểm tại $\mu$, và với vectơ $(Z, Z)$, ma trận là $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ và phân phối nằm trên đường chéo. Các phân phối như vậy không có hàm mật độ trên $\mathbb{R}^d$.

::: proposition prop:lind-gaussian-linear (Các tính chất của vectơ Gauss)
1. Với mỗi $\mu$ và mỗi ma trận đối xứng nửa xác định dương $\Sigma$, tồn tại một vectơ Gauss $N(\mu, \Sigma)$: nếu $\Sigma = A A^{\mathsf T}$ và $Z$ có các tọa độ chuẩn tắc độc lập, thì $\mu + AZ \sim N(\mu, \Sigma)$.
2. Nếu $X \sim N(\mu, \Sigma)$ trong $\mathbb{R}^d$, $B$ là một ma trận $m \times d$ và $c \in \mathbb{R}^m$, thì $BX + c \sim N(B \mu + c, B \Sigma B^{\mathsf T})$.
3. Một vectơ ngẫu nhiên $X$ là vectơ Gauss khi và chỉ khi $\langle a, X \rangle$ chuẩn hoặc là hằng số với mỗi $a \in \mathbb{R}^d$.
4. Nếu $X \sim N(\mu, \Sigma)$, thì $\mathbb{E} X = \mu$ và $\operatorname{Cov}(X_i, X_j) = \Sigma_{ij}$.
:::

::: proof
1. Theo @thm:spectral-real, $\Sigma = Q \Lambda Q^{\mathsf T}$ với $Q$ trực giao và $\Lambda$ chéo. Các phần tử của $\Lambda$ là $\langle q, \Sigma q \rangle \ge 0$ với các cột $q$ của $Q$, nên $A = Q \Lambda^{1/2}$ là ma trận thực, và $A A^{\mathsf T} = \Sigma$. Theo @prop:chf-vector-uniqueness và @prop:chf-table, $\varphi_Z(s) = \prod_j e^{-s_j^2/2} = e^{-\lvert s \rvert^2/2}$. Khi đó
$$ \varphi_{\mu + AZ}(t) = e^{i \langle t, \mu \rangle} \, \mathbb{E} e^{i \langle A^{\mathsf T} t, Z \rangle} = e^{i \langle t, \mu \rangle - \lvert A^{\mathsf T} t \rvert^2 / 2} , $$
và $\lvert A^{\mathsf T} t \rvert^2 = \langle t, A A^{\mathsf T} t \rangle = \langle t, \Sigma t \rangle$.

2. Với $s \in \mathbb{R}^m$, $\langle s, BX + c \rangle = \langle B^{\mathsf T} s, X \rangle + \langle s, c \rangle$. Vậy $\varphi_{BX + c}(s) = e^{i \langle s, c \rangle} \varphi_X(B^{\mathsf T} s)$, chính là @eq:lind-gaussian-chf với $B\mu + c$ và $B \Sigma B^{\mathsf T}$. Ma trận này đối xứng và nửa xác định dương, vì $\langle s, B \Sigma B^{\mathsf T} s \rangle = \langle B^{\mathsf T} s, \Sigma B^{\mathsf T} s \rangle \ge 0$.

3. Nếu $X \sim N(\mu, \Sigma)$, phần 2 với ma trận $1 \times d$ là $a^{\mathsf T}$ cho $\langle a, X \rangle \sim N(\langle a, \mu \rangle, \langle a, \Sigma a \rangle)$, là hằng số khi $\langle a, \Sigma a \rangle = 0$. Ngược lại, giả sử mỗi $\langle a, X \rangle$ chuẩn hoặc là hằng số. Lấy $a$ trong các vectơ đơn vị, mỗi tọa độ có phương sai hữu hạn, nên $\mu = \mathbb{E} X$ và ma trận $\Sigma$ các hiệp phương sai tồn tại, và $\Sigma$ nửa xác định dương. Biến $\langle a, X \rangle$ có trung bình $\langle a, \mu \rangle$ và phương sai $\langle a, \Sigma a \rangle$, nên $\varphi_X(a) = \varphi_{\langle a, X \rangle}(1) = e^{i \langle a, \mu \rangle - \langle a, \Sigma a \rangle / 2}$.

4. Theo phần 3, $\langle a, X \rangle \sim N(\langle a, \mu \rangle, \langle a, \Sigma a \rangle)$ với mỗi $a$. Các vectơ đơn vị $a = e_i$ cho $\mathbb{E} X_i = \mu_i$ và $\operatorname{Var} X_i = \Sigma_{ii}$. Các vectơ $a = e_i + e_j$ cho $\operatorname{Var}(X_i + X_j) = \Sigma_{ii} + 2 \Sigma_{ij} + \Sigma_{jj}$, và do đó $\operatorname{Cov}(X_i, X_j) = \Sigma_{ij}$.
:::

::: lean prop:lind-gaussian-linear
:::

::: proposition prop:lind-uncorrelated-independent (Các tọa độ Gauss không tương quan thì độc lập)
Cho $X \sim N(\mu, \Sigma)$. Nếu $\Sigma$ chéo, các tọa độ $X_1, \ldots, X_d$ độc lập. Tổng quát hơn, nếu các tọa độ tách thành hai nhóm với $\Sigma_{ij} = 0$ khi $i$ thuộc nhóm thứ nhất và $j$ thuộc nhóm thứ hai, thì hai nhóm độc lập.
:::

::: proof
Với $\Sigma$ chéo, số mũ trong @eq:lind-gaussian-chf là $\sum_j (i t_j \mu_j - \Sigma_{jj} t_j^2 / 2)$, nên $\varphi_X(t) = \prod_j \varphi_{X_j}(t_j)$, với $X_j \sim N(\mu_j, \Sigma_{jj})$ theo phần 3 của @prop:lind-gaussian-linear. Theo phần 2 của @prop:chf-vector-uniqueness, các tọa độ độc lập. Với hai nhóm, $\varphi_X$ tách theo cùng cách thành tích của một hàm của nhóm thứ nhất các $t_j$ và một hàm của nhóm thứ hai. Chứng minh của @prop:chf-vector-uniqueness áp dụng được cho hai vectơ con theo cùng cách.
:::

::: lean prop:lind-uncorrelated-independent
:::

Không thể làm yếu điều kiện $X$ là vectơ Gauss thành điều kiện các tọa độ chuẩn. @pit:jd-normal-marginals đưa ra hai biến chuẩn tắc có hiệp phương sai $0$ nhưng phụ thuộc. Cặp này không phải là vectơ Gauss, vì $X + Y$ có một nguyên tử tại $0$.

## Định lý giới hạn trung tâm trong R^d

::: theorem thm:lind-multivariate (Định lý giới hạn trung tâm trong R^d)
Cho $X_1, X_2, \ldots$ là các vectơ ngẫu nhiên độc lập trong $\mathbb{R}^d$ có cùng phân phối, trung bình $\mu$, và các mômen bậc hai hữu hạn, với ma trận các hiệp phương sai $\Sigma$. Khi đó
$$ \frac{X_1 + \cdots + X_n - n \mu}{\sqrt{n}} \Rightarrow N(0, \Sigma) . $$
:::

::: proof
Gọi $T_n$ là vectơ ở vế trái, và cho $W \sim N(0, \Sigma)$. Cố định $a \in \mathbb{R}^d$. Các biến $\langle a, X_k \rangle$ độc lập cùng phân phối, với trung bình $\langle a, \mu \rangle$ và phương sai $v = \langle a, \Sigma a \rangle$. Nếu $v > 0$, @thm:chf-clt cho $\langle a, T_n \rangle \Rightarrow N(0, v)$. Nếu $v = 0$, thì $\langle a, X_k \rangle = \langle a, \mu \rangle$ hầu chắc chắn, và $\langle a, T_n \rangle = 0$. Trong cả hai trường hợp, $\langle a, T_n \rangle \Rightarrow \langle a, W \rangle$, theo phần 3 của @prop:lind-gaussian-linear. Theo @thm:chf-cramer-wold, $T_n \Rightarrow W$.
:::

::: lean thm:lind-multivariate
:::

Điều kiện Lindeberg mở rộng theo cùng cách. Nếu các hình chiếu của một mảng tam giác các vectơ thỏa mãn nó theo mọi hướng, và các hiệp phương sai của các tổng theo hàng dần tới $\Sigma$, thì các tổng theo hàng dần tới $N(0, \Sigma)$. @exr:lind-vector-lindeberg yêu cầu chứng minh điều này.

## Thống kê khi bình phương Pearson

Gieo một con xúc xắc cân đối $n = 600$ lần, và gọi $O_1, \ldots, O_6$ là số lần xuất hiện của các mặt. Thống kê Pearson của @def:sim-chi-squared là $X^2 = \sum_i (O_i - 100)^2 / 100$. Với hạt giống $2$, chương trình Go lặp lại thí nghiệm $20\,000$ lần. Trung bình của $X^2$ là $5.0134$, và $X^2 > 11.0705$ xảy ra trong một tỉ lệ $0.0505$ các lần chạy. Với phân phối khi bình phương $\chi^2(5)$, trung bình là $5$ và xác suất là $0.05$. @fig:lind-multinomial cho thấy toàn bộ phân phối. P1 đã phát biểu giới hạn này mà không chứng minh. Đây là chứng minh.

::: figure fig:lind-multinomial {fig=p3-lind-multinomial width=0.8}
Biểu đồ tần suất của thống kê Pearson cho $20\,000$ thí nghiệm, mỗi thí nghiệm gồm $600$ lần gieo một con xúc xắc cân đối, so với hàm mật độ của $\chi^2(5)$. Phần đuôi được tô đậm $X^2 > 11.07$ có xác suất $0.05$ dưới $\chi^2(5)$.
:::

::: proposition prop:lind-pearson (Phân phối giới hạn của thống kê Pearson)
Cho $p_1, \ldots, p_k > 0$ với $\sum_i p_i = 1$. Cho $J_1, J_2, \ldots$ độc lập với $\mathbb{P}(J = i) = p_i$, gọi $O_i$ là số các $m \le n$ với $J_m = i$, và đặt $X_n^2 = \sum_i (O_i - n p_i)^2 / (n p_i)$. Khi đó $X_n^2 \Rightarrow \chi^2(k - 1)$.
:::

::: proof
Đặt $q = (\sqrt{p_1}, \ldots, \sqrt{p_k})$, một vectơ đơn vị. Với một lần thử $J$, gọi $V$ là vectơ có các tọa độ $V_i = (\mathbf{1}\{J = i\} - p_i)/\sqrt{p_i}$. Khi đó $\mathbb{E} V = 0$, và
$$ \operatorname{Cov}(V_i, V_j) = \frac{p_i \mathbf{1}\{i = j\} - p_i p_j}{\sqrt{p_i p_j}} = \mathbf{1}\{i = j\} - q_i q_j , $$
nên ma trận các hiệp phương sai là $P = I - q q^{\mathsf T}$. Vectơ $Y_n$ có các tọa độ $(O_i - n p_i)/\sqrt{n p_i}$ bằng $(V^{(1)} + \cdots + V^{(n)})/\sqrt{n}$, một tổng trên $n$ lần thử. Theo @thm:lind-multivariate, $Y_n \Rightarrow W \sim N(0, P)$. Ánh xạ $y \mapsto \lvert y \rvert^2$ liên tục, nên theo @thm:wconv-mapping, $X_n^2 = \lvert Y_n \rvert^2 \Rightarrow \lvert W \rvert^2$.

Còn phải tìm phân phối của $\lvert W \rvert^2$. Ma trận $P$ là phép chiếu trực giao lên siêu phẳng $q^\perp$ (@def:orthogonal-projection). Nó đối xứng với $P^2 = P$. Cho $Z$ chuẩn tắc trong $\mathbb{R}^k$. Theo phần 2 của @prop:lind-gaussian-linear, $PZ \sim N(0, P P^{\mathsf T}) = N(0, P)$, nên $\lvert W \rvert^2$ có phân phối của $\lvert PZ \rvert^2$. Bổ sung $u_k = q$ thành một cơ sở trực chuẩn $u_1, \ldots, u_k$ của $\mathbb{R}^k$, và gọi $U$ là ma trận trực giao có các hàng $u_i$. Khi đó $UZ \sim N(0, U U^{\mathsf T}) = N(0, I)$, nên các số $\langle u_i, Z \rangle$ độc lập và chuẩn tắc, theo @prop:lind-uncorrelated-independent. Vì $PZ = \sum_{i < k} \langle u_i, Z \rangle u_i$,
$$ \lvert PZ \rvert^2 = \sum_{i=1}^{k-1} \langle u_i, Z \rangle^2 \sim \chi^2(k - 1) , $$
theo sự kiện được phát biểu sau @def:cl-chi-squared. @exr:lind-chi-squared chứng minh lại điều này bằng hàm sinh mômen.
:::

::: lean prop:lind-pearson
:::

Chứng minh cho thấy $k - 1$ đến từ đâu. Các số đếm thỏa mãn $\sum_i O_i = n$, nên $\langle q, Y_n \rangle = \sum_i (O_i - n p_i)/\sqrt{n} = 0$, và $Y_n$ nằm trong siêu phẳng $q^\perp$ có số chiều $k - 1$.

::: check chk:lind-multivariate
1. Cho $X \sim N(0, \Sigma)$ với $\Sigma$ trong @ex:lind-correlated-pair. Tìm phân phối của $X_1 - X_2$, và một số $c$ sao cho $X_1$ và $X_2 - cX_1$ độc lập.
2. Với con xúc xắc, $p_i = \frac16$. Viết ma trận $P$ trong chứng minh của @prop:lind-pearson, và kiểm tra rằng $P q = 0$.
3. Có phải mọi vectơ có các tọa độ là các biến chuẩn độc lập đều là vectơ Gauss không?
:::
