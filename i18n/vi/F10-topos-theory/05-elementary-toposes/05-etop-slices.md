---
title: "Phạm trù lát cắt của một topos"
source: content/F10-topos-theory/05-elementary-toposes/05-etop-slices.md
source_hash: "ac29c770"
translator: agent
reviewed_by: ""
---

Một họ các tập đánh chỉ số bởi một tập $B$ là một ánh xạ $p \colon X \to B$: phần tử của họ tại $b$ là thớ $X_b = p^{-1}(b)$. Vậy phạm trù lát cắt $\mathsf{Set}/B$ là phạm trù các họ trên $B$, và các cách dựng của các tập hợp thực hiện được trong nó theo từng thớ. Mục này chứng minh rằng mỗi phạm trù lát cắt của một topos là một topos. Khi đó phép kéo lùi theo một ánh xạ $f \colon A \to B$ có liên hợp ở cả hai phía. Chương 1 và 4 đã chứng minh sự kiện thứ nhất cho các tiền bó và các bó bằng các site của các phần tử (@thm:pshf-slice, @thm:gira-slice). Ở đây không dùng site nào.

## Topos lát cắt

Cho $\mathcal{E}$ là một topos và $B$ là một vật. Một vật của $\mathcal{E}/B$ là một cặp $(X, p)$ với $p \colon X \to B$, và một ánh xạ $(X, p) \to (Y, q)$ là một ánh xạ $h \colon X \to Y$ với $q h = p$. Vật cuối là $(B, 1_B)$. Tích của $(X, p)$ và $(Y, q)$ là tích thớ $X \times_B Y$ cùng ánh xạ của nó đến $B$. Một bộ cân bằng của hai ánh xạ trên $B$ là bộ cân bằng của chúng trong $\mathcal{E}$. Vậy $\mathcal{E}/B$ có các giới hạn hữu hạn, và một hình vuông tích thớ trong $\mathcal{E}/B$ là một hình vuông tích thớ trong $\mathcal{E}$.

Một ánh xạ trên $B$ là một đơn cấu trong $\mathcal{E}/B$ khi và chỉ khi nó là một đơn cấu trong $\mathcal{E}$. Thật vậy, một ánh xạ là một đơn cấu khi và chỉ khi hai phép chiếu của cặp hạt nhân của nó bằng nhau. Cặp hạt nhân là như nhau trong cả hai phạm trù. Vậy $\operatorname{Sub}_{\mathcal{E}/B}(X, p) = \operatorname{Sub}_{\mathcal{E}}(X)$: một vật con của $(X, p)$ là một vật con của $X$, cùng với thu hẹp của $p$.

