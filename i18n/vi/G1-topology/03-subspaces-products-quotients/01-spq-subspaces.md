---
title: Không gian con
source: content/G1-topology/03-subspaces-products-quotients/01-spq-subspaces.md
source_hash: "b68b940c"
translator: agent
reviewed_by: ""
---

N3 cho mỗi tập con $Y$ của một không gian mêtric các tập mở riêng của nó, và chứng minh rằng chúng là các vết $Y \cap V$ của các tập mở $V$ của cả không gian (@prop:mtop-relatively-open). Dạng vết không dùng đến mêtric, nên nó dùng được trong mọi không gian tôpô.

::: definition def:spq-subspace (Không gian con)
Cho $X$ là một không gian tôpô và $A \subseteq X$. **Tôpô con** trên $A$ là họ các tập $U \cap A$ với $U$ mở trong $X$. Với tôpô này, $A$ là một không gian con của $X$.
:::

::: lean def:spq-subspace
:::

Các tập này tạo thành một tôpô trên $A$. Các tập $\varnothing \cap A$ và $X \cap A$ là $\varnothing$ và $A$. Với các hợp và các giao hữu hạn,
$$ \bigcup_i (U_i \cap A) = \Big( \bigcup_i U_i \Big) \cap A , \qquad (U_1 \cap A) \cap (U_2 \cap A) = (U_1 \cap U_2) \cap A . $$
Tôpô này phụ thuộc vào $X$. Trong $Y = [0, 1]$, tập $[0, \tfrac12)$ là mở, vì nó là vết của $(-\tfrac12, \tfrac12)$, nhưng nó không mở trong $\mathbb{R}$ (@fig:spq-subspace). Khi $X$ là một không gian mêtric, các tập mở của tôpô con là các tập mở tương đối của N3, nên mỗi tập con của $\mathbb{R}^n$ giữ nguyên tôpô mà nó đã có ở đó.

::: figure fig:spq-subspace {fig=g1-spq-subspace width=0.95}
(a) Một hình tròn mở $D$ của mặt phẳng cắt đường thẳng $A$ theo một khoảng mở, là tập mở trong $A$. (b) Trong không gian con $Y = [0, 1]$ của $\mathbb{R}$, tập $[0, \tfrac12)$ là mở, vì nó là vết của $(-\tfrac12, \tfrac12)$.
:::

Các tập đóng của $A$ là các tập $F \cap A$ với $F$ đóng trong $X$, vì $A \setminus (U \cap A) = (X \setminus U) \cap A$. Bao đóng cũng như vậy. Với $B \subseteq A$, viết $\overline{B}$ cho bao đóng trong $X$. Tập $\overline{B} \cap A$ đóng trong $A$ và chứa $B$. Một tập đóng trong $A$ chứa $B$ có dạng $F \cap A$ với $F$ đóng trong $X$ và $B \subseteq F$, nên $\overline{B} \subseteq F$. Vậy bao đóng của $B$ trong $A$ là $\overline{B} \cap A$. Nếu $\mathcal{B}$ là một cơ sở của $X$, các tập $B \cap A$ với $B \in \mathcal{B}$ là một cơ sở của $A$, vì $U \cap A$ là hợp của các tập $B \cap A$ với $B \subseteq U$.

Có những không gian con không có tập mở mới. Nếu $A$ mở trong $X$, một tập $U \cap A$ là giao của hai tập mở của $X$, nên các tập mở của $A$ là các tập mở của $X$ nằm trong $A$. Tương tự, nếu $A$ đóng trong $X$, các tập đóng của $A$ là các tập đóng của $X$ nằm trong $A$.

Phép bao hàm $\iota \colon A \to X$ là liên tục, vì $\iota^{-1}(U) = U \cap A$. Tôpô con là tôpô đầu của $\iota$ (@def:tmap-initial), tôpô thô nhất trên $A$ làm cho $\iota$ liên tục. Vậy @thm:tmap-initial-universal cho ta tính chất phổ dụng của nó.

::: theorem thm:spq-subspace-universal (Ánh xạ vào một không gian con)
Cho $A$ là một không gian con của $X$ với phép bao hàm $\iota \colon A \to X$. Một ánh xạ $g \colon Z \to A$ là liên tục đúng khi $\iota \circ g \colon Z \to X$ là liên tục.
:::

::: lean thm:spq-subspace-universal
:::

Định lý cho ta hai quy tắc mà ta dùng liên tục. Nếu $f \colon X \to Y$ liên tục và $A \subseteq X$, thì thu hẹp $f|_A = f \circ \iota$ là liên tục. Nếu $f(X) \subseteq B \subseteq Y$, thì ánh xạ $f$ với tập đích thu lại thành $B$ là liên tục, vì hợp của nó với phép bao hàm của $B$ là $f$. Chẳng hạn, $x \mapsto (\cos x, \sin x)$ liên tục từ $\mathbb{R}$ vào không gian con $S^1$ của mặt phẳng, vì các tọa độ của nó liên tục.

Tôpô con là tôpô duy nhất trên $A$ có tính chất phổ dụng này. Nếu một tôpô $\mathcal{T}$ trên $A$ có tính chất đó, áp dụng nó cho ánh xạ đồng nhất của $(A, \mathcal{T})$: khi đó $\iota$ liên tục đối với $\mathcal{T}$, nên $\mathcal{T}$ mịn hơn tôpô con. Áp dụng nó cho ánh xạ đồng nhất từ $A$ với tôpô con: ánh xạ đó liên tục vào $(A, \mathcal{T})$, nên $\mathcal{T}$ thô hơn.

Giờ thì việc mô tả các phép nhúng trở nên dễ dàng. Theo @def:tmap-embedding, một ánh xạ đơn ánh $f \colon X \to Y$ là một phép nhúng khi $f \colon X \to f(X)$ là một phép đồng phôi lên không gian con $f(X)$. Điều này đúng khi và chỉ khi tôpô của $X$ là tôpô đầu của $f$: các tập mở của $X$ là các tập $f^{-1}(V)$ với $V$ mở trong $Y$. Ánh xạ $x \mapsto (x, 0)$ nhúng $\mathbb{R}$ vào mặt phẳng, và đồ thị của mỗi ánh xạ liên tục $\mathbb{R} \to \mathbb{R}$ là một bản sao của $\mathbb{R}$. Ánh xạ $w$ của @ex:tmap-wrap là đơn ánh và liên tục, nhưng tập $[0, \tfrac14)$ mở trong $[0, 1)$ và không bằng $w^{-1}(V)$ với bất kỳ tập mở $V$ nào của mặt phẳng.

::: check chk:spq-subspaces
1. Tìm tôpô con trên $A = \{ 0 \} \cup \{ 1/n : n \ge 1 \}$ như một tập con của $\mathbb{R}$. Những điểm nào là mở?
2. Cho $X$ có tôpô thô. Tôpô của một không gian con $A$ là gì?
3. Cho $A = (0, 2) \cap \mathbb{Q}$, một không gian con của $\mathbb{R}$. Tập $(0, 1] \cap \mathbb{Q}$ có mở trong $A$ không? Nó có đóng trong $A$ không?
:::
