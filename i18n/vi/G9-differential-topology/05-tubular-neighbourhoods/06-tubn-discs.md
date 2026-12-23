---
title: "Mọi đĩa đều như nhau"
source: content/G9-differential-topology/05-tubular-neighbourhoods/06-tubn-discs.md
source_hash: "1019ae84"
translator: agent
reviewed_by: ""
---

Hãy cắt một đĩa ra khỏi một mặt cầu, ở gần cực bắc hoặc ở gần xích đạo, một đĩa nhỏ hoặc một đĩa có hình dạng kỳ lạ. Phần còn lại luôn luôn là một đĩa. Mục này chứng minh một khẳng định loại này cho mỗi đa tạp liên thông, rồi dùng nó để cộng các đa tạp.

Cho $D^n \subset \mathbb{R}^n$ là quả cầu đơn vị đóng. Một đĩa nhúng trong một đa tạp $M$ có số chiều $n$ là một phép nhúng trơn $f \colon D^n \to M$. Nếu $M$ có định hướng thì $f$ bảo toàn định hướng tại mọi điểm của $D^n$ hoặc không bảo toàn định hướng tại điểm nào.

## Định lý đĩa

::: lemma lem:tubn-gl (Đường đi của các ma trận) {lean="none: Mathlib không có phát biểu ở dạng này về các thành phần của nhóm tuyến tính tổng quát trên trường số thực"}
Cho $n \geq 1$. Với mỗi ma trận thực khả nghịch $L$ kích thước $n \times n$ có một đường đi trơn gồm các ma trận khả nghịch từ $L$ đến $I$ nếu $\det L > 0$, và đến $R = \operatorname{diag}(-1, 1, \dots, 1)$ nếu $\det L < 0$.
:::

::: proof
Cộng $c$ lần một hàng vào một hàng khác chính là nhân với một ma trận sơ cấp. Cùng ma trận đó với $tc$ thay cho $c$ cho một đường đi đến ma trận đơn vị. Bằng các bước như vậy, phép khử Gauss biến $L$ thành một ma trận đường chéo. Một đường đi gồm các ma trận đường chéo biến các phần tử thành $\pm 1$. Hai phần tử $-1$ trở thành $1$ nhờ một phép quay góc $\pi$ trong mặt phẳng của chúng. Vậy còn lại nhiều nhất một phần tử $-1$, và một phép quay góc $\pi/2$ trong một mặt phẳng đưa nó về vị trí đầu tiên. Định thức giữ nguyên dấu. Hãy nối các đoạn với nhau bằng hàm bậc thang trơn $h$, và đường đi thu được là trơn.
:::

::: theorem thm:tubn-disc (Định lý đĩa) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $M$ là một đa tạp liên thông không có biên, có số chiều $n \geq 1$, và cho $f_0, f_1 \colon D^n \to M$ là các phép nhúng trơn.

1. Nếu $M$ định hướng được, giả sử rằng với một định hướng của $M$, cả hai ánh xạ bảo toàn định hướng hoặc cả hai đảo ngược định hướng. Khi đó có một phép đẳng luân $\Phi$ của không gian bao quanh $M$ có giá compact và $\Phi_1 \circ f_0 = f_1$.
2. Nếu $M$ không định hướng được, một $\Phi$ như thế tồn tại mà không cần điều kiện nào.

Với một đa tạp liên thông $X$ có biên, điều tương tự đúng cho các đĩa trong $X \setminus \partial X$.
:::

Đây là **định lý đĩa**. Khi $n = 0$, đa tạp là một điểm, và không có gì phải chứng minh.

::: proof
*Bước 1: di chuyển các tâm.* Cho $\widetilde{M}$ là phủ kép định hướng của @def:stk-orientation-cover. Các điểm của nó là các cặp $(p, o)$ với một định hướng $o$ của $T_pM$. Một phép đẳng luân $\Phi$ của không gian bao quanh đưa một cặp như thế đến $(\Phi_1(p), d\Phi_1(o))$. Ta gọi hai cặp là tương đương nếu có một phép đẳng luân của không gian bao quanh có giá compact đưa cặp này đến cặp kia.

