---
title: "Diện tích và ký hiệu"
source: content/G6-riemann-surfaces/10-fuchsian-groups/05-fuch-area.md
source_hash: "a707c67d"
translator: agent
reviewed_by: ""
---

Các góc của một đa giác cơ bản được xác định bởi các điểm eliptic, và các góc quyết định diện tích. Vậy diện tích của $H/\Gamma$ chỉ phụ thuộc vào một vài số nguyên. Điều này cho một diện tích nhỏ nhất, và cùng với nó là cận Hurwitz.

## Điểm nhọn và ký hiệu

::: definition def:fuch-cusp (Điểm nhọn)
Một **điểm nhọn của nhóm Fuchs** $\Gamma$ là một điểm của $\mathbb{R} \cup \{ \infty \}$ là điểm bất động của một phần tử parabolic của $\Gamma$.
:::

::: lean def:fuch-cusp
:::

Một *đa giác cơ bản* của $\Gamma$ là một đa giác trắc địa $P$, có thể có các đỉnh ở vô cực, đồng thời là một miền cơ bản. Ngoài ra, đa giác đó phải có một phép ghép cạnh bằng các phần tử của $\Gamma$. Chẳng hạn, một miền Dirichlet compact là một đa giác cơ bản. Theo @thm:fuch-dirichlet, miền như vậy là một đa giác trắc địa và một miền cơ bản, và Mục 10.3 xây dựng phép ghép cạnh của nó. Miền modula $F$ là một đa giác cơ bản, với một đỉnh ở vô cực, là điểm nhọn $\infty$.

Thêm vào $P$ các đỉnh ở vô cực của nó và dán các cạnh. Kết quả là một mặt đóng theo @prop:cw-word-surface. Mỗi $g_s$ đảo chiều đi quanh $P$, nên trong từ của $P$ mỗi chữ cái xuất hiện một lần với mỗi số mũ. Vậy theo @thm:cw-classification, mặt đó là $S^2$ hoặc một $M_g$ nào đó, và nó có một giống $g$. Cho $v \in H$ là một đỉnh của $P$ với chu trình $v_1, \dots, v_n$, và cho $m = |\Gamma_v|$. Nếu ta đi quanh $v$ băng qua các cạnh như trong Mục 10.4, ta chỉ gặp các đa giác $hP$ với $h v_k = v$ với một $k$ nào đó. Chúng lấp đầy một đĩa quanh $v$ đúng một lần, nên không có $hP$ nào khác chứa $v$. Với mỗi $k$ có $m$ phần tử $h$ như vậy. Vậy tổng các góc của chu trình là $\frac{2 \pi}{m}$.

::: definition def:fuch-signature (Ký hiệu) {lean="none: định nghĩa dùng giống của mặt thương, mà Mathlib không có"}
Giả sử $\Gamma$ có một đa giác cơ bản $P$. **Ký hiệu của nhóm Fuchs** $\Gamma$ là $(g; m_1, \dots, m_r; s)$, trong đó $g$ là giống của mặt đóng ở trên. Các $m_i$ là các số $|\Gamma_v| \geq 2$ ứng với các chu trình đỉnh trong $H$, và $s$ là số chu trình gồm các đỉnh ở vô cực. Nếu $s = 0$, ta viết $(g; m_1, \dots, m_r)$.
:::

Các $m_i$ là cấp của các điểm eliptic trong $H/\Gamma$. Nếu $P$ compact thì mặt đóng là $H/\Gamma$, như trong chứng minh của @thm:fuch-poincare-polygon. Trong trường hợp tổng quát, nó là $H/\Gamma$ cùng với $s$ điểm, mỗi điểm ứng với một quỹ đạo điểm nhọn. Ta phát biểu điều này mà không chứng minh và không dùng nó. Vậy ký hiệu thuộc về $\Gamma$, chứ không thuộc về $P$.

## Diện tích

::: theorem thm:fuch-area (Diện tích của một nhóm Fuchs) {lean="none: Mathlib không có diện tích hyperbolic của một miền cơ bản"}
Cho $\Gamma$ là một nhóm Fuchs.

