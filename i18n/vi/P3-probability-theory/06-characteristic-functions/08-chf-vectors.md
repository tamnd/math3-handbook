---
title: Vectơ ngẫu nhiên, Cramér-Wold và Bochner
source: content/P3-probability-theory/06-characteristic-functions/08-chf-vectors.md
source_hash: "831d4a94"
translator: agent
reviewed_by: ""
---

Cho $X$ và $Y$ là các dấu cân đối độc lập, mỗi dấu bằng $\pm 1$ với xác suất $\frac12$, và xét cặp $(X, XY)$. Bốn giá trị $(\pm 1, \pm 1)$ của nó đều có xác suất $\frac14$. Trung bình của $e^{i(sX + tXY)}$ trên bốn giá trị là
$$ \frac14 \big( e^{i(s + t)} + e^{i(s - t)} + e^{i(-s - t)} + e^{i(-s + t)} \big) = \cos s \cos t , $$
tức là tích các hàm đặc trưng của hai dấu cân đối. Mục này chứng minh rằng một hàm hai biến như hàm này xác định phân phối đồng thời, và rằng một tích có nghĩa là độc lập. Vậy $X$ và $XY$ độc lập, mặc dù $XY$ được tính từ $X$.

## Hàm đặc trưng của một vectơ

::: definition def:chf-vector (Hàm đặc trưng của một vectơ ngẫu nhiên)
Cho $X = (X_1, \ldots, X_d)$ là một vectơ ngẫu nhiên. Hàm đặc trưng của nó là hàm $\varphi_X : \mathbb{R}^d \to \mathbb{C}$,
$$ \varphi_X(t) = \mathbb{E}\big[e^{i \langle t, X \rangle}\big] , \qquad \langle t, X \rangle = t_1 X_1 + \cdots + t_d X_d . $$
:::

::: lean def:chf-vector
:::

Như với $d = 1$, ta có $\varphi_X(0) = 1$, $\lvert \varphi_X \rvert \le 1$ và $\varphi_X$ liên tục đều. Hai sự kiện nối nó với trường hợp $d = 1$. Thứ nhất, $\varphi_X(st) = \varphi_{\langle t, X \rangle}(s)$ với $s$ thực: các giá trị của $\varphi_X$ trên đường thẳng qua $t$ tạo thành hàm đặc trưng của hình chiếu $\langle t, X \rangle$. Thứ hai, $\varphi_X(0, \ldots, 0, t_j, 0, \ldots, 0) = \varphi_{X_j}(t_j)$.

::: proposition prop:chf-vector-uniqueness (Tính duy nhất cho vectơ)
1. Nếu hai vectơ ngẫu nhiên trong $\mathbb{R}^d$ có cùng hàm đặc trưng, thì chúng có cùng phân phối.
2. Các tọa độ $X_1, \ldots, X_d$ độc lập khi và chỉ khi $\varphi_X(t) = \varphi_{X_1}(t_1) \cdots \varphi_{X_d}(t_d)$ với mọi $t \in \mathbb{R}^d$.
:::

::: proof
1. Cho $X$ và $Y$ có cùng hàm đặc trưng $\varphi$. Cho $a_j < b_j$ với $j = 1, \ldots, d$, cho $k_j(s) = \int_{a_j}^{b_j} e^{-isu} \, du$ như trong chứng minh của @thm:chf-inversion, và cho
$$ I_T = \frac{1}{(2\pi)^d} \int_{[-T, T]^d} k_1(t_1) \cdots k_d(t_d) \, \varphi(t) \, dt . $$
Hàm dưới dấu tích phân, viết thành một tích phân theo $x$ đối với phân phối của $X$, bị chặn bởi $\prod_j (b_j - a_j)$. Như trong chứng minh đó, định lý Fubini (@thm:fub-fubini) cho $I_T = \mathbb{E}\big[ \prod_j \frac{1}{2\pi} J_{j,T}(X_j) \big]$, trong đó $J_{j,T}$ là hàm $J_T$ của chứng minh đó ứng với khoảng $(a_j, b_j)$. Mỗi thừa số bị chặn bởi $8/\pi$, và nó tiến tới $h_j(x) = \frac12 \big( \operatorname{sgn}(x - a_j) - \operatorname{sgn}(x - b_j) \big)$. Theo định lý hội tụ bị chặn, $I_T \to \mathbb{E}\big[ \prod_j h_j(X_j) \big]$, và điều tương tự đúng với $Y$.