::: theorem thm:etop-slice (Các phạm trù lát cắt của một topos) {lean="none: Mathlib không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos và $B$ là một vật của $\mathcal{E}$. Khi đó $\mathcal{E}/B$ là một topos. Vật tập lũy thừa của $(X, p)$ là một vật con $Q$ của $PX \times B$ cùng phép chiếu đến $B$. Trong các tập hợp, thớ của $Q$ trên $b$ là $P(X_b)$.
:::

::: proof
*Kế hoạch.* Trong các tập hợp, $Q$ là tập các cặp $(u, b)$ với $u \subseteq X_b$. Ta cắt ra $Q$ bằng một phương trình, rồi kiểm tra rằng các ánh xạ vào $Q$ trên $B$ là các quan hệ.

*Vật $Q$.* Trong $(PX \times B) \times X$, cho $E_1$ là ảnh ngược của $\in_X$ theo $\pi_{PX} \times 1_X$. Cho $E_2$ là ảnh ngược của đồ thị $(p, 1_X) \colon X \rightarrowtail B \times X$ theo $\pi_B \times 1_X$. Trong các tập hợp, $E_1 = \{ ((u, b), x) : x \in u \}$ và $E_2 = \{ ((u, b), x) : p x = b \}$. Giao $E_1 \cap E_2$ của chúng là tích thớ của chúng. Cho $\alpha, \beta \colon PX \times B \to PX$ là tên của $E_1$ và của $E_1 \cap E_2$. Vậy $\alpha = \pi_{PX}$. Cho $Q$ là bộ cân bằng của $\alpha$ và $\beta$, với đơn cấu $j \colon Q \rightarrowtail PX \times B$ và $\pi = \pi_B j$.

*Các ánh xạ vào $Q$.* Cho $(Y, q)$ là một vật trên $B$, và cho $w = (u, q) \colon Y \to PX \times B$, trong đó $u$ là tên của một quan hệ $U \rightarrowtail Y \times X$. Theo tính tự nhiên của các tên, $\alpha w$ là tên của $(w \times 1_X)^{-1}(E_1) = U$, và $\beta w$ là tên của $U \cap (w \times 1_X)^{-1}(E_2)$. Vật con $(w \times 1_X)^{-1}(E_2)$ là tập các cặp có $p x = q y$, tức là tích thớ $Y \times_B X$ cùng đơn cấu của nó vào $Y \times X$. Vậy $w$ phân tích qua $Q$ khi và chỉ khi $U \leq Y \times_B X$. Một ánh xạ $v \colon (Y, q) \to (Q, \pi)$ trên $B$ là một ánh xạ có $j v = (u, q)$ với một $u$ nào đó. Vậy ta được một song ánh
$$ \Phi_Y \colon (\mathcal{E}/B)\bigl((Y, q), (Q, \pi)\bigr) \cong \operatorname{Sub}(Y \times_B X) , $$
vì các vật con $U \leq Y \times_B X$ của $Y \times X$ là các vật con của $Y \times_B X$.

*Tính tự nhiên.* Cho $g \colon (Y', q') \to (Y, q)$ là một ánh xạ trên $B$. Tên của $(g \times 1_X)^{-1}(U)$ là $u g$, và bên trong $Y' \times_B X$ vật con này là $(g \times_B 1_X)^{-1}(U)$. Vậy $\Phi_{Y'}(v g) = (g \times_B 1_X)^{-1} \Phi_Y(v)$.

*Kết luận.* Đặt $\in_Q = \Phi_Q(1_Q)$, một vật con của $Q \times_B X$, và $Q \times_B X$ là tích của $(Q, \pi)$ và $(X, p)$ trong $\mathcal{E}/B$. Tính tự nhiên với $g = v$ cho $\Phi_Y(v) = (v \times_B 1_X)^{-1}(\in_Q)$. Vì $\Phi_Y$ là một song ánh, mỗi vật con của tích $(Y, q) \times (X, p)$ là $(v \times 1)^{-1}(\in_Q)$ với đúng một $v$. Đây là @def:etop-topos trong $\mathcal{E}/B$. Trong các tập hợp, thớ của $Q$ trên $b$ là tập các $u$ với $u \subseteq X_b$.
:::

Vậy $\mathcal{E}/B$ là **topos lát cắt** của $\mathcal{E}$ trên $B$. Bộ phân loại vật con của nó là $(\Omega \times B, \pi_2)$, với $\top_B = (\top \, !_B, 1_B) \colon (B, 1_B) \to (\Omega \times B, \pi_2)$. Thật vậy, một ánh xạ $(X, p) \to (\Omega \times B, \pi_2)$ trên $B$ là một cặp $(\chi, p)$ với một ánh xạ $\chi \colon X \to \Omega$, và kéo lùi của $\top_B$ theo ánh xạ ấy là $\chi^{-1}(\top)$. Đó chính là tất cả các vật con của $(X, p)$.

::: example ex:etop-slice-three (Một phạm trù lát cắt trên ba điểm)
Cho $B = \{0, 1, 2\}$. Cho $p \colon X \to B$ có các thớ cỡ $1, 2, 2$, và $q \colon Y \to B$ có các thớ cỡ $2, 1, 3$. Trong $\mathsf{Set}/B$ vật tập lũy thừa của $p$ có các thớ $P(X_b)$ cỡ $2, 4, 4$. Vật lũy thừa $q^p$ có các thớ $Y_b^{X_b}$, cỡ $2^1 = 2$, $1^2 = 1$ và $3^2 = 9$. @fig:etop-slice-power vẽ vật tập lũy thừa. Các hàm `SlicePower` và `SliceExp` trong `examples/F10/finitetopos` cho hai danh sách ấy.
:::

