---
title: "Các tập thuần túy không khả trường"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/06-rcfb-unrectifiable.md
source_hash: "bb241fdf"
translator: agent
reviewed_by: ""
---

::: definition def:rcfb-unrectifiable (Tập thuần túy không khả trường)
Một tập đo được $U \subset \mathbb{R}^n$ là một tập thuần túy không $m$-khả trường, hay một **tập thuần túy không khả trường** có số chiều $m$, nếu $\mathcal{H}^m(U \cap f(\mathbb{R}^m)) = 0$ với mọi ánh xạ Lipschitz $f \colon \mathbb{R}^m \to \mathbb{R}^n$.
:::

Khi đó $U$ giao với mọi tập $m$-khả trường theo một tập có độ đo không. Một tập vừa là $m$-khả trường vừa là thuần túy không $m$-khả trường khi và chỉ khi nó là một tập có độ đo không.

::: theorem thm:rcfb-decomposition (Sự phân tích)
Cho $E \subset \mathbb{R}^n$ là tập đo được, và cho $\mathcal{H}^m \llcorner E$ là σ-hữu hạn. Khi đó $E$ là một hợp rời $E = R \cup U$ của một tập $m$-khả trường $R$ và một tập thuần túy không $m$-khả trường $U$. Nếu $E = R' \cup U'$ là một hợp khác như vậy thì $R$ và $R'$ sai khác nhau một tập có độ đo $\mathcal{H}^m$ bằng không, và $U$ và $U'$ cũng vậy.
:::

::: proof
Viết $E = \bigcup_i E_i$ với $\mathcal{H}^m(E_i) < \infty$. Độ đo $\nu(A) = \sum_i 2^{-i} (1 + \mathcal{H}^m(E_i))^{-1} \mathcal{H}^m(A \cap E_i)$ là hữu hạn, và nó có cùng các tập có độ đo không với $\mathcal{H}^m \llcorner E$. Gọi $s$ là cận trên đúng của $\nu(N)$ trên mọi hợp đếm được $N$ của các tập $f(\mathbb{R}^m)$ với $f$ Lipschitz. Mỗi $f(\mathbb{R}^m)$ là một hợp đếm được của các tập compact, nên $N$ là một tập Borel. Chọn các $N_j$ với $\nu(N_j) \to s$. Hợp $N = \bigcup_j N_j$ cũng được phép, nên $\nu(N) = s$.

Đặt $R = E \cap N$ và $U = E \setminus N$. Nếu $\mathcal{H}^m(U \cap f(\mathbb{R}^m)) > 0$ với một ánh xạ Lipschitz $f$ nào đó thì $\nu(N \cup f(\mathbb{R}^m)) > s$, mâu thuẫn. Về tính duy nhất, $R \cap U'$ và $R' \cap U$ là các tập có độ đo không, vì mỗi tập là giao của một tập khả trường và một tập thuần túy không khả trường.
:::

Các tiếp tuyến nói gì về $U$? Nếu $\mathcal{H}^m(U \cap K) < \infty$ với mọi tập compact $K$ thì tại hầu hết mọi điểm của nó, $U$ không có mặt phẳng tiếp xúc xấp xỉ. Thật vậy, áp dụng bước 2 trong chứng minh của @thm:rcfb-measure với $\mu = \mathcal{H}^m \llcorner U$. Bước này đặt tập mọi $x \in U$ có mặt phẳng tiếp xúc xấp xỉ lên một số đếm được các đồ thị Lipschitz. Mỗi đồ thị này giao với $U$ theo một tập có độ đo không.

## Tích của các tập có độ đo không

::: proposition prop:rcfb-null-product (Tích của các tập có độ đo không)
Cho $A, B \subset \mathbb{R}$ là hai tập có độ đo không của đường thẳng. Khi đó mọi tập $\mathcal{H}^1$-đo được $E \subset A \times B$ là thuần túy không $1$-khả trường.
:::

::: proof
Giả sử $\mathcal{H}^1(E \cap f(\mathbb{R})) > 0$ với một ánh xạ Lipschitz $f$ nào đó. Tập $E \cap f(\mathbb{R})$ là $1$-khả trường. Theo @thm:rcfb-c1, có một đường cong lớp $C^1$ giao với nó theo một tập có độ dài dương. Gần mỗi điểm của nó, đường cong là một đồ thị trên một trong hai trục, với hệ số góc có giá trị tuyệt đối không quá $2$. Vậy có một hàm $\psi$ lớp $C^1$ trên một khoảng $I$ với $|\psi'| \le 2$ sao cho $E$ giao với đồ thị $\{ (x, \psi(x)) : x \in I \}$ theo một tập có độ dài dương. Hoặc điều này đúng sau khi đổi chỗ hai trục. Các điểm của $E$ trên đồ thị này có $x \in A$. Vậy chúng nằm trong ảnh của tập có độ đo không $A \cap I$ qua ánh xạ Lipschitz $x \mapsto (x, \psi(x))$, và ảnh này là một tập có độ đo không. Đây là một mâu thuẫn. Trường hợp kia dùng $B$.
:::

