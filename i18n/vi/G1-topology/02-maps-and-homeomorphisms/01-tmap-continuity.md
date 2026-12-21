---
title: Tính liên tục
source: content/G1-topology/02-maps-and-homeomorphisms/01-tmap-continuity.md
source_hash: "23acac89"
translator: agent
reviewed_by: ""
---

Trong suốt chương này, $X$, $Y$ và $Z$ là các không gian tôpô (@def:tsp-topology), và một ánh xạ $f \colon X \to Y$ là một hàm bất kỳ. Với $V \subseteq Y$, nghịch ảnh là $f^{-1}(V) = \{ x \in X : f(x) \in V \}$. Nghịch ảnh giữ nguyên hợp, giao và phần bù: $f^{-1}(\bigcup_i V_i) = \bigcup_i f^{-1}(V_i)$, $f^{-1}(\bigcap_i V_i) = \bigcap_i f^{-1}(V_i)$ và $f^{-1}(Y \setminus V) = X \setminus f^{-1}(V)$.

::: definition def:tmap-continuous (Ánh xạ liên tục)
Một ánh xạ $f \colon X \to Y$ là **liên tục** khi $f^{-1}(V)$ mở trong $X$ với mỗi tập mở $V$ của $Y$.
:::

::: lean def:tmap-continuous
:::

Khi $X$ và $Y$ là các không gian mêtric với tôpô mêtric của chúng, đây chính là tính liên tục của N3, theo @thm:mcont-open-preimage, định lý về tính liên tục qua các tập mở. Vì vậy mỗi ánh xạ mà N3 chứng minh là liên tục, chẳng hạn một đa thức theo các tọa độ trên $\mathbb{R}^n$, cũng liên tục ở đây.

::: example ex:tmap-sierpinski (Các ánh xạ trên không gian Sierpiński)
Cho $S = \{ 0, 1 \}$ là [[sierpinski-space]], với các tập mở $\varnothing$, $\{ 1 \}$ và $S$. Trong bốn ánh xạ $S \to S$, ánh xạ đồng nhất và hai ánh xạ hằng là liên tục. Ánh xạ đổi chỗ $0$ và $1$ thì không: nghịch ảnh của tập mở $\{ 1 \}$ là $\{ 0 \}$, không phải tập mở.
:::

Hai trường hợp nữa không cần chứng minh gì. Nếu $X$ có tôpô rời rạc, mỗi ánh xạ $X \to Y$ đều liên tục, vì mỗi tập của $X$ đều mở. Nếu $Y$ có tôpô thô, mỗi ánh xạ $X \to Y$ đều liên tục, vì nghịch ảnh của $\varnothing$ và $Y$ là $\varnothing$ và $X$. Ánh xạ đồng nhất từ $(X, \mathcal{T})$ vào $(X, \mathcal{T}')$ liên tục đúng khi mỗi tập $\mathcal{T}'$-mở đều $\mathcal{T}$-mở, tức là khi $\mathcal{T}$ mịn hơn $\mathcal{T}'$ (@def:tsp-finer).

N3 cũng định nghĩa tính liên tục tại một điểm. Thay các hình cầu bằng các lân cận (@def:tsp-neighbourhood), định nghĩa vẫn dùng được.

::: definition def:tmap-continuous-at (Tính liên tục tại một điểm)
Một ánh xạ $f \colon X \to Y$ là liên tục tại $x \in X$ khi với mỗi lân cận $V$ của $f(x)$ có một lân cận $U$ của $x$ với $f(U) \subseteq V$.
:::

::: lean def:tmap-continuous-at
:::

::: theorem thm:tmap-equivalent-forms (Các dạng của tính liên tục)
Với một ánh xạ $f \colon X \to Y$, các khẳng định sau là tương đương.

1. Ánh xạ $f$ liên tục.
2. Nghịch ảnh của mỗi tập đóng của $Y$ là tập đóng trong $X$.
3. Ánh xạ $f$ liên tục tại mỗi điểm của $X$.
4. Với một cơ sở $\mathcal{B}$ của tôpô của $Y$ (@def:tsp-basis), mỗi tập $f^{-1}(B)$ với $B \in \mathcal{B}$ đều mở.
:::

::: proof
(1) và (2) tương đương, vì $f^{-1}(Y \setminus F) = X \setminus f^{-1}(F)$, và một tập là đóng đúng khi phần bù của nó là mở.

(1) suy ra (3). Cho $V$ là một lân cận của $f(x)$. Nó chứa một tập mở $W$ với $f(x) \in W$. Khi đó $U = f^{-1}(W)$ mở và chứa $x$, nên nó là một lân cận của $x$, và $f(U) \subseteq W \subseteq V$.

(3) suy ra (1). Cho $V$ mở trong $Y$ và cho $x \in f^{-1}(V)$. Khi đó $V$ là một lân cận của $f(x)$, nên có một lân cận $U$ của $x$ với $f(U) \subseteq V$. Chọn một tập mở $O_x$ với $x \in O_x \subseteq U$. Khi đó $O_x \subseteq f^{-1}(V)$, và $f^{-1}(V)$ là hợp của các tập mở $O_x$, nên nó mở.

(1) suy ra (4), vì mỗi phần tử của một cơ sở đều mở. (4) suy ra (1): mỗi tập mở $V$ là một hợp $\bigcup_i B_i$ của các phần tử của $\mathcal{B}$, nên $f^{-1}(V) = \bigcup_i f^{-1}(B_i)$ mở.
:::

::: lean thm:tmap-equivalent-forms
:::

Dạng (4) nghĩa là ta chỉ cần kiểm tra một ít tập mở. Với một ánh xạ $f \colon X \to \mathbb{R}$, các khoảng mở tạo thành một cơ sở, nên $f$ liên tục khi mỗi $f^{-1}((a, b))$ mở. @exr:tmap-closure-image cho thêm một dạng: $f$ liên tục đúng khi $f(\overline{A}) \subseteq \overline{f(A)}$ với mỗi $A \subseteq X$ (@def:tsp-closure).

::: check chk:tmap-continuity
1. Cho $X = \{ a, b \}$ với các tập mở $\varnothing$, $\{ a \}$ và $X$. Những ánh xạ $X \to \mathbb{R}$ nào là liên tục?
2. Chứng minh rằng mỗi đơn ánh từ $\mathbb{R}$ với tôpô đối hữu hạn vào chính nó đều liên tục.
3. Chứng minh rằng $f \colon X \to Y$ liên tục tại $x$ đúng khi $f^{-1}(V)$ là một lân cận của $x$ với mỗi lân cận $V$ của $f(x)$.
:::
