---
title: "Định lý Krein-Šmulian"
source: content/C17-convex-analysis/01-separation/07-csep-krein-smulian.md
source_hash: "714ceda7"
translator: agent
reviewed_by: ""
---

Trong mục này $X$ là một không gian Banach, và $X^*$ mang tôpô yếu-sao trừ khi có nói khác. Tôpô yếu-sao không khả mêtric khi $X$ vô hạn chiều, và các dãy không mô tả được các tập đóng của nó.

## Các phần bị chặn

Cho $X = \ell^2$, nên $X^* = \ell^2$ và tôpô yếu-sao là tôpô yếu. Cho $S = \{ \sqrt{n}\, e_n : n \ge 1 \}$. Một dãy hội tụ yếu trong $S$ bị chặn (@prop:wtop-bounded), nên nó nhận hữu hạn giá trị, và giới hạn của nó thuộc $S$. Nhưng $0 \notin S$ nằm trong bao đóng yếu của $S$. Lấy $y_1, \dots, y_m \in \ell^2$ và $\varepsilon > 0$. Chuỗi $\sum_n \sum_i \lvert y_{i,n} \rvert^2$ hội tụ và $\sum_n 1/n$ phân kỳ, nên một $n$ nào đó có $\sum_i \lvert y_{i,n} \rvert^2 < \varepsilon^2 / n$. Khi đó $\lvert \langle \sqrt{n}\, e_n, y_i \rangle \rvert < \varepsilon$ với mỗi $i$.

Với $X = \ell^1$ và nửa không gian $C = \{ f \in \ell^\infty : f_1 \le 1 \}$, mỗi phần bị chặn $C \cap r \overline{B}_{X^*}$ đóng yếu-sao: nó là giao của một nửa không gian đóng yếu-sao với một hình cầu compact yếu-sao (@thm:wtop-alaoglu).

Với một tập lồi, tính đóng theo chuẩn là không đủ. Trong $\ell^\infty = (\ell^1)^*$, không gian con $c_0$ đóng theo chuẩn. Giao của nó với hình cầu đơn vị không đóng yếu-sao: các điểm $(1, \dots, 1, 0, 0, \dots)$ dần tới $(1, 1, 1, \dots) \notin c_0$ theo tôpô yếu-sao, vì $\langle x, f \rangle$ hội tụ với mỗi $x \in \ell^1$.

**Định lý Krein-Šmulian** dưới đây kiểm tra tính đóng trên các tập bị chặn. Trong chứng minh của nó, tính compact của các hình cầu (@thm:wtop-alaoglu) cho các tập hữu hạn $F_n \subseteq \frac1n \overline{B}_X$ giữ $C \cap n \overline{B}_{X^*}$ cách xa một điểm $f_0 \notin C$. Một phép tách trong $c_0$ kết hợp các điểm của chúng thành một $x \in X$.

::: theorem thm:csep-krein-smulian (Định lý Krein-Šmulian) {lean="none: chứng minh được để lại cho một lượt làm sau"}
Cho $X$ là một không gian Banach, và cho $C \subseteq X^*$ lồi. Nếu $C \cap r \overline{B}_{X^*}$ đóng yếu-sao với mỗi $r > 0$, thì $C$ đóng yếu-sao.
:::

::: proof
Với một tập hữu hạn $F \subseteq X$, viết $P(F) = \{ f \in X^* : \lvert f(x) \rvert \le 1 \text{ với } x \in F \}$, tập cực của N7 (@def:wtop-polar). Nó đóng yếu-sao. Nếu $C$ rỗng thì nó đóng yếu-sao, nên giả sử $C \ne \emptyset$ và lấy $f_0 \notin C$. Ta tìm một lân cận yếu-sao của $f_0$ không gặp $C$.