Mỗi lớp tương đương là một tập mở. Cho trước $(p, o)$, và cho $\psi$ là một bản đồ từ một lân cận $O$ của $p$ lên $\mathbb{R}^n$, dương đối với $o$. Với mỗi $q \in O$ có một phép đẳng luân $\Phi$ của không gian bao quanh có giá compact nằm trong $O$ và $\Phi_1(p) = q$ (@lem:oint-move-points cho đa tạp $O$). Định thức của $d(\Phi_t)$ trong bản đồ $\psi$ không bao giờ bằng $0$, và nó bằng $1$ khi $t = 0$. Vậy $d\Phi_1$ biến $o$ thành định hướng của $T_qM$ mà $\psi$ là dương đối với nó. Các cặp này tạo thành một lân cận của $(p, o)$ trong $\widetilde{M}$.

Các lớp là các tập mở và rời nhau, nên mỗi lớp cũng là tập đóng, và là một hợp của các thành phần của $\widetilde{M}$. Với $i = 0, 1$, gọi $o_i$ là ảnh của định hướng chuẩn của $\mathbb{R}^n$ qua $d(f_i)_{\mathbf{0}}$. Nếu $M$ không định hướng được thì $\widetilde{M}$ liên thông, nên $(f_0(\mathbf{0}), o_0)$ và $(f_1(\mathbf{0}), o_1)$ tương đương. Nếu $M$ có một định hướng thì các cặp ứng với định hướng này tạo thành một bản sao của đa tạp liên thông $M$, và các cặp ứng với định hướng ngược lại cũng vậy. Theo giả thiết, cả hai cặp nằm trong cùng một bản sao, nên chúng tương đương. Do đó, sau một phép đẳng luân của không gian bao quanh, ta có thể giả sử $f_0(\mathbf{0}) = f_1(\mathbf{0}) = p$ và $o_0 = o_1$.

*Bước 2: làm cho các đĩa trở thành tuyến tính.* Cho $\psi$ là một bản đồ từ một lân cận của $p$ lên $\mathbb{R}^n$ với $\psi(p) = \mathbf{0}$, dương đối với $o_0$. Khi $r > 0$ nhỏ, ảnh $f_i(rD^n)$ nằm trong miền xác định của $\psi$. Các ánh xạ $x \mapsto f_i(sx)$ với $s$ đi từ $1$ đến $r$ là một phép đẳng luân. Ánh xạ $g(x) = \psi(f_i(rx))$ là một phép nhúng từ $D^n$ vào $\mathbb{R}^n$ với $g(\mathbf{0}) = \mathbf{0}$. Như trong @lem:tubn-microscope, với $S = \{\mathbf{0}\}$, các ánh xạ $\tfrac1t g(tx)$ là một phép đẳng luân từ $g$ đến ánh xạ tuyến tính $L = dg_{\mathbf{0}}$. Theo cách chọn $\psi$, ta có $\det L > 0$, và @lem:tubn-gl cho một phép đẳng luân từ $L$ đến ánh xạ đồng nhất. Vậy $f_i$ đẳng luân với $\psi^{-1}|_{D^n}$ khi $i = 0$ và khi $i = 1$.

*Bước 3.* Do đó $f_0$ và $f_1$ đẳng luân với nhau. Theo @thm:tubn-isotopy-extension, có một phép đẳng luân của không gian bao quanh với $\Phi_1 \circ f_0 = f_1$.

*Khi có biên.* Nếu $X$ liên thông thì đa tạp $X \setminus \partial X$ cũng liên thông, vì có thể đẩy một đường đi trong $X$ vào phần trong dọc theo một vành cổ. Hãy áp dụng định lý cho đa tạp này, và mở rộng $\Phi$ bằng ánh xạ đồng nhất.
:::

Nếu $M$ định hướng được thì điều kiện là cần thiết, vì một phép đẳng luân của không gian bao quanh bảo toàn mỗi định hướng. Trên một dải Möbius bạn có thể thấy phần 2: hãy di chuyển một đĩa nhỏ có vẽ một mũi tên một vòng dọc theo lõi. Đĩa trở lại chỗ cũ, và định hướng của nó bị đảo ngược.

