---
title: Lời giải
source: content/G1-topology/04-connected-spaces/solutions.md
source_hash: "76f70dac"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tcon-connected
1. Không gian thứ nhất là rời rạc, và $\{ 0 \}$ vừa mở vừa đóng, nên nó không liên thông. Không gian thứ hai là không gian Sierpiński với các điểm được đặt tên lại, và nó liên thông: tập mở thực sự khác rỗng duy nhất của nó là $\{ 0 \}$, và tập này không đóng.
2. Tập $f(X)$ liên thông theo @thm:tcon-image, và các tập con liên thông của $\mathbb{R}$ là các khoảng.
3. Mỗi đường tròn liên thông, vì là ảnh liên tục của $[0, 1]$, và hai đường tròn có một điểm chung. Áp dụng @thm:tcon-union.
:::

::: answer chk:tcon-products
1. Cả hai nhân tử đều liên thông, nên tích liên thông theo @thm:tcon-products.
2. Không, khi $X$ khác rỗng. Các tập $X \times \{ a \}$ và $X \times \{ b \}$ tạo thành một phép tách.
3. Một tập mở cơ sở của tôpô tích chỉ ràng buộc hữu hạn tọa độ, và một dãy trùng với một điểm cho trước tại các tọa độ đó và bằng $0$ sau chúng thì nằm trong tập ấy. Trong tôpô hộp, hộp $\prod_n (1, 2)$ không chứa dãy nào như vậy.
:::

::: answer chk:tcon-components
1. Các thành phần liên thông là $[0, 1]$, $(2, 3)$ và $\{ 4 \}$, các khoảng lớn nhất nằm trong tập.
2. Tập $\{ 1, 2 \}$ vừa mở vừa đóng, và với tư cách không gian con nó có các tập mở $\varnothing$, $\{ 1 \}$, $\{ 1, 2 \}$, nên nó liên thông. Các thành phần liên thông là $\{ 1, 2 \}$ và $\{ 3 \}$.
3. Cho $h \colon X \to Y$ là một phép đồng phôi và $C$ là một thành phần liên thông của $X$. Khi đó $h(C)$ liên thông, nên nó nằm trong một thành phần liên thông $D$. Tập $h^{-1}(D)$ liên thông và chứa $C$, nên nó bằng $C$, và $h(C) = D$.
:::

::: answer chk:tcon-paths
1. Ánh xạ $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ là một toàn ánh liên tục từ $[0, 1]$ lên $S^1$, nên $S^1$ liên thông đường theo @thm:tcon-paths.
2. Hợp của các trục là liên thông đường, đi qua gốc tọa độ. Hợp của các nửa đường thẳng mở không liên thông: mỗi nửa đường thẳng là vết của một nửa mặt phẳng mở, nên hai nửa đường thẳng tạo thành một phép tách.
3. Một đường đi trong một không gian rời rạc là hằng, vì ảnh của nó liên thông và các thành phần liên thông là các điểm.
:::

::: answer chk:tcon-local
1. Không. Mỗi tập mở quanh $0$ chứa các điểm $1/n$, và một tập của không gian con chứa $0$ và một điểm $1/n$ nào đó thì không liên thông, vì $\{ 1/n \}$ vừa mở vừa đóng trong nó.
2. Một tập con liên thông của $\mathbb{Q}$ có nhiều nhất một điểm, vì giữa hai số hữu tỉ có một số vô tỉ $c$, và các tập ở hai phía của $c$ tách chúng ra. Một tập mở khác rỗng của $\mathbb{Q}$ là vô hạn, nên nó không liên thông.
3. Không gian $X$ mở trong chính nó, nên các thành phần liên thông của nó là các thành phần liên thông đường theo @thm:tcon-open-path-connected. Có một thành phần liên thông, nên có một thành phần liên thông đường.
:::

