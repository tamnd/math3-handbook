---
title: "Công thức đối diện tích"
source: content/N20-geometric-measure-theory/03-area-coarea/06-arco-coarea.md
source_hash: "937ec100"
translator: agent
reviewed_by: ""
---

Cho $f$ là một ánh xạ từ $\mathbb{R}^n$ vào một không gian có số chiều $k$ nhỏ hơn. Các *lát cắt* $f^{-1}(y)$ lấp đầy $\mathbb{R}^n$, và nói chung chúng có số chiều $n - k$. Với phép chiếu $f(x) = (x_1, \dots, x_k)$, định lý Fubini nói rằng thể tích của $A$ là tích phân của độ đo các lát cắt của nó. Nếu $f$ là một ánh xạ Lipschitz bất kỳ, các lát cắt cong, và chúng nằm sát nhau ở nơi $f$ biến đổi nhanh. Jacobi đo mật độ này của các lát cắt.

## Các lát cắt của một tập đo được

::: lemma lem:arco-slices (Hầu hết các lát cắt là đo được)
Cho $1 \le k \le n$, cho $f \colon \mathbb{R}^n \to \mathbb{R}^k$ Lipschitz, và cho $A \subset \mathbb{R}^n$ đo được Lebesgue.

1. Nếu $|A| = 0$, thì $\mathcal{H}^{n-k}(A \cap f^{-1}(y)) = 0$ với hầu hết mọi $y \in \mathbb{R}^k$.
2. Với hầu hết mọi $y$, tập $A \cap f^{-1}(y)$ là $\mathcal{H}^{n-k}$-đo được.
3. Hàm $y \mapsto \mathcal{H}^{n-k}(A \cap f^{-1}(y))$ đo được Lebesgue trên $\mathbb{R}^k$.
:::

::: proof
Phần 1 là @thm:arco-eilenberg với $s = n$, vì $\mathcal{H}^n(A) = |A|$.

*Các tập compact.* Cho $A = K$ compact. Mọi lát cắt đều compact, và đó là phần 2. Với $\delta > 0$, gọi $h_\delta(y)$ là cận dưới đúng của $\omega_{n-k} 2^{-(n-k)} \sum_i (\operatorname{diam} W_i)^{n-k}$ trên các phép phủ đếm được của $K \cap f^{-1}(y)$ bằng các tập *mở* khác rỗng $W_i$ có đường kính không quá $\delta$. Mỗi tập $U$ nằm trong các tập mở có đường kính gần $\operatorname{diam} U$ tùy ý. Vậy $\mathcal{H}^{n-k}_\delta \le h_\delta$ và $h_{2\delta} \le \mathcal{H}^{n-k}_\delta$ trên các lát cắt, và $h_\delta(y)$ tăng tới $\mathcal{H}^{n-k}(K \cap f^{-1}(y))$ khi $\delta \to 0$.

