---
title: "Nón đạo hàm"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/05-hpbl-relaxations.md
source_hash: "f2408b42"
translator: agent
reviewed_by: ""
---

Theo @prop:hpbl-derivative, mỗi đa thức $p^{(k)} = D_e^k p$ hyperbolic theo hướng $e$. Các nón $\Lambda_+(p^{(k)}, e)$ là các **nón đạo hàm** của $p$, và tính xen kẽ làm chúng lớn dần. Với $x_1 x_2 x_3$, các nón là $\mathbb{R}^3_+$, nón của $e_2$ và nửa không gian của $e_1$. @fig:hpbl-elementary cắt chúng bởi mặt phẳng $x_1 + x_2 + x_3 = 1$.

::: proposition prop:hpbl-nested (Các nón đạo hàm lồng nhau) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó
$$ \Lambda_+(p) \subseteq \Lambda_+(p') \subseteq \dots \subseteq \Lambda_+(p^{(m-1)}) = \{ x : \lambda_1(x) + \dots + \lambda_m(x) \ge 0 \} , $$
và tập cuối cùng là một nửa không gian đóng. Điều tương tự đúng với các nón $\Lambda_{++}$, với một bất đẳng thức ngặt ở cuối.
:::

::: proof
Mọi nón đều lấy theo hướng $e$. Theo @prop:hpbl-derivative, trị riêng nhỏ nhất của $x$ đối với $p'$ ít nhất bằng $\lambda_m(x)$. Vậy $\lambda_m(x) \ge 0$ kéo theo $x \in \Lambda_+(p')$, và điều tương tự đúng với $> 0$. Lặp lại cho $p', p'', \dots$. Theo @eq:hpbl-derivatives và @lem:hpbl-scaling,
$$ p^{(m-1)}(x - t e) = (m-1)! \, p(e) \Big( \sum_{i=1}^m \lambda_i(x) - m t \Big) , $$
nên trị riêng duy nhất của $x$ đối với $p^{(m-1)}$ là trung bình của các $\lambda_i(x)$. Hàm $\sum_i \lambda_i$ tuyến tính và bằng $m$ tại $e$, nên $\{ \sum_i \lambda_i \ge 0 \}$ là một nửa không gian đóng.
:::

Hai công thức đó còn cho thấy nhiều hơn: $p^{(k)}(x - t e) = k! \, p(e) \, E_{m-k}(\lambda(x) - t \mathbf{1})$. Vậy *các trị riêng của $x$ đối với $p^{(k)}$ là các trị riêng của điểm $\lambda(x) \in \mathbb{R}^m$ đối với $e_{m-k}$ theo hướng $\mathbf{1}$.* Các nón đạo hàm của một $p$ bất kỳ là ảnh ngược của các nón đạo hàm của $x_1 \cdots x_m$ qua ánh xạ trị riêng.

## Bội

Với $x \in \mathbb{R}^n$, cho $\operatorname{mult}_p(x)$ là số các chỉ số $j$ với $\lambda_j(x) = 0$, tức là bội của $0$ như một nghiệm của $t \mapsto p(x - t e)$. Với $x \in \Lambda_+$, $\operatorname{mult}_p(x) = 0$ khi và chỉ khi $x \in \Lambda_{++}$.

::: lemma lem:hpbl-multiplicity (Bội giảm đi một) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$, cho $x \in \Lambda_+(p)$ và $r = \operatorname{mult}_p(x)$. Khi đó với $0 \le k \le m - 1$, $x \in \Lambda_+(p^{(k)})$ và $\operatorname{mult}_{p^{(k)}}(x) = \max(r - k, 0)$.
:::

