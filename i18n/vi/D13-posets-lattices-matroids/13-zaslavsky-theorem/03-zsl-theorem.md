---
title: "Định lý"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/03-zsl-theorem.md
source_hash: "309e37ae"
translator: agent
reviewed_by: ""
---

Mục này thêm một siêu phẳng vào một sắp xếp (@fig:zsl-add) và theo dõi các miền và các miền bị chặn tương đối. Sau đó hệ thức truy hồi @eq:har-recursion biến kết quả thành **định lý Zaslavsky**.

Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$ với $n \ge 1$, cho $H \in \mathcal{A}$, và cho $(\mathcal{A}, \mathcal{A}', \mathcal{A}'')$ là bộ ba tại $H$ (@def:har-deletion-restriction). Bộ ba này đi kèm điểm $p \in H$, cơ sở $w_1, \dots, w_{n-1}$ của không gian null $D$ của $a_H$, và ánh xạ $\psi$. Với $K \in \mathcal{A}'$ thỏa mãn $K \cap H \neq \emptyset$ và với $y \in \mathbb{R}^{n-1}$, ta có
$$ f_K(\psi(y)) = c_K \cdot y + a_K \cdot p - b_K . $$
Vậy $f_K \circ \psi$ là một phương trình của phần tử $\psi^{-1}(K \cap H)$ của $\mathcal{A}''$. Mỗi phần tử của $\mathcal{A}''$ có dạng này, có thể với nhiều $K$, và khi đó các phương trình sai khác nhau những thừa số khác không (@lem:har-same-hyperplane). Nếu $K \cap H = \emptyset$, thì theo @cor:consistency, ma trận có các hàng $a_K$ và $a_H$ có hạng $1$. Vậy $a_K$ là một bội của $a_H$, và $f_K$ là hằng trên $H$.

Sắp xếp xóa có $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A}$ nếu $a_H$ nằm trong bao tuyến tính của các vectơ $a_K$ với $K \in \mathcal{A}'$, và có $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A} - 1$ trong trường hợp còn lại.

