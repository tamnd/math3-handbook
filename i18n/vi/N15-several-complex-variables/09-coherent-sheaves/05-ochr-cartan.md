---
title: "Iđêan của một tập giải tích"
source: content/N15-several-complex-variables/09-coherent-sheaves/05-ochr-cartan.md
source_hash: "e6fb5c32"
translator: agent
reviewed_by: ""
---

Cho $A$ là một tập giải tích trong một đa tạp phức $X$ (@def:aset-analytic). Các hàm bằng $0$ trên $A$ tạo thành một bó iđêan, gọi là **bó iđêan của tập giải tích**:

$$ \mathcal{I}_A(U) = \{f \in \mathcal{O}(U) : f = 0 \text{ trên } A \cap U\} . $$ {#eq:ochr-ideal-sheaf}

Thớ của bó này tại $x$ là iđêan $\mathcal{I}(A_x)$ của @sec:aset-definition, và là $\mathcal{O}_x$ với $x \notin A$. Ở gần một điểm $a$, tập $A$ có các phương trình $f_1 = \dots = f_m = 0$. Theo định lý không điểm, tại mỗi $x$ gần $a$, các $f_i$ sinh ra một iđêan có căn là $\mathcal{I}(A_x)$. Thay vào đó, ta có thể chọn các phần tử sinh của $\mathcal{I}(A_a)$. Nhưng chúng có sinh ra cả $\mathcal{I}(A_x)$ tại các điểm $x$ ở gần không?

::: theorem thm:ochr-cartan (Định lý mạch lạc Cartan) {lean="none: dựa trên thm:aset-parametrization và cor:ochr-calculus"}
Bó iđêan $\mathcal{I}_A$ của một tập giải tích $A$ trong một đa tạp phức $X$ là mạch lạc. Vậy nếu $f_1, \dots, f_m$ là các hàm ở gần $a$ có các mầm sinh ra $\mathcal{I}(A_a)$, thì chúng sinh ra $\mathcal{I}(A_x)$ với mọi $x$ gần $a$.
:::

Đây là **định lý mạch lạc Cartan**. Trong chứng minh, ta dùng tham số hóa địa phương của $A$ (@thm:aset-parametrization). Kế hoạch như sau.

1. Ta đưa định lý về trường hợp một mầm bất khả quy tại $0$, với $A$ nằm phía trên một đa đĩa $P' \subseteq \mathbb{C}^d$ như trong định lý tham số hóa.
2. Các phương trình của định lý đó sinh ra một bó mạch lạc $\mathcal{F} \subseteq \mathcal{I}_A$ trên đa đĩa $P$. Nói chung, bó này quá nhỏ ở phía trên các không điểm của $\delta$.
3. Ta chỉ ra rằng $\mathcal{I}_A = (\mathcal{F} : \delta^N)$ với một số $N$ tường minh, tại mọi điểm của $P$. Bó này mạch lạc theo @cor:ochr-calculus.

Trong bước 3, ta lấy một hàm $f$ bằng $0$ trên $A$ ở gần một điểm $x$. Ta chia cho các đa thức $W_j$ và được một đa thức $g$. Đa thức này bằng $0$ trên toàn bộ phần của $A$ nằm trên một tập mở nhỏ $V' \subseteq P'$, chứ không chỉ ở gần $x$. Khi đó $\delta^Ng$ trở thành một đa thức một biến có nhiều không điểm hơn mức mà bậc của nó cho phép.

::: proof
*Đưa về trường hợp bất khả quy.* Khẳng định có tính địa phương, nên ta lấy $a = 0 \in \mathbb{C}^n$ và cho $A$ là một tập giải tích ở gần $0$. Với $0 \notin A$, ta có $\mathcal{I}_A = \mathcal{O}$ ở gần $0$. Trong trường hợp còn lại, cho $A^1, \dots, A^s$ là các tập giải tích ở gần $0$ đại diện cho các thành phần bất khả quy của $A_0$. Khi đó $A = A^1 \cup \dots \cup A^s$ ở gần $0$, nên $\mathcal{I}_A = \mathcal{I}_{A^1} \cap \dots \cap \mathcal{I}_{A^s}$ ở gần $0$. Theo phần 3 của @cor:ochr-calculus, chỉ cần chứng minh định lý cho mỗi $A^i$. Vậy ta giả sử $A_0$ bất khả quy, và đặt $\mathfrak{p} = \mathcal{I}(A_0)$ và $d = \dim \mathcal{O}_n/\mathfrak{p}$. Với $d = n$, ta có $\mathfrak{p} = 0$, nên $A$ là một lân cận của $0$ và $\mathcal{I}_A = 0$ ở gần $0$.

Cho $d < n$. Sau một phép đổi tọa độ tuyến tính, ta có các đa thức $W_j$, $Q_j$, biệt thức $\delta$ và một đa đĩa $P = P' \times P''$ của @thm:aset-parametrization. Gọi $k_j$ là bậc của $W_j$, và đặt $k = k_{d + 1}$. Gọi $\mathcal{F} \subseteq \mathcal{O}_P$ là bó iđêan sinh bởi các hàm

$$ W_j(z', z_j) \quad (j > d) \qquad \text{và} \qquad \delta(z') \, z_j - Q_j(z', z_{d + 1}) \quad (j > d + 1) . $$ {#eq:ochr-small-ideal}

Bó này mạch lạc, và mọi hàm của nó bằng $0$ trên $A \cap P$. Ta đặt $N = \sum_{j > d + 1} (k_j - 1)$ và khẳng định rằng

$$ \mathcal{I}_A = (\mathcal{F} : \delta^N) \quad \text{trên } P . $$ {#eq:ochr-colon}

Theo phần 6 của @cor:ochr-calculus, đẳng thức này chứng minh định lý. Khẳng định cuối cùng của định lý là phần 1 của @lem:ochr-near.

*Bao hàm $\supseteq$.* Cho $x \in P$ và $f \in \mathcal{O}_x$ với $\delta^Nf \in \mathcal{F}_x$. Khi đó $\delta^Nf = 0$ trên $A$ ở gần $x$, nên $f = 0$ tại mọi điểm của $A$ ở gần $x$ với $\delta \ne 0$. Các điểm này trù mật trong $A \cap P$ theo phần 3 của @thm:aset-parametrization. Vậy do tính liên tục, $f = 0$ trên $A$ ở gần $x$.

*Bao hàm $\subseteq$.* Cho $x = (x', x_{d + 1}, \dots, x_n) \in P$ và $f \in \mathcal{I}(A_x)$. Đặt $R = \mathcal{O}_{d, x'}$. Nếu $W_j(x', x_j) \ne 0$ với một $j$ nào đó, thì $W_j$ là một phần tử khả nghịch tại $x$, và $\mathcal{F}_x = \mathcal{O}_x$. Vậy ta giả sử $W_j(x', x_j) = 0$ với mọi $j > d$.

*Bước 1. Phân tích các đa thức.* Như trong Bước 3 của chứng minh @thm:ochr-oka, ta viết $W_j = W'_jW''_j$. Ở đây $W'_j$ là một đa thức Weierstrass theo $z_j - x_j$ trên $R$ có bậc $k'_j \ge 1$, và $W''_j$ là một đa thức monic theo $z_j$ trên $R$ có bậc $k_j - k'_j$ với $W''_j(x', x_j) \ne 0$. Đặt $E = \prod_{j > d} W''_j$. Đây là một phần tử khả nghịch của $\mathcal{O}_x$.

*Bước 2. Chia.* Ta chia $f$ cho $W'_n$ theo biến $z_n$. Phần dư là một đa thức theo $z_n$. Ta chia các hệ số của phần dư cho $W'_{n - 1}$ theo biến $z_{n - 1}$, và cứ tiếp tục như vậy (@thm:wprp-division). Ta được

$$ f = \sum_{j > d} q_jW'_j + r , \qquad r \in R[z_{d + 1}, \dots, z_n] , $$ {#eq:ochr-divided}

trong đó bậc của $r$ theo $z_j$ nhỏ hơn $k'_j$. Vì $EW'_j$ là một bội của $W_j$, ta có $Ef - Er \in \mathcal{F}_x$. Đa thức $g = Er$ có bậc theo $z_j$ nhiều nhất là $(k_j - k'_j) + (k'_j - 1) = k_j - 1$.

*Bước 3. Đa thức $g$ bằng $0$ trên toàn bộ phần của $A$ nằm trên một lân cận của $x'$.* Cho $V = V' \times V''$ là một đa đĩa có tâm $x$ mà trên đó $f$ và các $q_j$ chỉnh hình, @eq:ochr-divided đúng và $f = 0$ trên $A \cap V$. Ta cũng yêu cầu các hệ số của các đa thức $r$, $W'_j$ và $W''_j$ chỉnh hình trên $V'$. Theo @lem:wprp-good, ta có thể lấy $V'$ nhỏ đến mức với $z' \in V'$, mọi không điểm của $W'_j(z', \cdot)$ đều nằm trong đĩa của $V''$ ứng với $z_j$. Bây giờ cho $y = (y', y_{d + 1}, \dots, y_n) \in A \cap P$ với $y' \in V'$. Khi đó $W_j(y', y_j) = 0$ với mọi $j > d$. Có hai trường hợp.

- Ta có $W''_j(y', y_j) = 0$ với một $j$ nào đó. Khi đó $E(y) = 0$ và $g(y) = 0$.
- Ta có $W'_j(y', y_j) = 0$ với mọi $j > d$. Khi đó $y \in V$ theo cách chọn $V'$, và @eq:ochr-divided cho $0 = f(y) = r(y)$. Vậy $g(y) = 0$.

*Bước 4. Đếm không điểm.* Với $j > d + 1$, ta có $\delta z_j \equiv Q_j$ modulo $\mathcal{F}$. Trong mỗi đơn thức của $g$, các số mũ của $z_{d + 2}, \dots, z_n$ có tổng nhiều nhất là $N$. Vậy modulo $\mathcal{F}$, $\delta^Ng$ là một đa thức theo $z_{d + 1}$ có các hệ số thuộc $\mathcal{O}(V')$. Phép chia cho đa thức monic $W_{d + 1}$ cho

$$ \delta^Ng \equiv H(z', z_{d + 1}) \mod \mathcal{F}(V' \times P'') , \qquad \deg H < k . $$ {#eq:ochr-one-variable}

Vậy $H$ bằng $0$ tại mọi điểm của $A \cap P$ trên $V'$. Cho $z' \in V'$ với $\delta(z') \ne 0$. Khi đó $W_{d + 1}(z', \cdot)$ có $k$ không điểm khác nhau. Theo @eq:aset-sheets, mỗi không điểm này là tọa độ $z_{d + 1}$ của một điểm của $A$ trên $z'$. Vậy $H(z', \cdot)$ có $k$ không điểm và có bậc nhỏ hơn $k$, do đó $H(z', \cdot) = 0$. Các $z'$ như vậy trù mật trong $V'$, nên $H = 0$.

Suy ra $\delta^NEf \in \mathcal{F}_x$. Vì $E$ là một phần tử khả nghịch, $\delta^Nf \in \mathcal{F}_x$.
:::

::: example ex:ochr-cartan (Một đường cong trong không gian)
Cho $A \subseteq \mathbb{C}^3$ là ảnh của $t \mapsto (t^2, t^3, t^5)$. Ở đây $d = 1$ và $z' = z_1$. Các phương trình của định lý tham số hóa là

$$ W_2 = z_2^2 - z_1^3 , \quad W_3 = z_3^2 - z_1^5 , \quad \delta = 4z_1^3 , \quad \delta z_3 - Q_3 = 4z_1^3z_3 - 4z_1^4z_2 . $$ {#eq:ochr-curve-equations}

Đối với phương trình cuối cùng, ta để ý rằng $4t^6 \cdot t^5 = 4t^8 \cdot t^3$. Chứng minh trên cho $N = k_3 - 1 = 1$. Trên đường cong, ta còn có $z_3 = z_1z_2$. Ta khẳng định rằng $\mathcal{I}_A = (z_2^2 - z_1^3, \; z_3 - z_1z_2)$.

Thật vậy, modulo $z_3 - z_1z_2$, mỗi mầm là một mầm theo $z_1, z_2$. Mầm này phải bằng $0$ trên đường cong có điểm lùi $z_2^2 = z_1^3$, nên theo @thm:aset-hypersurface, nó là một bội của $z_2^2 - z_1^3$. Lập luận này đúng tại mỗi điểm.

Iđêan $\mathcal{F}_0$ nhỏ hơn. Ba hàm trong @eq:ochr-curve-equations sinh ra iđêan này không có số hạng cấp $0$ hay cấp $1$, còn $z_3 - z_1z_2$ có số hạng $z_3$. Vậy $z_3 - z_1z_2 \notin \mathcal{F}_0$, nhưng $\delta \cdot (z_3 - z_1z_2) \in \mathcal{F}_0$. Tại một điểm với $z_1 \ne 0$, hàm $\delta$ là một phần tử khả nghịch, và $\mathcal{F} = \mathcal{I}_A$.

*Một con số cho thấy sự khác nhau.* Ta cắt bằng mặt phẳng $z_1 = c$ và cộng các số chiều của $\mathcal{O}_{3, x}/(\mathcal{F}_x, z_1 - c)$ theo các điểm $x$ của mặt phẳng này. Với $c = 0$, chỉ có $x = 0$ đóng góp, và ta được $\mathbb{C}\{z_2, z_3\}/(z_2^2, z_3^2)$, có số chiều 4. Với $c \ne 0$, có hai điểm với $z_2 = \pm c^{3/2}$, và tổng là 2. Đối với $\mathcal{I}_A$, tổng là 2 với mọi $c$: tại $c = 0$, ta có $\mathbb{C}\{z_2, z_3\}/(z_2^2, z_3)$. @fig:ochr-cartan vẽ hai tổng này.
:::

::: figure fig:ochr-cartan {fig=n15-ochr-cartan width=1.0 panels=2}
Bên trái: đường cong của @ex:ochr-cartan, nhìn trong các tọa độ $z_1, z_2$, và đường thẳng $\delta = 0$. Bên phải: các tổng của các số chiều trên các mặt cắt $z_1 = c$, đối với $\mathcal{I}_A$ và đối với $\mathcal{F}$.
:::

*Cái ô.* Cho $A = \{x^2 = y^2z\} \subseteq \mathbb{C}^3$ là cái ô Whitney (@ex:aset-umbrella). Hàm $f = x^2 - y^2z$ bất khả quy tại $0$, nên $\mathcal{I}(A_0) = (f)$. Theo định lý Cartan, $f$ sinh ra $\mathcal{I}_A$ ở gần $0$. Tại các điểm $(0, 0, c)$ với $c \ne 0$, mầm của $f$ không còn bất khả quy: $f = (x - y\sqrt{z})(x + y\sqrt{z})$ với một căn chỉnh hình của $z$ ở gần $c$. Hai nhân tử này là các phần tử nguyên tố khác nhau, và theo @thm:aset-hypersurface, $(f)$ cũng là toàn bộ iđêan tại các điểm đó. Trên các số thực, điều này không đúng, như @exr:ochr-real-umbrella cho thấy.

Cho $\mathcal{J} \subseteq \mathcal{O}_X$ là một bó iđêan. *Căn* $\sqrt{\mathcal{J}}$ của bó này là bó các hàm có mầm tại mỗi điểm $x$ thuộc $\sqrt{\mathcal{J}_x}$. *Tập không điểm* của $\mathcal{J}$ là tập $V(\mathcal{J})$ các điểm $x$ với $\mathcal{J}_x \ne \mathcal{O}_x$. Với $\mathcal{J}$ mạch lạc, tập này là giá của $\mathcal{O}_X/\mathcal{J}$, và ở gần mỗi điểm, nó là tập các không điểm chung của các phần tử sinh của $\mathcal{J}$.

::: corollary cor:ochr-radical (Căn) {lean="none: dựa trên thm:ochr-cartan và thm:aset-nullstellensatz"}
Cho $\mathcal{J}$ là một bó iđêan mạch lạc trên $X$, và đặt $A = V(\mathcal{J})$. Khi đó $\sqrt{\mathcal{J}} = \mathcal{I}_A$, và bó này mạch lạc. Mỗi điểm có một lân cận mà trên đó $(\mathcal{I}_A)^m \subseteq \mathcal{J}$ với một $m$ nào đó.
:::

::: proof
Cho $x \in X$. Vì các phần tử sinh của $\mathcal{J}$ ở gần $x$ có tập không điểm $A$, ta có $A_x = \mathcal{V}(\mathcal{J}_x)$. Theo @thm:aset-nullstellensatz, $\mathcal{I}(A_x) = \sqrt{\mathcal{J}_x}$. Vậy hai bó trùng nhau, và $\mathcal{I}_A$ mạch lạc theo @thm:ochr-cartan. Cho $f_1, \dots, f_s$ sinh ra $\mathcal{I}(A_x)$ và cho $f_i^e \in \mathcal{J}_x$ với mọi $i$. Với $m = se$, mỗi tích của $m$ nhân tử $f_i$ thuộc $\mathcal{J}_x$, nên $\mathcal{I}(A_x)^m \subseteq \mathcal{J}_x$. Bó $(\mathcal{I}_A)^m$ có kiểu hữu hạn, và phần 3 của @lem:ochr-near cho bao hàm cần chứng minh ở gần $x$.
:::

::: check chk:ochr-cartan
1. Tìm $\mathcal{F}$ và $N$ của chứng minh trên đối với đường cong có điểm lùi $t \mapsto (t^2, t^3)$ trong $\mathbb{C}^2$. Khi đó @eq:ochr-colon nói gì?
2. Trong @ex:ochr-cartan, viết $z_3 - z_1z_2$ thành một tổ hợp của các phần tử sinh của $\mathcal{F}$ ở gần một điểm với $z_1 \ne 0$.
:::