::: figure fig:etop-slice-power {fig=f10-etop-slice-power width=0.9}
Vật tập lũy thừa của $p \colon X \to \{0, 1, 2\}$ trong $\mathsf{Set}/B$. Bên dưới: các thớ của $p$, với $1$, $2$ và $2$ điểm. Bên trên: các thớ của vật tập lũy thừa, với $2$, $4$ và $4$ tập con của các thớ ấy. Chương trình tính các tập con của mỗi thớ và kiểm tra rằng số của chúng là $2^{|X_b|}$.
:::

## Phép kéo lùi và hai liên hợp của nó

Cho $f \colon A \to B$ là một ánh xạ. Phép kéo lùi theo $f$ là một hàm tử $f^* \colon \mathcal{E}/B \to \mathcal{E}/A$, với $f^*(X, p) = (A \times_B X, \pi_1)$. Phép hợp với $f$ là một hàm tử $\Sigma_f \colon \mathcal{E}/A \to \mathcal{E}/B$, với $\Sigma_f(Z, r) = (Z, f r)$.

::: theorem thm:etop-pullback-functor (Phép kéo lùi có hai liên hợp) {lean="none: Mathlib có liên hợp trái dưới tên CategoryTheory.Over.mapPullbackAdj, và chương này không có liên kết với Lean"}
Cho $f \colon A \to B$ là một ánh xạ trong một topos $\mathcal{E}$.

1. $\Sigma_f$ là một liên hợp trái của $f^*$.
2. $f^*$ có một liên hợp phải $\Pi_f \colon \mathcal{E}/A \to \mathcal{E}/B$.
3. Ánh xạ $\theta \colon A \times_B (\Omega \times B) \to \Omega \times A$, $\theta(a, (w, b)) = (w, a)$, là một đẳng cấu trên $A$, và $\theta \, f^*(\top_B) = \top_A$. Vậy $f^*$ bảo toàn bộ phân loại vật con.
4. Với các vật $X, Y$ trên $B$, cho $\varphi \colon f^*(Y^X) \to (f^*Y)^{f^*X}$ là chuyển vị của $f^*(\operatorname{ev}) \colon f^*(Y^X) \times f^*X \cong f^*(Y^X \times X) \to f^*Y$. Khi đó $\varphi$ là một đẳng cấu. Vậy $f^*$ bảo toàn các vật lũy thừa.
:::

::: proof
*1.* Cho $(Z, r)$ là một vật trên $A$ và $(X, p)$ là một vật trên $B$. Một ánh xạ $Z \to A \times_B X$ trên $A$ có dạng $(r, h)$ với $p h = f r$. Vậy nó cũng chính là một ánh xạ $h \colon (Z, f r) \to (X, p)$ trên $B$. Song ánh này tự nhiên theo cả hai vật.

*2.* Một vật của $(\mathcal{E}/B)/(A, f)$ là một vật $(Z, s)$ trên $B$ cùng một ánh xạ $r \colon (Z, s) \to (A, f)$, nên $s = f r$. Nó cũng chính là vật $(Z, r)$ của $\mathcal{E}/A$, và các ánh xạ cũng tương ứng với nhau. Qua đẳng cấu phạm trù này, $f^*$ trở thành hàm tử $Y \mapsto Y \times (A, f)$ từ $\mathcal{F} = \mathcal{E}/B$ đến $\mathcal{F}/(A, f)$, vì các tích trong $\mathcal{F}$ là các tích thớ trên $B$. Phạm trù $\mathcal{F}$ là một topos theo @thm:etop-slice, và vì thế là đóng Descartes theo @thm:etop-ccc. Vậy chỉ cần chứng minh điều sau. Trong một phạm trù đóng Descartes $\mathcal{F}$ có các giới hạn hữu hạn, với mỗi vật $A$, hàm tử $A^* \colon Y \mapsto (Y \times A, \pi_2)$ từ $\mathcal{F}$ đến $\mathcal{F}/A$ có một liên hợp phải.