::: answer chk:tcon-invariants
1. Bỏ đi $0$ thì $[0, 1)$ vẫn liên thông. Bỏ đi một điểm bất kỳ của $(0, 1)$ thì còn lại hai thành phần liên thông. Một phép đồng phôi sẽ đưa $0$ tới một điểm mà khi bỏ đi thì còn lại một thành phần liên thông.
2. Chữ L, một đoạn thẳng bị gập, có điểm cắt. Chữ O, một đường tròn, không có điểm cắt nào.
3. Mỗi điểm của $\mathbb{R}$ là một điểm cắt, còn $0$ không phải là điểm cắt của $[0, 1]$.
:::

## Bài tập

::: solution exr:tcon-plane-sets
1. Liên thông đường. Một điểm có $x$ hữu tỉ nằm trên đường thẳng đứng đi qua nó, và một điểm có $y$ hữu tỉ nằm trên đường nằm ngang đi qua nó. Các đường này nằm trong tập, và mỗi đường thẳng đứng với $x$ hữu tỉ gặp mỗi đường nằm ngang với $y$ hữu tỉ.
2. Không liên thông: đường thẳng đứng $x = \sqrt{2}$ tách nó ra.
3. Không liên thông: hai đĩa mở rời nhau, mở và khác rỗng.
4. Liên thông đường: đoạn thẳng từ một điểm của một trong hai đĩa tới $(1, 0)$ nằm trong đĩa đó, trừ đầu mút của nó.
:::

::: solution exr:tcon-q-cantor
1. Theo @chk:tcon-local, các tập con liên thông của $\mathbb{Q}$ là các điểm. Với các tựa thành phần, tập $\mathbb{Q} \cap (-\infty, c)$ với $c$ vô tỉ là vừa mở vừa đóng, nên hai số hữu tỉ bất kỳ nằm trong các tập vừa mở vừa đóng khác nhau.
2. Hai điểm $x < y$ của tập Cantor nằm trong hai khoảng khác nhau ở một bước nào đó của phép dựng nó. Các điểm của tập Cantor nằm trong một trong các khoảng này tạo thành một tập vừa mở vừa đóng.
:::

::: solution exr:tcon-sorgenfrey
Tập $[a, b)$ là một tập mở cơ sở, và phần bù $(-\infty, a) \cup [b, \infty)$ của nó là một hợp của các tập cơ sở. Với $x < y$, tập $[x, y)$ vừa mở vừa đóng, chứa $x$ và không chứa $y$, nên không có tập liên thông nào chứa cả hai. Đường thẳng này không liên thông địa phương, vì một tập mở quanh $x$ chứa một tập $[x, y)$ nào đó, và tập này không liên thông.
:::

::: solution exr:tcon-union-proof
Đặt $B_n = A_1 \cup \dots \cup A_n$. Nếu $B_n$ liên thông thì $B_n$ và $A_{n + 1}$ liên thông và gặp nhau, nên $B_{n+1}$ liên thông theo phần 1. Mọi tập $B_n$ đều chứa $A_1$. Nếu $A_1$ rỗng thì cả hợp cũng rỗng. Nếu không, chúng có một điểm chung, và phần 1 chứng tỏ rằng $\bigcup_n B_n$ liên thông.
:::

::: solution exr:tcon-cofinite
1. Hai tập mở khác rỗng có phần bù hữu hạn, nên chúng gặp nhau, vì $X$ vô hạn. Vậy $X$ không có phép tách nào. Tôpô con trên một tập con vô hạn lại là tôpô đối hữu hạn.
2. Tập $\mathbb{N}$ với tôpô đối hữu hạn là đếm được và liên thông, và không gian Sierpiński cũng vậy.
:::

::: solution exr:tcon-path-relation
Tính phản xạ và tính đối xứng như trong bài. Cho $\alpha$ nối $x$ với $y$ và $\beta$ nối $y$ với $z$. Đặt $\gamma(t) = \alpha(2t)$ với $t \le \tfrac12$ và $\gamma(t) = \beta(2t - 1)$ với $t \ge \tfrac12$. Hai công thức trùng nhau tại $t = \tfrac12$, nơi cả hai đều cho $y$. Chúng liên tục trên các tập đóng $[0, \tfrac12]$ và $[\tfrac12, 1]$, nên $\gamma$ liên tục theo @thm:tmap-pasting, và nó nối $x$ với $z$.
:::