::: corollary cor:tubn-disc-complement (Bỏ đi một đĩa) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $M$ là một đa tạp liên thông không có biên, có số chiều $n \geq 1$. Đa tạp $M \setminus f(\operatorname{int} D^n)$ không phụ thuộc vào phép nhúng $f \colon D^n \to M$, sai khác một vi phôi.
:::

::: proof
Ảnh của $f$ cũng là ảnh của $f \circ R$, một phép nhúng có định hướng ngược lại. Vậy ta có thể chọn định hướng của $f_1$ như trong định lý.
:::

Với $M = S^n$, hãy lấy một nửa mặt cầu làm ảnh của $f$. Phần còn lại là nửa mặt cầu kia. Vậy phần bù của phần trong của mỗi đĩa nhúng có số chiều $n$ trong $S^n$ đều vi phôi với $D^n$.

## Tổng liên thông

Cho $M$ và $N$ là hai đa tạp liên thông có định hướng, không có biên, có số chiều $n$. Hãy cắt một đĩa ra khỏi mỗi đa tạp, và dán hai mặt cầu biên với nhau. @fig:tubn-sum cho thấy điều này với hai mặt.

::: figure fig:tubn-sum {fig=g9-tubn-sum width=1.0}
Tổng liên thông của hai mặt. (a) Hai mặt xuyến, mỗi mặt bỏ đi một đĩa mở. (b) Hai đường tròn biên được dán với nhau, và cùng với các vành cổ của chúng, chúng tạo thành một ống. Các đường tròn màu cam là các đầu ngoài của hai vành cổ. Kết quả có giống $2$.
:::

::: definition def:tubn-connected-sum (Tổng liên thông của các đa tạp trơn) {lean="none: Mathlib không có phép dán các đa tạp theo biên"}
Cho $n \geq 2$, và cho $M$ và $N$ là hai đa tạp liên thông có định hướng, không có biên, có số chiều $n$. Cho $f \colon D^n \to M$ là một phép nhúng bảo toàn định hướng, và $g \colon D^n \to N$ là một phép nhúng đảo ngược định hướng. **Tổng liên thông của các đa tạp trơn** $M$ và $N$ là
$$ M \# N = \bigl( M \setminus f(\operatorname{int} D^n) \bigr) \cup_\varphi \bigl( N \setminus g(\operatorname{int} D^n) \bigr) , \qquad \varphi = g \circ f^{-1} \colon f(S^{n-1}) \to g(S^{n-1}) . $$ {#eq:tubn-connected-sum}
:::

Các định hướng khớp với nhau. Mặt cầu $f(S^{n-1})$ có một định hướng khi xem là biên của $f(D^n)$ và có định hướng ngược lại khi xem là biên của $M \setminus f(\operatorname{int} D^n)$, và điều tương tự đúng với $g$. Vậy trên biên của hai mảnh, $f$ đảo ngược còn $g$ bảo toàn định hướng của $S^{n-1}$. Khi đó $\varphi$ đảo ngược các định hướng biên. Theo phần 4 của @prop:tubn-gluing, $M \# N$ có một định hướng trùng với định hướng của $M$ và của $N$ trên hai mảnh.

::: theorem thm:tubn-connected-sum (Tổng liên thông được xác định tốt) {lean="none: Mathlib không có phép dán các đa tạp theo biên"}
Cho $n \geq 2$, và cho $M$, $N$ và $P$ là các đa tạp liên thông có định hướng, không có biên, có số chiều $n$. Mọi vi phôi dưới đây đều bảo toàn định hướng.

