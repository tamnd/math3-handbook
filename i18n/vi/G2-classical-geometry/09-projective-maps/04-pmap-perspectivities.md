---
title: Phép phối cảnh và phép xạ ảnh
source: content/G2-classical-geometry/09-projective-maps/04-pmap-perspectivities.md
source_hash: "42b48c69"
translator: agent
reviewed_by: ""
---

Một họa sĩ vẽ một hàng cọc rào chiếu chúng từ mắt lên mặt tranh. Phép toán tương tự trong mặt phẳng đưa các điểm của một đường thẳng đến một đường thẳng khác qua một tâm cố định.

::: definition def:pmap-perspectivity (Phép phối cảnh)
Cho $\ell$ và $m$ là hai đường thẳng phân biệt của một mặt phẳng xạ ảnh, và $O$ là một điểm không nằm trên đường thẳng nào trong hai đường thẳng đó. **Phép phối cảnh** từ $\ell$ đến $m$ với tâm $O$ biến mỗi điểm $X$ của $\ell$ thành điểm $OX \cap m$.
:::

::: lean def:pmap-perspectivity
:::

Phép phối cảnh là một song ánh, và nghịch đảo của nó là phép phối cảnh từ $m$ đến $\ell$ với cùng tâm. Nó giữ cố định điểm $\ell \cap m$.