1. Hai miền cơ bản của $\Gamma$ có biên với diện tích $0$ thì có cùng diện tích. Với một nhóm con có chỉ số hữu hạn $n$ trong $\Gamma$, diện tích này lớn gấp $n$ lần.
2. Nếu $\Gamma$ có một đa giác cơ bản và ký hiệu $(g; m_1, \dots, m_r; s)$ thì diện tích này là
$$ 2 \pi \Big( 2g - 2 + s + \sum_{i=1}^r \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$ {#eq:fuch-area}
3. Một mặt Riemann compact có giống $g \geq 2$ có diện tích hyperbolic $2 \pi (2g - 2)$.
:::

::: proof
1. Cho $A$ và $B$ là hai miền đó. Theo @thm:fuch-discrete, nhóm $\Gamma$ đếm được. Các tập $A \cap gB$ phủ $A$ và chồng lên nhau trên các tập có diện tích $0$, và điều tương tự đúng với $B \cap g^{-1} A = g^{-1}(A \cap gB)$. Các tự đẳng cấu bảo toàn diện tích (@prop:unfm-area). Vậy cả hai diện tích đều bằng $\sum_g \operatorname{area}(A \cap gB)$. Nếu $h_1, \dots, h_n$ là đại diện của các lớp kề $\Gamma' h_i$ của nhóm con $\Gamma'$ thì $h_1 A \cup \dots \cup h_n A$ là một miền cơ bản của $\Gamma'$.
2. Giả sử $P$ có $2k$ cạnh và có $V$ chu trình đỉnh trong $H$. Mặt đóng có $V + s$ đỉnh, $k$ cạnh và một mặt, nên $V + s - k + 1 = 2 - 2g$. Các tổng các góc là $\frac{2 \pi}{m}$, trong đó $m = 1$ với các chu trình không được tính trong ký hiệu, và tổng các góc là $0$ với các đỉnh ở vô cực. Theo @cor:fuch-polygon-area, diện tích là
$$ (2k - 2) \pi - \sum \frac{2 \pi}{m} = 2 \pi \Big( k - 1 - V + \sum_{i=1}^r \Big( 1 - \frac{1}{m_i} \Big) \Big) , $$
và $k - 1 - V = 2g - 2 + s$.
3. Mặt đó là $H/\Gamma$, trong đó $\Gamma$ là nhóm Fuchs và không có phần tử eliptic. Theo @thm:fuch-dirichlet, một miền Dirichlet là compact. Phần trong của nó được ánh xạ đẳng cự lên một tập có phần bù với diện tích $0$. Mặt đóng của ký hiệu chính là $H/\Gamma$, nên giống của nó là $g$, và $s = r = 0$.
:::

Điều này chứng minh công thức mà Mục 9.7 đã báo trước. Với nhóm modula, $F$ có các góc $0$, $\frac{\pi}{3}$, $\frac{\pi}{3}$ và góc $\pi$ tại $i$. Diện tích của nó là $2 \pi - \frac{5 \pi}{3} = \frac{\pi}{3}$. Các chu trình là $\{ \infty \}$, $\{ i \}$ và $\{ \rho, \rho + 1 \}$, nên $k = 2$, $g = 0$, và ký hiệu là $(0; 2, 3; 1)$. Một nhóm Fuchs không nhất thiết có đa giác cơ bản, chẳng hạn nhóm tầm thường. Siegel đã chứng minh rằng một miền Dirichlet có diện tích hữu hạn thì có hữu hạn cạnh [@siegel1945]. Ta không dùng điều này.

::: proposition prop:fuch-least-area (Diện tích nhỏ nhất) {lean="none: chứng minh dùng công thức diện tích của một nhóm Fuchs, vốn cần diện tích hyperbolic mà Mathlib không có"}
Giả sử $\Gamma$ có một đa giác cơ bản với diện tích $A$. Khi đó $A \geq \frac{\pi}{21}$, với dấu bằng xảy ra đúng khi ký hiệu là $(0; 2, 3, 7)$, và $\Delta(2, 3, 7)$ có ký hiệu này. Nếu $s \geq 1$ thì $A \geq \frac{\pi}{3}$, với dấu bằng xảy ra đúng khi ký hiệu là $(0; 2, 3; 1)$, ký hiệu của nhóm modula.
:::

::: proof
Nếu $s = 0$ thì $\frac{A}{2 \pi} = 2g - 2 + \sum (1 - \frac{1}{m_i}) > 0$. Chứng minh của @thm:brc-hurwitz-bound cho thấy một số dương có dạng này, với các số nguyên $g \geq 0$ và $m_i \geq 2$, ít nhất là $\frac{1}{42}$, với dấu bằng xảy ra đúng khi là $(0; 2, 3, 7)$. Theo @prop:fuch-triangle-groups, nhóm $\Delta(2, 3, 7)$ có một đa giác cơ bản với $k = 2$ và $V = 3$, nên $g = 0$, và tổng các góc của nó cho $m_i = 2, 3, 7$.

Cho $s \geq 1$. Nếu $g \geq 1$ hoặc $s \geq 3$ thì $\frac{A}{2 \pi} \geq 1$. Nếu $g = 0$ và $s = 2$ thì $\frac{A}{2 \pi} = \sum (1 - \frac{1}{m_i}) \geq \frac{1}{2}$, vì tổng là dương. Cho $g = 0$ và $s = 1$, nên $\frac{A}{2 \pi} = - 1 + \sum (1 - \frac{1}{m_i})$. Vì số này dương nên $r \geq 2$. Với $r \geq 3$, nó ít nhất là $\frac{1}{2}$. Với $r = 2$, nó bằng $1 - \frac{1}{m_1} - \frac{1}{m_2}$, và trường hợp $m_1 = m_2 = 2$ bị loại. Vậy nó ít nhất là $1 - \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$, với dấu bằng chỉ khi các cấp là $2$ và $3$.
:::

## Lại cận Hurwitz

Mục 2.7 đã chứng minh rằng một nhóm hữu hạn các tự đẳng cấu của một mặt Riemann compact có giống $g \geq 2$ có không quá $84(g - 1)$ phần tử. Bây giờ ta chứng tỏ rằng cả nhóm tự đẳng cấu luôn hữu hạn, nên cận này áp dụng được cho nó.

::: proposition prop:fuch-hurwitz-area (Tự đẳng cấu của một mặt hyperbolic compact) {lean="none: chứng minh dùng cận Hurwitz và diện tích của một nhóm Fuchs, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact có giống $g \geq 2$. Khi đó $\operatorname{Aut}(X)$ hữu hạn, với nhiều nhất $84(g - 1)$ phần tử.
:::

::: proof
Viết $X = H/\Gamma$ như trong @thm:unfm-quotients. Theo phần 3 của chứng minh định lý đó, mỗi tự đẳng cấu của $X$ nâng lên thành một tự đẳng cấu $h$ của $H$ với $h \Gamma h^{-1} = \Gamma$. Ngược lại, mỗi $h$ như vậy cho một tự đẳng cấu của $X$. Tự đẳng cấu này là ánh xạ đồng nhất đúng khi $h \in \Gamma$. Vậy $\operatorname{Aut}(X) \cong N/\Gamma$ với $N = \{ h : h \Gamma h^{-1} = \Gamma \}$.

*Nhóm $N$ rời rạc.* Nếu không thì có các $h_n \in N$, $h_n \neq 1$, với $h_n \to 1$. Nhóm $\Gamma \cong \pi_1(X)$ không abel (@exr:svk-genus-onto-free), nên có $\gamma_1, \gamma_2 \in \Gamma$ với $\gamma_1 \gamma_2 \neq \gamma_2 \gamma_1$. Các phần tử $h_n \gamma_j h_n^{-1}$ của nhóm rời rạc $\Gamma$ hội tụ về $\gamma_j$. Vậy chúng bằng $\gamma_j$ khi $n$ lớn, và $\gamma_1$, $\gamma_2$ giao hoán với một $h = h_n \neq 1$. Ta chứng tỏ rằng mọi phần tử giao hoán với $h$ đều giao hoán với nhau, và đó là một mâu thuẫn. Ta dùng các dạng chuẩn tắc của @prop:fuch-trace-types. Nếu $h$ là eliptic thì một phần tử như vậy cố định cùng điểm $p$, nên nó là một phép quay quanh $p$. Nếu $h(z) = z \pm 1$ thì phần tử đó cố định $\infty$ và là một phép tịnh tiến. Nếu $h(z) = \lambda z$ thì phần tử đó bảo toàn $\{ 0, \infty \}$, và một ánh xạ $- \mu/z$ không giao hoán với $h$, nên phần tử đó là $\mu z$.

*Các diện tích.* Cho $E$ là một miền Dirichlet của $N$ với tâm $p$. Nó nằm trong miền Dirichlet $D_p$ của $\Gamma$, là một tập compact. Vậy $E$ là một đa giác cơ bản của $N$, với diện tích $A \geq \frac{\pi}{21}$. Nếu $h_1, \dots, h_n$ thuộc các lớp kề $\Gamma h_i$ khác nhau thì phần trong của các tập $h_i E$ được ánh xạ thành các tập rời nhau trong $X$. Vậy $n A \leq 2 \pi (2g - 2)$, và
$$ |\operatorname{Aut}(X)| = |N/\Gamma| \leq \frac{4 \pi (g - 1)}{\pi/21} = 84 (g - 1) . $$
:::

::: example ex:fuch-genus-three (Một mặt có 168 tự đẳng cấu)
Cho $\bar{S}$ và $\bar{T}$ là ảnh của $S$ và $T$ trong $\operatorname{PSL}(2, \mathbb{F}_7)$. Khi đó $\bar{S}^2 = 1$, $(\bar{S} \bar{T})^3 = 1$ và $\bar{T}^7 = 1$. Tích của $\bar{S}$ và $\bar{S} \bar{T}$ là $\bar{T}$. Vậy theo các quan hệ trong @prop:fuch-triangle-groups, có một đồng cấu từ $\Delta(2, 3, 7)$ lên $\operatorname{PSL}(2, \mathbb{F}_7)$ với $x \mapsto \bar{S}$ và $y \mapsto \bar{S} \bar{T}$. Cho $\Gamma$ là hạt nhân của nó. Theo phần 2 của @thm:fuch-poincare-polygon, một phần tử eliptic của $\Delta(2, 3, 7)$ liên hợp với một lũy thừa của $x$, $y$ hoặc $xy$. Các phần tử này có cùng cấp $2$, $3$, $7$ như ảnh của chúng. Vậy $\Gamma$ không có phần tử eliptic. Nó có chỉ số $168$, nên $X = H/\Gamma$ compact với diện tích $168 \cdot \frac{\pi}{21} = 8 \pi$. Vậy $X$ có giống $3$ và đạt cận $84 \cdot 2 = 168$. Nó gồm $336$ tam giác, tức là $24$ thất giác (@fig:fuch-klein). Người ta biết rằng $X$ là đường bậc bốn Klein [@klein1879; @elkies1999]. Ta không chứng minh điều này.
:::

::: check chk:fuch-area
1. Tìm diện tích ứng với ký hiệu $(1; 2)$, và chứng tỏ rằng không có ký hiệu $(0; m_1, m_2)$ nào xuất hiện.
2. Giả sử một mặt compact $X$ có giống $2$ có một tự đẳng cấu $\neq 1$ không có điểm bất động, với cấp nguyên tố $p$. Chứng tỏ rằng điều này không thể xảy ra.
3. Miền modula có diện tích $\frac{\pi}{3}$. Tìm diện tích của một miền cơ bản của $\Gamma(7)$.
:::