## Tập bốn góc

::: theorem thm:rcfb-four-corner (Tập bốn góc)
Tập $F$ thỏa mãn $\frac{3}{\sqrt5} \le \mathcal{H}^1(F) \le \sqrt2$ và có số chiều $1$. Nó là thuần túy không $1$-khả trường. Với hầu hết mọi $\theta \in [0, \pi)$, hình chiếu $p_\theta(F)$ của nó là một tập có độ đo không của đường thẳng, trong đó $p_\theta(x) = x \cdot (\cos \theta, \sin \theta)$.
:::

Các cận là các cận của @ex:rcfb-two-bounds. Tập $C$ có độ đo không, vì với mọi $k$, có $2^k$ đoạn độ dài $4^{-k}$ phủ nó. Vậy $F = C \times C$ là thuần túy không khả trường theo @prop:rcfb-null-product.

Trước khi chứng minh khẳng định cuối, ta xem một vài hướng. Hình chiếu $p_0(F) = C$ là một tập có độ đo không. Với $\theta = \frac\pi4$, ta chiếu lên $\frac{1}{\sqrt2}(C + C)$. Các tổng chữ số nằm trong $\{0, 3, 6\}$, nên $3^k$ đoạn độ dài $\sqrt2 \cdot 4^{-k}$ phủ tập này, và nó cũng là một tập có độ đo không. Nhưng với $\theta = \arctan 2$, hình chiếu là $\frac{1}{\sqrt5} [0, 3]$, theo @eq:rcfb-onto. Trong @fig:rcfb-projection, ta thấy độ dài của $p_\theta(F_k)$ ở các bước đầu. Các đường cong đi xuống khi $k$ tăng, nhưng không phải ở mọi góc.

::: figure fig:rcfb-projection {fig=n20-rcfb-projection width=0.85}
Độ dài của hình chiếu $p_\theta(F_k)$ với $k = 1, 2, 3, 4$ theo góc. Các đường cong đối xứng qua $45$ độ. Tại $\arctan 2$, khoảng $63.4$ độ, tất cả đều có giá trị $3/\sqrt5$.
:::

::: proof
Còn phải chỉ ra rằng hầu hết mọi hình chiếu là các tập có độ đo không. Ý tưởng được lấy từ [@peressimonsolomyak2003]. Theo một hướng mà hình chiếu có độ dài dương, hai mảnh của $F$ sẽ có hình chiếu gần như bằng nhau. Nhưng các hình chiếu của các mảnh chỉ có thể chồng lên nhau theo các tập có độ đo không.

Với $\theta \in \mathbb{R}$, đặt $S_\theta = p_\theta(F)$, một tập compact. Gọi $\Lambda$ là tập mọi $\theta$ với $|S_\theta| > 0$. Với mỗi $\eta > 0$, tập $\{ \theta : |S_\theta| < \eta \}$ là mở, nên $\Lambda$ là một tập Borel. Gọi $D_k$ là tập các đỉnh dưới bên trái của $4^k$ hình vuông mức $k$. Phần của $F$ trong một hình vuông như vậy là $d + 4^{-k} F$ với $d \in D_k$. Hình chiếu của phần này là $p_\theta(d) + 4^{-k} S_\theta$, một *mảnh mức $k$* của $S_\theta$. Hai điểm bất kỳ của $D_k$ có khoảng cách không quá $\sqrt2$.

*Bước 1: các mảnh cùng mức chồng lên nhau theo các tập có độ đo không.* Tập $S_\theta$ là hợp của $4^k$ mảnh mức $k$ của nó, và mỗi mảnh có độ đo $4^{-k} |S_\theta|$. Tổng của các độ đo này là $|S_\theta|$. Vậy giao của hai mảnh khác nhau là một tập có độ đo không.