::: proposition prop:pmap-perspectivity-projective (Phép phối cảnh là ánh xạ xạ ảnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Trong $\mathbf{P}^2(F)$, mọi phép phối cảnh đều là một ánh xạ xạ ảnh giữa các đường thẳng. Vậy nó giữ nguyên tỉ số kép.
:::

::: proof
Cho $\ell = \mathbf{P}(U)$, $m = \mathbf{P}(W)$ và $O = [o]$. Vì $O$ không nằm trên đường thẳng nào trong hai đường thẳng, $F^3 = U \oplus Fo = W \oplus Fo$. Cho $\pi \colon F^3 \to W$ là phép chiếu dọc theo $Fo$. Hạn chế của nó trên $U$ là tuyến tính, và là đơn ánh, vì hạt nhân $Fo$ của nó chỉ cắt $U$ tại $0$. Vậy nó là một song ánh tuyến tính $T \colon U \to W$. Với $u \in U$, vectơ $Tu = u - so$ nằm trong bao tuyến tính của $o$ và $u$, và nằm trong $W$. Vậy $[Tu] = OX \cap m$ với $X = [u]$. Tỉ số kép được giữ nguyên theo @thm:pmap-cross-ratio-invariant.
:::

Vậy tỉ số kép của bốn điểm trong @fig:pmap-cross-ratio chỉ phụ thuộc vào bốn đường thẳng qua $O$. Nó là tỉ số kép của bốn đường thẳng, xem như các điểm của mặt phẳng đối ngẫu.

::: figure fig:pmap-cross-ratio {fig=g2-pmap-cross-ratio width=0.65}
Bốn đường thẳng qua $O$ cắt đường thẳng $\ell$ tại $A$, $B$, $C$, $D$ và cắt đường thẳng $m$ tại $A'$, $B'$, $C'$, $D'$. Phép phối cảnh với tâm $O$ biến tập điểm này thành tập điểm kia, nên $(A, B; C, D) = (A', B'; C', D')$.
:::

::: definition def:pmap-projectivity (Phép xạ ảnh)
Một **phép xạ ảnh** từ một đường thẳng $\ell$ đến một đường thẳng $m$ là một tích của hữu hạn phép phối cảnh $\ell = \ell_0 \to \ell_1 \to \dots \to \ell_k = m$.
:::

::: lean def:pmap-projectivity
:::

Theo @prop:pmap-perspectivity-projective, mỗi phép xạ ảnh là một ánh xạ xạ ảnh giữa các đường thẳng. Điều ngược lại đến sau định lý tiếp theo, chính là @thm:pmap-frame cho một đường thẳng.

::: theorem thm:pmap-three-points (Ba điểm xác định một ánh xạ giữa các đường thẳng) {lean="none: chứng minh cần định lý nói rằng mỗi mục tiêu xác định một ánh xạ xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $A$, $B$, $C$ là ba điểm phân biệt của một đường thẳng $\ell$, và $A'$, $B'$, $C'$ là ba điểm phân biệt của một đường thẳng $m$. Có đúng một ánh xạ xạ ảnh $\varphi \colon \ell \to m$ với $\varphi(A) = A'$, $\varphi(B) = B'$ và $\varphi(C) = C'$. Với mỗi $X$ trên $\ell$, $\varphi(X)$ là điểm $X'$ với $(A', B'; C', X') = (A, B; C, X)$.
:::

::: proof
Ba điểm phân biệt của một đường thẳng tạo thành một mục tiêu xạ ảnh của đường thẳng đó. Chứng minh của @thm:pmap-frame với $n = 1$ cho một song ánh tuyến tính $T$ biến chúng thành $A'$, $B'$, $C'$, và chỉ ra rằng $T$ là duy nhất sai khác một thừa số. Khẳng định thứ hai suy ra từ @thm:pmap-cross-ratio-invariant, vì tỉ số kép xác định điểm thứ tư.
:::

Đặc biệt, một ánh xạ xạ ảnh từ một đường thẳng lên chính nó giữ cố định ba điểm là ánh xạ đồng nhất.

::: theorem thm:pmap-perspectivity-product (Ánh xạ xạ ảnh là tích của các phép phối cảnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F$ có ít nhất bốn phần tử. Một ánh xạ xạ ảnh $\varphi \colon \ell \to m$ giữa hai đường thẳng phân biệt của $\mathbf{P}^2(F)$ là tích của hai phép phối cảnh. Một ánh xạ xạ ảnh từ một đường thẳng lên chính nó là tích của ba phép phối cảnh.
:::

::: proof
Cho $X_0 = \ell \cap m$. Một đường thẳng có ít nhất năm điểm, nên ta có thể chọn ba điểm phân biệt $A$, $B$, $C$ trên $\ell$ với $A, B, C \ne X_0$ và với các ảnh $A' = \varphi(A)$, $B'$, $C'$ khác $X_0$.

Cho $P = A'B \cap AB'$ và $Q = A'C \cap AC'$, và cho $n$ là đường thẳng $PQ$, như trong @fig:pmap-perspectivity. Điểm $P$ không phải là $A$, vì đường thẳng $A'B$ chỉ cắt $\ell$ tại $B$. Các đường thẳng $AP = AB'$ và $AQ = AC'$ phân biệt, nên $A$ không nằm trên $n$. Tương tự, $A'$ không nằm trên $n$. Cho $\pi_1$ là phép phối cảnh từ $\ell$ đến $n$ với tâm $A'$, và $\pi_2$ là phép phối cảnh từ $n$ đến $m$ với tâm $A$.

Khi đó $\pi_1(B) = A'B \cap n = P$, và $\pi_2(P) = AP \cap m = AB' \cap m = B'$. Tương tự, $C$ đi đến $Q$ rồi đến $C'$. Điểm $A$ đi đến $A'A \cap n$, rồi đến điểm của $m$ trên đường thẳng $AA'$, tức là $A'$. Vậy $\pi_2 \circ \pi_1$ trùng với $\varphi$ tại $A$, $B$, $C$, và @thm:pmap-three-points cho $\pi_2 \circ \pi_1 = \varphi$.

Với $\varphi \colon \ell \to \ell$, lấy một phép phối cảnh $\pi \colon \ell \to m$ đến một đường thẳng khác. Khi đó $\varphi \circ \pi^{-1} \colon m \to \ell$ là tích của hai phép phối cảnh, và $\varphi = (\varphi \circ \pi^{-1}) \circ \pi$.
:::

::: figure fig:pmap-perspectivity {fig=g2-pmap-perspectivity width=0.8}
Chứng minh của @thm:pmap-perspectivity-product. Phép phối cảnh từ $A'$ biến $B$ và $C$ trên $\ell$ thành $P$ và $Q$ trên $n$. Phép phối cảnh từ $A$ biến $P$ và $Q$ thành $B'$ và $C'$ trên $m$.
:::

Vậy các phép xạ ảnh giữa các đường thẳng chính là các ánh xạ xạ ảnh giữa các đường thẳng. Von Staudt định nghĩa chúng theo một cách thứ ba, là các song ánh giữa các đường thẳng giữ nguyên hàng điểm điều hòa, và chỉ ra rằng với các đường thẳng thực cả ba định nghĩa trùng nhau [@staudt1847].

::: check chk:pmap-perspectivities
1. Một phép phối cảnh từ $\ell$ đến $m$ giữ cố định điểm $\ell \cap m$. Có phải mọi ánh xạ xạ ảnh từ $\ell$ đến $m$ giữ cố định $\ell \cap m$ đều là một phép phối cảnh? Hãy thử @exr:pmap-perspectivity-fixed.
2. Trên đường thẳng thực, tìm ánh xạ xạ ảnh đưa $0, 1, \infty$ đến $1, \infty, 0$.
3. Cho $(A, B; C, D) = -1$. Có bao nhiêu ánh xạ xạ ảnh của đường thẳng giữ cố định $A$ và $B$ và đổi chỗ $C$ và $D$?
:::