::: solution exr:tcon-interval-square
1. Điểm $\tfrac12$ là một điểm cắt của $[0, 1]$. Hình vuông bỏ đi một điểm là liên thông đường: hai điểm của nó được nối bằng một đoạn thẳng, hoặc bằng hai đoạn thẳng qua một điểm thứ ba khi đoạn thẳng kia chứa điểm bị bỏ đi.
2. Hai điểm của đường tròn chia nó thành hai cung mở, mỗi cung là vết của một nửa mặt phẳng mở. Trong đường theta, bỏ đi một điểm trong trên mỗi cung của hai cung. Phần còn lại chứa cung thứ ba cùng với cả hai đỉnh, và mỗi mảnh còn lại được nối với một đỉnh. Vậy đường tròn không có cặp điểm nào mà khi bỏ đi nó vẫn liên thông, còn đường theta có một cặp như vậy.
3. Đường tròn bỏ đi hai điểm thì không liên thông. Mặt cầu bỏ đi hai điểm là liên thông đường, nhờ phép chiếu nổi từ một trong hai điểm đó: nó đồng phôi với mặt phẳng bỏ đi một điểm.
:::

::: solution exr:tcon-sine-local
1. Cho $N$ là tập các điểm của đường cong có khoảng cách tới $(0, 0)$ nhỏ hơn $\tfrac12$, và cho $V \subseteq N$ mở với $(0, 0) \in V$. Khi đó $V$ chứa một điểm $(x_0, \sin(1/x_0))$ của đồ thị. Lấy $c \in (0, x_0)$ với $\sin(1/c) = 1$. Điểm duy nhất của đường cong nằm trên đường thẳng $x = c$ là $(c, 1)$, và điểm này không thuộc $N$. Vậy các điểm của $V$ ở hai phía của đường thẳng này tạo thành một phép tách của $V$.
2. Theo @thm:tcon-open-path-connected với $U = X$, mỗi thành phần liên thông là mở. Nó đóng theo @prop:tcon-components-partition.
:::

::: solution exr:tcon-lean
Mathlib cho cả hai sự kiện, dưới tên `IsConnected.image` và `isConnected_univ_pi`:

```lean
example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] (s : Set X)
    (hs : IsConnected s) (f : X → Y) (hf : Continuous f) : IsConnected (f '' s) :=
  hs.image f hf.continuousOn

example {ι : Type*} {X : ι → Type*} [∀ i, TopologicalSpace (X i)] (s : ∀ i, Set (X i))
    (hs : ∀ i, IsConnected (s i)) : IsConnected (Set.univ.pi s) :=
  isConnected_univ_pi.mpr hs
```
:::

::: solution exr:tcon-products-proof
1. Mỗi phép chiếu liên tục và là toàn ánh, vì $X$ khác rỗng. Áp dụng @thm:tcon-image.
2. Gửi $y \in \prod_{i \in F} X_i$ tới điểm $x$ với $x_i = y_i$ khi $i \in F$ và $x_i = a_i$ khi ngược lại. Mỗi tọa độ của ánh xạ này là một phép chiếu hoặc một hằng, nên nó liên tục theo @thm:spq-product-universal. Ánh xạ ngược của nó là thu hẹp của phép chiếu lên các tọa độ trong $F$, nên nó cũng liên tục.
3. Chọn $x$ với $x_i \ne a_i$ cho vô hạn chỉ số $i$. Khi đó $x \notin D$, nhưng $x \in \overline{D} = X$.
:::

::: solution exr:tcon-quasi-proof
Các tựa thành phần là các lớp của quan hệ trong bài, nên chúng tạo thành một phân hoạch của $X$. Mỗi tựa thành phần là một giao của các tập đóng, nên nó đóng. Với phần 2, cho $W$ vừa mở vừa đóng với $x \in W$. Khi đó $W \cap C(x)$ vừa mở vừa đóng trong tập liên thông $C(x)$ và chứa $x$, nên nó bằng $C(x)$. Vậy $C(x) \subseteq W$ với mỗi tập $W$ như vậy, và $C(x) \subseteq Q(x)$.
:::

