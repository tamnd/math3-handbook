---
title: "Bài tập"
source: content/F10-topos-theory/05-elementary-toposes/exercises.md
source_hash: "a9de2c01"
translator: agent
reviewed_by: ""
---

::: exercise exr:etop-perm-classifier {level=1}
Trong topos các tập hữu hạn có một hoán vị, hãy tìm $\Omega$ và $\top$. Hãy tìm ánh xạ phân loại của $C_1 \rightarrowtail C_1 + C_2$, trong đó $C_n$ là chu trình có $n$ điểm.
:::

::: exercise exr:etop-posets {level=1}
Phạm trù các tập sắp thứ tự bộ phận hữu hạn và các ánh xạ đơn điệu có các giới hạn hữu hạn. Chỉ ra rằng phạm trù này không có bộ phân loại vật con. Hãy dùng @prop:etop-balanced.
:::

::: exercise exr:etop-composite-graph {level=1}
Cho $f \colon A \to B$ và $g \colon B \to C$ là các ánh xạ trong một topos. Cho $R$ là tích thớ của $\Gamma_f \rightarrowtail A \times B$ và $\Gamma_g \rightarrowtail B \times C$ trên $B$. Chỉ ra rằng ảnh của $R \to A \times C$ là $\Gamma_{g f}$.
:::

::: exercise exr:etop-nno-slice {level=1}
Cho $I$ là một tập. Chỉ ra rằng $(I \times \mathbb{N}, \pi_1)$, cùng $0(i) = (i, 0)$ và $s(i, n) = (i, n + 1)$, là một vật số tự nhiên của $\mathsf{Set}/I$.
:::

::: exercise exr:etop-poset-topos {level=2}
Cho $P$ là một tập sắp thứ tự bộ phận, được xem như một phạm trù. Chỉ ra rằng nếu $P$ là một topos, thì $P$ có đúng một phần tử.
:::

::: exercise exr:etop-monoids {level=2}
Chỉ ra rằng phép bao hàm $\mathbb{N} \to \mathbb{Z}$ là một đơn cấu và một toàn cấu trong phạm trù các vị nhóm. Từ đó suy ra rằng phạm trù các vị nhóm không có bộ phân loại vật con.
:::

::: exercise exr:etop-omega-injective {level=2}
Chỉ ra rằng $\Omega$ là nội xạ trong một topos: với mỗi đơn cấu $m \colon A \rightarrowtail X$ và mỗi $\phi \colon A \to \Omega$, có $\psi \colon X \to \Omega$ với $\psi m = \phi$. Chỉ ra điều tương tự cho mỗi $PB$.
:::

::: exercise exr:etop-embed-injective {level=2}
Chỉ ra rằng mỗi vật của một topos có một đơn cấu vào một vật nội xạ.
:::

::: exercise exr:etop-degenerate {level=2}
Cho $\mathcal{E}$ là một topos với $0 \cong 1$. Chỉ ra rằng $\mathcal{E}$ tương đương với phạm trù có đúng một vật và đúng một mũi tên.
:::

::: exercise exr:etop-vertex-logical {level=2}
Chỉ ra rằng hàm tử từ phạm trù các đồ thị hữu hạn đến $\mathsf{FinSet}$ gửi một đồ thị đến tập các đỉnh của nó là logic.
:::

::: exercise exr:etop-subtraction {level=2}
Cho $N$ là một vật số tự nhiên trong một topos. Hãy dựng một ánh xạ $p \colon N \to N$ với $p 0 = 0$ và $p s = 1_N$. Gợi ý: trước hết hãy dựng $q \colon N \to N \times N$ với $q 0 = (0, 0)$ và $q s = (\pi_2, s \pi_2) q$. Sau đó hãy định nghĩa phép trừ cắt cụt $\mathrm{sub} \colon N \times N \to N$ với $\mathrm{sub}(0, a) = a$ và $\mathrm{sub}(s k, a) = p \, \mathrm{sub}(k, a)$, và tính nó trong các tập hợp.
:::

::: exercise exr:etop-sub-one {level=2}
Một topos có đủ phần tử toàn cục có $\operatorname{Sub}(1) = \{0, 1\}$ với $0 \neq 1$. Chỉ ra rằng điều ngược lại không đúng: hãy xét các tập hữu hạn có một tác động của nhóm có hai phần tử.
:::

::: exercise exr:etop-finset-etcs {level=2}
Chỉ ra rằng $\mathsf{FinSet}$ thỏa mãn mọi điều kiện của @def:etop-etcs trừ một điều kiện.
:::

