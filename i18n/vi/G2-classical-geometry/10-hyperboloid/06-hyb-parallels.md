---
title: Đường song song
source: content/G2-classical-geometry/10-hyperboloid/06-hyb-parallels.md
source_hash: "29d65ccb"
translator: agent
reviewed_by: ""
---

Tiên đề Playfair cho phép nhiều nhất một đường song song qua một điểm nằm ngoài một đường thẳng (@def:hax-playfair, [@playfair1795]). Trong $\mathbf{H}^2$ có vô hạn đường như vậy. Trong mục này ta đếm chúng, đo góc mà các đường đầu tiên rời khỏi điểm, và chỉ ra rằng tiên đề song song không suy ra được từ các tiên đề khác của một mặt phẳng Hilbert.

## Các đầu mút của đường thẳng

Phép chiếu xuyên tâm $\kappa(x) = (x_1 / x_3, x_2 / x_3)$ biến $\mathbf{H}^2$ lên đĩa đơn vị mở, vì $x_1^2 + x_2^2 < x_3^2$. Chia $n_1 x_1 + n_2 x_2 = n_3 x_3$ cho $x_3$: đường thẳng $L_n$ biến thành dây cung $n_1 u + n_2 v = n_3$. Tại tâm $\kappa(e_3) = 0$, các góc được giữ đúng. Chương 12 nghiên cứu hình này như một mô hình riêng.

Các đầu mút của các dây cung đến từ nón ánh sáng. Trên đường thẳng $\gamma(t) = \cosh t \, p + \sinh t \, u$ của @sec:hyb-model, $2 e^{-t} \gamma(t) \to p + u$ khi $t \to \infty$, và $\langle p + u, p + u \rangle = 0$.

::: definition def:hyb-ideal-point (Điểm lý tưởng)
Một **điểm lý tưởng** là một tia $\{ t \ell : t > 0 \}$ của một vectơ kiểu ánh sáng $\ell$ với $\ell_3 > 0$. Đường thẳng $\gamma$ có các điểm lý tưởng của $p + u$ và $p - u$, là các đầu mút của nó.
:::

::: lean def:hyb-ideal-point
:::

Ánh xạ $\kappa$ gửi điểm lý tưởng của $\ell$ tới điểm $(\ell_1 / \ell_3, \ell_2 / \ell_3)$ của đường tròn đơn vị. Hai đường thẳng không gặp nhau vẫn có thể có chung một đầu mút.

::: definition def:hyb-limiting-parallel (Song song giới hạn)
Hai đường thẳng phân biệt của $\mathbf{H}^2$ là **song song giới hạn** nếu chúng không gặp nhau và có một điểm lý tưởng chung.
:::

::: lean def:hyb-limiting-parallel
:::

::: definition def:hyb-ultraparallel (Các đường thẳng siêu song song)
Hai đường thẳng của $\mathbf{H}^2$ là **các đường thẳng siêu song song** nếu chúng không gặp nhau và không có điểm lý tưởng chung.
:::

::: lean def:hyb-ultraparallel
:::

