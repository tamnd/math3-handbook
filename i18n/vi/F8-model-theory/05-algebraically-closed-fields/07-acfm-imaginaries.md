---
title: "Mã cho các tập"
source: content/F8-model-theory/05-algebraically-closed-fields/07-acfm-imaginaries.md
source_hash: "696e42e5"
translator: agent
reviewed_by: ""
---

Chương 1 đã thêm vào mỗi cấu trúc các phần tử ảo, tức là các lớp của các quan hệ tương đương định nghĩa được (@def:mstr-eq). Một cấu trúc có tính khử phần tử ảo nếu mỗi lớp có một mã, tức là một bộ phần tử thực xác định lớp ấy và được lớp ấy xác định (@def:mstr-elimination-imaginaries). @ex:mstr-codes-field đã mã hóa một cặp $\{a, b\}$ các phần tử của trường bằng $(a + b, ab)$. Mục này mã hóa mỗi tập điểm hữu hạn, rồi mã hóa mỗi phần tử ảo của một trường đóng đại số.

## Tập hữu hạn

Với $x \in K^n$ và các biến mới $u = (u_1, \dots, u_n)$, viết $x \cdot u = x_1 u_1 + \dots + x_n u_n$. Với một tập hữu hạn $F \subseteq K^n$ có $k$ phần tử, đặt
$$ G_F(t, u) = \prod_{a \in F} (t - a \cdot u) \in K[t, u_1, \dots, u_n] . $$
Đa thức này thuần nhất bậc $k$, và là đa thức monic bậc $k$ theo $t$. Cố định một danh sách các đơn thức bậc $k$ theo $t, u_1, \dots, u_n$ khác $t^k$. Gọi $d_F$ là bộ các hệ số của $G_F$ ở các đơn thức này. Với một bộ $w$ có cùng độ dài, gọi $W_w$ là tổng của $t^k$ và các đơn thức của danh sách nhân với các hệ số trong $w$.

Gọi $\psi_{n, k}(x, w)$ là công thức nói rằng $W_w(x \cdot u, u)$ là đa thức không theo $u$. Khi ta khai triển $W_w(x \cdot u, u)$, mỗi hệ số là một đa thức hệ số nguyên theo $x$ và $w$. Vậy $\psi_{n, k}$ là một hội của các phương trình không có tham số.

::: lemma lem:acfm-finite-sets (Mã cho các tập hữu hạn)
Cho $K$ là một trường, và cho $F \subseteq K^n$ có $k$ phần tử.

1. Với mỗi $w$, tập $\psi_{n, k}(K, w)$ có nhiều nhất $k$ phần tử.
2. Ta có $\psi_{n, k}(K, d_F) = F$, và $d_F$ là bộ $w$ duy nhất với $\psi_{n, k}(K, w) \supseteq F$.
3. Gọi $E$ là quan hệ sau trên các bộ gồm $k$ điểm của $K^n$: hai bộ có quan hệ $E$ nếu chúng có cùng tập các thành phần và cả hai đều có $k$ thành phần khác nhau, hoặc nếu không bộ nào trong hai bộ có $k$ thành phần khác nhau. Khi đó $d_F$ là một mã của lớp của mỗi danh sách các điểm của $F$.
:::

::: proof
Theo định lý nhân tử trên vành $K[u]$ (@prop:pring-factor-theorem), $\psi_{n, k}(x, w)$ đúng khi và chỉ khi $t - x \cdot u$ chia hết $W_w$ trong $K[u][t]$. Vành $K[u]$ là một miền nguyên (@prop:pring-several-domain), và $x \cdot u \neq y \cdot u$ khi $x \neq y$.

Cho $y_1, \dots, y_j$ là các điểm khác nhau của $\psi_{n, k}(K, w)$. Ta chứng minh bằng quy nạp theo $i \leq j$ rằng $W_w = (t - y_1 \cdot u) \cdots (t - y_i \cdot u) V_i$ với một đa thức $V_i$ monic bậc $k - i$ theo $t$. Với $i = 0$, lấy $V_0 = W_w$. Giả sử $W_w = (t - y_1 \cdot u) \cdots (t - y_i \cdot u) V_i$ và thay $t = y_{i + 1} \cdot u$. Vế trái trở thành $0$, và $i$ nhân tử đầu trở thành các phần tử khác $0$ của $K[u]$. Vậy $V_i(y_{i + 1} \cdot u, u) = 0$, và $t - y_{i + 1} \cdot u$ chia hết $V_i$ với thương $V_{i + 1}$ là một đa thức monic.