::: exercise exr:etop-partial-maps {level=3}
Một ánh xạ bộ phận $X \rightharpoonup B$ là một vật con $U \rightarrowtail X$ cùng một ánh xạ $U \to B$. Cho $K \rightarrowtail PB \times B \times B$ là vật con của các bộ ba $(S, b, c)$ với $b \in S$ và $c \in S$. Như với $B^A$ trong @sec:etop-exponentials, cho $\tilde{B} \rightarrowtail PB$ là tích thớ của $\tau \colon 1 \to \Omega^{B \times B}$ kéo lùi theo chuyển vị của ánh xạ phân loại của $K \Rightarrow (PB \times \Delta_B)$. Chỉ ra rằng các ánh xạ bộ phận $X \rightharpoonup B$ tương ứng với các ánh xạ $X \to \tilde{B}$, một cách tự nhiên theo $X$. Hãy tìm $\tilde{B}$ trong các tập hợp.
:::

::: exercise exr:etop-infinity {level=3}
Cho $f \colon X \to X$ là một hàm đơn ánh và $x_0 \in X$ không thuộc ảnh của $f$. Cho $N_0$ là tập con nhỏ nhất của $X$ chứa $x_0$ và đóng với $f$. Chỉ ra rằng $N_0$, cùng $x_0$ và $f$, là một vật số tự nhiên trong $\mathsf{Set}$.
:::

::: exercise exr:etop-filtered-union {level=3}
Cho $\mathcal{E}$ là một phạm trù và $(\mathcal{E}_i)_{i \in I}$ là một họ khác rỗng các phạm trù con đầy đủ có hợp là $\mathcal{E}$. Giả sử mỗi $\mathcal{E}_i$ là một topos, hai phạm trù con bất kỳ nằm trong một phạm trù con thứ ba, và mỗi phép bao hàm $\mathcal{E}_i \subseteq \mathcal{E}_j$ là logic. Chỉ ra rằng $\mathcal{E}$ là một topos.
:::

::: exercise exr:etop-pi-partial {level=4}
Chứng minh có hướng dẫn này dựng $\Pi_f$ từ các ánh xạ bộ phận, không dùng các phạm trù lát cắt. Cho $f \colon A \to B$ và $p \colon X \to A$ là các ánh xạ trong một topos, và cho $\tilde{X}$ phân loại các ánh xạ bộ phận (@exr:etop-partial-maps).

1. Chỉ ra rằng các ánh xạ $Y \to \tilde{X}^A$ tương ứng với các ánh xạ bộ phận $Y \times A \rightharpoonup X$, một cách tự nhiên theo $Y$.
2. Với một vật con $S$ của $Z \times A$, cho $\forall(S) \rightarrowtail Z$ là tích thớ của $\tau \colon 1 \to \Omega^A$ kéo lùi theo chuyển vị của $\chi_S$. Chỉ ra rằng $y \colon Y \to Z$ phân tích qua $\forall(S)$ khi và chỉ khi $(y \times 1_A)^{-1}(S) = Y \times A$.
3. Đặt $Z = B \times \tilde{X}^A$, và cho $(D, g)$ là ánh xạ bộ phận trên $Z \times A$ mà phép chiếu lên $\tilde{X}^A$ mang theo. Cho $E \rightarrowtail Z \times A$ là vật con của các $(b, v, a)$ với $f a = b$, và cho $Q \rightarrowtail D$ là bộ cân bằng của $p g$ và $\pi_A$. Đặt $W = \forall\bigl((D \Leftrightarrow E) \wedge (D \Rightarrow Q)\bigr)$.
4. Chỉ ra rằng các ánh xạ $(Y, q) \to (W, \pi_B)$ trên $B$ tương ứng với các ánh xạ $f^*(Y, q) \to (X, p)$ trên $A$. Vậy $(W, \pi_B)$ là $\Pi_f(X, p)$.
:::

::: exercise exr:etop-lean-balanced {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng một phạm trù có một bộ phân loại vật con là cân bằng, dưới dạng một thể hiện của `CategoryTheory.Balanced`. Hãy dùng `regularMonoOfMono` và `isIso_of_regularMono_of_epi`.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao $\mathsf{FinSet}$ là một topos nhưng không phải là một topos Grothendieck.
2. Các tiên đề đòi hỏi các vật tập lũy thừa, và các đối giới hạn tự động có được. Vì sao điều ngược lại là không thể?
3. Những kết quả nào của chương này đúng trong $\mathsf{Set}$ khi không có tiên đề chọn?
4. Dự án: Hãy mở rộng gói `examples/F10/finitetopos` để tính $\Omega$ và $\Rightarrow$ cho các tập hữu hạn có một hoán vị.