::: solution exr:tcon-local-quotient
1. Cho $x \in q^{-1}(C)$ và cho $K$ là thành phần liên thông của $x$ trong $q^{-1}(W)$. Khi đó $q(K)$ liên thông, nằm trong $W$ và chứa $q(x) \in C$, nên $q(K) \subseteq C$ và $K \subseteq q^{-1}(C)$.
2. Theo phần 1 và @thm:tcon-open-path-connected cho $X$, tập $q^{-1}(C)$ là một hợp của các tập mở. Vậy $C$ mở, vì $q$ là một ánh xạ thương, và $Y$ liên thông địa phương theo cùng định lý đó.
:::

::: solution exr:tcon-cofinite-paths
Các điểm là đóng trong tôpô đối hữu hạn, nên các tập $\gamma^{-1}(n)$ là đóng. Chúng rời nhau, có đếm được tập như vậy, chúng phủ $[0, 1]$, và có hai tập trong số đó khác rỗng, là các tập ứng với $\gamma(0)$ và $\gamma(1)$. @exr:mcon-sierpinski chứng tỏ rằng điều này không thể xảy ra.
:::

::: solution exr:tcon-compact-quasi
Cho $x \in Q$, và giả sử $x \in A$. Mỗi điểm $y$ của tập compact $X \setminus (U \cup V)$ nằm ngoài $Q$, nên có một tập vừa mở vừa đóng $W_y$ chứa $x$ mà không chứa $y$. Các phần bù của các tập $W_y$ phủ $X \setminus (U \cup V)$, nên hữu hạn phần bù trong số đó đã phủ. Cho $W$ là giao của hữu hạn tập $W_y$ đó. Khi đó $W$ vừa mở vừa đóng, chứa $x$, và $W \subseteq U \cup V$. Tập $W \cap U$ mở, và nó bằng $W \setminus V$, nên nó đóng. Nó chứa $x$, nên $Q \subseteq W \cap U$. Nhưng $B \subseteq Q$ nằm trong $V$, mà $V$ không gặp $U$. Vậy $Q$ liên thông. Nó chứa $C(x)$ theo @prop:tcon-quasi, và nó là một tập liên thông chứa $x$, nên $Q = C(x)$.
:::

::: solution exr:tcon-sura-bura
1. Một tập vừa mở vừa đóng gặp tập liên thông $C$ thì chứa $C$, nên các tập vừa mở vừa đóng chứa một điểm $x$ của $C$ chính là các tập vừa mở vừa đóng chứa $C$. Giao của chúng là $Q(x) = C(x) = C$.
2. Như trong @exr:tcon-compact-quasi, với $U$ thay cho $U \cup V$: tập compact $X \setminus U$ được phủ bởi các phần bù của hữu hạn tập vừa mở vừa đóng chứa $C$, và giao của các tập này là $W$.
3. Các thành phần liên thông là các điểm. Với $x$ trong một tập mở $U$, phần 2 cho một tập vừa mở vừa đóng $W$ với $x \in W \subseteq U$.
:::

::: solution exr:tcon-lennes
1. Nếu $A = P \cup Q$ với $P, Q$ tách rời và khác rỗng thì $P = A \setminus \overline{Q}$ và $Q = A \setminus \overline{P}$ mở trong $A$, và chúng tạo thành một phép tách. Ngược lại, cho $(P, Q)$ là một phép tách của $A$. Khi đó $P$ đóng trong $A$, nên $P = A \cap \overline{P}$, và $Q \cap \overline{P} = \varnothing$. Tương tự, $P \cap \overline{Q} = \varnothing$.
2. Các tập đóng rời nhau là bao đóng của chính chúng. Bao đóng $[0, 1]$ của $(0, 1)$ không gặp $(1, 2)$, và bao đóng $[1, 2]$ của $(1, 2)$ không gặp $(0, 1)$. Bao đóng của $(1, 2)$ chứa $1 \in (0, 1]$.
:::
