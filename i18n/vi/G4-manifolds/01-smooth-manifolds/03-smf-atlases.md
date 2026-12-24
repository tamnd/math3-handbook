---
title: Tập bản đồ trơn
source: content/G4-manifolds/01-smooth-manifolds/03-smf-atlases.md
source_hash: "2d06fb54"
translator: agent
reviewed_by: ""
---

Một đa tạp tôpô có các bản đồ, và ta muốn làm vi tích phân trong đó. Một hàm $f$ trên $M$ nên được gọi là trơn gần $p$ khi $f \circ \varphi^{-1}$ trơn với một bản đồ $(U, \varphi)$ tại $p$. Để điều này có nghĩa, câu trả lời không được phụ thuộc vào bản đồ. Nếu $(V, \psi)$ là một bản đồ thứ hai tại $p$, thì $f \circ \psi^{-1} = (f \circ \varphi^{-1}) \circ (\varphi \circ \psi^{-1})$ gần $\psi(p)$. Vậy ta cần phép đổi bản đồ $\varphi \circ \psi^{-1}$ là trơn.

## Ánh xạ chuyển

::: definition def:smf-transition (Ánh xạ chuyển)
Cho $(U, \varphi)$ và $(V, \psi)$ là các bản đồ của một $n$-đa tạp tôpô $M$. **Ánh xạ chuyển** từ $\varphi$ sang $\psi$ là
$$ \psi \circ \varphi^{-1} \colon \varphi(U \cap V) \to \psi(U \cap V) . $$
:::

::: lean def:smf-transition
:::

Các tập $\varphi(U \cap V)$ và $\psi(U \cap V)$ mở trong $\mathbb{R}^n$, vì $U \cap V$ mở trong $U$ và trong $V$, và $\varphi$ và $\psi$ là các phép đồng phôi. Ánh xạ chuyển là một phép đồng phôi giữa hai tập đó, với nghịch đảo $\varphi \circ \psi^{-1}$. Nó là một ánh xạ giữa các tập mở của $\mathbb{R}^n$, nên N2 cho ta biết thế nào là nó trơn.

::: definition def:smf-compatible (Các bản đồ tương thích trơn)
Hai bản đồ $(U, \varphi)$ và $(V, \psi)$ của một đa tạp tôpô là **tương thích trơn** khi $U \cap V = \emptyset$, hoặc cả hai ánh xạ chuyển $\psi \circ \varphi^{-1}$ và $\varphi \circ \psi^{-1}$ đều trơn. Khi đó mỗi ánh xạ chuyển là một [[diffeomorphism|vi phôi]] giữa các tập mở của $\mathbb{R}^n$.
:::

::: lean def:smf-compatible
:::

Cần cả hai chiều. Ánh xạ $t \mapsto t^3$ từ $\mathbb{R}$ lên $\mathbb{R}$ trơn và là một phép đồng phôi, nhưng nghịch đảo của nó không trơn tại $0$.

::: proposition prop:smf-stereographic-transition (Ánh xạ chuyển của các bản đồ chiếu nổi) {lean="none: thư viện này chưa phát biểu kết quả này"}
Các bản đồ chiếu nổi $\varphi_N$ và $\varphi_S$ của $S^2$ chồng lên nhau trên $S^2 \setminus \{ N, S \}$, có ảnh là $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$. Ánh xạ chuyển là
$$ \varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} , \qquad \mathbf{u} \ne \mathbf{0} , $$ {#eq:smf-inversion}
và nó là nghịch đảo của chính nó. Định thức Jacobi của nó là $-1/\lVert \mathbf{u} \rVert^4$. Vậy hai bản đồ tương thích trơn.
:::

::: proof
Cho $p = (x, y, z) = \varphi_N^{-1}(\mathbf{u})$ với $\mathbf{u} \ne \mathbf{0}$, nên $z \ne \pm 1$. Theo @ex:smf-stereographic, $\lVert \mathbf{u} \rVert^2 = (1 + z)/(1 - z)$. Vậy
$$ \varphi_S(p) = \frac{(x, y)}{1 + z} = \frac{(x, y)}{1 - z} \cdot \frac{1 - z}{1 + z} = \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} . $$
Ánh xạ $\iota(\mathbf{u}) = \mathbf{u}/\lVert \mathbf{u} \rVert^2$ thỏa $\lVert \iota(\mathbf{u}) \rVert = 1/\lVert \mathbf{u} \rVert$, nên $\iota(\iota(\mathbf{u})) = \mathbf{u}$. Các tọa độ của nó là thương của các đa thức với mẫu $\lVert \mathbf{u} \rVert^2 \ne 0$, nên $\iota$ trơn. Với $r^2 = (u^1)^2 + (u^2)^2$, ma trận Jacobi của nó là
$$ \frac{1}{r^4} \begin{pmatrix} r^2 - 2(u^1)^2 & -2u^1u^2 \\ -2u^1u^2 & r^2 - 2(u^2)^2 \end{pmatrix} , $$
với định thức $\big( (r^2 - 2(u^1)^2)(r^2 - 2(u^2)^2) - 4(u^1u^2)^2 \big)/r^8 = (r^4 - 2r^4)/r^8 = -1/r^4$.
:::

