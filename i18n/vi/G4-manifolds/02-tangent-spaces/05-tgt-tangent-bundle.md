---
title: Phân thớ tiếp xúc
source: content/G4-manifolds/02-tangent-spaces/05-tgt-tangent-bundle.md
source_hash: "553e1fde"
translator: agent
reviewed_by: ""
---

Mỗi điểm của $M$ có không gian tiếp xúc riêng của nó. Một trường vectơ, chủ đề của Chương 5, chọn một vectơ tiếp xúc tại mỗi điểm, và ta muốn nói khi nào việc chọn đó là trơn. Để làm điều này, ta gom tất cả các không gian tiếp xúc thành một đa tạp, gọi là phân thớ tiếp xúc.

## Tập hợp và các bản đồ của nó

::: definition def:tgt-tangent-bundle (Phân thớ tiếp xúc)
**Phân thớ tiếp xúc** của một đa tạp trơn $M$ là hợp rời của các không gian tiếp xúc của nó,
$$ TM = \bigsqcup_{p \in M} T_pM = \{ (p, v) : p \in M , \ v \in T_pM \} , $$
với phép chiếu $\pi \colon TM \to M$, $\pi(p, v) = p$. Thớ $\pi^{-1}(p)$ là không gian tiếp xúc $T_pM$.
:::

::: lean def:tgt-tangent-bundle
:::