1. Một đa thức monic theo $t$ có bậc $k - j \geq 0$, nên $j \leq k$.
2. Với $a \in F$, đa thức $t - a \cdot u$ chia hết $W_{d_F} = G_F$. Với $x \notin F$, $G_F(x \cdot u, u) = \prod_{a \in F} (x - a) \cdot u \neq 0$, vì mỗi nhân tử khác $0$ trong miền nguyên $K[u]$. Vậy $\psi_{n, k}(K, d_F) = F$. Nếu $\psi_{n, k}(K, w) \supseteq F$, ta lấy các $y_i$ là $k$ điểm của $F$. Khi đó $W_w = G_F V_k$ với $V_k$ monic bậc $0$ theo $t$, nên $V_k = 1$ và $w = d_F$.
3. Quan hệ $E$ là một quan hệ tương đương không có tham số, và lớp $X$ của một danh sách của $F$ là tập mọi bộ gồm $k$ điểm khác nhau của $F$. Gọi $\psi'(x_1, \dots, x_k, w)$ là $\bigwedge_i \psi_{n, k}(x_i, w) \wedge \bigwedge_{i < j} x_i \neq x_j$. Theo phần 2, $\psi'(K, d_F) = X$. Nếu $\psi'(K, w) = X$, thì $\psi_{n, k}(K, w) \supseteq F$, nên $w = d_F$. Vậy $d_F$ là một mã theo @lem:mstr-codes.
:::

::: example ex:acfm-code (Mã của hai điểm và của ba điểm)
Với $F = \{(0, 1), (1, 0)\}$ trong $K^2$, ta được $G_F = (t - u_2)(t - u_1) = t^2 - t u_1 - t u_2 + u_1 u_2$.

Với $F = \{(0, 1), (1, 0), (1, 1)\}$ trong $K^2$,
$$ G_F = t^3 - 2 t^2 u_1 - 2 t^2 u_2 + t u_1^2 + 3 t u_1 u_2 + t u_2^2 - u_1^2 u_2 - u_1 u_2^2 . $$
Mã liệt kê các hệ số này, với $0$ ở các đơn thức $u_1^3$ và $u_2^3$. Khi chỉ có một biến, mã của $\{a_1, \dots, a_k\}$ là bộ các hệ số của $\prod_i (t - a_i u_1)$. Các hệ số này là các giá trị của các đa thức đối xứng sơ cấp, sai khác dấu, nên với $k = 2$ ta nhận lại $(a + b, ab)$ của @ex:mstr-codes-field.
:::

@fig:acfm-code minh họa ví dụ này.

::: figure fig:acfm-code {fig=f8-acfm-code width=0.95}
Bên trái: tập ba điểm của @ex:acfm-code. Bên phải: với mỗi điểm $a$, nhân tử $t - a \cdot u$ bằng $0$ trên một mặt phẳng trong không gian các điểm $(u_1, u_2, t)$; hình vẽ cho thấy đường thẳng của mặt phẳng ấy tại $u_2 = 1$, tức là $t = a_1 u_1 + a_2$. Mã là đa thức bằng $0$ trên cả ba mặt phẳng. Hình vẽ bỏ qua các lát cắt khác và các điểm phức.
:::

## Mọi phần tử ảo

Bước đi từ các tập hữu hạn đến mọi phần tử ảo cần thêm một bổ đề. Trong bổ đề này, $\operatorname{acl}$ là bao đóng đại số trong $K^{\mathrm{eq}}$. Các quy tắc 2 và 4 của @prop:mstr-closure-rules đúng trong mỗi cấu trúc, nên đúng trong $K^{\mathrm{eq}}$.

::: lemma lem:acfm-algebraic-point (Một điểm trên bao đóng đại số)
Cho $K$ là một trường đóng đại số, cho $B$ là một tập các phần tử của $K^{\mathrm{eq}}$, và cho $X \subseteq K^n$ là một tập không rỗng định nghĩa được trên $B$ trong $K^{\mathrm{eq}}$. Khi đó $X$ có một điểm với mọi thành phần nằm trong $\operatorname{acl}(B)$.
:::

::: proof
Ta dùng quy nạp theo $n$. Xét $n = 1$. Một công thức trên $B$ dùng hữu hạn phần tử ảo $\pi_{E_i}(c_i)$. Theo @prop:mstr-eq-formulas, tập $X$ định nghĩa được trong $K$ với tham số là các bộ phần tử thực $c_i$. Vậy $X$ hữu hạn hoặc có phần bù hữu hạn theo @cor:acfm-line. Nếu $X$ hữu hạn, mọi điểm của $X$ đều nằm trong $\operatorname{acl}(B)$. Nếu $X$ có phần bù hữu hạn, ta dùng tập $Q$ gồm các phần tử của $K$ đại số trên trường nguyên tố. Tập này là một trường đóng đại số (@prop:aclo-qbar-closed), nên vô hạn theo Mục 5.2. Theo @thm:acfm-closure, $Q = \operatorname{acl}^{K}(\emptyset)$. Một $\mathcal{L}$-công thức với các lượng từ được giới hạn vào $P$ định nghĩa trong $K^{\mathrm{eq}}$ cùng một tập như trong $K$, nên $Q \subseteq \operatorname{acl}(\emptyset) \subseteq \operatorname{acl}(B)$ theo quy tắc 2. Tập $X$ có phần bù hữu hạn, nên có phần tử chung với tập vô hạn $Q$.