::: proposition prop:hyb-two-reflections (Hai đường thẳng và hai phép phản xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $m \ne \pm n$ là các pháp vectơ đơn vị, và cho $c = \langle m, n \rangle$. Khi đó $\operatorname{tr}(r_m r_n) = 4 c^2 - 1$, và:

1. Nếu $|c| < 1$, các đường thẳng $L_m$ và $L_n$ gặp nhau theo góc $\theta$ với $\cos \theta = |c|$, và $r_m r_n$ là một phép quay góc $2 \theta$ quanh điểm chung.
2. Nếu $|c| = 1$, các đường thẳng là song song giới hạn, và $r_m r_n$ là parabolic.
3. Nếu $|c| > 1$, các đường thẳng là siêu song song, và $r_m r_n$ là một phép tịnh tiến một đoạn $2 \delta$ với $\cosh \delta = |c|$.
:::

::: proof
Khai triển $(I - 2 m m^{\mathsf{T}} J)(I - 2 n n^{\mathsf{T}} J)$ và dùng $\operatorname{tr}(a b^{\mathsf{T}} J) = \langle b, a \rangle$: vết là $3 - 2 - 2 + 4 c^2$. Các vectơ chung của $m^{\perp}$ và $n^{\perp}$ tạo thành đường thẳng $V^{\perp}$, trong đó $V$ được sinh bởi $m$ và $n$, với định thức Gram $1 - c^2$. Nếu $|c| < 1$, dạng xác định dương trên $V$. Khi đó $V^{\perp}$ có kiểu thời gian và chứa một điểm chung $p$. Trong $p^{\perp}$, dạng là một tích vô hướng, các đường thẳng chạy vuông góc với $m$ và $n$, và $r_m r_n$ là tích của hai phép phản xạ theo góc $\theta$. Nếu $|c| > 1$, dạng trên $V$ có ký số $(1, 1)$, nên $V^{\perp}$ có kiểu không gian: các đường thẳng không gặp nhau và cũng không có chung đầu mút. Vết là $1 + 2 \cosh 2 \delta$, nên @thm:hyb-classification áp dụng được. Nếu $|c| = 1$, vectơ $m - c n$ có kiểu ánh sáng và trực giao với $m$ và $n$, nên $V^{\perp}$ là một điểm lý tưởng chung, và vết bằng $3$.
:::

Trong trường hợp 3, đường thẳng có pháp vectơ $J(m \times n)$ vuông góc với cả hai đường thẳng, và $\delta$ là khoảng cách giữa chúng dọc theo đường đó (@exr:hyb-ultraparallel-distance).

::: proposition prop:hyb-distance-to-line (Khoảng cách tới một đường thẳng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Khoảng cách $d$ từ một điểm $p$ tới điểm gần nhất của $L_n$ thỏa $\sinh d = |\langle p, n \rangle|$.
:::

::: proof
Cho $s = \langle p, n \rangle$ và $q = (p - s n) / \sqrt{1 + s^2}$. Khi đó $q$ nằm trên $L_n$, và với mỗi điểm $q'$ của $L_n$,
$$\cosh d(p, q') = -\langle p, q' \rangle = -\sqrt{1 + s^2} \, \langle q, q' \rangle = \sqrt{1 + s^2} \, \cosh d(q, q').$$
Đại lượng này nhỏ nhất tại $q' = q$, nơi $\cosh d = \sqrt{1 + s^2}$.
:::

## Nhiều đường song song

::: proposition prop:hyb-many-parallels (Nhiều đường song song) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $p$ cách một đường thẳng $L$ một khoảng $d > 0$. Qua $p$ có đúng hai đường thẳng song song giới hạn với $L$, và vô hạn đường thẳng siêu song song với $L$.
:::

::: proof
Theo @lem:hyb-transitive và @prop:hyb-distance-to-line, ta có thể lấy $p = e_3$ và $L = L_n$ với $n = (0, \cosh d, \sinh d)$. Các đường thẳng qua $e_3$ có các pháp vectơ $m_\phi = (\cos \phi, \sin \phi, 0)$, $0 \le \phi < \pi$, và $\langle m_\phi, n \rangle = \cosh d \sin \phi$. Theo @prop:hyb-two-reflections, đường thẳng gặp $L$ khi $\sin \phi < 1 / \cosh d$. Nó song song giới hạn với hai góc thỏa $\sin \phi = 1 / \cosh d$, và siêu song song với mỗi $\phi$ nằm giữa hai góc đó.
:::

Đường thẳng $\phi = 0$ là đường vuông góc từ $e_3$ tới $L$. @fig:hyb-parallels vẽ trường hợp $d = 0.9$, khi đó $L$ trở thành dây cung $v = \tanh d$.

::: figure fig:hyb-parallels {fig=g2-hyb-parallels width=0.5}
Một điểm $p$ cách một đường thẳng $L$ một khoảng $0.9$, vẽ bằng phép chiếu xuyên tâm. Đường vuông góc $d$ gặp $L$ theo một góc vuông. Hai đường song song giới hạn kết thúc tại các đầu mút của $L$ và rời $p$ theo góc $\Pi$ so với đường vuông góc. Các đường thẳng màu xám giữa chúng siêu song song với $L$.
:::

::: definition def:hyb-angle-of-parallelism (Góc song song) {lean="none: định nghĩa dùng khoảng cách từ một điểm tới một đường thẳng, mà thư viện này chưa định nghĩa"}
Cho $p$ cách một đường thẳng $L$ một khoảng $d > 0$. **Góc song song** $\Pi(d)$ là góc tại $p$ giữa đường vuông góc tới $L$ và một đường song song giới hạn với $L$.
:::

::: theorem thm:hyb-angle-of-parallelism (Công thức Lobachevsky) {lean="none: phát biểu dùng góc song song, mà thư viện này chưa định nghĩa"}
Với mỗi $d > 0$, $\sin \Pi(d) = 1 / \cosh d$. Một cách tương đương, $\tan(\Pi(d) / 2) = e^{-d}$.
:::

::: proof
Tại $e_3$, góc giữa hai đường thẳng là góc giữa các pháp vectơ của chúng trong mặt phẳng $x_3 = 0$. Vậy $\Pi(d)$ là góc $\phi < \pi / 2$ với $\sin \phi = 1 / \cosh d$. Khi đó $\cos \Pi = \tanh d$ và
$$\tan \frac{\Pi}{2} = \frac{\sin \Pi}{1 + \cos \Pi} = \frac{1}{\cosh d + \sinh d} = e^{-d}.$$
:::

Lobachevsky tìm ra dạng thứ hai vào năm 1840 [@lobachevsky1840]. Góc này dần tới $\pi / 2$ khi $d \to 0$ và dần tới $0$ khi $d \to \infty$. Tại $d = 1$, nó xấp xỉ $0.71$.

## Tính độc lập của tiên đề song song

::: theorem thm:hyb-independence (Một mặt phẳng Hilbert không có tiên đề Playfair) {lean="none: chứng minh cần kiểm tra từng tiên đề của mặt phẳng Hilbert, và chứng minh này dài"}
Lấy các điểm và đường thẳng của $\mathbf{H}^2$. Cho $y$ nằm giữa $x$ và $z$ khi ba điểm phân biệt và $d(x, y) + d(y, z) = d(x, z)$. Cho hai đoạn thẳng bằng nhau khi chúng có cùng độ dài, và hai góc bằng nhau khi chúng có cùng số đo. Đây là một mặt phẳng Hilbert trong đó tiên đề Playfair sai.
:::

::: proof
Ta phác thảo các bước. Các tiên đề liên thuộc đúng theo @prop:hyb-unique-line. Mỗi đường thẳng là một bản sao của $\mathbb{R}$, và theo @thm:hyb-triangle-inequality, quan hệ nằm giữa trên nó là thứ tự của $\mathbb{R}$. Điều này cho B1 đến B3 và việc đặt các đoạn thẳng. Với B4 (@def:hax-pasch), dọc theo một đường thẳng, $\langle \gamma(t), n \rangle = a \cosh t + b \sinh t$ có nhiều nhất một nghiệm trừ khi nó bằng $0$. Vậy một đoạn thẳng gặp $L_n$ khi và chỉ khi các dấu của $\langle x, n \rangle$ tại hai đầu mút của nó khác nhau, và B4 suy ra từ một phép đếm dấu (@exr:hyb-plane-separation). Với các tiên đề về góc, dời đỉnh tới $e_3$, nơi các góc là các góc Euclid trong $e_3^{\perp}$. Với c.g.c, @lem:hyb-transitive cho một phép đẳng cự đưa tam giác này lên tam giác kia. Tiên đề Playfair sai theo @prop:hyb-many-parallels.
:::

Mặt phẳng Descartes là một mặt phẳng Hilbert trong đó tiên đề Playfair đúng (@thm:hax-cartesian-model). Vậy cả [[parallel-postulate|tiên đề song song]] lẫn phủ định của nó đều không suy ra được từ các tiên đề còn lại.

::: check chk:hyb-parallels
1. Tìm $\langle m, n \rangle$ với $m = (1, 0, 0)$ và $n = (\cosh 1, 0, \sinh 1)$. Các đường thẳng có gặp nhau không?
2. Tìm khoảng cách từ $e_3$ tới đường thẳng có pháp vectơ $(0, \cosh 2, \sinh 2)$.
3. Tìm $\Pi(d)$ với $d = \ln 3$.
:::
