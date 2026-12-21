---
title: Ánh xạ riêng
source: content/G1-topology/05-compact-spaces/06-tcpt-proper.md
source_hash: "4227594a"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục biến các tập compact thành các tập compact. Một số ánh xạ còn kéo các tập compact về các tập compact, và các ánh xạ này hành xử khá giống các ánh xạ giữa các không gian compact.

::: definition def:tcpt-proper (Ánh xạ riêng)
Một ánh xạ liên tục $f \colon X \to Y$ là **riêng** khi $f^{-1}(K)$ compact với mỗi tập compact $K \subseteq Y$.
:::

::: lean def:tcpt-proper
:::

Một số ví dụ:

- Một ánh xạ liên tục từ một không gian compact vào một không gian Hausdorff là riêng. Tập $f^{-1}(K)$ đóng, vì $K$ đóng, và một tập con đóng của một không gian compact là compact.
- Phép bao hàm của một tập con đóng $F$ của $X$ là riêng, vì $F \cap K$ đóng trong $K$.
- Một ánh xạ đa thức $p \colon \mathbb{R} \to \mathbb{R}$ có bậc ít nhất $1$ là riêng. Ta có $|p(x)| \to \infty$ khi $|x| \to \infty$, nên nghịch ảnh của một tập bị chặn là bị chặn, và nghịch ảnh của một tập đóng là đóng.
- Một ánh xạ hằng $\mathbb{R} \to \mathbb{R}$ không riêng, và $x \mapsto e^x$ cũng không: nghịch ảnh của $[0, 1]$ là $(-\infty, 0]$.

@fig:tcpt-proper so sánh một ánh xạ riêng và một ánh xạ không riêng.

::: figure fig:tcpt-proper {fig=g1-tcpt-proper width=0.9}
Trái: đồ thị của $x^3 - x$. Nghịch ảnh của khoảng $[-1, 1]$ trên trục đứng là một tập đóng bị chặn, được đánh dấu trên trục ngang. Phải: đồ thị của $\arctan x$. Nghịch ảnh của $[-2, 2]$ là cả đường thẳng, tập này không compact.
:::

::: proposition prop:tcpt-proper-closed (Ánh xạ riêng là đóng)
Cho $f \colon X \to Y$ là riêng, và cho $Y$ là một không gian Hausdorff compact địa phương. Khi đó $f$ là một ánh xạ đóng.
:::

::: proof
Cho $C \subseteq X$ là đóng, và cho $y$ là một điểm thuộc bao đóng của $f(C)$. Lấy $U$ mở và $K$ compact với $y \in U \subseteq K$. Tập $C \cap f^{-1}(K)$ đóng trong tập compact $f^{-1}(K)$, nên nó compact, và ảnh $f(C) \cap K$ của nó là compact, nên đóng trong $Y$. Mỗi tập mở $W$ chứa $y$ cho tập mở $W \cap U$ chứa $y$, tập này giao $f(C)$ tại một điểm của $K$. Vậy $y$ nằm trong bao đóng của $f(C) \cap K$, tức là trong $f(C) \cap K$. Do đó $y \in f(C)$, và $f(C)$ là đóng.
:::

::: lean prop:tcpt-proper-closed
:::

Một ánh xạ riêng có các thớ $f^{-1}(y)$ compact, vì một điểm là compact. Chiều ngược lại sai. Ánh xạ $\arctan \colon \mathbb{R} \to \mathbb{R}$ là đơn ánh, nên mỗi thớ có nhiều nhất một điểm, nhưng nó không riêng. Nó cũng không đóng: ảnh $(-\pi/2, \pi/2)$ của nó không đóng. @exr:tcpt-closed-fibres chứng minh rằng một ánh xạ đóng có các thớ compact là riêng. Vậy với các không gian tốt, ánh xạ riêng chính là các ánh xạ đóng có các thớ compact.

Ánh xạ riêng cũng hợp với compact hóa một điểm. Một ánh xạ liên tục $f \colon X \to Y$ mở rộng thành $f^* \colon X^* \to Y^*$ với $f^*(\infty) = \infty$. Khi $X$ và $Y$ là các không gian Hausdorff compact địa phương, $f^*$ liên tục đúng khi $f$ riêng, vì các tập mở chứa $\infty$ là phần bù của các tập compact. Nói bằng lời, một ánh xạ riêng biến các điểm đi ra vô cùng thành các điểm đi ra vô cùng.

::: check chk:tcpt-proper
1. Ánh xạ $\mathbb{R}^2 \to \mathbb{R}$ với $(x, y) \mapsto x^2 + y^2$ có riêng không? Còn $(x, y) \mapsto x$ thì sao?
2. Chứng minh rằng hợp của hai ánh xạ riêng là riêng.
3. Chứng minh rằng một phép đồng phôi là riêng.
:::
