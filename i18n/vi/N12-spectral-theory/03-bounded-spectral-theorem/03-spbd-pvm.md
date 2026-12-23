---
title: "Độ đo giá trị phép chiếu"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/03-spbd-pvm.md
source_hash: "83c01c07"
translator: agent
reviewed_by: ""
---

Với một ma trận, $A = \sum_j \lambda_j P_j$, và các phép chiếu $P_j$ cộng lại trên các tập trị riêng: $E(\Omega) = \sum_{\lambda_j \in \Omega} P_j$ là phép chiếu lên tổng các không gian riêng có trị riêng trong $\Omega$. Hàm tập này là đối tượng còn tồn tại với các toán tử không có vectơ riêng.

::: definition def:spbd-pvm (Độ đo giá trị phép chiếu)
Cho $X$ là $\mathbb{R}$ hoặc $\mathbb{C}$. Một **độ đo giá trị phép chiếu** trên $X$ là một ánh xạ $E$ từ các tập Borel của $X$ vào các phép chiếu trực giao trên $\mathcal{H}$ với $E(\emptyset) = 0$, $E(X) = I$, và
$$ E \Big( \bigcup_{n} \Omega_n \Big) x = \sum_{n} E(\Omega_n) x \qquad \text{với mọi } x \in \mathcal{H} $$ {#eq:spbd-pvm}
khi $\Omega_1, \Omega_2, \dots$ rời nhau. Chuỗi hội tụ theo chuẩn của $\mathcal{H}$. Nó cũng được gọi là một phân tích đơn vị. Giá của nó là phần bù của hợp các tập mở $U$ với $E(U) = 0$.
:::

Có hai quy tắc suy ra. Thứ nhất, $E(\Omega \cap \Omega') = E(\Omega) E(\Omega')$, nên các giá trị của $E$ giao hoán. Với $\Omega$ và $\Omega'$ rời nhau, $P = E(\Omega)$ và $Q = E(\Omega')$ có tổng là phép chiếu $P + Q$, nên $\lVert P y \rVert^2 + \lVert Q y \rVert^2 = \langle y, (P + Q) y \rangle \le \lVert y \rVert^2$. Với $y = Q x$, điều này cho $\lVert P Q x \rVert^2 \le 0$, nên $PQ = 0$. Trong trường hợp tổng quát, viết $\Omega$ và $\Omega'$ thành các hợp rời của $\Omega \cap \Omega'$ với $\Omega \setminus \Omega'$ và với $\Omega' \setminus \Omega$, rồi nhân ra. Thứ hai, với mỗi $x$,
$$ \mu^E_x(\Omega) = \langle x, E(\Omega) x \rangle = \lVert E(\Omega) x \rVert^2 $$
là một độ đo dương hữu hạn có khối lượng toàn phần $\lVert x \rVert^2$, cộng tính đếm được theo @eq:spbd-pvm, và $\mu^E_{x, y}(\Omega) = \langle x, E(\Omega) y \rangle$ là một độ đo phức.

::: proposition prop:spbd-pvm-integral (Tích phân theo một độ đo giá trị phép chiếu)
Cho $E$ là một độ đo giá trị phép chiếu, và cho $f$ là một hàm Borel bị chặn. Có đúng một toán tử $\int f \, dE \in B(\mathcal{H})$ với
$$ \Big\langle x, \Big( \int f \, dE \Big) y \Big\rangle = \int f \, d\mu^E_{x, y} \qquad \text{với mọi } x, y . $$
Với một hàm đơn giản $f = \sum_j c_j \chi_{\Omega_j}$, nó là $\sum_j c_j E(\Omega_j)$. Ánh xạ $f \mapsto \int f \, dE$ tuyến tính và nhân tính, $\int \overline{f} \, dE = (\int f \, dE)^*$, và
$$ \Big\lVert \Big( \int f \, dE \Big) x \Big\rVert^2 = \int |f|^2 \, d\mu^E_x , \qquad \Big\lVert \int f \, dE \Big\rVert \le \sup |f| . $$ {#eq:spbd-pvm-norm}
:::

Phép chứng minh là @exr:spbd-pvm-integral: kiểm tra mọi điều cho các hàm đơn giản bằng hai quy tắc trên, rồi chuyển qua các giới hạn đều.

Nếu giá $L$ của $E$ bị chặn, thì nó compact, và $E(X \setminus L) = 0$, vì $X \setminus L$ là một hợp đếm được các tập mở $U$ với $E(U) = 0$. Với một hàm liên tục $f$ trên $X$, như $\lambda$ hoặc $z$, tích phân $\int f \, dE$ khi đó có nghĩa là $\int f \chi_L \, dE$. Theo @eq:spbd-pvm-norm, bất kỳ tập compact nào mang $E$ cũng cho cùng toán tử đó.

::: example ex:spbd-pvm-multiplication
Trên $L^2[0, 1]$ cho $E(\Omega)$ là phép nhân với $\chi_\Omega$. Mỗi $E(\Omega)$ là một phép chiếu trực giao, và @eq:spbd-pvm đúng theo định lý hội tụ bị trội trong $L^2$. Với $f \in L^2[0, 1]$, $\mu^E_f(\Omega) = \int_\Omega |f|^2 \, dx$, và $\int g \, dE = M_g$ với $g$ Borel bị chặn, vì hai vế có cùng dạng $\int g \, \overline{u} v \, dx$. Nói riêng, $\int \lambda \, dE(\lambda) = M_x$. Giá của $E$ là $[0, 1]$, nhưng $E(\{\lambda\}) = 0$ với mọi $\lambda$.
:::

Hàm $\lambda \mapsto \langle x, E((-\infty, \lambda]) x \rangle$ là hàm phân phối của $\mu^E_x$. Với một ma trận, nó là một hàm bậc thang với các bước nhảy $\lVert P_j x \rVert^2$ tại các trị riêng, và với @ex:spbd-pvm-multiplication và $f = 1$, nó là đường dốc $\lambda$ trên $[0, 1]$ (@fig:spbd-pvm).

::: figure fig:spbd-pvm {fig=n12-spbd-pvm width=0.95}
Các hàm phân phối $\lambda \mapsto \langle x, E((-\infty, \lambda]) x \rangle$. (a) Với $\operatorname{diag}(0.2, 0.5, 0.5, 0.9)$ và $x = \frac12 (1, 1, 1, 1)$: một hàm bậc thang với các bước nhảy $\frac14, \frac12, \frac14$. (b) Với $M_x$ trên $L^2[0, 1]$ và hàm $1$: đường dốc $\lambda$, không có bước nhảy.
:::

::: pitfall
Chuỗi @eq:spbd-pvm hội tụ với mỗi $x$, không phải theo chuẩn toán tử. Trong @ex:spbd-pvm-multiplication, $[0, 1]$ là hợp rời của $\{0\}$ và các khoảng $(2^{-n}, 2^{1-n}]$, nhưng các tổng riêng khác $I$ một lượng $E([0, 2^{-N}])$, có chuẩn $1$ với mọi $N$.
:::

::: check chk:spbd-pvm
1. Chứng minh rằng $E(\mathbb{R} \setminus \Omega) = I - E(\Omega)$ và rằng $E(\Omega) \le E(\Omega')$, theo nghĩa của các dạng toàn phương, khi $\Omega \subseteq \Omega'$.
2. Với $A = \operatorname{diag}(0, 1, 1)$ và $x = (1, 1, 1)$, tìm $\langle x, E((-\infty, \lambda]) x \rangle$ với mọi $\lambda$.
:::