Ánh xạ $\iota$ là phép nghịch đảo qua đường tròn đơn vị. @fig:smf-transition cho thấy nó làm gì với một lưới cực. Mỗi tia từ $0$ đi vào chính nó, đường tròn bán kính $r$ đi vào đường tròn bán kính $1/r$, và đường tròn đơn vị đứng yên. Dấu của định thức Jacobi là âm: $\iota$ đảo hướng.

::: figure fig:smf-transition {fig=g4-smf-transition width=0.9}
Ánh xạ chuyển $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$ của hai bản đồ chiếu nổi. (a) Một lưới cực với các bán kính $0.5$, $1$ và $2$ và một hình quạt được tô bóng. (b) Ảnh của nó: các đường tròn bán kính $0.5$ và $2$ đổi chỗ cho nhau, các tia và đường tròn đơn vị đứng yên, và hình quạt chuyển ra ngoài đường tròn đơn vị.
:::

## Tập bản đồ

::: definition def:smf-atlas (Tập bản đồ trơn)
Một **tập bản đồ trơn** của một $n$-đa tạp tôpô $M$ là một họ $\mathcal{A} = \{ (U_\alpha, \varphi_\alpha) \}$ gồm các bản đồ có miền phủ $M$ và tương thích trơn từng đôi một.
:::

::: lean def:smf-atlas
:::

Hai bản đồ chiếu nổi tạo thành một tập bản đồ trơn của $S^2$, theo @prop:smf-stereographic-transition. Một không gian có nhiều tập bản đồ. Sáu bản đồ đồ thị của @sec:smf-four-examples tạo thành một tập bản đồ trơn thứ hai của $S^2$, và @sec:smf-examples chứng minh rằng nó cho cùng một phép tính vi tích phân như tập thứ nhất. Để nói “cùng” nghĩa là gì, ta gom mọi bản đồ tương thích với một tập bản đồ.

::: lemma lem:smf-compatible-pair (Hai bản đồ tương thích với một tập bản đồ)
Cho $\mathcal{A}$ là một tập bản đồ trơn của $M$, và cho $(U, \varphi)$ và $(V, \psi)$ là các bản đồ của $M$ tương thích trơn với mỗi bản đồ của $\mathcal{A}$. Khi đó $(U, \varphi)$ và $(V, \psi)$ tương thích trơn với nhau.
:::

::: proof
Cho $\mathbf{x} \in \varphi(U \cap V)$ và $p = \varphi^{-1}(\mathbf{x})$. Chọn một bản đồ $(W, \theta)$ của $\mathcal{A}$ với $p \in W$. Trên tập mở $\varphi(U \cap V \cap W)$, vốn chứa $\mathbf{x}$, ta có
$$ \psi \circ \varphi^{-1} = (\psi \circ \theta^{-1}) \circ (\theta \circ \varphi^{-1}) . $$
Cả hai nhân tử đều trơn, theo giả thiết. Vậy $\psi \circ \varphi^{-1}$ trơn gần mỗi điểm của miền của nó, và tính trơn là một tính chất địa phương. Cùng lập luận đó với $\varphi$ và $\psi$ đổi chỗ cho thấy $\varphi \circ \psi^{-1}$ trơn.
:::

::: lean lem:smf-compatible-pair
:::