*Bước 2: với $\theta \in \Lambda$, có hai mảnh trong bốn mảnh mức $1$ có điểm chung.* Giả sử chúng rời nhau từng đôi, và gọi $\delta > 0$ là khoảng cách nhỏ nhất giữa hai mảnh. Hai mảnh mức $k$ nằm trong hai mảnh con khác nhau của một mảnh có mức $l < k$ nào đó. Vậy khoảng cách của chúng ít nhất là $4^{-l} \delta \ge 4^{1-k} \delta$. Cho $t \in S_\theta$, và gọi $J$ là mảnh mức $k$ chứa $t$. Khoảng mở độ dài $4^{1-k} \delta$ ở bên phải $\max J$ không chứa điểm nào của $S_\theta$. Nó nằm trong khoảng quanh $t$ với bán kính $(\sqrt2 + 4\delta) 4^{-k}$, và tỉ phần của nó trong khoảng này không phụ thuộc vào $k$. Vậy $t$ không phải là điểm mật độ của $S_\theta$. Điều này đúng với mọi $t \in S_\theta$, và theo @thm:ldiff-density ta có $|S_\theta| = 0$. Điều này mâu thuẫn với $\theta \in \Lambda$.

*Bước 3: các mảnh gần như bằng nhau.* Với $\varepsilon \in (0, 1)$, đặt
$$ V_\varepsilon = \big\{ \theta \in \mathbb{R} : |p_\theta(d - d')| \le \varepsilon 4^{-k} \text{ với một } k \ge 1 \text{ và một cặp } d \ne d' \text{ trong } D_k \big\} . $$
Đây là một hợp đếm được của các tập đóng. Ta chỉ ra rằng $\Lambda \setminus V_\varepsilon$ là một tập có độ đo không.

Cho $\theta \in \Lambda$. Theo bước 2, có các điểm $x, x' \in F$ trong hai hình vuông mức $1$ khác nhau với $p_\theta(x) = p_\theta(x')$. Với $k \ge 1$, gọi $d, d' \in D_k$ là các đỉnh dưới bên trái của các hình vuông mức $k$ chứa $x$ và $x'$, và đặt $z = d - d'$. Khi đó $|x - d| \le \sqrt2 \cdot 4^{-k}$ và $|x' - d'| \le \sqrt2 \cdot 4^{-k}$, nên $|p_\theta(z)| \le 2\sqrt2 \cdot 4^{-k}$. Hai hình vuông mức $1$ khác nhau có khoảng cách ít nhất $\frac12$, nên $|z| \ge \frac12$.

Hàm $\alpha \mapsto p_\alpha(z)$ là $|z|$ nhân với một hàm cosin tịnh tiến. Gọi $\theta_1$ là không điểm của nó gần $\theta$ nhất. Khi đó $|\theta - \theta_1| \le \frac\pi2$ và $|z| \, |\sin(\theta - \theta_1)| \le 2\sqrt2 \cdot 4^{-k}$. Vì $|\sin s| \ge \frac2\pi |s|$ với $|s| \le \frac\pi2$, điều này cho $|\theta - \theta_1| \le 2\sqrt2 \, \pi \, 4^{-k} < 9 \cdot 4^{-k}$. Với $|\alpha - \theta_1| \le \frac{\varepsilon}{\sqrt2} 4^{-k}$, ta có $|p_\alpha(z)| \le |z| \, |\alpha - \theta_1| \le \varepsilon 4^{-k}$, và do đó $\alpha \in V_\varepsilon$.

Vậy với mỗi $k$, khoảng quanh $\theta$ với bán kính $10 \cdot 4^{-k}$ chứa một khoảng độ dài $\sqrt2 \, \varepsilon 4^{-k}$ nằm trong $V_\varepsilon$. Do đó không điểm $\theta \in \Lambda$ nào là điểm mật độ của $\mathbb{R} \setminus V_\varepsilon$. Theo @thm:ldiff-density, ta có $|\Lambda \setminus V_\varepsilon| = 0$.

*Bước 4: kết thúc.* Theo bước 3, hầu hết mọi $\theta \in \Lambda$ nằm trong $V_{1/i}$ với mọi $i \ge 2$. Giả sử có một $\theta$ như vậy. Với mỗi $i$, ta được $k$ và $d \ne d'$ trong $D_k$ sao cho $\tau_i = 4^k p_\theta(d - d')$ có $|\tau_i| \le \frac1i$. Theo bước 1, các mảnh của $d$ và $d'$ chồng lên nhau theo một tập có độ đo không. Tịnh tiến theo $-p_\theta(d')$ và nhân với $4^k$. Kết quả là $|S_\theta \cap (S_\theta + \tau_i)| = 0$. Mặt khác, với mọi tập mở $W \supset S_\theta$, ta có $S_\theta + \tau_i \subset W$ khi $i$ lớn, và khi đó $|S_\theta \cap (S_\theta + \tau_i)| \ge 2 |S_\theta| - |W|$. Vì $|W|$ có thể gần $|S_\theta|$ tùy ý, số này dương khi $i$ lớn. Mâu thuẫn này chứng tỏ $|\Lambda| = 0$.
:::