Như trong @thm:chf-uniqueness, tập các điểm $c$ với $\mathbb{P}(X_j = c) > 0$ hoặc $\mathbb{P}(Y_j = c) > 0$ với một $j$ nào đó là đếm được. Phần bù của nó chứa một tập trù mật đếm được $D$: với mỗi cặp số hữu tỉ $r < r'$, chọn một điểm của phần bù trong $(r, r')$. Nếu mọi $a_j$ và $b_j$ đều nằm trong $D$, thì $\prod_j h_j(X_j) = \mathbf{1}\{X \in B\}$ hầu chắc chắn, trong đó $B = (a_1, b_1] \times \cdots \times (a_d, b_d]$. Vậy $\mathbb{P}(X \in B) = \mathbb{P}(Y \in B)$ với mọi hộp như vậy. Chúng tạo thành một π-hệ, vì giao của hai hộp như vậy là rỗng hoặc là một hộp khác như vậy. Có đếm được các hộp này, và mỗi tập mở của $\mathbb{R}^d$ là một hợp của chúng, vì $D$ trù mật, nên chúng sinh ra các tập Borel. Theo @thm:pspace-law-unique, $X$ và $Y$ có cùng phân phối.

2. Giả sử các tọa độ độc lập. Các biến $e^{it_j X_j}$ là các hàm phức bị chặn của các tọa độ độc lập. Lập luận trong chứng minh của @prop:chf-sum, cùng với quy nạp theo $d$, cho thấy trung bình của tích của chúng bằng tích các trung bình của chúng. Ngược lại, cho $\mu_1, \ldots, \mu_d$ là phân phối của các tọa độ, và cho $Y$ có phân phối tích $\mu_1 \otimes \cdots \otimes \mu_d$. Theo định lý Fubini, $\varphi_Y(t) = \prod_j \varphi_{X_j}(t_j) = \varphi_X(t)$. Theo phần 1, $X$ có phân phối tích, và theo @prop:indep-product-law các tọa độ của nó độc lập.
:::

::: lean prop:chf-vector-uniqueness
:::

## Phương pháp Cramér-Wold

Cặp trong @pit:wconv-marginals cho thấy sự hội tụ theo phân phối của từng tọa độ không kéo theo sự hội tụ của vectơ: với $X_n = Z$ và $Y_n = (-1)^n Z$, tổng $X_n + Y_n$ nhảy qua lại giữa $2Z$ và $0$. Tổng này là một hình chiếu $\langle t, (X_n, Y_n) \rangle$ với $t = (1, 1)$. Nếu mọi hình chiếu đều hội tụ, thì vectơ hội tụ.

::: theorem thm:chf-cramer-wold (Phương pháp Cramér-Wold)
Cho $X, X_1, X_2, \ldots$ là các vectơ ngẫu nhiên trong $\mathbb{R}^d$. Các điều sau là tương đương:

1. $X_n \Rightarrow X$;
2. $\langle t, X_n \rangle \Rightarrow \langle t, X \rangle$ với mỗi $t \in \mathbb{R}^d$;
3. $\varphi_{X_n}(t) \to \varphi_X(t)$ với mỗi $t \in \mathbb{R}^d$.
:::

::: lean thm:chf-cramer-wold
:::

Ta gọi bước từ 2 đến 1 là **phương pháp Cramér-Wold**. Nó đưa sự hội tụ theo phân phối của các vectơ về sự hội tụ theo phân phối của các biến ngẫu nhiên thực.

::: proof
Từ 1 đến 2: ánh xạ $x \mapsto \langle t, x \rangle$ liên tục, nên đây là định lý ánh xạ liên tục (@thm:wconv-mapping).

Từ 2 đến 3: $\varphi_{X_n}(t) = \varphi_{\langle t, X_n \rangle}(1) \to \varphi_{\langle t, X \rangle}(1) = \varphi_X(t)$, theo phần 1 của @thm:chf-levy-continuity.

Từ 3 đến 1. Bước 1: tính chặt. Với mỗi $j$, $\varphi_{X_{n,j}}(s) = \varphi_{X_n}(s e_j) \to \varphi_{X_j}(s)$, trong đó $e_j$ là vectơ đơn vị thứ $j$. Theo @thm:chf-levy-continuity, $X_{n,j} \Rightarrow X_j$. Các phân phối của một dãy hội tụ yếu trên $\mathbb{R}$ tạo thành một họ compact tương đối, nên chúng chặt theo phần 2 của @thm:wconv-prokhorov. Cho $\varepsilon > 0$, chọn $a$ với $\mathbb{P}(\lvert X_{n,j} \rvert > a) \le \varepsilon / d$ với mọi $n$ và $j$. Khi đó $\mathbb{P}(X_n \notin [-a, a]^d) \le \varepsilon$, và hình lập phương này compact.