Nói chung, tính tương thích không có tính bắc cầu: các bản đồ $t \mapsto t^3$ và $t \mapsto t$ của $\mathbb{R}$ đều tương thích với bản đồ $t \mapsto t^3$ của tập mở $(1, 2)$, nhưng chúng không tương thích với nhau. Bổ đề cần miền của các bản đồ ở giữa phủ $M$.

::: definition def:smf-maximal-atlas (Tập bản đồ tối đại)
Một tập bản đồ trơn $\mathcal{A}$ của $M$ là một **tập bản đồ tối đại** khi nó không nằm trong một tập bản đồ trơn lớn hơn. Khi đó mỗi bản đồ tương thích trơn với mọi bản đồ của $\mathcal{A}$ đều đã nằm trong $\mathcal{A}$.
:::

::: lean def:smf-maximal-atlas
:::

::: theorem thm:smf-maximal-atlas (Mỗi tập bản đồ nằm trong đúng một tập bản đồ tối đại) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\mathcal{A}$ là một tập bản đồ trơn của một đa tạp tôpô $M$.

1. Họ $\overline{\mathcal{A}}$ gồm mọi bản đồ của $M$ tương thích trơn với mỗi bản đồ của $\mathcal{A}$ là một tập bản đồ trơn cực đại. Nó là tập bản đồ trơn cực đại duy nhất chứa $\mathcal{A}$.
2. Hai tập bản đồ trơn $\mathcal{A}$ và $\mathcal{B}$ cho cùng một tập bản đồ tối đại khi và chỉ khi $\mathcal{A} \cup \mathcal{B}$ là một tập bản đồ trơn.
:::

::: proof
1. Mỗi bản đồ của $\mathcal{A}$ tương thích với các bản đồ khác của $\mathcal{A}$, theo định nghĩa của tập bản đồ, và với chính nó, vì ánh xạ chuyển từ nó sang chính nó là ánh xạ đồng nhất. Vậy $\mathcal{A} \subseteq \overline{\mathcal{A}}$, và các miền của $\overline{\mathcal{A}}$ phủ $M$. Hai bản đồ của $\overline{\mathcal{A}}$ tương thích với nhau theo @lem:smf-compatible-pair. Vậy $\overline{\mathcal{A}}$ là một tập bản đồ trơn.

Nó là cực đại. Cho $(U, \varphi)$ là một bản đồ tương thích với mỗi bản đồ của $\overline{\mathcal{A}}$. Khi đó nó tương thích với mỗi bản đồ của $\mathcal{A} \subseteq \overline{\mathcal{A}}$, nên nó nằm trong $\overline{\mathcal{A}}$. Nó là duy nhất. Cho $\mathcal{M}$ là một tập bản đồ tối đại với $\mathcal{A} \subseteq \mathcal{M}$. Mỗi bản đồ của $\mathcal{M}$ tương thích với mỗi bản đồ của $\mathcal{A}$, nên $\mathcal{M} \subseteq \overline{\mathcal{A}}$. Vì $\mathcal{M}$ cực đại và $\overline{\mathcal{A}}$ là một tập bản đồ, $\mathcal{M} = \overline{\mathcal{A}}$.

2. Giả sử $\mathcal{A} \cup \mathcal{B}$ là một tập bản đồ trơn. Tập bản đồ tối đại của nó chứa $\mathcal{A}$ và $\mathcal{B}$, nên theo phần 1 nó bằng $\overline{\mathcal{A}}$ và bằng $\overline{\mathcal{B}}$. Ngược lại, giả sử $\overline{\mathcal{A}} = \overline{\mathcal{B}}$. Khi đó $\mathcal{A} \cup \mathcal{B}$ nằm trong tập bản đồ này, nên các bản đồ của nó tương thích từng đôi một, và các miền của chúng phủ $M$.
:::

::: definition def:smf-smooth-structure (Cấu trúc trơn)
Một **cấu trúc trơn** trên một đa tạp tôpô $M$ là một tập bản đồ trơn cực đại của $M$.
:::

::: lean def:smf-smooth-structure
:::

::: definition def:smf-smooth-manifold (Đa tạp trơn)
Một **đa tạp trơn** có số chiều $n$ là một $n$-đa tạp tôpô $M$ cùng với một cấu trúc trơn trên $M$.
:::

