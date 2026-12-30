---
title: "Khi nào căn Jacobson là nil"
source: content/A18-noncommutative-rings/05-primitive-rings-density/07-prmt-amitsur.md
source_hash: "996fcb67"
translator: agent
reviewed_by: ""
---

Trên một trường $k$ lớn so với số chiều của một đại số, mọi phần tử của căn Jacobson đều lũy linh. Cùng lập luận đếm đó chỉ ra rằng các tự đồng cấu của một môđun đơn là các vô hướng.

Một $k$-đại số là một vành $R$ chứa trường $k$ trong tâm của nó. Khi đó $R$ là một không gian vectơ trên $k$, và $\dim_k R$ là một lực lượng (A2, @thm:fld-dimension-invariant). Căn Jacobson của một vành không nhất thiết là nil: $J(\mathbb{Z}_{(p)}) = p\mathbb{Z}_{(p)}$ chứa $p$, và $p$ không lũy linh (@ex:prsr-local).

::: theorem thm:prmt-amitsur-nil (Định lý Amitsur về căn Jacobson) {lean="none: Mathlib has Ring.jacobson but no comparison of the dimension of an algebra with the cardinality of its field"}
Cho $k$ là một trường và $R$ là một $k$-đại số với $\dim_k R < \lvert k \rvert$. Khi đó mọi phần tử của $J(R)$ đều đại số trên $k$, và $J(R)$ là một iđêan nil [@amitsur1956].
:::

Nếu $k$ hữu hạn, thì giả thiết nói rằng $R$ có số chiều hữu hạn trên $k$. Khi đó $R$ là Artin trái, vì các iđêan trái của nó là các không gian con, và A6, @thm:jrad-artinian-nilpotent, cho nhiều hơn: $J(R)^s = 0$ với một $s$ nào đó. Vậy định lý chỉ mới với các trường vô hạn. Chẳng hạn, mọi đại số có số chiều đếm được trên $\mathbb{R}$ hoặc $\mathbb{C}$ đều có căn Jacobson nil.

