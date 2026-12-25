---
title: "Cặp Kazhdan"
source: content/G17-geometric-group-theory/08-property-t/02-kazh-pairs.md
source_hash: "b45ed552"
translator: agent
reviewed_by: ""
---

Một *biểu diễn unita* của một nhóm $G$ trên một không gian Hilbert phức $\mathcal{H}$ là một đồng cấu $\pi$ từ $G$ đến nhóm các toán tử unita của $\mathcal{H}$. Vậy $\|\pi(g)v\| = \|v\|$, và toán tử liên hợp của $\pi(g)$ là $\pi(g^{-1})$. Không gian này có thể có số chiều tùy ý, và không nhất thiết phải khả ly. Một vectơ $v$ là *bất động* nếu $\pi(g)v = v$ với mọi $g \in G$. Các vectơ bất động tạo thành một không gian con đóng $\mathcal{H}^G$. Các nhóm của ta là rời rạc: ta không đòi hỏi tính liên tục.

::: definition def:kazh-almost-invariant (Vectơ hầu bất biến)
Cho $S \subseteq G$ hữu hạn và $\varepsilon > 0$. Một vectơ $v \neq 0$ là *$(S, \varepsilon)$-bất biến* nếu $\| \pi(s)v - v \| < \varepsilon \|v\|$ với mọi $s \in S$. Biểu diễn $\pi$ có các **vectơ hầu bất biến** nếu nó có một vectơ $(S, \varepsilon)$-bất biến với mỗi tập hữu hạn $S \subseteq G$ và mỗi $\varepsilon > 0$.
:::

Vectơ này có thể thay đổi theo $S$ và $\varepsilon$, như các hàm $f_n$ của @sec:kazh-opening.

::: definition def:kazh-pair (Cặp Kazhdan)
Cho $S \subseteq G$ hữu hạn và $\varepsilon > 0$. Cặp $(S, \varepsilon)$ là một **cặp Kazhdan** của $G$ nếu mỗi biểu diễn unita của $G$ có một vectơ $(S, \varepsilon)$-bất biến đều có một vectơ bất động $\neq 0$.
:::

Nói cách khác: nếu $\pi$ không có vectơ bất động nào ngoài $0$, thì với mỗi $v$ có một $s \in S$ dịch chuyển $v$ một khoảng ít nhất là $\varepsilon\|v\|$. Một tập $S$ lớn hơn hoặc một số $\varepsilon$ nhỏ hơn lại cho một cặp Kazhdan.

::: definition def:kazh-property-t (Tính chất (T))
Một nhóm có **tính chất (T) của Kazhdan** nếu nó có một cặp Kazhdan.
:::

Ta không đòi hỏi $S$ sinh ra $G$. Điều này sẽ được suy ra.

::: example ex:kazh-cyclic (Một nhóm cyclic cấp $5$)
Cho $1 \in \mathbb{Z}/5$ tác động lên $\mathbb{C}$ như phép nhân với $\zeta = e^{2\pi i/5}$. Nó dịch chuyển mỗi vectơ đơn vị một khoảng $|\zeta - 1| = 2 \sin\frac\pi5 = 1.1756$ (@fig:kazh-pair). Một biểu diễn bất kỳ $\pi$ của $\mathbb{Z}/5$ là tổng trực giao của các không gian riêng của toán tử $\pi(1)$, ứng với các trị riêng $\zeta^j$. Nếu không vectơ $\neq 0$ nào bất động, thì trị riêng $1$ không xuất hiện, và $\|\pi(1)v - v\|^2 = \sum_j |\zeta^j - 1|^2 \|v_j\|^2$ với các thành phần $v_j$ của $v$. Vậy $(\{ 1 \}, 2\sin\frac\pi5)$ là một cặp Kazhdan, và với tập này không thể có số nào lớn hơn.

Với $\mathbb{Z}/m$, cũng phần tử sinh ấy cho $2 \sin\frac{\pi}{m}$, và số này tiến đến $0$ khi $m$ tăng. Với $m \geq 4$, có thể có một số lớn hơn nếu ta dùng mọi phần tử của nhóm.
:::

::: figure fig:kazh-pair {fig=g17-kazh-pair width=0.62}
Vectơ $v = 1$ và các ảnh của nó dưới $\mathbb{Z}/5$. Phần tử sinh dịch chuyển $v$ một khoảng $1.1756$, và không ảnh $\neq v$ nào nằm bên trong đĩa được tô có bán kính này. Hai ảnh cách $v$ xa hơn $\sqrt2$ (đường tròn nét đứt).
:::

::: proposition prop:kazh-finite (Các nhóm hữu hạn)
Cho $G$ là một nhóm hữu hạn có $m \geq 2$ phần tử. Khi đó $(G, \varepsilon)$ là một cặp Kazhdan với $\varepsilon = \sqrt{2m/(m - 1)}$, và không là cặp Kazhdan với số $\varepsilon$ nào lớn hơn. Nói riêng, $(G, \sqrt2)$ là một cặp Kazhdan của mỗi nhóm hữu hạn.
:::