Cho $(X, p)$ là một vật trên $A$. Cho $\ulcorner 1_A \urcorner \colon 1 \to A^A$ là chuyển vị của phép chiếu $1 \times A \to A$, và cho $p^A \colon X^A \to A^A$ là chuyển vị của $p \operatorname{ev}$. Cho $\Pi_A(X, p)$ là kéo lùi của $p^A$ theo $\ulcorner 1_A \urcorner$. Một ánh xạ $Y \to \Pi_A(X, p)$ là một ánh xạ $v \colon Y \to X^A$ với $p^A v = \ulcorner 1_A \urcorner !_Y$. Lấy các chuyển vị, với $g = \operatorname{ev}(v \times 1_A)$. Chuyển vị của $p^A v$ là $p g$, và chuyển vị của $\ulcorner 1_A \urcorner !_Y$ là $\pi_A \colon Y \times A \to A$. Vậy $v$ tương ứng với một ánh xạ $g \colon Y \times A \to X$ có $p g = \pi_A$, tức là một ánh xạ $(Y \times A, \pi_2) \to (X, p)$ trên $A$. Song ánh này tự nhiên theo $Y$. Vậy $A^* \dashv \Pi_A$.

*3.* Nghịch đảo của $\theta$ là $(w, a) \mapsto (a, (w, f a))$. Viết bằng các ánh xạ, $\theta^{-1} = (\pi_A, (\pi_\Omega, f \pi_A))$, và hai hợp là các ánh xạ đồng nhất. Ánh xạ $f^*(\top_B)$ gửi $a$ đến $(a, (\top, f a))$, nên $\theta f^*(\top_B) = (\top \, !_A, 1_A) = \top_A$.

*4.* Viết $W = Y^X$. Với mỗi $Z$ trên $A$ có các song ánh sau, tự nhiên theo $Z$:
$$ \begin{aligned} (\mathcal{E}/A)(Z, f^*W) &\cong (\mathcal{E}/B)(\Sigma_f Z, W) \cong (\mathcal{E}/B)(\Sigma_f Z \times X, Y) \\ &\cong (\mathcal{E}/B)\bigl(\Sigma_f(Z \times f^*X), Y\bigr) \cong (\mathcal{E}/A)(Z \times f^*X, f^*Y) \cong (\mathcal{E}/A)\bigl(Z, (f^*Y)^{f^*X}\bigr) . \end{aligned} $$
Bước thứ nhất và bước thứ tư là phần 1. Bước thứ hai và bước thứ năm là các vật lũy thừa của hai topos lát cắt. Bước thứ ba dùng đẳng cấu $\Sigma_f(Z \times f^*X) \cong \Sigma_f Z \times X$ trên $B$: cả hai đều là $Z \times_A (A \times_B X) \cong Z \times_B X$, theo @prop:lim-pasting. Theo bổ đề Yoneda (@thm:yon-lemma), hợp của các bước đến từ một đẳng cấu $f^*W \cong (f^*Y)^{f^*X}$, cụ thể là ảnh của $1_{f^*W}$. Theo dõi $1_{f^*W}$ qua các bước. Nó đi tới đối đơn vị $\Sigma_f f^* W \to W$, rồi tới $\operatorname{ev}$ hợp với đối đơn vị, và ở bước thứ tư tới $f^*(\operatorname{ev})$ sau đẳng cấu $f^*W \times f^*X \cong f^*(W \times X)$. Bước cuối lấy chuyển vị của nó, và đó là $\varphi$.
:::

Hàm tử $\Pi_f$ là **tích phụ thuộc** theo $f$. Chương 4 đã tìm ra nó cho các topos Grothendieck mà không có công thức (@sec:gira-uses). Ở đây chứng minh của phần 2 cho nó dưới dạng một kéo lùi của các vật lũy thừa.

