---
title: Phạm trù các phần tử
source: content/F6-category-theory/04-yoneda/06-yon-elements.md
source_hash: "46a8f952"
translator: agent
reviewed_by: ""
---

Một phần tử phổ dụng của $F$ là một phần tử mà từ mỗi phần tử có đúng một cấu xạ tới nó. Nghe giống một vật cuối, và nó đúng là một vật cuối, trong một phạm trù dựng từ các phần tử của $F$.

::: definition def:yon-elements (Phạm trù các phần tử)
Cho $F$ là một tiền bó trên $\mathcal{C}$. **Phạm trù các phần tử** $\operatorname{el}(F)$ có các vật là các cặp $(X, x)$ với $X$ là một vật của $\mathcal{C}$ và $x \in F(X)$. Một cấu xạ $(Y, y) \to (X, x)$ là một cấu xạ $f \colon Y \to X$ của $\mathcal{C}$ với $F(f)(x) = y$. Hợp thành và cấu xạ đồng nhất là của $\mathcal{C}$. Với một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$, phạm trù $\operatorname{el}(G)$ có cùng các vật, và một cấu xạ $(X, x) \to (Y, y)$ là một $f \colon X \to Y$ với $G(f)(x) = y$.
:::

::: lean def:yon-elements
:::

Hợp thành là một cấu xạ của $\operatorname{el}(F)$. Nếu $F(f)(x) = y$ và $F(g)(y) = z$ với $g \colon Z \to Y$, thì $F(f \circ g)(x) = F(g)(F(f)(x)) = z$. Cấu xạ đồng nhất $1_X$ là một cấu xạ $(X, x) \to (X, x)$ vì $F(1_X) = 1_{F(X)}$. Các luật đúng vì chúng đúng trong $\mathcal{C}$. Ánh xạ $(X, x) \mapsto X$, $f \mapsto f$ là một hàm tử $\operatorname{el}(F) \to \mathcal{C}$.

Nhắc lại từ @sec:eqv-invariance rằng một vật là *vật cuối* khi mỗi vật có đúng một cấu xạ tới nó, và là *vật đầu* khi nó có đúng một cấu xạ tới mỗi vật.

::: theorem thm:yon-elements (Phép biểu diễn là phần tử cuối) {lean="none: thư viện này chỉ có dạng cho hàm tử hiệp biến, chưa có tiêu chuẩn để hàm tử biểu diễn được"}
Cho $F$ là một tiền bó trên một phạm trù nhỏ địa phương $\mathcal{C}$. Các vật cuối của $\operatorname{el}(F)$ chính là các phần tử phổ dụng của $F$. Vì vậy $F$ biểu diễn được khi và chỉ khi $\operatorname{el}(F)$ có một vật cuối. Với một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$, các vật đầu của $\operatorname{el}(G)$ chính là các phần tử phổ dụng của $G$.
:::

::: proof
Các cấu xạ $(Y, y) \to (A, a)$ của $\operatorname{el}(F)$ là các cấu xạ $f \colon Y \to A$ với $F(f)(a) = y$. Vì vậy $(A, a)$ là vật cuối khi và chỉ khi, với mỗi $(Y, y)$, có đúng một $f$ như thế. Đây chính là @def:yon-universal-element. Theo @prop:yon-universal, $F$ biểu diễn được khi và chỉ khi nó có một phần tử phổ dụng. Trường hợp hiệp biến cũng vậy, với các mũi tên của $\operatorname{el}(G)$ đảo chiều.
:::

Với @thm:yon-elements, @thm:yon-unique là một trường hợp của một sự kiện đơn giản: hai vật cuối của một phạm trù đẳng cấu với nhau qua đúng một đẳng cấu. Mỗi vật có đúng một cấu xạ tới vật kia và đúng một cấu xạ tới chính nó, là cấu xạ đồng nhất.

