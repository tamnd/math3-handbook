---
title: Số $R_0$
source: content/C23-mathematical-biology/03-structured-populations/04-popm-r0.md
source_hash: "3b182b96"
translator: agent
reviewed_by: ""
---

Ở con bọ của @eq:popm-beetle, một con mới sinh đẻ trung bình $\frac12 \cdot \frac13 \cdot 6 = 1$ con cái trong đời nó, và hệ số tăng trưởng là $\lambda = 1$. Ở con bọ đã đổi, một con mới sinh đẻ $\frac12 \cdot 1 + \frac16 \cdot 6 = 1.5$ con cái, và $\lambda = 1.165$. Số con cái tính trên một con mới sinh có luôn nằm cùng một phía của 1 với hệ số tăng trưởng không? Số này dễ tính hơn, vì nó không cần nghiệm của một đa thức, và Chương 4 dùng cùng số này cho các dịch bệnh.

## Số con cái trong một đời

Tách một ma trận dự phóng thành hai phần, $A = F + S$. Ma trận $F \ge 0$ chứa các lần sinh: $f_{ij}$ là số trung bình các con mới sinh của lớp $i$ ở lần đếm tiếp theo đến từ một cá thể của lớp $j$. Ma trận $S \ge 0$ chứa sự sống sót và các lần chuyển giữa các lớp. Giả sử $\rho(S) < 1$, để mọi cá thể cuối cùng đều chết. Theo @prop:man-neumann,
$$ (I - S)^{-1} = \sum_{t=0}^\infty S^t \ge 0 . $$
Phần tử $(S^t)_{kj}$ là xác suất để một cá thể của lớp $j$ ở trong lớp $k$ sau $t$ bước. Vậy phần tử $k j$ của $(I - S)^{-1}$ là số trung bình các lần đếm mà một cá thể của lớp $j$ ở trong lớp $k$, trong cả đời nó. Khi đó
$$ K = F (I - S)^{-1} , \qquad R_0 = \rho(K) . $$ {#eq:popm-r0}
Phần tử $K_{ij}$ là số trung bình các con mới sinh của lớp $i$ mà một con mới sinh của lớp $j$ đẻ ra trong cả đời nó. Ta gọi $K$ là ma trận thế hệ kế tiếp và $R_0$ là số sinh sản thuần. Trong các mô hình dịch bệnh của Chương 4, cùng cách dựng này cho [[basic-reproduction-number|số sinh sản cơ bản]].

::: example ex:popm-r0-leslie ($R_0$ của một ma trận Leslie)
Với một ma trận Leslie @eq:popm-leslie, $F$ là hàng thứ nhất và $S$ là phần dưới đường chéo. Khi đó $S^m = 0$, nên $\rho(S) = 0$. Cột 1 của $S^t$ là vectơ đơn vị của lớp $t + 1$ nhân với $\ell_{t+1}$, nên cột 1 của $(I - S)^{-1}$ là $(\ell_1, \dots, \ell_m)$. Ma trận $K$ chỉ có hàng thứ nhất khác không. Một ma trận như vậy có các trị riêng $K_{11}$ và $0$, nên
$$ R_0 = K_{11} = \sum_{i=1}^m \ell_i f_i . $$ {#eq:popm-r0-leslie}
Đây là giá trị của tổng trong @eq:popm-euler-lotka tại $\lambda = 1$. Với con bọ, $R_0 = 1$, với con bọ đã đổi, $R_0 = 1.5$, và với @ex:popm-three-classes, $R_0 = 2.625$.
:::

Với một ma trận Leslie, định lý dưới đây có một chứng minh ngắn. Tổng $\varphi(x) = \sum_i \ell_i f_i x^{-i}$ giảm, $\varphi(\lambda) = 1$ và $\varphi(1) = R_0$. Vậy $R_0 > 1$ khi và chỉ khi $\lambda > 1$. Với một ma trận tổng quát, ta cần ba công cụ.

## Ba công cụ cho các ma trận có các phần tử không âm

::: lemma lem:popm-spectral-tools (So sánh các bán kính phổ) {lean="none: các chứng minh dùng định lý Perron-Frobenius của A2, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $M, B, C$ là các ma trận thực cỡ $m \times m$ có các phần tử $\ge 0$. Các bất đẳng thức giữa các ma trận hoặc các vectơ được hiểu theo từng phần tử.

1. Nếu $u > 0$ là một vectơ và $u^{\mathsf T} M \le \mu u^{\mathsf T}$, thì $\rho(M) \le \mu$. Nếu $B \le C$, thì $\rho(B) \le \rho(C)$.
2. Số $\rho(M)$ là một trị riêng của $M$ với một vectơ riêng $x \ge 0$, $x \ne 0$.
3. Nếu $C$ bất khả quy, $B \le C$ và $B \ne C$, thì $\rho(B) < \rho(C)$.
:::

::: proof
1\. Trên $\mathbb{C}^m$, lấy chuẩn $\lVert x \rVert_u = \sum_i u_i \lvert x_i \rvert$. Khi đó
$$ \lVert M x \rVert_u = \sum_i u_i \Big\lvert \sum_j M_{ij} x_j \Big\rvert \le \sum_j \Big( \sum_i u_i M_{ij} \Big) \lvert x_j \rvert \le \mu \lVert x \rVert_u . $$
Nếu $M x = \nu x$ với $x \ne 0$, điều này cho $\lvert \nu \rvert \le \mu$. Với khẳng định thứ hai, $0 \le B^t \le C^t$ với mọi $t$, nên $\lVert B^t \rVert_\infty \le \lVert C^t \rVert_\infty$ với $\lVert \cdot \rVert_\infty$ là tổng hàng lớn nhất. Công thức Gelfand @thm:man-gelfand cho $\rho(B) \le \rho(C)$.

2\. Gọi $J$ là ma trận có mọi phần tử bằng một, và cho $\varepsilon > 0$. Ma trận $M + \varepsilon J$ dương, nên nó bất khả quy. Theo @thm:man-perron-frobenius, bán kính phổ $\rho_\varepsilon$ của nó là một trị riêng với một vectơ riêng $x_\varepsilon > 0$, và ta chuẩn hóa vectơ này để $\sum_i (x_\varepsilon)_i = 1$. Theo phần 1, $\rho_\varepsilon$ không tăng khi $\varepsilon$ giảm, và $\rho_\varepsilon \ge \rho(M)$. Cho $\varepsilon = 1/k$ với $k \to \infty$. Khi đó $\rho_{1/k}$ dần tới một giới hạn $\rho^* \ge \rho(M)$. Các vectơ $x_{1/k}$ nằm trong tập compact $\{ x \ge 0 : \sum_i x_i = 1 \}$, nên có một dãy con dần tới một $x^*$ nào đó trong tập này. Qua giới hạn, $M x^* = \rho^* x^*$. Vậy $\rho^*$ là một trị riêng của $M$, và $\rho^* \le \rho(M)$. Do đó $\rho^* = \rho(M)$, với vectơ riêng $x^* \ge 0$, $x^* \ne 0$.

3\. Theo phần 1, $\rho(B) \le \rho(C)$. Giả sử $\rho(B) = \rho(C) = \rho$. Theo phần 2, có $y \ge 0$, $y \ne 0$, với $B y = \rho y$. Theo @thm:man-perron-frobenius cho $C^{\mathsf T}$, có $u > 0$ với $u^{\mathsf T} C = \rho u^{\mathsf T}$. Khi đó
$$ u^{\mathsf T} (C - B) y = \rho u^{\mathsf T} y - \rho u^{\mathsf T} y = 0 . $$
Mọi số hạng $u_i (C - B)_{ij} y_j$ đều $\ge 0$ và $u > 0$, nên $(C - B) y = 0$. Vậy $C y = B y = \rho y$. Theo phần 3 của @thm:man-perron-frobenius, $y$ là một bội của vectơ Perron của $C$, nên $y > 0$. Khi đó $(C - B) y = 0$ với $C - B \ge 0$ cho $C = B$, một mâu thuẫn.
:::

## Định lý về $R_0$

::: theorem thm:popm-r0 (Hệ số tăng trưởng và $R_0$) {lean="none: chứng minh dùng định lý Perron-Frobenius của A2, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $A = F + S$ với $F \ge 0$, $F \ne 0$, $S \ge 0$ và $\rho(S) < 1$, và cho $A$ bất khả quy. Đặt $\lambda = \rho(A)$ và cho $R_0$ như trong @eq:popm-r0. Khi đó đúng một trong ba trường hợp sau xảy ra:
$$ 1 < \lambda \le R_0 , \qquad \lambda = R_0 = 1 , \qquad R_0 \le \lambda < 1 . $$
Nếu $S \ne 0$, các bất đẳng thức giữa $\lambda$ và $R_0$ là ngặt. Nếu $S = 0$, thì $\lambda = R_0$.
:::

::: proof
Với $\mu > \rho(S)$, chuỗi $(\mu I - S)^{-1} = \sum_{t \ge 0} \mu^{-t-1} S^t$ hội tụ theo @prop:man-neumann, và nó $\ge 0$. Đặt $M_\mu = F (\mu I - S)^{-1} \ge 0$. Khi đó $M_1 = K$ và $R_0 = \rho(M_1)$.

*Bước 1: $\rho(S) < \lambda$.* Ta có $S \le A$ và $S \ne A$, vì $F \ne 0$. Phần 3 của @lem:popm-spectral-tools cho $\rho(S) < \lambda$. Vậy $M_\lambda$ được xác định.

*Bước 2: $\rho(M_\lambda) = 1$.* Gọi $v > 0$ là vectơ Perron bên trái, $v^{\mathsf T} A = \lambda v^{\mathsf T}$. Khi đó $v^{\mathsf T} F = v^{\mathsf T} (\lambda I - S)$, nên $v^{\mathsf T} M_\lambda = v^{\mathsf T}$. Vậy $1$ là một trị riêng của $M_\lambda$, và $\rho(M_\lambda) \ge 1$. Phần 1 của @lem:popm-spectral-tools cho $\rho(M_\lambda) \le 1$.

*Bước 3: ba trường hợp.* Nếu $\lambda \ge 1$, thì $\lambda (\lambda I - S)^{-1} = \sum_t \lambda^{-t} S^t \le \sum_t S^t = (I - S)^{-1}$. Vậy $\lambda M_\lambda \le M_1$, và phần 1 của @lem:popm-spectral-tools cho $\lambda = \rho(\lambda M_\lambda) \le R_0$. Nếu $\lambda \le 1$, cùng các chuỗi đó cho $M_1 \le \lambda M_\lambda$ và $R_0 \le \lambda$. Vậy $\lambda > 1$ cho $R_0 \ge \lambda > 1$, $\lambda < 1$ cho $R_0 \le \lambda < 1$, và $\lambda = 1$ cho $M_1 = M_\lambda$ và $R_0 = 1$. Ba trường hợp này loại trừ nhau, và ba trường hợp tương ứng của $R_0$ cũng vậy.

*Bước 4: dấu bằng.* Nếu $S = 0$, thì $K = F = A$ và $R_0 = \lambda$. Cho $S \ne 0$ và $R_0 \ne 1$. Với mọi $\mu > \rho(S)$, một phần tử của $(\mu I - S)^{-1}$ bằng $0$ khi và chỉ khi phần tử này bằng $0$ trong mọi lũy thừa $S^t$. Vậy $M_\lambda$ và $K$ có các phần tử bằng không ở cùng các vị trí, và $K \ge \varepsilon M_\lambda$ với một $\varepsilon > 0$ nào đó. Do đó $R_0 \ge \varepsilon > 0$ theo bước 2 và phần 1 của @lem:popm-spectral-tools. Đặt $C = S + F / R_0$. Ma trận này có các phần tử bằng không ở cùng các vị trí như $A$, nên nó bất khả quy, và ma trận thế hệ kế tiếp $K / R_0$ của nó có bán kính phổ 1. Theo các bước 1 đến 3 áp dụng cho $C$, $\rho(C) = 1$. Nếu $R_0 > 1$, thì $R_0 C - A = (R_0 - 1) S \ge 0$ khác $0$, và phần 3 của @lem:popm-spectral-tools cho ma trận bất khả quy $R_0 C$ cho $\lambda < \rho(R_0 C) = R_0$. Nếu $R_0 < 1$, thì $A - R_0 C = (1 - R_0) S \ge 0$ khác $0$, và phần 3 cho ma trận bất khả quy $A$ cho $R_0 = \rho(R_0 C) < \lambda$.
:::

Li và Schneider chứng minh dạng ngặt cho một ma trận bất khả quy với $S \ne 0$, và một dạng với các bất đẳng thức không ngặt cho các ma trận khả quy [@lischneider2002, Theorems 3.1 and 3.3]. Phép thử `TestR0Order` của phần ví dụ lấy ngẫu nhiên 1000 ma trận bất khả quy, với các cách tách cho $F$ có những hàng toàn số 0, và với một số cách tách được chỉnh để $R_0 = 1$. Trong mọi trường hợp, ba số $1$, $\lambda$ và $R_0$ đến theo một trong các thứ tự của @thm:popm-r0, với các bất đẳng thức ngặt khi $S \ne 0$.

::: example ex:popm-census-time (Sinh trước hay sống sót trước)
Một loài động vật sinh sản mỗi năm một lần và đẻ $b$ con cái. Một con cái non sống tới một năm tuổi với xác suất $s_0$, và một con trưởng thành sống thêm một năm với xác suất $s$. Đếm các con vật ngay trước mùa sinh sản. Khi đó có một lớp, là các con trưởng thành, và $\lambda = s_0 b + s$, với $F = s_0 b$ và $S = s$. Vậy $R_0 = s_0 b / (1 - s)$.

Thay vào đó, đếm ngay sau mùa sinh sản. Bây giờ có hai lớp, các con mới sinh và các con trưởng thành. Một con mới sinh trở thành con trưởng thành với xác suất $s_0$ rồi đẻ $b$ con cái, và một con trưởng thành sống tiếp với xác suất $s$ rồi đẻ $b$ con cái:
$$ A = \begin{pmatrix} s_0 b & s b \\ s_0 & s \end{pmatrix} = \underbrace{\begin{pmatrix} s_0 b & s b \\ 0 & 0 \end{pmatrix}}_{F} + \underbrace{\begin{pmatrix} 0 & 0 \\ s_0 & s \end{pmatrix}}_{S} . $$
Vết là $s_0 b + s$ và định thức là $0$, nên lại có $\lambda = s_0 b + s$. Ngoài ra $(I - S)^{-1}$ có cột thứ nhất là $(1, s_0 / (1 - s))$, và $K_{11} = s_0 b + s b s_0 / (1 - s) = s_0 b / (1 - s)$, còn hàng thứ hai của $K$ bằng $0$. Vậy lại có $R_0 = s_0 b / (1 - s)$. Với $b = 2$, $s_0 = 0.3$ và $s = 0.5$, cả hai cách đếm đều cho $\lambda = 1.1$ và $R_0 = 1.2$, theo thứ tự $1 < \lambda < R_0$.
:::

::: pitfall pit:popm-r0-split ($R_0$ phụ thuộc vào cách tách)
Hệ số tăng trưởng là một tính chất của $A$, nhưng $R_0$ là một tính chất của cách tách $A = F + S$. Trong cách đếm thứ nhất của @ex:popm-census-time, ta gọi sự sống sót của một con trưởng thành là một lần sinh: $F = s_0 b + s$ và $S = 0$. Khi đó $R_0 = 1.1 = \lambda$, không phải $1.2$. Cả hai cách tách đều tuân theo @thm:popm-r0. Chỉ cách tách thành các lần sinh thật và sự sống sót thật mới cho $R_0$ ý nghĩa của nó, là số con cái của một con mới sinh.
:::

## Thời gian liên tục

Trong thời gian liên tục, một quần thể có cấu trúc thỏa mãn $n' = (F - V) n$. Ma trận $F \ge 0$ chứa các tốc độ sinh. Ma trận $V$ chứa các tốc độ chết và tốc độ chuyển giữa các lớp: $V_{ii}$ là tốc độ rời lớp $i$. Với $i \ne j$, số $-V_{ij} \ge 0$ là tốc độ chuyển từ lớp $j$ sang lớp $i$. Tốc độ tăng trưởng của quần thể là hoành độ phổ $s(F - V)$, tức là phần thực lớn nhất của một trị riêng. Phần tử $(V^{-1})_{kj}$ là thời gian trung bình mà một cá thể của lớp $j$ ở trong lớp $k$ trong cả đời nó, nên $F V^{-1}$ là ma trận thế hệ kế tiếp.

::: theorem thm:popm-metzler (Ngưỡng trong thời gian liên tục) {lean="none: chứng minh quy về @thm:popm-r0, định lý này chưa có chứng minh Lean ở đây"}
Cho $F \ge 0$ với $F \ne 0$, và cho $V$ là một ma trận thực khả nghịch với $V_{ij} \le 0$ khi $i \ne j$ và $V^{-1} \ge 0$. Giả sử $F - V + cI$ bất khả quy với một $c > 0$ nào đó làm mọi phần tử của nó $\ge 0$. Khi đó $s(F - V)$ và $\rho(F V^{-1}) - 1$ cùng âm, cùng bằng $0$ hoặc cùng dương.
:::

::: proof
Vị trí của các phần tử ngoài đường chéo không phụ thuộc vào $c$, và một $c$ lớn hơn chỉ thêm các vòng. Vậy ta có thể lấy $c$ đủ lớn để $c \ge V_{ii}$ với mọi $i$ và $F - V + cI$ bất khả quy. Đặt $S = I - V/c$ và $B = I + (F - V)/c = F/c + S$. Khi đó $S \ge 0$, $F/c \ge 0$, $F/c \ne 0$, và $B$ bất khả quy.

Thứ nhất, $\rho(S) < 1$. Ở đây $I - S = V/c$, nên $(I - S)^{-1} = c V^{-1} \ge 0$. Theo phần 2 của @lem:popm-spectral-tools, $S x = \rho(S) x$ với một $x \ge 0$, $x \ne 0$ nào đó. Khi đó $(I - S) x = (1 - \rho(S)) x$, và $1 - \rho(S) \ne 0$ vì $I - S$ khả nghịch. Vậy $x = (1 - \rho(S)) (I - S)^{-1} x$. Vectơ $(I - S)^{-1} x$ có mọi phần tử $\ge 0$ và khác $0$, nên $1 - \rho(S) > 0$.

Thứ hai, ma trận thế hệ kế tiếp của $B = F/c + S$ là $(F/c)(c V^{-1}) = F V^{-1}$, nên $R_0$ của nó là $\rho(F V^{-1})$.

Thứ ba, $\rho(B) = 1 + s(F - V)/c$. Các trị riêng của $B$ là các số $1 + \mu/c$ với $\mu$ là các trị riêng của $F - V$. Theo phần 2 của @lem:popm-spectral-tools, $\rho(B)$ là một trong các số đó, $\rho(B) = 1 + \mu_0/c$ với một $\mu_0$ thực. Với mọi trị riêng $\mu$,
$$ 1 + \frac{\operatorname{Re} \mu}{c} = \operatorname{Re} \Big( 1 + \frac{\mu}{c} \Big) \le \Big\lvert 1 + \frac{\mu}{c} \Big\rvert \le \rho(B) = 1 + \frac{\mu_0}{c} , $$
nên $\operatorname{Re} \mu \le \mu_0$, và $s(F - V) = \mu_0$. Bây giờ @thm:popm-r0 cho $B$ nói rằng $\rho(B) - 1$ và $\rho(F V^{-1}) - 1$ cùng dấu.
:::

::: example ex:popm-two-stages (Con chưa trưởng thành và con trưởng thành)
Các con chưa trưởng thành lớn lên thành con trưởng thành với tốc độ $g$ và chết với tốc độ $d_1$. Các con trưởng thành chết với tốc độ $d_2$ và đẻ con với tốc độ $b$. Khi đó
$$ F = \begin{pmatrix} 0 & b \\ 0 & 0 \end{pmatrix} , \qquad V = \begin{pmatrix} g + d_1 & 0 \\ -g & d_2 \end{pmatrix} , \qquad F V^{-1} = \begin{pmatrix} \dfrac{b g}{(g + d_1) d_2} & \dfrac{b}{d_2} \\ 0 & 0 \end{pmatrix} . $$
Vậy $R_0 = \frac{g}{g + d_1} \cdot \frac{b}{d_2}$: xác suất để trưởng thành nhân với số con trung bình của một con trưởng thành. Với $g = d_1 = 1$, $d_2 = 0.5$ và $b = 2$, ta được $R_0 = 2$. Ma trận $F - V$ có vết $-2.5$ và định thức $-1$, nên $s(F - V) = (-2.5 + \sqrt{10.25})/2 = 0.3508 > 0$.
:::

::: check chk:popm-r0
1. Kiểm tra @thm:popm-r0 cho @ex:popm-three-classes, với $\lambda = 1.5$ và $R_0 = 2.625$.
2. Trong @ex:popm-two-stages, chỉ ra từ định thức của $F - V$ rằng $s(F - V) > 0$ khi và chỉ khi $b g > (g + d_1) d_2$.
3. Tại sao bước 4 của chứng minh @thm:popm-r0 cần $C$ bất khả quy?
:::