::: corollary cor:etop-stable (Các đối giới hạn ổn định qua phép kéo lùi) {lean="none: chương này không có liên kết với Lean"}
Trong một topos, cho $X$ là đối giới hạn của một biểu đồ hữu hạn $(X_j)$, với các ánh xạ $\iota_j \colon X_j \to X$, và cho $f \colon Y \to X$ là một ánh xạ. Khi đó $Y$ là đối giới hạn của các tích thớ $Y \times_X X_j$.
:::

::: proof
Một đối giới hạn trong $\mathcal{E}/X$ là đối giới hạn trong $\mathcal{E}$ cùng ánh xạ cảm sinh đến vật nền. Thật vậy, một đối nón trong $\mathcal{E}/X$ là một đối nón trong $\mathcal{E}$ có các ánh xạ tôn trọng các ánh xạ đến $X$. Ánh xạ cảm sinh từ đối giới hạn cũng tôn trọng chúng, vì các ánh xạ đi ra từ một đối giới hạn bằng nhau khi chúng trùng nhau trên mỗi $X_j$. Vậy $(X, 1_X)$ là đối giới hạn của các $(X_j, \iota_j)$ trong $\mathcal{E}/X$. Hàm tử $f^*$ là một liên hợp trái theo @thm:etop-pullback-functor, nên nó bảo toàn các đối giới hạn (@thm:adj-preserves-limits). Nó gửi $(X, 1_X)$ đến $(Y, 1_Y)$ và $(X_j, \iota_j)$ đến $Y \times_X X_j$. Một đối giới hạn của các vật này trong $\mathcal{E}/Y$ là một đối giới hạn trong $\mathcal{E}$.
:::

## Các tích của các họ

Lấy $f = !_I \colon I \to 1$, và đồng nhất $\mathcal{E}/1$ với $\mathcal{E}$. Khi đó $!_I^*$ gửi $Y$ đến $(I \times Y, \pi_1)$, họ hằng. Với một họ $p \colon X \to I$, vật $\Sigma_I X = X$ là tổng của họ, và $\Pi_I(X, p)$ là *tích* của họ. Trong các tập hợp, một ánh xạ $1 \to \Pi_I(X, p)$ là một ánh xạ $(I, 1_I) \to (X, p)$ trên $I$, tức là một nghịch đảo phải của $p$. Nó chọn một phần tử trong mỗi thớ. Vậy $\Pi_I(X, p) = \prod_{i \in I} X_i$. @fig:etop-products cho thấy bốn nghịch đảo phải của một ánh xạ có các thớ cỡ $1, 2, 2$.

::: figure fig:etop-products {fig=f10-etop-products width=0.85}
Tích của một họ là tập các nghịch đảo phải của nó. Ánh xạ $p$ gửi năm điểm lên $I = \{0, 1, 2\}$ với các thớ cỡ $1, 2, 2$. Mỗi đường trong bốn đường được vẽ chọn một điểm trong mỗi thớ, và đó là bốn phần tử của $\Pi_I X$. Tổng $\Sigma_I X$ có năm điểm. Chương trình liệt kê mọi ánh xạ $I \to X$, giữ lại các ánh xạ có $p s = 1_I$, và kiểm tra rằng có $1 \cdot 2 \cdot 2 = 4$ ánh xạ như vậy.
:::

Với họ của @ex:etop-slice-three, các phép thử trong `examples/F10/finitetopos` kiểm tra cả hai phép liên hợp. Cho $S$ là một tập có nhiều nhất $3$ phần tử. Có $4^{|S|}$ ánh xạ trên $B$ từ $B \times S$ đến $X$, và $|S|^5$ ánh xạ trên $B$ từ $X$ đến $B \times S$. Đó là số các ánh xạ $S \to \Pi_B X$ và số các ánh xạ $\Sigma_B X \to S$.

::: check chk:etop-slices
1. Trong $\mathsf{Set}/B$, tích của $(X, p)$ và $(Y, q)$ là gì, theo từng thớ?
2. Cho $f \colon A \to 1$ trong $\mathsf{Set}$. $f^*$ và $\Pi_f$ áp dụng vào một tập $Y$ là gì, theo $Y^A$?
3. Tìm một họ các tập $p \colon X \to I$ với $X$ khác rỗng và $\Pi_I(X, p)$ rỗng.
:::
