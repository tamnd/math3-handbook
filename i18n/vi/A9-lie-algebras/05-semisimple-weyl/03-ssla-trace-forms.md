---
title: "Dạng vết của các môđun trung thành"
source: content/A9-lie-algebras/05-semisimple-weyl/03-ssla-trace-forms.md
source_hash: "3cd13f87"
translator: agent
reviewed_by: ""
---

Chương 4 dùng dạng vết của môđun phụ hợp. Các môđun khác cho các dạng vết thường dễ tính hơn, chẳng hạn $\operatorname{tr}(xy)$ trên $\mathfrak{sl}_n$.

## Các dạng vết không suy biến

Với đại số Lie $L$, một môđun $V$ được gọi là trung thành khi chỉ $x = 0$ tác động bằng $0$ lên $V$. Khi đó $x \mapsto x_V$ là một đẳng cấu từ $L$ đến một đại số con của $\mathfrak{gl}(V)$. Nhắc lại rằng $\beta_V(x, y) = \operatorname{tr}(x_Vy_V)$ (@def:kill-trace-form).

::: proposition prop:ssla-trace-nondegenerate (Dạng vết của các môđun trung thành) {lean="none: needs Cartan's criterion, which Mathlib has only in an auxiliary form"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $V$ là một môđun trung thành hữu hạn chiều trên $L$. Khi đó dạng vết $\beta_V$ không suy biến.
:::

::: proof
Gọi $S$ là căn của $\beta_V$, tức không gian các $x \in L$ với $\beta_V(x, y) = 0$ cho mọi $y \in L$. Dạng này bất biến (@prop:kill-invariant), nên $S = L^{\perp}$ là một iđêan của $L$ (@prop:kill-perp-ideal). Gọi $S_V \subseteq \mathfrak{gl}(V)$ là ảnh của $S$. Với mọi $x, y \in S$ ta có $\operatorname{tr}(x_Vy_V) = 0$. Vậy $S_V$ giải được theo tiêu chuẩn Cartan (@thm:kill-cartan-solvable). Vì $V$ trung thành, $S \cong S_V$, và $S$ là một iđêan giải được của $L$. Vì $\operatorname{Rad} L = 0$, $S = 0$.
:::

::: example ex:ssla-trace-forms (Trung thành hay không, nửa đơn hay không)
1. Môđun $V(m)$ của $\mathfrak{sl}_2$ trung thành với $m \ge 1$: hạt nhân của tác động là một iđêan, $h$ không tác động bằng $0$, và $\mathfrak{sl}_2$ đơn (@thm:lalg-sl2-simple). Với $m = 0$ dạng bằng $0$.
2. Trên $V(m)$, $ef v_i = (i + 1)(m - i)v_i$ và $h^2v_i = (m - 2i)^2v_i$. Các tổng theo $i$ là
$$ \beta_{V(m)}(e, f) = \frac{m(m + 1)(m + 2)}{6}, \qquad \beta_{V(m)}(h, h) = \frac{m(m + 1)(m + 2)}{3} . $$ {#eq:ssla-trace-vm}
Với các cặp $(e, e)$, $(f, f)$, $(e, h)$ và $(h, f)$ tích làm dịch trị riêng của $h$, nên vết của nó bằng $0$. Vậy $\beta_{V(m)}$ bằng $\tfrac16m(m + 1)(m + 2)$ lần dạng $\operatorname{tr}(xy)$ của $\mathbb{C}^2$. Với $m = 2$ hệ số là $4$, như trong $\kappa = 4\operatorname{tr}(xy)$.
3. Môđun $\mathbb{C}^2$ của $\mathfrak{b}_2$ trung thành. Nhưng $\operatorname{tr}(E_{12}y) = y_{21} = 0$ với mọi $y \in \mathfrak{b}_2$. Vậy dạng suy biến, và $\mathfrak{b}_2$ không nửa đơn.
:::

## Các cơ sở đối ngẫu

Cho $\beta$ là một dạng song tuyến tính đối xứng không suy biến trên $L$, và cho $x_1, \dots, x_d$ là một cơ sở của $L$. Ánh xạ $y \mapsto \beta(\,\cdot\,, y)$ là một đẳng cấu từ $L$ đến $L^*$. Vậy có các $y_1, \dots, y_d \in L$ duy nhất với
$$ \beta(x_i, y_j) = \delta_{ij} . $$ {#eq:ssla-dual}
Ta gọi $y_1, \dots, y_d$ là cơ sở đối ngẫu của $x_1, \dots, x_d$ dưới $\beta$. Đẳng cấu đưa nó đến [[dual-basis|cơ sở đối ngẫu]] của A2 (@def:dual-basis). Mọi $z \in L$ có các tọa độ
$$ z = \sum_j \beta(z, y_j)x_j = \sum_j \beta(z, x_j)y_j . $$ {#eq:ssla-coordinates}
Để kiểm tra đẳng thức thứ hai, lấy $\beta(\,\cdot\,, x_i)$ của cả hai vế. Đẳng thức thứ nhất được kiểm tra bằng $y_i$.

::: algorithm alg:ssla-dual-basis (Cơ sở đối ngẫu dưới một dạng)
Đầu vào: ma trận $G$ với các phần tử $\beta(x_i, x_j)$ của một dạng đối xứng trên $\mathbb{Q}$. Đầu ra: một ma trận $Q$ với $y_i = \sum_j Q_{ij}x_j$, hoặc câu trả lời rằng $\beta$ suy biến.

1. với mỗi $i$, giải hệ tuyến tính $Gq = u_i$, trong đó $u_i$ là vectơ đơn vị thứ $i$.
2. nếu một hệ không có nghiệm, $\beta$ suy biến. Dừng lại.
3. trả về ma trận $Q$ có hàng thứ $i$ là nghiệm $q$ ứng với $i$.
:::

Phần tử thứ $k$ của $Gq$ là $\beta(x_k, \sum_j q_jx_j)$, nên bước 1 chính là @eq:ssla-dual. Ma trận $Q$ là $G^{-1}$, một ma trận đối xứng.

::: example ex:ssla-dual-sl2 (Các cơ sở đối ngẫu trong $\mathfrak{sl}_2$)
Dưới $\operatorname{tr}(xy)$ trên $\mathbb{C}^2$, các giá trị khác không trên cơ sở là $\operatorname{tr}(ef) = 1$ và $\operatorname{tr}(h^2) = 2$. Vậy cơ sở đối ngẫu của $e, h, f$ là $f, \tfrac12h, e$ (@fig:ssla-dual-bases). Dưới $\kappa = 4\operatorname{tr}(xy)$ cơ sở đối ngẫu là $\tfrac14f, \tfrac18h, \tfrac14e$: khi dạng tăng lên một số lần, cơ sở đối ngẫu giảm đi từng ấy lần.
:::

::: figure fig:ssla-dual-bases {fig=a9-ssla-dual-bases width=0.75}
Cơ sở $e, h, f$ của $\mathfrak{sl}_2$ ở bên trái và cơ sở đối ngẫu của nó dưới dạng vết của $\mathbb{C}^2$ ở bên phải. Ba đường nối các cặp có giá trị $1$. Sáu giá trị còn lại là $0$.
:::

::: example ex:ssla-dual-sl3 (Các cơ sở đối ngẫu trong $\mathfrak{sl}_3$)
Lấy cơ sở gồm $E_{ij}$ với $i \neq j$, $H_1 = E_{11} - E_{22}$ và $H_2 = E_{22} - E_{33}$ của $\mathfrak{sl}_3$, với dạng $\operatorname{tr}(xy)$. Vì $\operatorname{tr}(E_{ij}E_{kl})$ là $1$ với $(k, l) = (j, i)$ và $0$ trong các trường hợp khác, vectơ đối ngẫu của $E_{ij}$ là $E_{ji}$. Trên $H_1, H_2$ ma trận của dạng là
$$ \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} \quad \text{với nghịch đảo} \quad \frac13\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} . $$
Vậy các vectơ đối ngẫu của $H_1$ và $H_2$ là $\tfrac13(2H_1 + H_2) = \tfrac13\operatorname{diag}(2, -1, -1)$ và $\tfrac13(H_1 + 2H_2) = \tfrac13\operatorname{diag}(1, 1, -2)$.
:::

## Tác động lên hai cơ sở

Với một dạng bất biến, các ma trận của $\operatorname{ad} x$ trong hai cơ sở liên hệ chặt chẽ với nhau.

::: lemma lem:ssla-dual-action (Ánh xạ phụ hợp trong các cơ sở đối ngẫu) {lean="none: a computation in dual bases for the Casimir element, which Mathlib does not have"}
Cho $L$ là một đại số Lie trên một trường $k$ với một dạng song tuyến bất biến, đối xứng và không suy biến $\beta$. Cho $x_1, \dots, x_d$ là một cơ sở với cơ sở đối ngẫu $y_1, \dots, y_d$. Cho $x \in L$ và $[x, x_i] = \sum_j a_{ij}x_j$. Khi đó $[x, y_i] = -\sum_j a_{ji}y_j$.
:::

::: proof
Theo @eq:ssla-coordinates hệ số của $y_j$ trong $[x, y_i]$ là $\beta([x, y_i], x_j) = \beta(x_j, [x, y_i])$. Dạng này bất biến, $\beta([u, v], w) = \beta(u, [v, w])$. Vậy
$$ \beta(x_j, [x, y_i]) = \beta([x_j, x], y_i) = -\beta([x, x_j], y_i) = -\sum_l a_{jl}\,\beta(x_l, y_i) = -a_{ji} . $$
:::

Với $x = h$ trong $\mathfrak{sl}_2$, các số $a_{ii}$ là $2, 0, -2$ trong cơ sở $e, h, f$. Trên cơ sở đối ngẫu $f, \tfrac12h, e$ phần tử $h$ có các trị riêng $-2, 0, 2$, như bổ đề nói.

::: check chk:ssla-trace-forms
1. Tìm cơ sở đối ngẫu của $e + f$, $e - f$, $h$ trong $\mathfrak{sl}_2$ dưới $\operatorname{tr}(xy)$.
2. Cho $V$ là một môđun trung thành trên $L$. $V \oplus V$ có trung thành không? Hai dạng vết liên hệ với nhau thế nào?
3. Trong $\mathfrak{so}_3$ với cơ sở $e_1, e_2, e_3$ và tác động lên $\mathbb{C}^3$ bởi $v \mapsto e_i \times v$, $\operatorname{tr}(e_ie_j) = -2\delta_{ij}$. Tìm cơ sở đối ngẫu.
:::