::: lean def:smf-smooth-manifold
:::

::: definition def:smf-chart (Bản đồ trơn)
Cho $M$ là một đa tạp trơn. Một **bản đồ trơn** của $M$ là một bản đồ nằm trong cấu trúc trơn của nó. Một **quả cầu tọa độ trơn** là miền $U$ của một bản đồ trơn $(U, \varphi)$ với $\varphi(U)$ là một quả cầu mở của $\mathbb{R}^n$.
:::

::: lean def:smf-chart
:::

Trong thực hành, ta không bao giờ viết ra một tập bản đồ tối đại. Nó quá lớn: chẳng hạn, nó chứa thu hẹp của mỗi bản đồ trơn trên mỗi tập con mở của miền của nó. Ta cho một tập bản đồ trơn, và @thm:smf-maximal-atlas biến nó thành một cấu trúc trơn. Vậy $S^2$ với hai bản đồ chiếu nổi là một đa tạp trơn. Khi nói “một bản đồ trơn của $S^2$”, ta muốn nói một bản đồ bất kỳ tương thích với hai bản đồ này. Mỗi điểm của một đa tạp trơn nằm trong một quả cầu tọa độ trơn, vì ta có thể thu hẹp một bản đồ trơn trên một quả cầu quanh $\varphi(p)$ trong $\varphi(U)$.

Từ nay trở đi, một đa tạp có nghĩa là một đa tạp trơn, và một bản đồ của một đa tạp có nghĩa là một bản đồ trơn, trừ khi ta nói khác đi.

## Hai cấu trúc trên đường thẳng

::: proposition prop:smf-cube-root (Bản đồ $t^3$) {lean="none: thư viện này chưa phát biểu kết quả này"}
Các ánh xạ $\varphi(t) = t$ và $\psi(t) = t^3$ là các bản đồ của $\mathbb{R}$ với miền $\mathbb{R}$. Mỗi bản đồ tự nó là một tập bản đồ trơn, và hai bản đồ không tương thích trơn. Vậy chúng cho hai cấu trúc trơn khác nhau trên $\mathbb{R}$.
:::

::: proof
Ánh xạ $\psi$ là một song ánh liên tục của $\mathbb{R}$ với nghịch đảo liên tục $t \mapsto t^{1/3}$, nên nó là một phép đồng phôi, và $(\mathbb{R}, \psi)$ là một bản đồ. Một tập bản đồ chỉ có một bản đồ là một tập bản đồ trơn, vì ánh xạ chuyển từ một bản đồ sang chính nó là ánh xạ đồng nhất. Ánh xạ chuyển $\varphi \circ \psi^{-1}(t) = t^{1/3}$ có tỉ sai phân $h^{1/3}/h = h^{-2/3}$ tại $0$, không bị chặn khi $h \to 0$. Vậy nó không khả vi tại $0$, và hai bản đồ không tương thích. Theo @thm:smf-maximal-atlas, hai tập bản đồ tối đại là khác nhau.
:::

@fig:smf-cube-root cho thấy hai ánh xạ chuyển. Hàm căn bậc ba có tiếp tuyến thẳng đứng tại $0$. Hai cấu trúc là hai tập bản đồ khác nhau. Chương 2 chứng minh rằng ánh xạ $t \mapsto t^{1/3}$ là một vi phôi từ $\mathbb{R}$ với bản đồ $\psi$ sang $\mathbb{R}$ với bản đồ $\varphi$, nên hai đa tạp là như nhau sai khác một vi phôi.

::: figure fig:smf-cube-root {fig=g4-smf-cube-root width=0.8}
Các ánh xạ chuyển của các bản đồ $\varphi(t) = t$ và $\psi(t) = t^3$ của $\mathbb{R}$. (a) $\psi \circ \varphi^{-1}(t) = t^3$ trơn. (b) $\varphi \circ \psi^{-1}(t) = t^{1/3}$ có tiếp tuyến thẳng đứng tại $0$, nên nó không trơn.
:::

Đường thẳng có hai gốc cho cùng bài học dưới một dạng khác.

