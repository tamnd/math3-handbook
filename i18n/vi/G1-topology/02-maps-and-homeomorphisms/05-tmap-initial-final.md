---
title: Tôpô đầu và tôpô cuối
source: content/G1-topology/02-maps-and-homeomorphisms/05-tmap-initial-final.md
source_hash: "53c0cc94"
translator: agent
reviewed_by: ""
---

Thường thì một tập $X$ chưa có tôpô nào, và có các ánh xạ $f_i \colon X \to Y_i$ vào những không gian tôpô. Để mọi $f_i$ đều liên tục, mỗi tập $f_i^{-1}(V)$ với $V$ mở trong $Y_i$ phải mở. Tôpô rời rạc trên $X$ làm được điều này, và đó là tôpô mịn nhất. Lựa chọn hữu ích là tôpô thô nhất.

::: definition def:tmap-initial (Tôpô đầu)
Cho $X$ là một tập và cho $f_i \colon X \to Y_i$, với $i \in I$, là các ánh xạ vào những không gian tôpô. **Tôpô đầu** trên $X$ là tôpô sinh bởi tiền cơ sở gồm các tập $f_i^{-1}(V)$, với $i \in I$ và $V$ mở trong $Y_i$.
:::

::: lean def:tmap-initial
:::

Mỗi $f_i$ liên tục đối với tôpô này. Một tôpô trên $X$ làm cho mọi $f_i$ liên tục thì chứa tiền cơ sở đó, nên nó chứa tôpô mà tiền cơ sở sinh ra (@prop:tsp-subbasis-generates). Vậy tôpô đầu là tôpô thô nhất trên $X$ làm cho mọi $f_i$ liên tục. Nó cũng dùng để kiểm tra tính liên tục của các ánh xạ vào $X$, như trong @fig:tmap-initial-final (a).

::: theorem thm:tmap-initial-universal (Ánh xạ vào một tôpô đầu)
Cho $X$ có tôpô đầu của các ánh xạ $f_i \colon X \to Y_i$. Một ánh xạ $g \colon Z \to X$ liên tục đúng khi mỗi ánh xạ hợp $f_i \circ g$ liên tục.
:::

::: lean thm:tmap-initial-universal
:::

@exr:tmap-initial-proof chứng minh định lý này bằng phép kiểm tra qua tiền cơ sở, và chỉ ra rằng tôpô đầu là tôpô duy nhất trên $X$ có tính chất này. Trường hợp ngược lại có các ánh xạ vào một tập.

::: definition def:tmap-final (Tôpô cuối)
Cho $Y$ là một tập và cho $g_i \colon X_i \to Y$, với $i \in I$, là các ánh xạ từ những không gian tôpô. **Tôpô cuối** trên $Y$ có các tập mở là các tập $V \subseteq Y$ sao cho $g_i^{-1}(V)$ mở trong $X_i$ với mỗi $i$.
:::

::: lean def:tmap-final
:::

Các tập này tạo thành một tôpô, vì nghịch ảnh giữ nguyên hợp và giao hữu hạn, và $g_i^{-1}(\varnothing) = \varnothing$ và $g_i^{-1}(Y) = X_i$. Mỗi $g_i$ đều liên tục. Nếu mọi $g_i$ liên tục đối với một tôpô $\mathcal{T}$ trên $Y$, thì mỗi $V \in \mathcal{T}$ có các nghịch ảnh mở, nên nó mở trong tôpô cuối. Vậy tôpô cuối là tôpô mịn nhất trên $Y$ làm cho mọi $g_i$ liên tục.

::: theorem thm:tmap-final-universal (Ánh xạ ra từ một tôpô cuối)
Cho $Y$ có tôpô cuối của các ánh xạ $g_i \colon X_i \to Y$. Một ánh xạ $h \colon Y \to Z$ liên tục đúng khi mỗi ánh xạ hợp $h \circ g_i$ liên tục.
:::

::: proof
Nếu $h$ liên tục, mỗi $h \circ g_i$ liên tục theo @prop:tmap-composition. Ngược lại, cho mỗi $h \circ g_i$ liên tục, và cho $W$ mở trong $Z$. Khi đó $g_i^{-1}(h^{-1}(W)) = (h \circ g_i)^{-1}(W)$ mở trong $X_i$ với mỗi $i$. Theo định nghĩa của tôpô cuối, $h^{-1}(W)$ mở trong $Y$.
:::

::: lean thm:tmap-final-universal
:::

::: figure fig:tmap-initial-final {fig=g1-tmap-initial-final width=0.85}
(a) $X$ có tôpô đầu của các ánh xạ $f_i$, và $g$ liên tục khi mỗi ánh xạ hợp $f_i \circ g$ vẽ nét đứt là liên tục. (b) $Y$ có tôpô cuối của các ánh xạ $g_i$, và $h$ liên tục khi mỗi ánh xạ hợp $h \circ g_i$ vẽ nét đứt là liên tục.
:::

Chương 3 dựng các không gian mới theo cách này. Với $A \subseteq X$, tôpô đầu của phép bao hàm $A \to X$ có các tập mở $U \cap A$, đó là tôpô con của @sec:tmap-building. Tích của các không gian $X_i$ nhận tôpô đầu của các phép chiếu lên các nhân tử. Thương của $X$ theo một quan hệ tương đương nhận tôpô cuối của ánh xạ biến mỗi điểm thành lớp của nó.

::: check chk:tmap-initial-final
1. Cho $f \colon X \to \mathbb{R}$ là một ánh xạ trên một tập $X$. Mô tả các tập mở của tôpô đầu của $f$.
2. Cho $f \colon \mathbb{R} \to \{ 0, 1 \}$ là ánh xạ với $f(x) = 0$ khi $x < 0$ và $f(x) = 1$ khi $x \ge 0$. Tìm tôpô cuối của $f$ trên $\{ 0, 1 \}$.
3. Tôpô đầu của một họ rỗng các ánh xạ trên $X$ là gì? Tôpô cuối của một họ rỗng là gì?
:::