Giả sử $n \geq 2$. Tập $X_1$ gồm các thành phần đầu tiên của các điểm của $X$ không rỗng và định nghĩa được trên $B$. Theo trường hợp $n = 1$, tập này chứa một phần tử $a_1 \in \operatorname{acl}(B)$. Tập $\{ y \in K^{n - 1} : (a_1, y) \in X \}$ không rỗng và định nghĩa được trên $B \cup \{a_1\}$. Theo giả thiết quy nạp, tập này có một điểm $y$ với các thành phần nằm trong $\operatorname{acl}(B \cup \{a_1\})$. Theo các quy tắc 2 và 4, $\operatorname{acl}(B \cup \{a_1\})$ là tập con của $\operatorname{acl}(\operatorname{acl}(B)) = \operatorname{acl}(B)$. Vậy $(a_1, y)$ là điểm mà ta cần.
:::

::: theorem thm:acfm-imaginaries (Khử phần tử ảo)
Lý thuyết $\operatorname{ACF}$ có tính khử phần tử ảo.
:::

::: proof
Cho $K \models \operatorname{ACF}$, và cho $e = a / E$ là một phần tử ảo, trong đó $E$ là quan hệ trên các bộ $n$ phần tử. Lớp $X$ của $a$ được định nghĩa trên $e$ bởi $\pi_E(x) = e$. Theo @lem:acfm-algebraic-point có $b \in X$ với mọi thành phần nằm trong $\operatorname{acl}(e)$. Với mỗi $j$, chọn một tập hữu hạn $S_j \subseteq K$ định nghĩa được trên $e$ và chứa $b_j$. Khi đó $F = (S_1 \times \dots \times S_n) \cap X$ hữu hạn, chứa $b$, và được định nghĩa trên $e$ bởi một công thức $\chi(x, e)$. Đặt $k = \lvert F \rvert$ và $d = d_F$.

Theo phần 2 của @lem:acfm-finite-sets, $d$ là bộ phần tử thực $w$ duy nhất sao cho $\psi_{n, k}(x, w) \leftrightarrow \chi(x, e)$ đúng với mọi bộ phần tử thực $x$. Vậy mỗi thành phần của $d$ nằm trong $\operatorname{dcl}(e)$. Vì $\emptyset \neq F \subseteq X$, phần tử $e$ là $z$ duy nhất thỏa mãn $\exists x \, (\psi_{n, k}(x, d) \wedge \pi_E(x) = z)$. Vậy $e \in \operatorname{dcl}(d)$, và $d$ là một mã của $e$.
:::

Chứng minh không mã hóa chính $X$, vì $X$ có thể vô hạn. Chứng minh tìm một tập hữu hạn định nghĩa được trên $e$ bên trong $X$, và $e$ là lớp của mỗi điểm của tập hữu hạn ấy. Chứng minh dùng phép khử lượng từ thông qua @cor:acfm-line. Bao hàm thức $Q \subseteq \operatorname{acl}(\emptyset)$ chỉ dùng việc đếm nghiệm.

::: example ex:acfm-imaginary-square (Một lớp không có điểm nào định nghĩa được trên mã của nó)
Giả sử đặc số của $K$ khác $2$, và cho $x \mathrel{E} y$ nghĩa là $x^2 = y^2$. Với $a \neq 0$, lớp của $a$ là $\{a, -a\}$, và chứng minh cho ta $G_F = t^2 - a^2 u_1^2$ với mã $(0, -a^2)$. Trong $\mathbb{C}$ với $a = i$, mã là $(0, 1)$, và mã này nằm trong $\operatorname{dcl}(\emptyset)$, còn $\pm i$ thì không. Vậy lớp không nhất thiết có một điểm trong $\operatorname{dcl}(e)$, và chứng minh phải dùng $\operatorname{acl}(e)$.
:::

::: check chk:acfm-imaginaries
1. Tính $d_F$ với $F = \{(1, 2), (3, 4)\}$ trong $K^2$, với các đơn thức $t u_1, t u_2, u_1^2, u_1 u_2, u_2^2$.
2. Trong $\mathbb{C}$ cho $(x_1, x_2) \mathrel{E} (y_1, y_2)$ nghĩa là $x_1 - x_2 = y_1 - y_2$. Nêu một mã của lớp của $(a_1, a_2)$ mà không dùng chứng minh tổng quát.
3. Chứng minh của @lem:acfm-algebraic-point dùng giả thiết $K$ đóng đại số ở chỗ nào?
:::