::: proof
Giả sử $\pi$ không có vectơ bất động nào ngoài $0$, và cho $\|v\| = 1$. Tổng $\sum_g \pi(g)v$ là bất động, nên nó bằng $0$. Do đó
$$ \sum_{g \in G} \| \pi(g)v - v \|^2 = 2m - 2 \operatorname{Re} \Big\langle \sum_{g \in G} \pi(g)v, v \Big\rangle = 2m . $$
Số hạng ứng với $g = 1$ là $0$. Vậy một trong $m - 1$ số hạng còn lại ít nhất là $2m/(m - 1)$.

Với khẳng định thứ hai, cho $G$ tác động lên các hàm $f \colon G \to \mathbb{C}$ có $\sum_x f(x) = 0$ bởi $(\pi(g)f)(x) = f(g^{-1}x)$. Một hàm bất động là hàm hằng, nên nó bằng $0$. Đặt $v = \delta_1 - \frac1m$. Khi đó $\|v\|^2 = 1 - \frac1m$, và $\|\pi(g)v - v\|^2 = \|\delta_g - \delta_1\|^2 = 2$ với mỗi $g \neq 1$. Thương của hai số này là $2m/(m - 1)$ với mọi $g \neq 1$. Nhóm tầm thường có cặp $(\{ 1 \}, \sqrt2)$, vì mỗi vectơ của nó đều bất động.
:::

## Gần một vectơ bất động

Một cặp Kazhdan nói rằng có một vectơ bất động, nhưng không nói vectơ đó ở đâu. Bổ đề sau đây đặt nó ở gần vectơ mà ta xuất phát.

::: lemma lem:kazh-near (Vectơ bất động ở gần)
Cho $(S, \varepsilon)$ là một cặp Kazhdan của $G$, cho $\pi$ là một biểu diễn unita trên $\mathcal{H}$, và cho $P$ là phép chiếu trực giao lên $\mathcal{H}^G$. Giả sử $\delta \geq 0$ và $\|\pi(s)v - v\| \leq \delta\varepsilon\|v\|$ với mọi $s \in S$. Khi đó
$$ \| v - Pv \| \leq \delta\|v\| , \qquad \text{và} \qquad \| \pi(g)v - v \| \leq 2\delta\|v\| \quad \text{với mọi } g \in G . $$
Nói riêng, nếu $v \neq 0$ và $\delta < 1$, thì $Pv \neq 0$.
:::

::: proof
Phần bù trực giao của $\mathcal{H}^G$ là bất biến: nếu $w \perp \mathcal{H}^G$ và $u$ bất động, thì $\langle \pi(g)w, u \rangle = \langle w, \pi(g^{-1})u \rangle = \langle w, u \rangle = 0$. Vậy $\pi$ thu hẹp thành một biểu diễn trên phần bù này (@thm:hilb-decomposition), và ở đó nó không có vectơ bất động nào ngoài $0$. Đặt $w = v - Pv$. Khi đó $\pi(g)w - w = \pi(g)v - v$, vì $Pv$ bất động. Theo tính chất của cặp này, có một $s \in S$ với
$$ \varepsilon\|w\| \leq \|\pi(s)w - w\| = \|\pi(s)v - v\| \leq \delta\varepsilon\|v\| . $$
Đây là bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, ta có $\|\pi(g)v - v\| = \|\pi(g)w - w\| \leq 2\|w\|$.
:::

Vậy nếu các phần tử của $S$ dịch chuyển $v$ ít, thì *mọi* phần tử của nhóm đều dịch chuyển $v$ ít. Trong $\mathbb{Z}$, điều này sai: $1$ dịch chuyển $f_n$ một khoảng $\sqrt{2/n}$, còn $n$ dịch chuyển nó một khoảng $\sqrt2$.

Tính chất (T) cũng có thể được phát biểu mà không dùng cặp nào: mỗi biểu diễn của $G$ có các vectơ hầu bất biến đều có một vectơ bất động $\neq 0$. Điều này suy ra từ một cặp Kazhdan. Nếu không có cặp nào như vậy, thì mỗi cặp $(S, \frac1n)$ không dùng được với một biểu diễn nào đó. Biểu diễn này có một vectơ $(S, \frac1n)$-bất biến nhưng không có vectơ bất động $\neq 0$ nào. Tổng trực giao của tất cả các biểu diễn này có các vectơ hầu bất biến và không có vectơ bất động $\neq 0$ nào.

::: check chk:kazh-pairs
1. Với những $\varepsilon$ nào thì $(\{ 1 \}, \varepsilon)$ là một cặp Kazhdan của nhóm $\mathbb{Z}/2$? So sánh với @prop:kazh-finite.
2. Cho $(S, \varepsilon)$ là một cặp Kazhdan của $G$. Chứng tỏ rằng $\varepsilon \leq 2$ nếu $G \neq 1$.
3. Cho một nhóm có cặp Kazhdan $(S, 1)$. Một biểu diễn của nó có một vectơ đơn vị mà mỗi $s \in S$ dịch chuyển một khoảng không quá $\frac{1}{10}$. Hình chiếu của vectơ này lên không gian các vectơ bất động dài ít nhất bao nhiêu?
:::