Bước 1: đưa về trường hợp đơn giản hơn. Tập $C - f_0$ thỏa mãn giả thiết: $(C - f_0) \cap r \overline{B}_{X^*}$ là tịnh tiến theo $-f_0$ của giao của $C \cap (r + \lVert f_0 \rVert) \overline{B}_{X^*}$ với hình cầu đóng yếu-sao $f_0 + r \overline{B}_{X^*}$. Vậy ta có thể giả sử $f_0 = 0$. Một dãy các điểm của $C$ hội tụ theo chuẩn thì bị chặn, nên nó nằm trong một $C \cap r \overline{B}_{X^*}$ nào đó, và giới hạn của nó cũng là một giới hạn yếu-sao. Do đó $C$ đóng theo chuẩn, và $d = \operatorname{dist}(0, C) > 0$. Phép nhân với $2/d$ là một phép đồng phôi yếu-sao, nên ta cũng có thể giả sử $C \cap \overline{B}_{X^*} = \emptyset$.

Bước 2: các tập hữu hạn. Cho $F_0 = \{ 0 \}$. Ta chọn các tập hữu hạn $F_n \subseteq \frac1n \overline{B}_X$ với $n \ge 1$ sao cho, với $G_n = F_0 \cup \dots \cup F_{n-1}$,
$$ P(G_n) \cap C \cap n \overline{B}_{X^*} = \emptyset \qquad (n \ge 1) . $$ {#eq:csep-ks-step}
Với $n = 1$, điều này nói rằng $C \cap \overline{B}_{X^*} = \emptyset$, vì $P(\{ 0 \}) = X^*$. Giả sử @eq:csep-ks-step đúng với $n$, và giả sử phản chứng rằng mỗi tập hữu hạn $F \subseteq \frac1n \overline{B}_X$ cho một tập khác rỗng
$$ Q_F = P(G_n) \cap P(F) \cap C \cap (n + 1) \overline{B}_{X^*} . $$
Mỗi $Q_F$ compact yếu-sao, vì là một tập con đóng của hình cầu compact $(n + 1) \overline{B}_{X^*}$. Và $Q_{F_1} \cap Q_{F_2} \supseteq Q_{F_1 \cup F_2}$, nên họ này có tính chất giao hữu hạn. Vậy một $f$ nào đó thuộc mọi $Q_F$. Khi đó $\lvert f(x) \rvert \le 1$ với mỗi $x \in \frac1n \overline{B}_X$, nên $\lVert f \rVert \le n$, và $f \in P(G_n) \cap C \cap n \overline{B}_{X^*}$. Điều này mâu thuẫn với @eq:csep-ks-step. Vậy một tập hữu hạn $F_n$ nào đó có $Q_{F_n} = \emptyset$, và đây là @eq:csep-ks-step với $n + 1$.

Bước 3: gộp thành một dãy. Liệt kê các điểm của $F_1, F_2, \dots$ thành một dãy $(x_k)$. Khi đó $\lVert x_k \rVert \to 0$, vì mỗi $F_n$ hữu hạn. Cho $f \in C$, và chọn $n \ge \lVert f \rVert$. Theo @eq:csep-ks-step, $f \notin P(G_n)$, nên $\lvert f(x_k) \rvert > 1$ với một $k$ nào đó. Vậy $T f = (f(x_k))_k$ xác định một ánh xạ tuyến tính bị chặn $T : X^* \to c_0$ với $\lVert T f \rVert_\infty > 1$ với mỗi $f \in C$.

Bước 4: phép tách trong $c_0$. Tập lồi $T(C)$ không gặp hình cầu đơn vị mở của $c_0$. Phần 1 của @thm:csep-separation và $c_0^* = \ell^1$ (@sec:bop-dual) cho một $a \in \ell^1$ khác không và một $\alpha$ với $\sum_k a_k t_k < \alpha \le \sum_k a_k f(x_k)$ với $\lVert t \rVert_\infty < 1$ và $f \in C$. Supremum của vế trái theo $t$ là $\lVert a \rVert_1$, nên sau khi co giãn, $\lVert a \rVert_1 = 1 \le \alpha$. Chuỗi $x = \sum_k a_k x_k$ hội tụ trong $X$, vì $\sum_k \lvert a_k \rvert \lVert x_k \rVert < \infty$ và $X$ đầy đủ. Khi đó $f(x) = \sum_k a_k f(x_k) \ge 1$ với mỗi $f \in C$. Vậy tập mở yếu-sao $\{ f : f(x) < 1 \}$ chứa $0$ và không gặp $C$.
:::

Chứng minh chỉ dùng tính đầy đủ ở bước 4, cho chuỗi $\sum_k a_k x_k$. Định lý không còn đúng với không gian không đầy đủ $c_{00}$ mang chuẩn của $\ell^2$ (@exr:csep-ks-fails).

## Dãy và phiếm hàm liên tục

::: corollary cor:csep-sequential (Dãy là đủ với một không gian khả li) {lean="none: không dự định nối với Lean"}
Cho $X$ là một không gian Banach khả li, và cho $C \subseteq X^*$ lồi. Nếu $C$ chứa giới hạn yếu-sao của mỗi dãy các điểm của $C$ hội tụ yếu-sao, thì $C$ đóng yếu-sao.
:::

::: proof
Cho $r > 0$. Theo @prop:wtop-sequential, co giãn với hệ số $r$, tôpô yếu-sao trên $r \overline{B}_{X^*}$ đến từ một mêtric. Trong một không gian mêtric, một tập là đóng khi nó chứa giới hạn của các dãy hội tụ của nó. Một dãy hội tụ yếu-sao các điểm của $C \cap r \overline{B}_{X^*}$ có giới hạn thuộc $C$, theo giả thiết, và thuộc hình cầu đóng yếu-sao. Vậy $C \cap r \overline{B}_{X^*}$ đóng trong $r \overline{B}_{X^*}$, và do đó đóng yếu-sao trong $X^*$. Bây giờ áp dụng @thm:csep-krein-smulian.
:::

Định lý này cũng cho biết những phiếm hàm tuyến tính nào trên $X^*$ đến từ $X$. Cho $\varphi$ là một phiếm hàm tuyến tính trên $X^*$ có thu hẹp lên $\overline{B}_{X^*}$ liên tục yếu-sao. Ta chứng minh rằng $\varphi(f) = f(x)$ với một $x \in X$ nào đó.

1. Trên mỗi hình cầu $r \overline{B}_{X^*}$, ánh xạ $f \mapsto \varphi(f) = r \varphi(f/r)$ liên tục yếu-sao. Vậy tập lồi $\ker \varphi \cap r \overline{B}_{X^*}$ đóng yếu-sao, và @thm:csep-krein-smulian cho thấy $\ker \varphi$ đóng yếu-sao.
2. Giả sử $\varphi \ne 0$, và chọn $g$ với $\varphi(g) = 1$. Điểm $g$ có một lân cận cơ sở $g + V$ không gặp $\ker \varphi$, trong đó $V = \{ f : \lvert f(x_i) \rvert < \varepsilon \text{ với } i \le n \}$. Tập $\varphi(V)$ là một khoảng đối xứng không chứa $-1$, nên $\lvert \varphi \rvert < 1$ trên $V$. Vậy $\varphi$ liên tục yếu-sao.
3. Theo @thm:csep-dual-pair cho cặp đối ngẫu $(X^*, X)$, phiếm hàm $\varphi$ là $f \mapsto f(x)$ với một $x \in X$ nào đó.

::: check chk:csep-krein-smulian
1. Cho $X = \ell^1$. Tập $\{ f \in \ell^\infty : f_n \ge 0 \text{ với mỗi } n \}$ có đóng yếu-sao không? Hãy dùng các phần bị chặn.
2. Chứng minh của @thm:csep-krein-smulian dùng việc các tập $F_n$ hữu hạn ở đâu?
3. Cho $X$ phản xạ. Chứng minh rằng một tập con lồi của $X^*$ đóng theo chuẩn thì đóng yếu-sao.
:::