Từ @ex:rcfb-shadow ta được một chứng minh thứ hai rằng $F$ là thuần túy không khả trường. Nếu một phần khả trường của $F$ có độ dài dương thì có không quá một hướng trong $[0, \pi)$ cho hình chiếu là tập có độ đo không. Nhưng $F$ có ít nhất hai hướng như vậy, là $0$ và $\frac\pi4$.

Từ @fig:rcfb-corner ta thấy vì sao $F$ không có tiếp tuyến. Bốn đỉnh của một hình vuông mức $k$ thuộc $F$. Hình vuông có cạnh $4^{-k}$, và bề rộng của nó theo mỗi hướng ít nhất bằng số này. Vậy mỗi đường thẳng cách một trong bốn đỉnh ít nhất $\frac12 4^{-k}$.

Đây là một phát biểu về các điểm, còn ta cần một phát biểu về các độ dài. Cho $x \in F$, cho $T$ là một đường thẳng đi qua $0$, và gọi $Q$ là hình vuông mức $k$ chứa $x$. Một đỉnh của $Q$ cách đường thẳng $x + T$ ít nhất $\frac12 4^{-k}$. Hình vuông mức $k + 2$ tại đỉnh này có đường kính $\sqrt2 \cdot 4^{-k-2} < 0.09 \cdot 4^{-k}$, và phần của $F$ trong đó có độ dài $4^{-k-2} \, \mathcal{H}^1(F)$. Đặt $r = 4^{-k}$. Khi đó ảnh phóng to $\eta_{x,r}(F)$ có độ dài ít nhất $\frac{1}{16} \mathcal{H}^1(F)$ trong tập compact
$$ \big\{ w : |w| \le \sqrt2 , \ |P_{T^\perp} w| \ge 0.4 \big\} . $$
Điều này đúng với mọi $k$, và tập compact này không gặp $T$. Nếu $T$ là đường thẳng tiếp xúc xấp xỉ tại $x$ thì các độ dài này phải tiến tới $0$ theo @prop:hcov-weak-limits. Vậy $F$ không có đường thẳng tiếp xúc xấp xỉ tại bất kỳ điểm nào của nó.

::: figure fig:rcfb-corner {fig=n20-rcfb-corner width=0.6}
Một hình vuông mức $k$, hai bước sau của $F$ bên trong nó, và một đường thẳng. Dải quanh đường thẳng với nửa bề rộng $\frac12 4^{-k}$ không thể chứa cả bốn đỉnh trong phần trong của nó. Hình vẽ là như nhau với mọi $k$.
:::

## Định lý phép chiếu

Định lý tiếp theo được phát biểu mà không chứng minh, và không chứng minh nào về sau dùng đến nó. Cụm từ “hầu hết mọi mặt phẳng” được hiểu theo độ đo trên $\mathbf{G}(n, m)$ bất biến với các phép quay. Với $n = 2$ và $m = 1$, đó là độ đo $d\theta$ trên các góc.

::: theorem thm:rcfb-besicovitch-federer (Định lý phép chiếu Besicovitch-Federer)
Cho $1 \le m < n$ và cho $E \subset \mathbb{R}^n$ là tập đo được với $\mathcal{H}^m(E) < \infty$. Khi đó $E$ là thuần túy không $m$-khả trường khi và chỉ khi $P_T(E)$ là một tập có độ đo không của $T$ với hầu hết mọi $T \in \mathbf{G}(n, m)$.
:::

Bạn có thể tìm một chứng minh của **định lý phép chiếu Besicovitch-Federer** trong [@mattila1995, Chapter 18]. Với $n = 2$, một nửa là @ex:rcfb-shadow: một phần của $E$ có độ dài dương trên một đường cong Lipschitz có hình chiếu là tập có độ đo không theo không quá một hướng. Nửa còn lại là nửa khó, và với tập $F$ ta đã chứng minh nó.

::: check chk:rcfb-unrectifiable
1. Trong sự phân tích của $E = F \cup ([0, 1] \times \{0\})$, các tập $R$ và $U$ là những tập nào?
2. Một tập con đo được của một tập thuần túy không khả trường có phải là thuần túy không khả trường không?
3. Hình chiếu của $F$ theo hướng $\arctan 2$ có độ dài dương. Vì sao điều này không mâu thuẫn với định lý?
:::