Bước 2: giới hạn. Giả sử 1 không đúng. Khi đó có $f \in C_b(\mathbb{R}^d)$, $\delta > 0$ và một dãy con với $\lvert \mathbb{E} f(X_{n_k}) - \mathbb{E} f(X) \rvert \ge \delta$ với mọi $k$. Theo bước 1 và phần 1 của @thm:wconv-prokhorov, một dãy con tiếp theo hội tụ theo phân phối tới một vectơ ngẫu nhiên $W$ nào đó. Theo chiều từ 1 đến 3, áp dụng cho dãy con đó, $\varphi_W = \lim \varphi_{X_{n_k}} = \varphi_X$ dọc theo dãy con đó. Theo @prop:chf-vector-uniqueness, $W$ có phân phối của $X$, nên $\mathbb{E} f(X_{n_k}) \to \mathbb{E} f(X)$ dọc theo dãy con tiếp theo. Điều này mâu thuẫn với cách chọn $\delta$.
:::

Ví dụ, cho $(U_n, V_n)$ là các cặp có các tọa độ $U_n$ và $V_n$ độc lập, với $U_n \Rightarrow U$ và $V_n \Rightarrow V$, và cho $U$ và $V$ độc lập. Theo phần 2 của @prop:chf-vector-uniqueness và phần 1 của @thm:chf-levy-continuity, $\varphi_{(U_n, V_n)}(s, t) = \varphi_{U_n}(s) \varphi_{V_n}(t) \to \varphi_U(s) \varphi_V(t) = \varphi_{(U, V)}(s, t)$, nên $(U_n, V_n) \Rightarrow (U, V)$. Với các tọa độ độc lập, sự hội tụ của từng tọa độ là đủ.

## Những hàm nào là hàm đặc trưng?

Một hàm đặc trưng liên tục, có $\varphi(0) = 1$ và $\lvert \varphi \rvert \le 1$. Các điều kiện này chưa đủ: theo @exr:chf-not-cf, $e^{-t^4}$ có cả ba tính chất nhưng không phải là một hàm đặc trưng. Bochner đã tìm ra điều kiện chính xác.

::: proposition prop:chf-bochner (Định lý Bochner)
Một hàm $g : \mathbb{R} \to \mathbb{C}$ là hàm đặc trưng của một phân phối khi và chỉ khi $g$ liên tục, $g(0) = 1$ và $g$ xác định dương: với mọi $n$, mọi số thực $t_1, \ldots, t_n$ và mọi số phức $z_1, \ldots, z_n$,
$$ \sum_{j=1}^{n} \sum_{k=1}^{n} g(t_j - t_k) \, z_j \overline{z_k} \ge 0 . $$
:::

::: lean prop:chf-bochner
:::

Ta gọi kết quả này là **định lý Bochner**, và ở đây ta chỉ chứng minh chiều thứ nhất. Chiều còn lại cần thêm giải tích Fourier; tập thứ hai trong sách của Feller có một chứng minh [@feller1971].

::: proof
Cho $g = \varphi_X$. Theo @lem:chf-complex-exp, $e^{i(t_j - t_k)X} z_j \overline{z_k} = \big(z_j e^{it_j X}\big) \overline{\big(z_k e^{it_k X}\big)}$. Lấy tổng theo $j$ và $k$ rồi lấy trung bình,
$$ \sum_{j, k} \varphi_X(t_j - t_k) \, z_j \overline{z_k} = \mathbb{E}\Big[ \Big\lvert \sum_{j} z_j e^{it_j X} \Big\rvert^2 \Big] \ge 0 . $$
Tính liên tục và $g(0) = 1$ là các phần 3 và 1 của @prop:chf-basic.
:::

Tính xác định dương khó kiểm tra bằng tay. Pólya đưa ra một điều kiện đơn giản áp dụng cho nhiều hàm chẵn, và bước chính của nó là mệnh đề tiếp theo.

::: proposition prop:chf-polya (Hỗn hợp các hàm tam giác)
1. Hàm tam giác $(1 - \lvert t \rvert)_+ = \max(1 - \lvert t \rvert, 0)$ là hàm đặc trưng của phân phối có mật độ $\frac{1 - \cos x}{\pi x^2}$.
2. Với mỗi $s > 0$, $(1 - \lvert t \rvert / s)_+$ là một hàm đặc trưng.
3. Nếu $\nu$ là một xác suất trên $(0, \infty)$, thì $g(t) = \int (1 - \lvert t \rvert / s)_+ \, d\nu(s)$ là một hàm đặc trưng.
:::