::: proof
Cho $a \in J(R)$ với $a \neq 0$. Với $\lambda \in k$, phần tử $1 - \lambda a$ khả nghịch, theo A6, @thm:jrad-characterizations, điều kiện 4 với $r = \lambda$. Đặt
$$ u_\lambda = (1 - \lambda a)^{-1} \qquad (\lambda \in k) . $$
Các phần tử này đôi một khác nhau: $u_\lambda = u_\mu$ cho $1 - \lambda a = 1 - \mu a$, nên $(\lambda - \mu) a = 0$ và $\lambda = \mu$. Nếu chúng độc lập tuyến tính trên $k$, thì chúng là một phần của một cơ sở của $R$ (A2, @thm:fld-basis-exists), và $\dim_k R \geq \lvert k \rvert$. Vậy chúng phụ thuộc tuyến tính. Có các $\lambda_1, \dots, \lambda_m \in k$ đôi một khác nhau và các $c_1, \dots, c_m \in k$ khác không, với $m \geq 1$, sao cho
$$ \sum_{i=1}^{m} c_i u_{\lambda_i} = 0 . $$
Mọi phần tử $1 - \lambda_j a$ là đa thức theo $a$, nên chúng giao hoán với nhau và với các $u_{\lambda_i}$. Ta nhân với $\prod_j (1 - \lambda_j a)$ và được $p(a) = 0$ với
$$ p(t) = \sum_{i=1}^{m} c_i \prod_{j \neq i} (1 - \lambda_j t) \in k[t] . $$ {#eq:prmt-resolvent-poly}
Ta chỉ ra rằng $p \neq 0$. Nếu $m = 1$, thì $p = c_1$. Nếu $m \geq 2$, thì nhiều nhất một $\lambda_i$ bằng $0$, vì chúng đôi một khác nhau, nên có một $\lambda_i \neq 0$. Tại $t = 1/\lambda_i$, mọi số hạng có chỉ số khác $i$ đều có thừa số $1 - \lambda_i t = 0$, nên
$$ p(1/\lambda_i) = c_i \prod_{j \neq i} \Bigl( 1 - \frac{\lambda_j}{\lambda_i} \Bigr) \neq 0 . $$
Vậy $a$ đại số trên $k$.

Bây giờ cho $q \neq 0$ là một đa thức bất kỳ với $q(a) = 0$. Viết $q(t) = t^s (c + t g(t))$ với $c \neq 0$ và $g \in k[t]$. Khi đó $a^s (c + a g(a)) = 0$, và
$$ c + a g(a) = c \bigl( 1 - r a \bigr) , \qquad r = -c^{-1} g(a) , $$
khả nghịch theo điều kiện 4 của @thm:jrad-characterizations. Vậy $a^s = 0$. Do đó mọi phần tử của $J(R)$ đều lũy linh.
:::

@fig:prmt-resolvents vẽ các phần tử $u_\lambda$ cho một phần tử có $a^3 = 0$.

::: example ex:prmt-resolvents (Một quan hệ giữa các giải thức)
Cho $a$ là một phần tử của một đại số trên $\mathbb{Q}$ với $a^3 = 0$ và $a^2 \neq 0$. Khi đó $u_\lambda = 1 + \lambda a + \lambda^2 a^2$, vì $(1 - \lambda a)(1 + \lambda a + \lambda^2 a^2) = 1 - \lambda^3 a^3 = 1$. Bốn phần tử trong số đó phụ thuộc tuyến tính, vì chúng nằm trong không gian con sinh bởi $1, a, a^2$:
$$ u_{-1} - 3 u_0 + 3 u_1 - u_2 = 0 , $$
vì $1 - 3 + 3 - 1 = 0$, $-1 + 0 + 3 - 2 = 0$ và $1 + 0 + 3 - 4 = 0$. Ở đây có xuất hiện $\lambda_2 = 0$. Đa thức @eq:prmt-resolvent-poly với $\lambda = (-1, 0, 1, 2)$ và $c = (1, -3, 3, -1)$ là $p(t) = -6t^3$, theo phép tính tay và theo chương trình của chúng ta, và $p(a) = -6a^3 = 0$.
:::

::: figure fig:prmt-resolvents {fig=a18-prmt-resolvents width=0.8}
Với $k = \mathbb{Q}$ và $a^3 = 0$, phần tử $u_\lambda = 1 + \lambda a + \lambda^2 a^2$ có tọa độ $(\lambda, \lambda^2)$ trong mặt phẳng đi qua $1$ với hai phương $a$ và $a^2$. Hình vẽ trục $a^2$ theo tỉ lệ một nửa. Các điểm $u_{-1}, u_0, u_1, u_2$ nằm trên một parabol, và các trọng số $1, -3, 3, -1$ cho quan hệ của @ex:prmt-resolvents.
:::

Không thể làm yếu điều kiện $\dim_k R < \lvert k \rvert$ thành $\dim_k R \leq \lvert k \rvert$. Cho $R$ là vành các phân thức $f/g$ của các đa thức trong $\mathbb{Q}[t]$ với $g(0) \neq 0$. Với $r = f/g \in R$, phần tử $1 - rt$ có giá trị $1$ tại $0$, nên nghịch đảo của nó thuộc $R$. Theo @thm:jrad-characterizations, $t \in J(R)$, và $t$ không lũy linh. Tập $R$ đếm được, và $R$ chứa $\mathbb{Q}[t]$, nên $\dim_{\mathbb{Q}} R$ là vô hạn đếm được, bằng $\lvert \mathbb{Q} \rvert$.

Cùng lập luận đó, với $\varphi - \lambda$ thay cho $1 - \lambda a$, cho một bổ đề kiểu Schur với các đại số lớn.

::: proposition prop:prmt-schur-dixmier (Các tự đồng cấu là vô hướng) {lean="none: Mathlib has Module.End.instDivisionRing for simple modules but no comparison of dimension with the cardinality of the field"}
Cho $k$ là một trường đóng đại số, $R$ là một $k$-đại số với $\dim_k R < \lvert k \rvert$, và $V$ là một $R$-môđun trái đơn. Khi đó $\operatorname{End}_R(V) = k$: mọi ánh xạ $R$-tuyến tính $V \to V$ đều là phép nhân với một vô hướng.
:::

::: proof
Đặt $E = \operatorname{End}_R(V)$. Các phép nhân với $\lambda \in k$ thuộc $E$, vì $\lambda$ thuộc tâm của $R$. Ta so sánh các số chiều trên $k$. Cố định $v \neq 0$. Ánh xạ $R \to V$, $r \mapsto rv$, là $k$-tuyến tính và toàn ánh, vì $V$ là đơn, nên $\dim_k V \leq \dim_k R$. Ánh xạ $E \to V$, $\varphi \mapsto \varphi(v)$, là $k$-tuyến tính và đơn ánh: nếu $\varphi(v) = 0$, thì $\varphi(V) = \varphi(Rv) = R \varphi(v) = 0$. Vậy
$$ \dim_k E \leq \dim_k V \leq \dim_k R < \lvert k \rvert . $$
Cho $\varphi \in E$, và giả sử $\varphi \notin k$. Khi đó $\varphi - \lambda \neq 0$ với mọi $\lambda \in k$, và $\varphi - \lambda$ là một phần tử khả nghịch của vành chia $E$ (@thm:ssm-schur). Các phần tử $(\varphi - \lambda)^{-1}$ đôi một khác nhau, và số các phần tử này lớn hơn $\dim_k E$. Như trong chứng minh của @thm:prmt-amitsur-nil, một quan hệ $\sum_i c_i (\varphi - \lambda_i)^{-1} = 0$ với các $\lambda_i$ đôi một khác nhau, các $c_i$ khác không và $m \geq 1$ cho $p(\varphi) = 0$ với
$$ p(t) = \sum_{i=1}^{m} c_i \prod_{j \neq i} (t - \lambda_j) . $$
Ở đây $p(\lambda_i) = c_i \prod_{j \neq i} (\lambda_i - \lambda_j) \neq 0$, nên $p \neq 0$. Vì $k$ đóng đại số, $p = c \prod_l (t - \mu_l)$ với $c \neq 0$. Nếu $p$ là hằng số, thì $p(\varphi) = c \neq 0$, điều này sai. Nếu không, $\prod_l (\varphi - \mu_l) = 0$ trong vành chia $E$, nên $\varphi = \mu_l$ với một $l$ nào đó. Cả hai trường hợp đều mâu thuẫn với $\varphi \notin k$.
:::

Với đại số Weyl $A_1(\mathbb{C})$, các đơn thức $x^i \partial^j$ tạo thành một cơ sở đếm được (@prop:weya-basis), và $\mathbb{C}$ không đếm được. Vậy mọi $A_1(\mathbb{C})$-môđun đơn đều có $\operatorname{End} = \mathbb{C}$. Giả thiết về số chiều là cần thiết. Trường $R = \overline{\mathbb{Q}}(t)$ có số chiều đếm được trên trường đếm được $\overline{\mathbb{Q}}$, và môđun đơn $V = R$ có $\operatorname{End}_R(V) = R \neq \overline{\mathbb{Q}}$.

::: check chk:prmt-amitsur

1. Trong chứng minh của @thm:prmt-amitsur-nil, vì sao phải chỉ ra rằng $p$ khác không, và $\lambda_i = 0$ gây khó khăn ở chỗ nào?
2. Cho $R = \mathbb{C}[t]/(t^2)$. Tìm $J(R)$ và $u_\lambda = (1 - \lambda t)^{-1}$, và cho một quan hệ giữa $u_0, u_1, u_2$.
3. Vì sao @prop:prmt-schur-dixmier không đúng với $k = \mathbb{R}$ và $R = V = \mathbb{C}$?
:::