Ta thường viết $v$ thay cho $(p, v)$ khi $p$ đã rõ. Một bản đồ cho tọa độ trên phần của $TM$ nằm phía trên nó. Cho $(U, \varphi) = (x^i)$ là một bản đồ trơn của $M$. Mỗi $v \in T_pM$ với $p \in U$ có các thành phần $v^i = v(x^i)$ của @eq:tgt-components. Định nghĩa
$$ \tilde{\varphi} \colon \pi^{-1}(U) \to \varphi(U) \times \mathbb{R}^n , \qquad \tilde{\varphi}\Big( p, \sum_{i=1}^n v^i \frac{\partial}{\partial x^i}\Big|_p \Big) = \big( x^1(p), \dots, x^n(p), v^1, \dots, v^n \big) . $$ {#eq:tgt-natural-chart}
Đây là bản đồ tự nhiên của $TM$ ứng với bản đồ $(U, \varphi)$. Nó là một song ánh, vì các vectơ tiếp xúc tọa độ tạo thành một cơ sở của mỗi $T_pM$.

::: theorem thm:tgt-tangent-bundle (Phân thớ tiếp xúc là một đa tạp)
Cho $M$ là một đa tạp trơn $n$ chiều. Khi đó $TM$ có đúng một tôpô và một cấu trúc trơn mà trong đó các bản đồ tự nhiên @eq:tgt-natural-chart là các bản đồ trơn. Với chúng, $TM$ là một đa tạp trơn có số chiều $2n$, và $\pi \colon TM \to M$ trơn.
:::

::: proof
Ta kiểm tra các điều kiện của bổ đề bản đồ (@thm:smf-chart-lemma) cho các bản đồ tự nhiên của mọi bản đồ trơn của $M$.

1. Mỗi $\tilde{\varphi}$ là đơn ánh, với ảnh mở $\varphi(U) \times \mathbb{R}^n$ trong $\mathbb{R}^{2n}$.
2. Với hai bản đồ, $\tilde{\varphi}\big( \pi^{-1}(U) \cap \pi^{-1}(V) \big) = \varphi(U \cap V) \times \mathbb{R}^n$, là một tập mở.
3. Cho $\tau = \psi \circ \varphi^{-1}$ là ánh xạ chuyển của hai bản đồ $(x^i)$ và $(\tilde{x}^j)$. Theo @eq:tgt-change-components, các thành phần thay đổi theo ma trận Jacobi của $\tau$, nên
$$ \tilde{\psi} \circ \tilde{\varphi}^{-1}(\mathbf{x}, \mathbf{v}) = \big( \tau(\mathbf{x}), \, D\tau(\mathbf{x}) \mathbf{v} \big) . $$ {#eq:tgt-bundle-transition}
Các phần tử của $D\tau(\mathbf{x})$ trơn theo $\mathbf{x}$, nên ánh xạ này trơn.
4. $M$ được phủ bởi một họ đếm được các miền bản đồ, vì nó đếm được thứ hai, và các nghịch ảnh của chúng phủ $TM$.
5. Cho $\xi \ne \eta$ trong $TM$. Nếu $\pi(\xi) = \pi(\eta)$ thì có một miền bản đồ chứa cả hai. Nếu không, vì $M$ Hausdorff nên $\pi(\xi)$ và $\pi(\eta)$ nằm trong hai miền bản đồ rời nhau $U$ và $V$, và khi đó $\pi^{-1}(U)$ và $\pi^{-1}(V)$ rời nhau.

Vậy $TM$ là một đa tạp tôpô $2n$ chiều, và các bản đồ tự nhiên tạo thành một tập bản đồ trơn. Trong bản đồ tự nhiên và $\varphi$, biểu diễn địa phương của $\pi$ là $(\mathbf{x}, \mathbf{v}) \mapsto \mathbf{x}$, một ánh xạ trơn.
:::

::: lean thm:tgt-tangent-bundle
:::

Ánh xạ chuyển @eq:tgt-bundle-transition tuyến tính trên mỗi thớ. Nó dời điểm gốc theo $\tau$ và dời vectơ theo ma trận $D\tau(\mathbf{x})$. Đây là khuôn mẫu của một phân thớ vectơ, khái niệm mà Chương 6 định nghĩa tổng quát.

Với một tập mở $U \subseteq \mathbb{R}^n$, bản đồ đồng nhất cho một bản đồ tự nhiên, và $TU = U \times \mathbb{R}^n$. Một điểm của $TU$ là một điểm gốc cùng với một mũi tên đặt tại đó.

## Đường tròn và mặt cầu

::: example ex:tgt-circle-bundle (Phân thớ tiếp xúc của đường tròn)
$TS^1$ vi phôi với mặt trụ $S^1 \times \mathbb{R}$. Với $p = (\cos\theta, \sin\theta)$, cho $\partial_\theta|_p$ là vận tốc tại $0$ của đường cong $t \mapsto (\cos(\theta + t), \sin(\theta + t))$. Nó không phụ thuộc vào cách chọn $\theta$. Trong một bản đồ góc, tức là ánh xạ ngược của $\theta \mapsto (\cos\theta, \sin\theta)$ trên một khoảng mở có độ dài nhỏ hơn $2\pi$, vectơ này là vectơ tiếp xúc tọa độ $\partial/\partial\theta$. Định nghĩa
$$ F \colon S^1 \times \mathbb{R} \to TS^1 , \qquad F(p, t) = \big( p, \, t \, \partial_\theta|_p \big) . $$
Trong một bản đồ góc trên $S^1$ và bản đồ tự nhiên của nó trên $TS^1$, biểu diễn địa phương của $F$ là $(\theta, t) \mapsto (\theta, t)$. Vậy $F$ và ánh xạ ngược của nó trơn, và $F$ là một vi phôi.
:::

@fig:tgt-tangent-bundle cho thấy hình ảnh này. Các tiếp tuyến của đường tròn trong mặt phẳng cắt nhau. Trong $TS^1$ chúng rời nhau, và khi dựng đứng mỗi tiếp tuyến tại điểm của nó, chúng trở thành các đường sinh của một mặt trụ.

::: figure fig:tgt-tangent-bundle {fig=g4-tgt-tangent-bundle width=1.0}
Phân thớ tiếp xúc của đường tròn. (a) Đường tròn trong mặt phẳng với các tiếp tuyến tại mười hai điểm, mỗi tiếp tuyến được đánh dấu bằng vectơ $\partial_\theta$; các tiếp tuyến cắt nhau trong mặt phẳng. (b) Cũng các đường đó được dựng đứng, thành các thớ của $TS^1 = S^1 \times \mathbb{R}$. Các điểm của mỗi thớ mang các vectơ $t \, \partial_\theta$, ở độ cao $t$, và một trường vectơ được vẽ thành một đường cong trên mặt trụ.
:::

Với $S^2$ không có hình ảnh tích như vậy. Theo @prop:tgt-level-set, $TS^2$ là tập các cặp $(\mathbf{p}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3$ với $\lVert \mathbf{p} \rVert = 1$ và $\mathbf{p} \cdot \mathbf{v} = 0$, một đa tạp $4$ chiều trong $\mathbb{R}^6$. Một vi phôi $S^2 \times \mathbb{R}^2 \to TS^2$ tuyến tính trên các thớ sẽ cho hai trường vectơ trên $S^2$ độc lập tại mỗi điểm. Chương 10 chứng minh rằng mọi trường vectơ trên $S^2$ đều bằng không tại một điểm nào đó, nên không có ánh xạ như vậy. Phân thớ tiếp xúc của $S^2$ bị xoắn theo một cách mà phân thớ tiếp xúc của $S^1$ không bị.

## Vi phân toàn cục

Các vi phân của một ánh xạ trơn tại mọi điểm ghép lại với nhau.

::: proposition prop:tgt-global-differential (Vi phân toàn cục)
Cho $F \colon M \to N$ trơn. Ánh xạ $dF \colon TM \to TN$, $dF(p, v) = \big( F(p), dF_p(v) \big)$, trơn, và $d(G \circ F) = dG \circ dF$ với $G \colon N \to P$ trơn.
:::

::: proof
Trong các bản đồ tự nhiên, theo @eq:tgt-differential-coordinates, biểu diễn địa phương của $dF$ là
$$ (\mathbf{x}, \mathbf{v}) \mapsto \big( \hat{F}(\mathbf{x}), \, D\hat{F}(\mathbf{x}) \mathbf{v} \big) , $$
một ánh xạ trơn, vì các phần tử của $D\hat{F}(\mathbf{x})$ trơn. Quy tắc hợp thành là @thm:tgt-chain-rule tại mỗi điểm.
:::

::: lean prop:tgt-global-differential
:::

Chẳng hạn, vi phân của ánh xạ bao hàm $\iota \colon S^2 \to \mathbb{R}^3$ là ánh xạ $TS^2 \to T\mathbb{R}^3 = \mathbb{R}^3 \times \mathbb{R}^3$ biến $(\mathbf{p}, v)$ thành $(\mathbf{p}, d\iota_{\mathbf{p}}(v))$. Ảnh của nó là tập các cặp ở trên, và đây là nghĩa mà theo đó $TS^2$ là một tập của $\mathbb{R}^6$. Vi phân của một phép quay $A$ của $S^2$ là $(\mathbf{p}, \mathbf{v}) \mapsto (A\mathbf{p}, A\mathbf{v})$.

Phân thớ tiếp xúc của một đa tạp có số chiều $n$ có số chiều $2n$, và ta chỉ vẽ được nó khi $n = 1$. Với $n = 2$, ta vẽ một mặt phẳng tại mỗi điểm, như trong @fig:tgt-opening, và nhớ rằng các mặt phẳng này không gặp nhau trong $TM$.

::: check chk:tgt-tangent-bundle
1. Viết ánh xạ chuyển @eq:tgt-bundle-transition của $T\mathbb{R}^2$ cho bản đồ Descartes và bản đồ cực, tại điểm có $r = 2$, $\theta = 0$.
2. Lát cắt không $p \mapsto (p, 0)$ có phải là một ánh xạ trơn $M \to TM$ không? Dùng một bản đồ tự nhiên.
3. Số chiều của $T(TM)$ là bao nhiêu?
:::