1. Sai khác một vi phôi, $M \# N$ không phụ thuộc vào $f$, vào $g$ và vào các vành cổ. Nó liên thông.
2. $M \# N \cong N \# M$.
3. $(M \# N) \# P \cong M \# (N \# P)$.
4. $M \# S^n \cong M$.
:::

::: proof
*Phần 1.* Cho $f'$ và $g'$ là các phép nhúng khác. Theo @thm:tubn-disc, có một vi phôi $\alpha$ của $M$ và một vi phôi $\beta$ của $N$ với $\alpha \circ f = f'$ và $\beta \circ g = g'$. Vậy $\alpha$ biến $M \setminus f(\operatorname{int} D^n)$ thành $M \setminus f'(\operatorname{int} D^n)$, và $\beta$ cũng làm như thế trong $N$. Hơn nữa, $\varphi' \circ \alpha = g' \circ f'^{-1} \circ \alpha = g' \circ f^{-1} = \beta \circ \varphi$ trên $f(S^{n-1})$. Phần 2 của @prop:tubn-isotopic-gluing cho một vi phôi của hai tổng, và nó bảo toàn định hướng vì $\alpha$ và $\beta$ bảo toàn định hướng. Với các vành cổ, hãy dùng phần 3 của @prop:tubn-gluing, trong đó ánh xạ cũng bảo toàn định hướng. Theo @prop:trnv-complement, đa tạp $M$ bỏ đi điểm $f(\mathbf{0})$ là liên thông, và có thể đẩy đĩa thủng ra biên của nó. Vậy cả hai mảnh đều liên thông, và chúng gặp nhau.

*Phần 2.* Với $N \# M$, hãy dùng các phép nhúng $g \circ R$ vào $N$ và $f \circ R$ vào $M$, với phép phản xạ $R$. Chúng có các định hướng đúng như yêu cầu. Ánh xạ dán là $f \circ R \circ (g \circ R)^{-1} = \varphi^{-1}$. Vậy cả hai tổng là cùng một không gian.

*Phần 3.* Theo phần 1, ta có thể chọn đĩa của $M \# N$ được bỏ đi khi lấy tổng với $P$ nằm bên trong mảnh $N \setminus g(D^n)$. Tương tự, ta chọn đĩa của $N \# P$ dùng cho tổng với $M$ nằm bên trong phần của $N$. Khi đó cả hai vế là $N$ bỏ đi hai đĩa mở rời nhau, với $M$ và $P$, mỗi đa tạp bỏ đi một đĩa mở, được dán vào hai mặt cầu biên bằng cùng các ánh xạ.

*Phần 4.* Cho $\sigma$ là phép phản xạ của $S^n$ đổi chỗ hai nửa mặt cầu và giữ cố định xích đạo. Cho $g$ là một vi phôi từ $D^n$ lên nửa mặt cầu dưới và đảo ngược định hướng. Khi đó $g^+ = \sigma \circ g$ là một ánh xạ từ $D^n$ lên nửa mặt cầu trên, bảo toàn định hướng, và trùng với $g$ trên $S^{n-1}$. Đa tạp $M$ là hợp của $X_1 = M \setminus f(\operatorname{int} D^n)$ và $f(D^n)$. Theo @cor:tubn-cut, nó vi phôi với $X_1 \cup_{\mathrm{id}} f(D^n)$. Lấy ánh xạ đồng nhất của $X_1$ và $\beta = g^+ \circ f^{-1} \colon f(D^n) \to S^n \setminus g(\operatorname{int} D^n)$. Trên $f(S^{n-1})$ ta có $\varphi = g \circ f^{-1} = \beta$. Vậy phần 2 của @prop:tubn-isotopic-gluing nói rằng $X_1 \cup_{\mathrm{id}} f(D^n)$ và $M \# S^n$ vi phôi với nhau.
:::

*Hai phép kiểm tra trong số chiều thấp.* Khi $n = 2$, tổng của một mặt có giống $g$ và một mặt có giống $g'$ có giống $g + g'$. Khi $n = 1$, @eq:tubn-connected-sum vẫn có nghĩa với hai đường tròn, và nó cho một đường tròn: hai cung được dán ở cả hai đầu. Nhưng với $M = N = \mathbb{R}$ nó cho hai đường thẳng, vì một đường thẳng bỏ đi một khoảng mở có hai mảnh. Vì lý do này, định nghĩa đòi hỏi $n \geq 2$.

## Ảnh hưởng của các định hướng

Ta viết $-N$ cho $N$ với định hướng ngược lại. Hai tổng $M \# N$ và $M \# (-N)$ có thể là hai đa tạp khác nhau, kể cả khi ta bỏ qua các định hướng.

::: proposition prop:tubn-sum-homology (Đối đồng điều của một tổng liên thông) {lean="none: Mathlib không có phép dán các đa tạp theo biên"}
Cho $M$ và $N$ là hai đa tạp compact liên thông có định hướng, không có biên, có số chiều $n \geq 2$. Có các ánh xạ $c_M \colon M \# N \to M$ và $c_N \colon M \# N \to N$ có bậc $1$ sao cho
$$ H^k(M) \oplus H^k(N) \to H^k(M \# N) , \qquad (x, y) \mapsto c_M^*x + c_N^*y $$ {#eq:tubn-sum-cohomology}
là một đẳng cấu với $0 < k < n$. Nếu bậc của $x$ và bậc của $y$ dương thì $c_M^*x \smile c_N^*y = 0$. Nếu $n = 2m$ thì [[intersection-form|dạng giao]] của $M \# N$ là tổng trực giao của $Q_M$ và $Q_N$.
:::

::: proof
Cho $B$ là mối nối. Trên $M \setminus f(\operatorname{int} D^n)$, ở ngoài một vành cổ của biên của nó, cho $c_M$ là ánh xạ đồng nhất. Trên vành cổ, $c_M$ kéo giãn các đoạn theo hướng xuyên tâm ra khắp đĩa $f(D^n)$, sao cho $B$ đi đến $f(\mathbf{0})$. Mảnh kia cũng đi đến $f(\mathbf{0})$. Định nghĩa $c_N$ theo cùng cách. Khi đó $(c_M, c_N)$ là một ánh xạ từ $M \# N$ lên tổng nêm $M \vee N$, trong đó $f(\mathbf{0})$ và $g(\mathbf{0})$ là cùng một điểm. Nó biến $B$ thành điểm này và là đơn ánh ở ngoài $B$. Vậy nó là ánh xạ thương $M \# N \to (M \# N)/B \cong M \vee N$. Một giá trị chính quy của $c_M$ nằm ngoài $f(D^n)$ và ngoài vành cổ có đúng một nghịch ảnh, với dấu $+1$. Vậy $c_M$ có bậc $1$.

Mối nối có một vành cổ hai phía, nên cặp này là cặp tốt. Theo @prop:exc-good-pair-quotient và dãy khớp của cặp, ở dạng của nó cho đối đồng điều, dãy
$$ \tilde{H}^{k-1}(B) \to \tilde{H}^k(M \vee N) \to \tilde{H}^k(M \# N) \to \tilde{H}^k(B) $$ {#eq:tubn-sum-sequence}
là khớp. Ở đây $B$ là một mặt cầu có số chiều $n - 1$. Với $0 < k < n - 1$, cả hai đầu bằng $0$. Với $k = n - 1$, đầu bên trái bằng $0$, và dãy tiếp tục với
$$ H^{n-1}(M \# N) \to H^{n-1}(B) \cong \mathbb{Z} \to H^n(M \vee N) \cong \mathbb{Z}^2 \to H^n(M \# N) \cong \mathbb{Z} \to 0 . $$ {#eq:tubn-sum-top}
Hạt nhân của một đồng cấu từ $\mathbb{Z}^2$ lên $\mathbb{Z}$ đẳng cấu với $\mathbb{Z}$. Vậy ảnh của ánh xạ thứ hai là vô hạn, ánh xạ này là đơn ánh, và ánh xạ thứ nhất bằng $0$. Do đó @eq:tubn-sum-cohomology là một đẳng cấu với $0 < k < n$.

Tích $c_M^*x \smile c_N^*y$ đến từ một tích trên $M \vee N$, và các hạn chế của tích đó trên $M$ và trên $N$ là $x \smile 0$ và $0 \smile y$. Vậy nó bằng $0$. Với $x, x' \in H^m(M)$, bậc của $c_M$ cho
$$ \langle c_M^*x \smile c_M^*x', [M \# N] \rangle = \langle x \smile x', [M] \rangle . $$ {#eq:tubn-sum-form}
Điều tương tự đúng với $N$, và các tích hỗn hợp bằng $0$.
:::

::: example ex:tubn-forms (Ba đa tạp có số chiều 4)
Cho $x \in H^2(\mathbb{C}P^2)$ là một phần tử sinh. Với định hướng phức, $\langle x \smile x, [\mathbb{C}P^2] \rangle = 1$, và với định hướng ngược lại giá trị này là $-1$. Vậy @prop:tubn-sum-homology và tích chéo của $S^2 \times S^2$ (@prop:cup-cross-ring) cho các ma trận

| đa tạp | $\mathbb{C}P^2 \# \mathbb{C}P^2$ | $\mathbb{C}P^2 \# (-\mathbb{C}P^2)$ | $S^2 \times S^2$ |
| --- | --- | --- | --- |
| dạng giao | $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ | $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ | $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ |
| các giá trị $Q(a, a)$ | $u^2 + v^2$ | $u^2 - v^2$ | $2uv$ |

Cả ba đa tạp đều đơn liên: khi bỏ đi một quả cầu, nhóm cơ bản của một đa tạp có số chiều $4$ không đổi (@prop:trnv-complement), rồi ta áp dụng định lý Seifert-van Kampen. Cả ba có cùng các nhóm đối đồng điều. Dạng thứ nhất chỉ có các giá trị cùng một dấu, còn hai dạng kia có các giá trị thuộc cả hai dấu. Dạng thứ ba chỉ có các giá trị $Q(a, a)$ chẵn, còn dạng thứ hai có giá trị $1$. Một tương đương đồng luân bảo toàn dạng này sai khác một dấu, nên không có hai đa tạp nào trong ba đa tạp này tương đương đồng luân với nhau. Nói riêng, $M \# N$ và $M \# (-N)$ có thể khác nhau.
:::

Nếu một trong hai đa tạp không định hướng được thì lựa chọn này không còn. Cho $M$ là một đa tạp liên thông và không định hướng được, và cho $f$ và $g$ là các phép nhúng tùy ý. Việc thay $g$ bằng $g \circ R$ có cùng tác dụng lên $\varphi = g \circ f^{-1}$ như việc thay $f$ bằng $f \circ R$. Theo phần 2 của @thm:tubn-disc, việc này cho một đa tạp vi phôi với $M \# N$. Vậy $M \# N$ được xác định tốt mà không cần định hướng nếu $M$ hoặc $N$ không định hướng được, và chứng minh của các phần 2 đến 4 của @thm:tubn-connected-sum vẫn đúng. Trong phần 3, nếu $M$ không định hướng được còn $N$ và $P$ định hướng được thì trước hết hãy chọn các định hướng của $N$ và $P$.

::: example ex:tubn-rp2-sum (Hai mặt phẳng xạ ảnh)
Theo @prop:mint-one-sided, một ống đóng của một đường thẳng trong $\mathbb{R}P^2$ là một dải Möbius. Phần còn lại là một đĩa: trong các tọa độ $[x, y, z]$, đường thẳng $z = 0$ có ống đóng $z^2 \leq x^2 + y^2$, và phần bù của ống này là $x^2 + y^2 < z^2$. Vậy $\mathbb{R}P^2$ bỏ đi một đĩa mở là một dải Möbius đóng. Do đó $\mathbb{R}P^2 \# \mathbb{R}P^2$ gồm hai dải Möbius được dán dọc theo hai đường tròn biên. Theo @exr:tubn-two-discs, mỗi vi phôi của một đường tròn đẳng luân với một phép quay hoặc một phép phản xạ của $S^1$. Tất cả các phép này đều mở rộng được ra dải Möbius. Theo @prop:tubn-isotopic-gluing, tổng này là đa tạp nhân đôi của dải Möbius, và đó là chai Klein (@exr:tubn-double-mobius). G5 chứng minh điều tương tự trong @prop:cw-klein-rp2 bằng các đa giác, sai khác một phép đồng phôi.
:::

::: check chk:tubn-discs
1. Trong chứng minh của @thm:tubn-disc, ta dùng giả thiết $M$ liên thông ở chỗ nào?
2. Cho $f \colon D^2 \to \mathbb{R}^2$ là phép bao hàm và $f_1 = f \circ R$. Có phép đẳng luân nào của không gian bao quanh $\mathbb{R}^2$ từ $f$ đến $f_1$ không? Có phép nào đưa ảnh $f(D^2)$ đến ảnh $f_1(D^2)$ không?
3. Dạng giao của tổng của ba bản sao của $\mathbb{C}P^2$ và một bản sao của $-\mathbb{C}P^2$ là gì?
4. Hãy chứng tỏ rằng $\mathbb{R}^n \# \mathbb{R}^n$ vi phôi với $S^{n-1} \times \mathbb{R}$, với $n \geq 2$.
:::