::: lemma lem:zsl-recursion (Thêm một siêu phẳng) {lean="none: Mathlib has `Convex` and `Module.finrank` but no arrangements; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$ với $n \ge 1$, và cho $(\mathcal{A}, \mathcal{A}', \mathcal{A}'')$ là bộ ba của nó tại $H \in \mathcal{A}$.

1. $R(\mathcal{A}) = R(\mathcal{A}') + R(\mathcal{A}'')$.
2. $\operatorname{rank} \mathcal{A}'' = \operatorname{rank} \mathcal{A} - 1$.
3. Nếu $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A}$, thì $B(\mathcal{A}) = B(\mathcal{A}') + B(\mathcal{A}'')$.
4. Nếu $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A} - 1$, thì $B(\mathcal{A}) = 0$ và $B(\mathcal{A}') = B(\mathcal{A}'')$.
:::

::: figure fig:zsl-add {fig=d13-zsl-add width=0.5}
Ba đường thẳng của trường hợp 1 tạo ra $7$ miền. Một đường thẳng mới $H$ cắt $4$ miền trong số đó (được tô màu), và nó cắt mỗi miền này làm hai. Sắp xếp hạn chế $\mathcal{A}''$ là $3$ điểm trên $H$, và chúng cắt $H$ thành $4$ khoảng. Vậy $R(\mathcal{A}) = 7 + 4 = 11$.
:::

::: proof
Kế hoạch: phần 1 cho các miền của $\mathcal{A}''$ tương ứng với các miền của $\mathcal{A}'$ mà $H$ cắt làm hai (@fig:zsl-add). Với phần 3 và phần 4, ta phân loại các miền này theo việc cái gì bị chặn.

*Bước 1: các miền nằm trong một miền của $\mathcal{A}'$.* Vectơ dấu của một điểm đối với $\mathcal{A}$ là vectơ dấu của nó đối với $\mathcal{A}'$ cùng với dấu của $f_H$. Vậy mỗi miền của $\mathcal{A}$ nằm trong một miền của $\mathcal{A}'$. Với một miền $C'$ của $\mathcal{A}'$, gọi $C'_{+}$ và $C'_{-}$ lần lượt là tập các điểm của $C'$ có $f_H > 0$ và tập các điểm có $f_H < 0$. Các miền của $\mathcal{A}$ nằm trong $C'$ là các tập khác rỗng trong hai tập $C'_{+}$ và $C'_{-}$. Cả hai tập đều khác rỗng khi và chỉ khi $C'$ cắt $H$. Thật vậy, với $x \in C'_{+}$ và $y \in C'_{-}$, đoạn thẳng $[x, y]$ nằm trong $C'$ theo @prop:zsl-convex và cắt $H$. Ngược lại, với $z \in C' \cap H$ và $\varepsilon > 0$ đủ nhỏ, các điểm $z \pm \varepsilon a_H$ nằm trong $C'$ theo @prop:zsl-convex, và $f_H(z \pm \varepsilon a_H) = \pm \varepsilon \, a_H \cdot a_H$. Vậy $R(\mathcal{A})$ bằng $R(\mathcal{A}')$ cộng với số miền của $\mathcal{A}'$ cắt $H$.

*Bước 2: các miền của $\mathcal{A}''$.* Cho $y \in \mathbb{R}^{n-1}$. Điểm $\psi(y)$ không nằm trên $K \in \mathcal{A}'$ nào có $K \cap H = \emptyset$, và nó nằm trên một $K \in \mathcal{A}'$ khác khi và chỉ khi $y \in \psi^{-1}(K \cap H)$. Vậy $y$ nằm ngoài $\bigcup \mathcal{A}''$ khi và chỉ khi $\psi(y)$ nằm ngoài $\bigcup \mathcal{A}'$. Vì $\psi$ là afin, nó biến $[y, y']$ lên $[\psi(y), \psi(y')]$, và theo cùng cách đó, $[y, y']$ cắt $\bigcup \mathcal{A}''$ khi và chỉ khi $[\psi(y), \psi(y')]$ cắt $\bigcup \mathcal{A}'$. Vậy $y$ và $y'$ nằm trong cùng một miền của $\mathcal{A}''$ khi và chỉ khi $\psi(y)$ và $\psi(y')$ nằm trong cùng một miền của $\mathcal{A}'$. Do đó $C' \mapsto C'' = \psi^{-1}(C' \cap H)$ là một song ánh từ tập các miền của $\mathcal{A}'$ cắt $H$ lên tập các miền của $\mathcal{A}''$. Cùng với Bước 1, điều này chứng minh phần 1.

*Bước 3: hạng.* Đặt $T(a) = (a \cdot w_1, \dots, a \cdot w_{n-1})$ với $a \in \mathbb{R}^n$, để có $c_K = T(a_K)$. Ma trận có các hàng $w_i$ có hạng $n - 1$, nên theo @thm:rank-nullity, không gian null của nó có số chiều $1$. Không gian null này chứa $a_H$, nên $T(a) = 0$ khi và chỉ khi $a$ là một bội của $a_H$. Gọi $S$ là bao tuyến tính của mọi $a_K$ với $K \in \mathcal{A}$. Nó chứa $a_H$, nên @thm:rank-nullity-maps áp dụng cho $T$ trên $S$ cho $\dim T(S) = \operatorname{rank} \mathcal{A} - 1$. Không gian $T(S)$ được sinh ra bởi các $c_K$ với $K \in \mathcal{A}'$ và $K \cap H \neq \emptyset$, vì $T(a_K) = 0$ với các $K$ còn lại. Các vectơ pháp tuyến của các phần tử của $\mathcal{A}''$ là các bội khác không của các $c_K$ này. Vậy $\operatorname{rank} \mathcal{A}'' = \dim T(S)$, đó là phần 2.

*Bước 4: hạng giảm.* Cho $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A} - 1$. Gọi $A'$ là ma trận có các hàng $a_K$ với $K \in \mathcal{A}'$. Thêm hàng $a_H$ làm hạng của nó tăng $1$, nên theo @thm:rank-nullity, có một $u$ thỏa mãn $A' u = 0$ và $a_H \cdot u \neq 0$. Đặt $v = u / (a_H \cdot u)$. Khi đó
$$ f_K(x + t v) = f_K(x) \quad (K \in \mathcal{A}') , \qquad f_H(x + t v) = f_H(x) + t . $$
Cho $C$ là một miền của $\mathcal{A}$ và $x \in C$. Các điểm $x + t v$ với $t f_H(x) > 0$ giữ nguyên mọi dấu, nên chúng nằm trong $C$, và trên các điểm đó $\lvert f_H \rvert$ nhận các giá trị lớn tùy ý. Vậy không miền nào của $\mathcal{A}$ là bị chặn tương đối, và $B(\mathcal{A}) = 0$. Không $a_K$ nào với $K \in \mathcal{A}'$ là bội của $a_H$, nên mỗi $K \in \mathcal{A}'$ đều cắt $H$. Cho $C'$ là một miền của $\mathcal{A}'$ và $x \in C'$. Điểm $z = x - f_H(x) v$ có vectơ dấu của $x$ đối với $\mathcal{A}'$, nên $z \in C' \cap H$, và $f_K(x) = f_K(z)$ với $K \in \mathcal{A}'$. Vậy mỗi $f_K$ nhận trên $C'$ cùng các giá trị như trên $C' \cap H$, tức là cùng các giá trị như $f_K \circ \psi$ trên $C''$. Các hàm này là phương trình của mọi phần tử của $\mathcal{A}''$. Do đó $C'$ là bị chặn tương đối khi và chỉ khi $C''$ là bị chặn tương đối, và Bước 2 cho $B(\mathcal{A}') = B(\mathcal{A}'')$.

*Bước 5: hạng không đổi.* Cho $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A}$, nên $a_H = \sum_{K \in \mathcal{A}'} \gamma_K a_K$ với các số $\gamma_K$. Khi đó $f_H = \sum_K \gamma_K f_K + d$ với một số $d$, nên $f_H$ bị chặn tại nơi mọi $f_K$ với $K \in \mathcal{A}'$ đều bị chặn. Một miền $C'$ của $\mathcal{A}'$ không cắt $H$ là một miền của $\mathcal{A}$. Nó là bị chặn tương đối đối với $\mathcal{A}$ khi và chỉ khi nó là bị chặn tương đối đối với $\mathcal{A}'$, và nó không cho miền nào của $\mathcal{A}''$. Bây giờ cho $C'$ cắt $H$. Theo đoạn thứ nhất của mục này, $C''$ là bị chặn tương đối khi và chỉ khi mỗi $f_K$ với $K \in \mathcal{A}'$ đều bị chặn trên $C' \cap H$. Ta chỉ ra rằng số tập bị chặn tương đối trong hai tập $C'_{+}$ và $C'_{-}$ bằng số tập như vậy trong hai tập $C'$ và $C''$. Ba trường hợp sau bao quát mọi khả năng (@fig:zsl-bounded).

(a) $C'$ là bị chặn tương đối. Khi đó $C'_{+}$, $C'_{-}$ và $C''$ là bị chặn tương đối, và $2 = 1 + 1$.

(b) $C''$ không là bị chặn tương đối. Khi đó $C'$ không là bị chặn tương đối, và có một $f_K$ không bị chặn trên $C' \cap H$. Với $z \in C' \cap H$ và $\varepsilon > 0$ đủ nhỏ, các điểm $z \pm \varepsilon a_H$ nằm trong $C'_{\pm}$, và các giá trị của $f_K$ tại đó gần $f_K(z)$. Vậy $f_K$ không bị chặn trên $C'_{+}$ và cũng không bị chặn trên $C'_{-}$, và $0 = 0 + 0$.

(c) $C''$ là bị chặn tương đối và $C'$ thì không. Gọi $N \ge 1$ là một cận chung của mọi $\lvert f_K \rvert$ với $K \in \mathcal{A}'$ trên $C' \cap H$. Hai tập $C'_{+}$ và $C'_{-}$ không thể cùng là bị chặn tương đối, vì $C' = C'_{+} \cup C'_{-} \cup (C' \cap H)$. Ta chỉ ra rằng một trong hai tập là bị chặn tương đối, để có $1 = 0 + 1$.

Thứ nhất, nếu $f_H$ bị chặn trên $C'_{+}$, thì $C'_{+}$ là bị chặn tương đối. Cho $0 < f_H \le Q$ trên $C'_{+}$, cố định $y_0 \in C'_{-}$, và đặt $q = -f_H(y_0) > 0$. Với $x \in C'_{+}$, đặt $\lambda = f_H(x) / (f_H(x) + q)$. Theo @eq:zsl-affine, điểm $z = (1 - \lambda) x + \lambda y_0$ của $C'$ có $f_H(z) = 0$, nên $\lvert f_K(z) \rvert \le N$. Vì $1 - \lambda \ge q / (Q + q)$, ta có
$$ \lvert f_K(x) \rvert = \frac{\lvert f_K(z) - \lambda f_K(y_0) \rvert}{1 - \lambda} \le \frac{(N + \lvert f_K(y_0) \rvert)(Q + q)}{q} . $$
Theo cùng cách đó, nếu $f_H$ bị chặn trên $C'_{-}$, thì $C'_{-}$ là bị chặn tương đối.

Thứ hai, $f_H$ bị chặn trên $C'_{+}$ hoặc trên $C'_{-}$. Giả sử điều này sai, và đặt $s = 1 + N \sum_K \lvert \gamma_K \rvert$. Tập $C'_{+}$ có một điểm với $f_H > s$ và, như trong (b), một điểm với $f_H < s$. Theo @eq:zsl-affine, đoạn thẳng nối hai điểm đó cho một điểm $x \in C'_{+}$ có $f_H(x) = s$. Theo cùng cách đó, có một $y \in C'_{-}$ có $f_H(y) = -s$. Đặt $m = (x + y)/2$ và $u = (x - y)/2$. Khi đó $m \in C' \cap H$, nên $\lvert f_K(m) \rvert \le N$. Các điểm $x$, $y$ và $m$ nằm trong $C'$, nên các số $f_K(x) = f_K(m) + a_K \cdot u$ và $f_K(y) = f_K(m) - a_K \cdot u$ cùng dấu với $f_K(m)$, do đó $\lvert a_K \cdot u \rvert < \lvert f_K(m) \rvert \le N$. Từ đó ta có
$$ s = f_H(x) - f_H(m) = a_H \cdot u = \sum_K \gamma_K \, a_K \cdot u < s , $$
đây là một mâu thuẫn. Cộng lại trên mọi miền $C'$ của $\mathcal{A}'$, ta được phần 3.
:::

::: figure fig:zsl-bounded {fig=d13-zsl-bounded width=0.95}
Ba trường hợp của Bước 5 cho một miền $C'$ của $\mathcal{A}'$ và đường thẳng mới $H$ (thẳng đứng); các phần bị chặn tương đối được tô màu. (a) $C'$ là một tam giác: cả hai phần đều được đếm, và $C' \cap H$ cũng vậy. (b) $C'$ là một hình nêm và $C' \cap H$ là một nửa đường thẳng: không có gì được đếm. (c) $C' \cap H$ là một khoảng bị chặn: chính xác một phần được đếm, và $C' \cap H$ cũng vậy.
:::

::: theorem thm:zsl-zaslavsky (Định lý Zaslavsky) {lean="none: Mathlib has `Polynomial.eval` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$ với $n \ge 0$. Khi đó
$$ R(\mathcal{A}) = (-1)^n \chi(\mathcal{A}, -1) , \qquad B(\mathcal{A}) = (-1)^{\operatorname{rank} \mathcal{A}} \chi(\mathcal{A}, 1) . $$ {#eq:zsl-zaslavsky}
:::

::: proof
Ta quy nạp theo $\lvert \mathcal{A} \rvert$, đồng thời cho mọi $n$. Nếu $\mathcal{A} = \emptyset$, thì $\chi(\mathcal{A}, t) = t^n$, cả hai vế phải đều bằng $1$, và $R(\emptyset) = B(\emptyset) = 1$. Cho $\mathcal{A} \neq \emptyset$. Khi đó $n \ge 1$, và ta lấy $H \in \mathcal{A}$ và bộ ba tại $H$. Cả $\mathcal{A}'$ và $\mathcal{A}''$ đều có ít phần tử hơn $\mathcal{A}$, nên định lý đúng cho chúng. Đặt $r = \operatorname{rank} \mathcal{A}$. Theo @eq:har-recursion và phần 1 của @lem:zsl-recursion, ta có
$$ (-1)^n \chi(\mathcal{A}, -1) = (-1)^n \chi(\mathcal{A}', -1) + (-1)^{n-1} \chi(\mathcal{A}'', -1) = R(\mathcal{A}') + R(\mathcal{A}'') = R(\mathcal{A}) . $$
Theo phần 2, $\operatorname{rank} \mathcal{A}'' = r - 1$. Nếu $\operatorname{rank} \mathcal{A}' = r$, thì theo cùng cách đó, phần 3 cho
$$ (-1)^r \chi(\mathcal{A}, 1) = (-1)^r \chi(\mathcal{A}', 1) + (-1)^{r-1} \chi(\mathcal{A}'', 1) = B(\mathcal{A}') + B(\mathcal{A}'') = B(\mathcal{A}) . $$
Nếu $\operatorname{rank} \mathcal{A}' = r - 1$, thì phần 4 cho $(-1)^{r-1} \chi(\mathcal{A}', 1) = B(\mathcal{A}') = B(\mathcal{A}'') = (-1)^{r-1} \chi(\mathcal{A}'', 1)$. Vậy $\chi(\mathcal{A}, 1) = 0 = B(\mathcal{A})$.
:::

Vậy cả hai số chỉ phụ thuộc vào tập sắp thứ tự $L(\mathcal{A})$ cùng với các số chiều của nó. Mỗi khoảng $[\hat{0}, x]$ của $L(\mathcal{A})$ là một dàn hình học có hạng $n - \dim x$ (@prop:har-geometric), nên theo phần 3 của @thm:mfl-sign, ta có $(-1)^{n - \dim x} \mu(x) > 0$. Do đó mỗi hạng tử của $(-1)^n \chi(\mathcal{A}, -1) = \sum_x (-1)^{n - \dim x} \mu(x)$ đều dương, và
$$ R(\mathcal{A}) = \sum_{x \in L(\mathcal{A})} \lvert \mu(x) \rvert . $$ {#eq:zsl-mu-sum}
Với bốn trường hợp của @sec:har-opening, @eq:zsl-zaslavsky cho các số của @sec:zsl-opening. Chương trình `examples/D13/regions` liệt kê các miền theo các vectơ dấu của chúng, với các số hữu tỉ chính xác. Các phép thử của nó kiểm tra @eq:zsl-zaslavsky trên $300$ sắp xếp ngẫu nhiên trong các số chiều từ $1$ đến $3$, có cả các siêu phẳng song song và các sắp xếp không cốt yếu, và kiểm tra từng phần của @lem:zsl-recursion trên $150$ sắp xếp khác.

::: check chk:zsl-theorem

1. Cho $\mathcal{A}$ là các đường thẳng $x = 0$, $y = 0$ và $x = 1$ trong $\mathbb{R}^2$, và cho $H$ là đường thẳng $x = 1$. Phần nào của @lem:zsl-recursion áp dụng được? Hãy kiểm tra nó.
2. Dùng @eq:zsl-zaslavsky để tìm $R$ và $B$ cho một đường thẳng trong $\mathbb{R}^n$, với mỗi $n \ge 1$.
:::