::: example ex:yon-elements (Phạm trù các phần tử)
1. *Tập lũy thừa.* Với tiền bó $\mathcal{P}$ trên $\mathsf{Set}$, một vật của $\operatorname{el}(\mathcal{P})$ là một tập cùng một tập con $(Y, T)$. Một cấu xạ $(Y, T) \to (X, S)$ là một ánh xạ $f$ với $f^{-1}(S) = T$. Vật $(\{0, 1\}, \{1\})$ là vật cuối, như @prop:yon-power-set phát biểu.
2. *Tác động nhóm.* Cho $F$ là một tác động phải của một nhóm $G$ lên một tập $X$, một tiền bó trên $\mathsf{B}G$. Các vật của $\operatorname{el}(F)$ là các điểm của $X$, và một cấu xạ $y \to x$ là một phần tử $g$ với $x \cdot g = y$. Mỗi cấu xạ có một nghịch đảo, $g^{-1}$, nên $\operatorname{el}(F)$ là một grupoit. Nó được gọi là *grupoit tác động*. Hai điểm đẳng cấu với nhau khi và chỉ khi chúng nằm trong cùng một quỹ đạo, và các tự đẳng cấu của $x$ tạo thành nhóm con ổn định của $x$. Một điểm $x$ là vật cuối khi mỗi $y$ là $x \cdot g$ với đúng một $g$, nên $F$ biểu diễn được khi và chỉ khi tác động là bắc cầu và mọi nhóm con ổn định đều tầm thường. Khi đó $X$ là một bản sao của $G$ tác động lên chính nó, $\operatorname{Hom}(-, \ast)$.
3. *Đồ thị.* Cho $F$ là một đồ thị, xem như một tiền bó trên cặp song song $u, v \colon 0 \to 1$. Các vật của $\operatorname{el}(F)$ là các đỉnh $(0, p)$ và các cạnh $(1, e)$. Ngoài các cấu xạ đồng nhất, có hai cấu xạ từ các đỉnh tới mỗi cạnh $e$: $u$ từ đỉnh đầu của nó và $v$ từ đỉnh cuối của nó. Một đỉnh $(0, p)$ là vật cuối chỉ khi nó là phần tử duy nhất, tức là $F$ là đồ thị $\operatorname{Hom}(-, 0)$, có một đỉnh và không có cạnh. Một cạnh là vật cuối khi nó có đúng một cấu xạ từ mỗi đỉnh, và từ mỗi cạnh. Điều này chỉ xảy ra khi $F$ là đồ thị $\operatorname{Hom}(-, 1)$, có hai đỉnh và một cạnh nối chúng.
:::

@fig:yon-elements vẽ grupoit tác động của $S_3$ tác động lên ba điểm. Nó có ba vật, đều đẳng cấu với nhau, và hai cấu xạ giữa mỗi cặp. Không vật nào là vật cuối, nên tác động này không biểu diễn được. Các nhóm con ổn định của nó có hai phần tử, nên nó không phải là $S_3$ tác động lên chính nó.

::: figure fig:yon-elements {fig=f6-yon-elements width=0.85}
Phạm trù các phần tử của tác động của $S_3$ lên $\{1, 2, 3\}$ cho bởi $x \cdot g = g^{-1}(x)$. Bên trái: tác động, xem như một tiền bó trên $\mathsf{B}S_3$, với $s = (1\,2)$ và $t = (1\,2\,3)$. Bên phải: grupoit tác động, với ba vật của nó và các cấu xạ $s$ màu mực và $t$ màu nhấn. Một cấu xạ $g \colon y \to x$ nghĩa là $x \cdot g = y$. Chương trình dựng phạm trù các phần tử, và tìm được $18$ cấu xạ, mỗi cấu xạ đều khả nghịch, với hai cấu xạ giữa mỗi cặp vật và không có vật cuối. Với $S_3$ tác động lên chính nó, chương trình tìm được $36$ cấu xạ và sáu vật cuối.
:::

Phạm trù các phần tử của một tiền bó trên $\mathcal{C}$ là nơi các phần tử của tiền bó gặp các cấu xạ của $\mathcal{C}$. Chương 5 dùng nó để dựng mọi tiền bó từ các tiền bó biểu diễn được, dưới dạng một đối giới hạn.

::: check chk:yon-elements
1. Trong phạm trù các phần tử của đồ thị $\operatorname{Hom}(-, 1)$, vật nào là vật cuối?
2. Với hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$, hãy chứng minh rằng $(\mathbb{Z}, 1)$ là vật đầu trong $\operatorname{el}(U)$.
3. Cho $G = \mathbb{Z}/4$ tác động lên chính nó từ bên phải, và lên tập $\{0, 1\}$ bởi $x \cdot g = x + g \bmod 2$. Mỗi phạm trù các phần tử có bao nhiêu vật là vật cuối?
:::