::: proof
Chỉ cần chứng minh trường hợp $k = 1$ rồi lặp lại, vì $x \in \Lambda_+(p')$ theo @prop:hpbl-nested. Đặt $f(t) = p(x - t e)$. Mọi nghiệm của $f$ đều $\ge 0$. Nếu $r \ge 1$, thì $0$ là nghiệm nhỏ nhất của $f$, và theo chứng minh của @prop:hpbl-derivative, nó là một nghiệm của $f'$ với bội đúng bằng $r - 1$. Nếu $r = 0$, mọi nghiệm của $f$ đều $> 0$, và do tính xen kẽ, mọi nghiệm của $f'$ cũng vậy. Vì $p'(x - t e) = -f'(t)$, ta được khẳng định.
:::

Với $\mathbb{R}^3_+$, điểm $x = (1, 0, 0)$ có bội $2$. Vậy nó nằm trên biên của các nón của $e_3$ và của $e_2$, và nằm bên trong nửa không gian của $e_1$. Thật vậy, các trị riêng của nó là $\frac23, 0$ đối với $e_2$ và $\frac13$ đối với $e_1$, như đã tính trong @sec:hpbl-definition. Điểm $(1, 1, 0)$ có bội $1$, và nó nằm bên trong nón của $e_2$: $e_2(x - t \mathbf{1}) = 3 t^2 - 4 t + 1$, với các nghiệm $1$ và $\frac13$.

## Mọi mặt đều là mặt lộ

Mặt và mặt lộ được hiểu như trong Chương 8. Một mặt của $\Lambda_+$ là một tập lồi $F \subseteq \Lambda_+$ sao cho, mỗi khi một điểm của một đoạn mở giữa $y, z \in \Lambda_+$ nằm trong $F$, thì cả $y$ và $z$ đều nằm trong $F$. Mặt đó là mặt lộ nếu $F = \Lambda_+ \cap \{ x : \langle a, x \rangle = \beta \}$ với một $a$ và một $\beta$ nào đó mà $\langle a, x \rangle \le \beta$ trên $\Lambda_+$. Một mặt khác rỗng $F$ của một nón lồi $K$ là một nón: với $z \in F$ và $s > 0$, $s \ne 1$,
$$ z = \frac{1}{1 + s} (s z) + \frac{s}{1 + s} \Big( \frac{z}{s} \Big) , $$
với cả hai điểm đều thuộc $K$, nên $s z \in F$; và $z = \frac12 \cdot 0 + \frac12 (2 z)$ cho $0 \in F$.

::: theorem thm:hpbl-exposed (Các mặt của nón hyperbolic) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó mọi mặt của $\Lambda = \Lambda_+(p, e)$ đều là mặt lộ [@renegar2006].
:::

::: proof
Các mặt $\emptyset$ và $\Lambda$ là mặt lộ, với $a = 0$ và $\beta = 1$ hoặc $\beta = 0$. Nếu một mặt $F$ chứa một điểm $x \in \Lambda_{++}$, thì $F = \Lambda$: với $y \in \Lambda$ và một $\varepsilon > 0$ nhỏ, điểm $w = x - \varepsilon (y - x)$ nằm trong $\Lambda$, và $x$ nằm trên đoạn mở giữa $w$ và $y$.

Vậy cho $F \ne \emptyset$ là một mặt với $F \cap \Lambda_{++} = \emptyset$. Mọi điểm của $F$ có bội $\ge 1$. Chọn $\bar x \in F$ có bội nhỏ nhất $r$, và đặt $q = p^{(r-1)}$, có bậc $m - r + 1 \ge 1$. Mọi nón và trị riêng của $q$ đều lấy theo hướng $e$. Theo @lem:hpbl-multiplicity, $\operatorname{mult}_q(\bar x) = 1$, nên $q(\bar x) = 0$, và $\operatorname{mult}_q(z) \ge 1$ với mọi $z \in \Lambda$ có $\operatorname{mult}_p(z) \ge r$. Đặt $g = \nabla q(\bar x)$.

*Mặt $G$.* Theo đẳng thức Euler (@prop:euler-homogeneous), $\langle g, \bar x \rangle = (m - r + 1) \, q(\bar x) = 0$. Cho $y \in \Lambda$. Khi đó $y \in \Lambda_+(q)$ theo @prop:hpbl-nested, nên $\bar x + s y \in \Lambda_+(q)$ với $s \ge 0$, và $q(\bar x + s y) \ge 0$ theo @thm:hpbl-root-concave. Vì $q(\bar x) = 0$, đạo hàm tại $s = 0$ là $\langle g, y \rangle \ge 0$. Vậy $G = \Lambda \cap \{ x : \langle -g, x \rangle = 0 \}$ là một mặt lộ, và $\bar x \in G$.

*$F \subseteq G$.* Cho $y \in F$. Đoạn $[\bar x, y]$ nằm trong $F$, nên các điểm của nó có bội $\ge r$ đối với $p$, và $q$ triệt tiêu trên đoạn đó. Đạo hàm của $q(\bar x + s (y - \bar x))$ tại $s = 0$ là $\langle g, y - \bar x \rangle = 0$, nên $\langle g, y \rangle = 0$.

*$G \subseteq F$.* Cho $y \in G$, và cho $h(s)$ là trị riêng nhỏ nhất của $\bar x + s y$ đối với $q$. Theo @thm:hpbl-garding, phần 4, áp dụng cho $q$, hàm $h$ lõm, và $h(0) = 0$. Giả sử $h(s_0) > 0$ với một $s_0 > 0$ nào đó. Khi đó $h(s) \ge c s$ trên $[0, s_0]$, với $c = h(s_0)/s_0$. Các trị riêng khác của $\bar x$ đối với $q$ đều dương, nên do tính liên tục, chúng không nhỏ hơn một $\delta > 0$ nào đó khi $s \ge 0$ nhỏ. Theo @eq:hpbl-factor cho $q$, $q(\bar x + s y) \ge q(e) \, c s \, \delta^{m-r}$ với $s > 0$ nhỏ. Nhưng $q(\bar x + s y) = q(\bar x) + s \langle g, y \rangle + O(s^2) = O(s^2)$, mâu thuẫn. Vậy $h(s) \le 0$ với $s \ge 0$. Ngoài ra $\bar x + s y \in \Lambda$, nên $h(s) = 0$, $\operatorname{mult}_q(\bar x + s y) \ge 1$, và theo @lem:hpbl-multiplicity, $\operatorname{mult}_p(\bar x + s y) \ge r$ với mọi $s \ge 0$.

Vậy $t^r$ chia hết $p(\bar x + s y - t e)$ với $s \ge 0$: các hệ số của $1, t, \dots, t^{r-1}$ triệt tiêu. Chúng là các đa thức theo $s$, nên chúng triệt tiêu với mọi $s$ thực. Do đó $\bar x - \varepsilon y$ có ít nhất $r$ trị riêng bằng không với mọi $\varepsilon$. Nếu $r = m$, mọi trị riêng của nó đều bằng $0$. Nếu $r < m$, thì $\lambda_{m-r}(\bar x) > 0$, và do tính liên tục, $\lambda_{m-r}(\bar x - \varepsilon y) > 0$ với $\varepsilon > 0$ nhỏ; vậy $r$ trị riêng bằng không là $r$ trị riêng cuối cùng. Trong cả hai trường hợp, $\bar x - \varepsilon y \in \Lambda$. Bây giờ
$$ \bar x = \tfrac12 \cdot 2 (\bar x - \varepsilon y) + \tfrac12 \cdot 2 \varepsilon y , $$
với cả hai điểm đều thuộc $\Lambda$. Nếu hai điểm bằng nhau, thì $2 \varepsilon y = \bar x \in F$. Trong trường hợp còn lại, $\bar x$ nằm trên đoạn mở giữa chúng, nên $2 \varepsilon y \in F$. Vì $F$ là một nón, $y \in F$.
:::

Với các phổ diện, cùng sự kiện này được chứng minh trong @sec:cprg-spectrahedra. Các nón phổ diện là các nón hyperbolic (@sec:hpbl-lax), nên đối với các nón, định lý này bao hàm trường hợp đó.

::: check chk:hpbl-relaxations
(a) Tìm các trị riêng của $(2, 1, 0)$ đối với $e_2$ theo hướng $\mathbf{1}$. Điểm này có nằm bên trong nón không? (b) Với $p = x_1 x_2 x_3 x_4$ và $x = (1, 1, 0, 0)$, với những $k$ nào thì $x$ nằm trong $\Lambda_{++}(p^{(k)})$?
:::