::: proposition prop:smf-two-origins (Đường thẳng có hai gốc có một tập bản đồ trơn) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $L$ là đường thẳng có hai gốc, với các bản đồ $\varphi_i \colon U_i \to \mathbb{R}$ đưa $0_i$ tới $0$ và mỗi điểm $x$ khác tới $x$. Hai bản đồ này tạo thành một tập bản đồ trơn, và $L$ đếm được thứ hai và không Hausdorff.
:::

::: proof
Phần chung $U_1 \cap U_2$ là $L$ bỏ đi cả hai gốc, và $\varphi_1(U_1 \cap U_2) = \mathbb{R} \setminus \{ 0 \}$. Ánh xạ chuyển $\varphi_2 \circ \varphi_1^{-1}$ là ánh xạ đồng nhất của $\mathbb{R} \setminus \{ 0 \}$, vốn trơn. Hai khẳng định còn lại là @prop:spq-two-origins và các nhận xét của @sec:smf-charts.
:::

Vậy các ánh xạ chuyển trơn không làm một không gian trở thành Hausdorff. Đây là lý do định nghĩa đa tạp trơn xuất phát từ một đa tạp tôpô.

## Bổ đề bản đồ

Thường ta có một tập hợp với các ánh xạ tọa độ tự nhiên mà chưa có tôpô. Định lý tiếp theo dựng tôpô và cấu trúc trơn trong một bước. @sec:smf-projective dùng nó cho các đa tạp Grassmann.

::: theorem thm:smf-chart-lemma (Bổ đề bản đồ cho đa tạp trơn) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $M$ là một tập hợp, và cho $\{ U_\alpha \}$ là một họ các tập con của $M$ với các ánh xạ $\varphi_\alpha \colon U_\alpha \to \mathbb{R}^n$. Giả sử:

1. mỗi $\varphi_\alpha$ là đơn ánh, và $\varphi_\alpha(U_\alpha)$ mở trong $\mathbb{R}^n$;
2. với mọi $\alpha$ và $\beta$, tập $\varphi_\alpha(U_\alpha \cap U_\beta)$ mở trong $\mathbb{R}^n$;
3. khi $U_\alpha \cap U_\beta \ne \emptyset$, ánh xạ $\varphi_\beta \circ \varphi_\alpha^{-1} \colon \varphi_\alpha(U_\alpha \cap U_\beta) \to \varphi_\beta(U_\alpha \cap U_\beta)$ trơn;
4. đếm được tập $U_\alpha$ phủ $M$;
5. với $p \ne q$ trong $M$, có một $U_\alpha$ chứa cả $p$ và $q$, hoặc có các tập rời nhau $U_\alpha \ni p$ và $U_\beta \ni q$.

Khi đó $M$ có đúng một tôpô trong đó mỗi $U_\alpha$ là mở và mỗi $\varphi_\alpha$ là một phép đồng phôi lên ảnh của nó. Với tôpô này, $M$ là một $n$-đa tạp tôpô, và $\{ (U_\alpha, \varphi_\alpha) \}$ là một tập bản đồ trơn của $M$.
:::

::: proof
Cho $\mathcal{B}$ là họ các tập $\varphi_\alpha^{-1}(V)$ với $V$ mở trong $\mathbb{R}^n$. Ta chứng minh rằng $\mathcal{B}$ là một cơ sở của một tôpô. Các tập của nó phủ $M$, vì các tập $U_\alpha = \varphi_\alpha^{-1}(\varphi_\alpha(U_\alpha))$ cũng phủ. Với hai tập của nó,
$$ \varphi_\alpha^{-1}(V) \cap \varphi_\beta^{-1}(W) = \varphi_\alpha^{-1}\Big( V \cap (\varphi_\beta \circ \varphi_\alpha^{-1})^{-1}(W) \Big) , $$
trong đó $\varphi_\beta \circ \varphi_\alpha^{-1}$ là ánh xạ trên $\varphi_\alpha(U_\alpha \cap U_\beta)$ của điều kiện 3. Ánh xạ này liên tục trên một tập mở, theo các điều kiện 2 và 3, nên nghịch ảnh của $W$ mở trong $\mathbb{R}^n$. Vậy giao nằm trong $\mathcal{B}$, và $\mathcal{B}$ là một cơ sở.