::: proof
1. Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $[-\frac12, \frac12]$. Tổng của chúng có mật độ tam giác $(1 - \lvert x \rvert)_+$, và theo @prop:chf-table, @prop:chf-basic và @prop:chf-sum, hàm đặc trưng của nó là
$$ \Big( \frac{\sin(t/2)}{t/2} \Big)^2 = \frac{2(1 - \cos t)}{t^2} . $$
Hàm này không vượt quá $\min(1, 4/t^2)$, nên nó khả tích. Theo @prop:chf-density, $(1 - \lvert x \rvert)_+ = \frac{1}{2\pi} \int e^{-itx} \frac{2(1 - \cos t)}{t^2} \, dt$. Thay $t$ bởi $-t$, điều này không làm thay đổi phân thức chẵn, rồi đổi tên $x$ và $t$ cho nhau:
$$ (1 - \lvert t \rvert)_+ = \int_{\mathbb{R}} e^{itx} \, \frac{1 - \cos x}{\pi x^2} \, dx . $$
Tại $t = 0$, đẳng thức này cho thấy $\frac{1 - \cos x}{\pi x^2}$, vốn lớn hơn hoặc bằng $0$, có tích phân bằng $1$. Vậy nó là một mật độ, và đẳng thức trên là hàm đặc trưng của nó.
2. Nếu $X$ có phân phối của phần 1, thì $X/s$ có hàm đặc trưng $(1 - \lvert t \rvert / s)_+$, theo @prop:chf-basic.
3. Cho $S$ có phân phối $\nu$, độc lập với $X$. Phân phối của $(X, S)$ là phân phối tích (@prop:indep-product-law), nên định lý Fubini cho $\mathbb{E}\big[e^{itX/S}\big] = \int \varphi_X(t/s) \, d\nu(s) = g(t)$.
:::

::: lean prop:chf-polya
:::

::: example ex:chf-cauchy-mixture (Phân phối Cauchy như một hỗn hợp)
Lấy $\nu$ là phân phối gamma có mật độ $s e^{-s}$ trên $(0, \infty)$. Với $t \ne 0$,
$$ \int_{\lvert t \rvert}^{\infty} \Big(1 - \frac{\lvert t \rvert}{s}\Big) s e^{-s} \, ds = \int_{\lvert t \rvert}^{\infty} (s - \lvert t \rvert) e^{-s} \, ds = e^{-\lvert t \rvert} . $$
Vậy $e^{-\lvert t \rvert}$ là một hỗn hợp các hàm tam giác, và phân phối Cauchy chuẩn tắc là phân phối của $X/S$, với $X$ như trong @prop:chf-polya và $S$ có phân phối gamma, độc lập. Chương trình vẽ hình kiểm tra hỗn hợp tại $t = 0.5$, $1$ và $2$ bằng công thức trung điểm.
:::

@fig:chf-polya vẽ bốn hàm tam giác và hỗn hợp này.

::: figure fig:chf-polya {fig=p3-chf-polya width=0.8}
Các hàm tam giác $(1 - \lvert t \rvert / s)_+$ với $s = 0.5$, $1$, $2$ và $4$, và hỗn hợp của chúng $e^{-\lvert t \rvert}$ (nét đậm) với trọng $s e^{-s}$. Mỗi hàm tam giác là một hàm đặc trưng, nên hỗn hợp cũng vậy.
:::

Mọi hàm chẵn liên tục $g$ với $g(0) = 1$, lồi và không tăng trên $[0, \infty)$ với giới hạn $0$, đều là một hỗn hợp như vậy. Đây là tiêu chuẩn Pólya, chủ đề của @exr:chf-polya-general. Chẳng hạn, nó cho thấy $e^{-\lvert t \rvert^a}$ là một hàm đặc trưng với $0 < a \le 1$.

::: check chk:chf-vectors
1. Cho $X$ là một biến chuẩn tắc và $Y = X$. $\varphi_{(X, Y)}(s, t)$ có bằng tích $\varphi_X(s) \varphi_Y(t)$ không?
2. Dùng @thm:chf-cramer-wold để chứng minh rằng $(Z, (-1)^n Z)$ không hội tụ theo phân phối với một biến chuẩn tắc $Z$.
3. Chứng minh rằng $\frac12 (1 - \lvert t \rvert)_+ + \frac12 (1 - \lvert t \rvert / 3)_+$ là một hàm đặc trưng, và tìm giá trị của nó tại $t = 2$. Vì sao $\cos t$ xác định dương?
:::
