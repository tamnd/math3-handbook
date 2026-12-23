---
title: "Một tập phẳng đến đâu ở mỗi tỉ lệ?"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/08-rcfb-beta.md
source_hash: "985f6e62"
translator: agent
reviewed_by: ""
---

Các mặt phẳng tiếp xúc mô tả một tập trong giới hạn $r \to 0$. Trong mục này, ta đo độ phẳng ở mỗi tỉ lệ rồi cộng theo mọi tỉ lệ. Các *hình lập phương nhị phân* của $\mathbb{R}^n$ ở mức $k \in \mathbb{Z}$ là các tích của các khoảng $[i 2^{-k}, (i + 1) 2^{-k})$ với $i \in \mathbb{Z}$. Với một hình lập phương nhị phân $Q$, gọi $\ell(Q) = 2^{-k}$ là cạnh của nó, và gọi $3Q$ là hợp của $Q$ và $3^n - 1$ hình lập phương kề với nó ở cùng mức.

::: definition def:rcfb-beta (Các số beta)
Cho $E \subset \mathbb{R}^n$ và cho $Q$ là một hình lập phương nhị phân. **Số beta** của $E$ trong $Q$ là
$$ \beta_E(Q) = \frac{1}{\ell(Q)} \, \inf_{\Lambda} \, \sup_{y \in E \cap 3Q} \operatorname{dist}(y, \Lambda) , $$ {#eq:rcfb-beta}
trong đó $\Lambda$ chạy trên mọi đường thẳng, và $\beta_E(Q) = 0$ nếu $E \cap 3Q$ rỗng.
:::

Vậy $2 \beta_E(Q) \ell(Q)$ là bề rộng của dải hoặc ống mỏng nhất chứa $E \cap 3Q$, như @fig:rcfb-beta cho thấy. Số này không thay đổi nếu $E$ và $Q$ được phóng to cùng nhau. Có nhân tử $3$ là vì một tập có thể nằm ở biên của một hình lập phương.

::: figure fig:rcfb-beta {fig=n20-rcfb-beta width=0.9}
Ba hình vuông nhị phân $Q$ có kích thước khác nhau trên một đường cong, mỗi hình đi kèm hình vuông $3Q$ và dải mỏng nhất chứa phần đường cong bên trong $3Q$. Dải của hình vuông nhỏ nhất mỏng hơn, tính theo tỉ lệ với hình vuông của nó.
:::

::: theorem thm:rcfb-jones (Jones, Okikiolu)
Một tập bị chặn $E \subset \mathbb{R}^n$ là một tập con của một continuum có độ dài hữu hạn khi và chỉ khi
$$ \beta^2(E) = \sum_Q \beta_E(Q)^2 \, \ell(Q) < \infty , $$ {#eq:rcfb-jones}
trong đó $Q$ chạy trên mọi hình lập phương nhị phân. Có một hằng số $C = C(n)$ sao cho mọi continuum $\Gamma \supset E$ thỏa mãn $\operatorname{diam} E + \beta^2(E) \le C \, \mathcal{H}^1(\Gamma)$, và có một continuum $\Gamma \supset E$ với $\mathcal{H}^1(\Gamma) \le C (\operatorname{diam} E + \beta^2(E))$.
:::

Định lý này được phát biểu mà không chứng minh, và không chứng minh nào về sau dùng đến nó. Peter Jones đã chứng minh nó trong mặt phẳng [@jones1990], và Kate Okikiolu đã chứng minh một nửa của nó trong $\mathbb{R}^n$ [@okikiolu1992]. Theo @thm:rcfb-continua, các continuum có độ dài hữu hạn là các tập $\gamma([0, 1])$ với $\gamma$ Lipschitz. Bình phương của $\beta$ đến từ định lý Pythagoras. Lấy một đoạn thẳng có độ dài $\ell$. Một đường rời xa nó một khoảng $\beta \ell$ thì dài hơn nó khoảng $\beta^2 \ell$.

Các hình lập phương lớn không bao giờ quan trọng. Nếu $\ell(Q) \ge \operatorname{diam} E$ thì $\beta_E(Q) \le \operatorname{diam} E / \ell(Q)$, và ở mỗi mức có không quá $5^n$ hình lập phương thỏa mãn $E \cap 3Q \ne \emptyset$. Vậy tất cả các mức này gộp lại cho một tổng hữu hạn. Các hình lập phương nhỏ mới quyết định.

::: example ex:rcfb-beta-circle (Đường tròn đơn vị)
Cho $\ell(Q) = 2^{-k}$ với $k \ge 0$, và cho $x$ là một điểm của đường tròn trong $3Q$. Một điểm $y$ của đường tròn cách tiếp tuyến tại $x$ một khoảng $\frac12 |y - x|^2$. Trong $3Q$ ta có $|y - x| \le 3\sqrt2 \cdot 2^{-k}$. Vậy $\beta(Q) \le 9 \cdot 2^{-k}$. Đường tròn là hợp của $7 \cdot 2^k$ cung có đường kính không quá $2^{-k}$, và mỗi cung gặp $3Q$ với không quá $25$ hình vuông $Q$ ở mức này. Vậy các hình vuông mức $k$ cho không quá
$$ 7 \cdot 2^k \cdot 25 \cdot (9 \cdot 2^{-k})^2 \cdot 2^{-k} = 14175 \cdot 4^{-k} . $$
Tổng theo $k$ là hữu hạn, như định lý đòi hỏi.
:::

::: example ex:rcfb-beta-koch (Đường cong Koch và tập bốn góc)
Cho $K$ là đường cong Koch trên $[0, 1]$. Nó chứa các đỉnh của một tam giác có đáy $1$ và chiều cao $\frac{\sqrt3}{6}$. Không dải nào hẹp hơn $\frac{\sqrt3}{6}$ chứa tam giác này. Cho $\ell = 2^{-k} \le 1$ và chọn $j$ với $3^{-j} \le \ell < 3^{1-j}$. Nếu $Q$ ở mức $k$ gặp $K$ thì $3Q$ chứa một bản sao của $K$ có đường kính $3^{-j}$. Vậy ta có
$$ \beta_K(Q) \ge \frac{1}{\ell} \cdot \frac12 \cdot \frac{\sqrt3}{6} \cdot 3^{-j} > \frac{\sqrt3}{36} . $$
Đường cong $K$ nối $(0, 0)$ với $(1, 0)$, nên có ít nhất $2^k$ hình vuông mức $k$ gặp nó. Mỗi mức cho ít nhất $\frac{3}{36^2} = \frac{1}{432}$, và tổng trong @eq:rcfb-jones phân kỳ. Không phần bị chặn nào của đường cong mà chứa một bản sao của $K$ lại nằm trên một continuum có độ dài hữu hạn.

Với tập $F$, lấy $4^k$ hình vuông cạnh $4^{-k}$ của bước $F_k$. Với hình vuông nhị phân $Q$ có cùng các đỉnh, $3Q$ chứa bốn đỉnh đó, và chúng thuộc $F$. Vậy $\beta_F(Q) \ge \frac12$ theo nhận xét ở @fig:rcfb-corner. Các hình vuông này cho ít nhất $4^k \cdot \frac14 \cdot 4^{-k} = \frac14$ ở mỗi tỉ lệ $4^{-k}$. Vậy tổng lại phân kỳ, mặc dù $F$ có độ dài hữu hạn.
:::

::: example ex:rcfb-beta-polygon (Một đa giác)
Cho $E$ là một đa giác, tức là một đường khép kín gồm hữu hạn đoạn thẳng và không tự cắt. Nếu $3Q$ chỉ gặp một cạnh thì $\beta_E(Q) = 0$. Gọi $\alpha$ là số nhỏ nhất trong các số $\sin$ của các góc của nó, trong đó một góc tù được tính là $1$. Với $\ell(Q)$ nhỏ, hình vuông $3Q$ không thể gặp hai cạnh không có đỉnh chung. Nếu nó gặp hai cạnh có đỉnh chung $v$ thì $3Q$ nằm trong hình tròn tâm $v$ với bán kính $\frac{6\sqrt2}{\alpha} \ell(Q)$. Vậy ở mỗi mức, số hình vuông có $\beta_E(Q) > 0$ có một cận chỉ phụ thuộc vào $\alpha$ và số đỉnh. Mỗi $\beta_E(Q)$ không quá $\frac32 \sqrt2$. Vậy mức có cạnh $\ell$ cho không quá $C\ell$, và tổng là hữu hạn. Hằng số $C$ tăng lên nếu một góc trở nên nhỏ.
:::

## Các dạng tích phân

Các số beta của @def:rcfb-beta nhìn thấy mọi điểm của $E$, kể cả các điểm của một tập có độ đo không. Để xét tính khả trường sai khác các tập có độ đo không, người ta lấy trung bình. Với một độ đo Radon $\mu$ trên $\mathbb{R}^n$, đặt
$$ \beta_{\mu,2}(x, r) = \inf_\Lambda \Big( r^{-m} \int_{B(x, r)} \Big( \frac{\operatorname{dist}(y, \Lambda)}{r} \Big)^2 d\mu(y) \Big)^{1/2} , $$ {#eq:rcfb-beta-mean}
trong đó $\Lambda$ chạy trên mọi mặt phẳng affine có số chiều $m$. Hai định lý tiếp theo cũng được phát biểu mà không chứng minh.

::: theorem thm:rcfb-azzam-tolsa (Azzam, Tolsa)
Cho $E \subset \mathbb{R}^n$ là $\mathcal{H}^m$-đo được với $\mathcal{H}^m(E) < \infty$, và đặt $\mu = \mathcal{H}^m \llcorner E$. Khi đó $E$ là $m$-khả trường khi và chỉ khi
$$ \int_0^1 \beta_{\mu,2}(x, r)^2 \, \frac{dr}{r} < \infty \qquad \text{với } \mathcal{H}^m\text{-hầu hết mọi } x \in E . $$
:::

Bài báo [@azzamtolsa2015] chứng tỏ rằng tích phân hữu hạn kéo theo tính khả trường. Nửa còn lại nằm trong phần thứ nhất [@tolsa2015].

Lý thuyết định lượng của Guy David và Stephen Semmes đòi hỏi cùng các hằng số tại mọi điểm và ở mọi tỉ lệ. Một độ đo Radon $\mu$ là *$m$-chính quy* nếu có một hằng số $c \ge 1$ sao cho $c^{-1} r^m \le \mu(B(x, r)) \le c \, r^m$ với mọi $x \in \operatorname{spt} \mu$ và $0 < r < \operatorname{diam}(\operatorname{spt} \mu)$. Nó là *khả trường đều* nếu có các số $\lambda, M > 0$ như sau. Với mỗi hình cầu như vậy có một ánh xạ $f$ từ hình cầu $B(0, r)$ của $\mathbb{R}^m$ vào $\mathbb{R}^n$ với hằng số Lipschitz $M$ và $\mu(B(x, r) \cap f(B(0, r))) \ge \lambda r^m$.

::: theorem thm:rcfb-david-semmes (David, Semmes)
Một độ đo $m$-chính quy $\mu$ là khả trường đều khi và chỉ khi có một hằng số $c$ sao cho với mọi $x \in \operatorname{spt} \mu$ và mọi $0 < r < \operatorname{diam}(\operatorname{spt} \mu)$ ta có
$$ \int_{B(x, r)} \int_0^r \beta_{\mu,2}(y, t)^2 \, \frac{dt}{t} \, d\mu(y) \le c \, r^m . $$
:::

Cuốn sách [@davidsemmes1993] trình bày lý thuyết này với nhiều điều kiện tương đương khác.

::: check chk:rcfb-beta
1. Những tập $E$ nào có $\beta_E(Q) = 0$ với mọi hình lập phương nhị phân $Q$?
2. Cho $E$ là một tập hữu hạn. Vì sao tổng trong @eq:rcfb-jones hữu hạn?
3. Cho $E = \mathbb{Q} \cap [0, 1]$, xem như một tập con của trục hoành trong mặt phẳng, cùng với điểm $(0, 1)$. Số $\beta^2(E)$ có hữu hạn không?
:::