Trong tôpô này, mỗi $U_\alpha$ là mở. Ánh xạ $\varphi_\alpha$ liên tục trên $U_\alpha$, vì $\varphi_\alpha^{-1}(V)$ là một tập cơ sở. Nó là ánh xạ mở, vì công thức trên với $V = \varphi_\alpha(U_\alpha)$ cho thấy $\varphi_\alpha$ đưa $U_\alpha \cap \varphi_\beta^{-1}(W)$ lên một tập mở. Vậy $\varphi_\alpha$ là một phép đồng phôi lên ảnh mở của nó. Trong một tôpô bất kỳ có hai tính chất này, mỗi tập của $\mathcal{B}$ là mở, và mỗi tập mở $O$ là hợp của các tập $O \cap U_\alpha = \varphi_\alpha^{-1}(\varphi_\alpha(O \cap U_\alpha))$, vốn nằm trong $\mathcal{B}$. Vậy tôpô là duy nhất.

Còn lại phải kiểm tra các điều kiện của một đa tạp. $M$ là Euclid địa phương, nhờ các bản đồ. Nó Hausdorff: hai điểm cùng nằm trong một $U_\alpha$ có các lân cận rời nhau trong $U_\alpha$, vốn đồng phôi với một tập mở của $\mathbb{R}^n$, và hai điểm nằm trong các tập rời nhau $U_\alpha$ và $U_\beta$ được tách bởi chính các tập đó. Nó đếm được thứ hai: mỗi $U_\alpha$ có một cơ sở đếm được, vì nó đồng phôi với một tập mở của $\mathbb{R}^n$, và đếm được tập $U_\alpha$ phủ $M$. Cuối cùng, các bản đồ tương thích trơn theo điều kiện 3.
:::

Trên đường thẳng có hai gốc, điều kiện 5 không thỏa với các điểm $0_1$ và $0_2$.

## Kiểm tra một tập bản đồ bằng máy tính

Một phép thử tập bản đồ bằng máy tính tìm ra lỗi rất nhanh, chẳng hạn một dấu sai trong một bản đồ hay một miền sai. Gói `examples/G4/atlas` mô tả một bản đồ của $S^2$ bằng bốn hàm: một phép thử cho các điểm của miền, ánh xạ $\varphi$, nghịch đảo $\varphi^{-1}$, và một phép thử cho các điểm của ảnh.

::: algorithm alg:smf-transition (Kiểm tra các ánh xạ chuyển của một tập bản đồ)
Đầu vào: hai bản đồ $(U, \varphi)$ và $(V, \psi)$ của $S^2$, một hình vuông $[-L, L]^2$, một cỡ lưới $n$ và một lề $m > 0$.

1. Với mỗi điểm $\mathbf{u}$ của lưới $n \times n$ trong $[-L, L]^2$, kiểm tra xem $\mathbf{u}$ và tám điểm cách nó một khoảng $m$ có nằm trong $\varphi(U \cap V)$ không. Nếu không, chuyển sang điểm tiếp theo.
2. Tính $p = \varphi^{-1}(\mathbf{u})$, và ghi lại $\lVert \varphi(p) - \mathbf{u} \rVert$.
3. Tính ma trận Jacobi của $\psi \circ \varphi^{-1}$ tại $\mathbf{u}$ bằng sai phân trung tâm với bước $h = 10^{-6}$, và ghi lại giá trị tuyệt đối của định thức của nó.
4. Trả về số điểm đã kiểm tra, sai số lớn nhất của bước 2 và định thức nhỏ nhất của bước 3.
:::