Tập $\{h_\delta < t\}$ là mở. Thật vậy, cho $h_\delta(y) < t$, và gọi $W$ là hợp của các tập của một phép phủ của $K \cap f^{-1}(y)$ có tổng nhỏ hơn $t$. Ta khẳng định rằng $K \cap f^{-1}(y') \subset W$ với mọi $y'$ gần $y$. Nếu không, có $y_j \to y$ và $x_j \in K \setminus W$ với $f(x_j) = y_j$. Một điểm giới hạn $x$ của các $x_j$ nằm trong tập compact $K \setminus W$, và $f(x) = y$, mâu thuẫn. Vậy $h_\delta$ là một hàm Borel, và giới hạn cũng vậy.

*Các tập đo được.* Viết $A = K_1 \cup K_2 \cup \dots \cup Z$ với các tập compact $K_1 \subset K_2 \subset \dots$ và $|Z| = 0$. Với hầu hết mọi $y$, lát cắt của $Z$ có độ đo $0$ theo phần 1. Với các $y$ này, lát cắt của $A$ đo được, và độ đo của nó là giới hạn của độ đo các lát cắt của $K_j$.
:::

## Một công thức cho định thức

::: lemma lem:arco-split (Tách hạt nhân)
Cho $1 \le k < n$, và cho $L \colon \mathbb{R}^n \to \mathbb{R}^k$ và $P \colon \mathbb{R}^n \to \mathbb{R}^{n-k}$ tuyến tính. Giả sử $M = (L, P) \colon \mathbb{R}^n \to \mathbb{R}^k \times \mathbb{R}^{n-k}$ khả nghịch. Đặt $G_0(w) = M^{-1}(0, w)$ với $w \in \mathbb{R}^{n-k}$. Khi đó
$$ J_L = J_{G_0} \, |\det M| . $$ {#eq:arco-split}
:::

::: proof
Cho $Q = (Q_1, Q_2)$ là một ma trận trực giao sao cho $n - k$ cột của $Q_2$ là một cơ sở của $\ker L$. Khi đó $L Q_2 = 0$, và
$$ M Q = \begin{pmatrix} L Q_1 & 0 \\ P Q_1 & P Q_2 \end{pmatrix} , \qquad |\det M| = |\det L Q_1| \, |\det P Q_2| . $$
Vì $L L^{\mathsf T} = (LQ)(LQ)^{\mathsf T} = (L Q_1)(L Q_1)^{\mathsf T}$, ta có $J_L = |\det L Q_1|$. Vectơ $x = G_0(w)$ là phần tử của $\ker L$ có $Px = w$. Vậy $G_0 = Q_2 (P Q_2)^{-1}$. Các cột của $Q_2$ trực chuẩn, do đó $J_{G_0} = |\det P Q_2|^{-1}$.
:::

Chứng minh cho thấy $J_L$ có nghĩa gì khi $m \ge N$. Ma trận $L Q_1$ là ánh xạ $L$ trên phần bù trực giao của hạt nhân của nó, và $J_L$ là nhân tử thể tích của ma trận này.

## Định lý

::: theorem thm:arco-coarea (Công thức đối diện tích)
Cho $1 \le k \le n$, cho $f \colon \mathbb{R}^n \to \mathbb{R}^k$ Lipschitz, và cho $A \subset \mathbb{R}^n$ đo được Lebesgue. Khi đó
$$ \int_A Jf(x) \, dx = \int_{\mathbb{R}^k} \mathcal{H}^{n-k} \big( A \cap f^{-1}(y) \big) \, dy . $$ {#eq:arco-coarea}
:::

Đây là **công thức đối diện tích**. Với $k = n$, cả hai vế là hai vế của công thức diện tích với $m = N = n$, vì $\mathcal{H}^n$ là độ đo Lebesgue trên $\mathbb{R}^n$. Vậy ta giả sử $k < n$.

::: proof
Gọi vế phải là $\mu(A)$. Theo @lem:arco-slices, cả hai vế đều cộng tính đếm được trên các tập đo được rời nhau, và cả hai bằng $0$ nếu $|A| = 0$. Vậy ta có thể giả sử $f$ khả vi tại mỗi điểm của $A$. Ta cũng có thể xét lần lượt các tập $\{Jf > 0\}$ và $\{Jf = 0\}$, và cắt mỗi tập thành một số đếm được các mảnh.

*Bước 1: $Jf > 0$ trên $A$.* Với $x \in A$, $k$ hàng của $Df(x)$ độc lập tuyến tính. Ta có thể bổ sung chúng thành một cơ sở bằng $n - k$ vectơ đơn vị của các trục tọa độ. Vậy có một phép chiếu $P$ từ $\mathbb{R}^n$ lên $n - k$ tọa độ của nó sao cho $(Df(x), P)$ khả nghịch. Có hữu hạn phép chiếu $P$ như vậy, và ta có thể giả sử một trong số chúng dùng được cho mọi $x \in A$. Ánh xạ
$$ h \colon \mathbb{R}^n \to \mathbb{R}^k \times \mathbb{R}^{n-k} , \qquad h(x) = (f(x), Px) , $$ {#eq:arco-straighten}
là Lipschitz, và $Dh(x)$ khả nghịch với $x \in A$. Theo @lem:lipf-linearization, ta có thể cắt $A$ nhỏ hơn nữa, sao cho $h$ là đơn ánh trên $A$ và ánh xạ ngược $h(A) \to A$ là Lipschitz. Theo @thm:lipf-kirszbraun, ánh xạ ngược có một mở rộng Lipschitz $G \colon \mathbb{R}^n \to \mathbb{R}^n$. Đặt $C = h(A)$, một tập đo được.

Ánh xạ $h$ làm thẳng các lát cắt (@fig:arco-coarea cho thấy các lát cắt cong). Một điểm $x \in A$ có $f(x) = y$ khi và chỉ khi $h(x) = (y, w)$ với một $w$ nào đó. Đặt $C_y = \{ w : (y, w) \in C \}$ và $G_y(w) = G(y, w)$. Khi đó điều này trở thành
$$ A \cap f^{-1}(y) = G_y(C_y) , \qquad G_y \text{ là đơn ánh trên } C_y . $$
Theo định lý Tonelli, $C_y$ đo được với hầu hết mọi $y$ (@thm:fub-complete). Công thức diện tích cho $G_y \colon \mathbb{R}^{n-k} \to \mathbb{R}^n$ cho ta
$$ \mathcal{H}^{n-k}(A \cap f^{-1}(y)) = \int_{C_y} JG_y(w) \, dw . $$ {#eq:arco-slice-area}

Ta tính $JG_y$. Các ánh xạ Lipschitz $G \circ h$ và $x \mapsto x$ bằng nhau trên $A$, nên chúng có cùng đạo hàm tại hầu hết mọi điểm của $A$ (@exr:lipf-level). Tập các $z \in C$ mà tại đó $G$ không khả vi có độ đo $0$, và ảnh của nó qua $G$ cũng vậy. Theo quy tắc dây chuyền, $DG(h(x)) \, Dh(x) = I$ với hầu hết mọi $x \in A$. Vì $h$ đưa các tập có độ đo không vào các tập có độ đo không, với hầu hết mọi $z = (y, w) \in C$ và với $x = G(z)$ ta có
$$ DG(z) = Dh(x)^{-1} = (Df(x), P)^{-1} , \qquad JG_y(w) = \frac{Jf(x)}{Jh(x)} , $$
trong đó công thức thứ hai là @lem:arco-split. Theo định lý Tonelli, với hầu hết mọi $y$, điều này đúng tại hầu hết mọi $w \in C_y$. Ta lấy tích phân @eq:arco-slice-area theo $y$ rồi dùng @cor:arco-change cho ánh xạ $h$, là đơn ánh trên $A$:
$$ \mu(A) = \int_C \frac{Jf(G(z))}{Jh(G(z))} \, dz = \int_A \frac{Jf(x)}{Jh(x)} \, Jh(x) \, dx = \int_A Jf \, dx . $$

*Bước 2: $Jf = 0$ trên $A$.* Ta phải chứng minh $\mu(A) = 0$, và ta có thể giả sử $|A| < \infty$. Cho $L$ là một hằng số của $f$, cho $B$ là hình cầu đơn vị đóng của $\mathbb{R}^k$, và $0 < \varepsilon \le 1$. Ta thêm $k$ biến mới $w$ và đặt
$$ F \colon \mathbb{R}^n \times \mathbb{R}^k \to \mathbb{R}^k , \qquad F(x, w) = f(x) + \varepsilon w . $$ {#eq:arco-new-variables}
Khi đó $DF \, DF^{\mathsf T} = Df \, Df^{\mathsf T} + \varepsilon^2 I$. Trị riêng nhỏ nhất là $\varepsilon^2$, và các trị riêng khác không quá $L^2 + 1$. Vậy $0 < JF \le \varepsilon \, (L^2 + 1)^{(k-1)/2}$ trên $A \times B$. Bước 1 áp dụng được cho $F$ trên tập này. Với $S_y = (A \times B) \cap F^{-1}(y)$ và $c = (L^2 + 1)^{(k-1)/2}$, ta có
$$ \int_{\mathbb{R}^k} \mathcal{H}^n(S_y) \, dy = \int_{A \times B} JF \le \varepsilon \, c \, \omega_k \, |A| . $$ {#eq:arco-small-slices}
Bây giờ cố định $y$ và dùng bất đẳng thức Eilenberg cho $S_y$, số chiều $n$ và phép chiếu $(x, w) \mapsto w$, có hằng số $1$. Lát cắt của $S_y$ trên $w \in B$ là $\{ x \in A : f(x) = y - \varepsilon w \} \times \{w\}$. Với $\varphi(y) = \mathcal{H}^{n-k}(A \cap f^{-1}(y))$ và $c_1 = \frac{\omega_{n-k} \omega_k}{\omega_n}$, ta được
$$ \int_B \varphi(y - \varepsilon w) \, dw \le c_1 \, \mathcal{H}^n(S_y) $$
với mọi $y$. Vế trái là một tích phân thông thường, vì $\varphi$ đo được Lebesgue. Ta lấy tích phân theo $y$. Với mỗi $w$, tích phân của $\varphi(y - \varepsilon w)$ theo $y$ là $\mu(A)$. Vậy định lý Tonelli và @eq:arco-small-slices cho $\omega_k \, \mu(A) \le c_1 \, \varepsilon \, c \, \omega_k \, |A|$. Cho $\varepsilon \to 0$, ta được $\mu(A) = 0$.
:::

::: figure fig:arco-coarea {fig=n20-arco-coarea width=0.95}
Các đường mức của $u(x, y) = (x^2 - 1)^2 + y^2$. (a) Các mức $\frac14$, $1$ và $4$. (b) Các dải giữa hai mức $t$ và $t + \frac1{10}$ với cùng các $t$ đó. Dải rộng ở nơi $|Du|$ nhỏ và hẹp ở nơi $|Du|$ lớn. Bề rộng của nó tại một điểm xấp xỉ $\frac{1}{10 |Du|}$, nên tích phân của $|Du|$ trên dải xấp xỉ $\frac{1}{10}$ lần độ dài của đường mức.
:::

## Đổi biến

::: corollary cor:arco-coarea-change (Tích phân trên các lát cắt)
Cho $1 \le k \le n$, và cho $f \colon \mathbb{R}^n \to \mathbb{R}^k$ Lipschitz. Cho $g \colon \mathbb{R}^n \to [0, \infty]$ đo được Lebesgue. Khi đó, với hầu hết mọi $y$, thu hẹp của $g$ lên $f^{-1}(y)$ là $\mathcal{H}^{n-k}$-đo được, tích phân của nó là một hàm đo được của $y$, và
$$ \int_{\mathbb{R}^n} g \, Jf \, dx = \int_{\mathbb{R}^k} \Big( \int_{f^{-1}(y)} g \, d\mathcal{H}^{n-k} \Big) dy . $$ {#eq:arco-coarea-change}
Nếu $g$ nhận giá trị thực, đo được, và $g \, Jf$ khả tích, thì với hầu hết mọi $y$ thu hẹp của $g$ lên $f^{-1}(y)$ là $\mathcal{H}^{n-k}$-khả tích, và công thức đúng.
:::

::: proof
Viết $g = \sum_j c_j 1_{A_j}$ với $c_j > 0$ và các tập đo được $A_j$. Theo @lem:arco-slices, có một tập có độ đo không sao cho với mọi $y$ khác và mọi $j$, các lát cắt của $A_j$ là đo được. Nhân @eq:arco-coarea cho $A_j$ với $c_j$, cộng lại, và dùng định lý hội tụ đơn điệu. Nếu $g \, Jf$ khả tích, áp dụng phần thứ nhất cho $g^+$ và $g^-$. Cả hai tích phân ở bên trong đều hữu hạn với hầu hết mọi $y$, và ta có thể lấy hiệu.
:::

Tại các điểm $y$ ngoại lệ, ta không nói gì. Tích phân trên lát cắt có thể không tồn tại, và ngay cả với một hàm $g$ liên tục, một lát cắt có thể có độ đo vô hạn. Phần thứ hai bao gồm mọi hàm $g$ khả tích, vì $Jf$ bị chặn theo @eq:arco-jacobian-bound.

::: example ex:arco-line-distance (Khoảng cách tới một đường thẳng)
Trong $\mathbb{R}^3$, cho $f(x) = \sqrt{x_1^2 + x_2^2}$, khoảng cách tới trục $x_3$. Nó có hằng số $1$, và $|Df| = 1$ ở ngoài trục này. Tập mức $f^{-1}(r)$, $r > 0$, là một mặt trụ bán kính $r$. Với một hàm $g \ge 0$, công thức đối diện tích cho
$$ \int_{\mathbb{R}^3} g \, dx = \int_0^\infty \Big( \int_{f = r} g \, d\mathcal{H}^2 \Big) dr . $$
Với phần $\{ f \le a , \ 0 \le x_3 \le h \}$, các diện tích ở bên trong là $2 \pi r h$, và thể tích là $\int_0^a 2\pi r h \, dr = \pi a^2 h$.
:::

::: check chk:arco-coarea
1. Bạn được định lý nào với $f(x) = (x_1, \dots, x_k)$?
2. Với những $f \colon \mathbb{R}^n \to \mathbb{R}$ nào thì vế phải của @eq:arco-coarea bằng $0$ với mọi $A$?
3. Bước 2 dùng bất đẳng thức Eilenberg trong $\mathbb{R}^{n+k}$. Một hằng số lớn gấp mười lần có dùng được không?
:::