```go file=examples/G4/atlas/atlas.go region=transition
// Transition returns the transition map from chart a to chart b, u -> b.Phi(a.Inv(u)), and reports whether u lies
// in the image under a of the overlap of the two domains.
func Transition(a, b Chart, u Vec2) (Vec2, bool) {
    if !a.Image(u) {
        return Vec2{}, false
    }
    p := a.Inv(u)
    if !a.In(p) || !b.In(p) {
        return Vec2{}, false
    }
    return b.Phi(p), true
}

// Jacobian returns the 2 by 2 Jacobian matrix of the transition from a to b at u, by central differences with the
// step h, and its determinant.
func Jacobian(a, b Chart, u Vec2, h float64) (j [2][2]float64, det float64) {
    for c := 0; c < 2; c++ {
        up, um := u, u
        up[c] += h
        um[c] -= h
        fp, _ := Transition(a, b, up)
        fm, _ := Transition(a, b, um)
        for r := 0; r < 2; r++ {
            j[r][c] = (fp[r] - fm[r]) / (2 * h)
        }
    }
    return j, j[0][0]*j[1][1] - j[0][1]*j[1][0]
}

// Report is the result of a test of one transition map.
type Report struct {
    From, To   string
    Samples    int     // the sample points that lie in the overlap
    MaxRoundup float64 // the largest |a.Phi(a.Inv(u)) - u|
    MinAbsDet  float64 // the smallest |det| of the Jacobian at the samples
}

// Check evaluates the transition map from a to b at the n by n points of the grid [-L, L]^2 that lie in the image of
// the overlap, at a distance at least margin from the edge of that image. It checks that a.Inv is a right inverse of
// a.Phi there, and records the smallest |det| of the Jacobian of the transition map.
func Check(a, b Chart, n int, L, margin float64) Report {
    rep := Report{From: a.Name, To: b.Name, MinAbsDet: math.Inf(1)}
    for i := 0; i < n; i++ {
        for k := 0; k < n; k++ {
            u := Vec2{-L + 2*L*(float64(i)+0.5)/float64(n), -L + 2*L*(float64(k)+0.5)/float64(n)}
            if !inside(a, b, u, margin) {
                continue
            }
            rep.Samples++
            back := a.Phi(a.Inv(u))
            rep.MaxRoundup = math.Max(rep.MaxRoundup, math.Hypot(back[0]-u[0], back[1]-u[1]))
            _, det := Jacobian(a, b, u, 1e-6)
            rep.MinAbsDet = math.Min(rep.MinAbsDet, math.Abs(det))
        }
    }
    return rep
}

// inside reports whether the disc of radius margin about u lies in the image of the overlap, tested at its centre
// and eight points of its edge.
func inside(a, b Chart, u Vec2, margin float64) bool {
    if _, ok := Transition(a, b, u); !ok {
        return false
    }
    for k := 0; k < 8; k++ {
        t := float64(k) * math.Pi / 4
        if _, ok := Transition(a, b, Vec2{u[0] + margin*math.Cos(t), u[1] + margin*math.Sin(t)}); !ok {
            return false
        }
    }
    return true
}
```

Với hai bản đồ chiếu nổi, phép thử khớp với @prop:smf-stereographic-transition tại 1000 điểm ngẫu nhiên. Bảng dưới cho bốn trong các ma trận Jacobi. Mỗi ma trận là một bội của một phép phản xạ, vì $\iota$ giữ nguyên góc và đảo hướng.

| $\mathbf{u}$ | Ma trận Jacobi của $\varphi_S \circ \varphi_N^{-1}$ | định thức |
| --- | --- | --- |
| $(1, 0)$ | $\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$ | $-1$ |
| $(2, 0)$ | $\begin{pmatrix} -1/4 & 0 \\ 0 & 1/4 \end{pmatrix}$ | $-1/16$ |
| $(1, 1)$ | $\begin{pmatrix} 0 & -1/2 \\ -1/2 & 0 \end{pmatrix}$ | $-1/4$ |
| $(1/2, 0)$ | $\begin{pmatrix} -4 & 0 \\ 0 & 4 \end{pmatrix}$ | $-16$ |

Một định thức nhỏ báo trước một điểm mà tại đó một ánh xạ chuyển có thể không còn là vi phôi. Một phép thử tại các điểm lưới không chứng minh được tính trơn, vì một lưới có thể bỏ sót điểm xấu duy nhất của một ánh xạ như $t^{1/3}$.

::: check chk:smf-atlases
1. Tìm ánh xạ chuyển $\varphi_S \circ \varphi_N^{-1}$ tại $\mathbf{u} = (3, 4)$, và định thức Jacobi tại đó.
2. $\psi(t) = t^3 + t$ có tương thích trơn với bản đồ đồng nhất của $\mathbb{R}$ không?
3. Cho $\mathcal{A}$ là tập bản đồ $\{ (\mathbb{R}, t \mapsto t) \}$ của $\mathbb{R}$. Bản đồ $(0, \infty) \to \mathbb{R}$, $t \mapsto \log t$, có nằm trong tập bản đồ tối đại của $\mathcal{A}$ không?
:::
