---
title: Lời giải
source: content/G1-topology/02-maps-and-homeomorphisms/solutions.md
source_hash: "eb7df038"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tmap-continuity
1. Chỉ các ánh xạ hằng. Nếu $f(a) \ne f(b)$, một khoảng mở quanh $f(b)$ không chứa $f(a)$ có nghịch ảnh là $\{ b \}$, không phải tập mở.
2. Các tập đóng của tôpô đối hữu hạn là các tập hữu hạn và $\mathbb{R}$. Một đơn ánh có nghịch ảnh hữu hạn với mỗi tập hữu hạn, và nghịch ảnh của $\mathbb{R}$ là $\mathbb{R}$. Vậy nó liên tục theo (2) của @thm:tmap-equivalent-forms.
3. Nếu $f$ liên tục tại $x$ và $V$ là một lân cận của $f(x)$, thì $f^{-1}(V)$ chứa một lân cận $U$ của $x$, nên nó cũng là một lân cận của $x$. Ngược lại, lấy $U = f^{-1}(V)$; khi đó $f(U) \subseteq V$.
:::

::: answer chk:tmap-building
1. Các tập $(-\infty, 0]$ và $[0, \infty)$ đóng, các ánh xạ $x$ và $x^2$ liên tục trên chúng, và chúng trùng nhau tại $0$. Áp dụng @thm:tmap-pasting.
2. Các tập $(a, \infty)$ mở đối với tôpô thông thường, nên ánh xạ đồng nhất liên tục. Nghịch ảnh của $(0, \infty)$ qua $x \mapsto -x$ là $(-\infty, 0)$, không mở trong $R$.
3. Lấy $A = [0, 1)$ và $B = \mathbb{R} \setminus A$, với ánh xạ $0$ trên $A$ và $1$ trên $B$. Không tập nào trong hai tập là mở hay đóng, và ánh xạ dán được nhảy tại $0$ và tại $1$.
:::

::: answer chk:tmap-homeomorphisms
1. Ánh xạ $t \mapsto t/(1 - t)$, với ánh xạ ngược $s \mapsto s/(1 + s)$.
2. Không. Ánh xạ đồng nhất là một song ánh liên tục, nhưng ánh xạ ngược của nó không liên tục: $\{ 0 \}$ mở trong tôpô rời rạc nhưng không mở trong tôpô thông thường.
3. Vì $f$ liên tục, $f(\overline{A}) \subseteq \overline{f(A)}$ theo @exr:tmap-closure-image. Áp dụng điều này cho $f^{-1}$ và $f(A)$ ta được $f^{-1}(\overline{f(A)}) \subseteq \overline{A}$, nên $\overline{f(A)} \subseteq f(\overline{A})$.
:::

::: answer chk:tmap-open-closed
1. Hàm mũ là một phép đồng phôi từ $\mathbb{R}$ lên tập mở $(0, \infty)$, nên nó biến các tập mở thành các tập mở của $(0, \infty)$, và các tập này mở trong $\mathbb{R}$. Tập đóng $\mathbb{R}$ đi tới $(0, \infty)$, một tập không đóng.
2. Mỗi tập con của một không gian rời rạc vừa mở vừa đóng.
3. Nếu $f$ và $g$ mở và $U$ mở, thì $f(U)$ mở, và $g(f(U))$ cũng vậy.
:::

::: answer chk:tmap-initial-final
1. Các tập $f^{-1}(V)$ với $V$ mở trong $\mathbb{R}$. Chúng đã tạo thành một tôpô, vì nghịch ảnh giữ nguyên hợp và giao.
2. Nghịch ảnh của $\{ 0 \}$, $\{ 1 \}$ là $(-\infty, 0)$ và $[0, \infty)$; chỉ tập thứ nhất là mở. Vậy các tập mở là $\varnothing$, $\{ 0 \}$ và $\{ 0, 1 \}$, một bản sao của không gian Sierpiński.
3. Tôpô đầu của một họ rỗng là tôpô thô, vì tiền cơ sở rỗng sinh ra $\{ \varnothing, X \}$. Tôpô cuối của một họ rỗng là tôpô rời rạc, vì mỗi tập đều thỏa điều kiện rỗng.
:::

::: answer chk:tmap-sequences
1. Một dãy hội tụ tới $x$ đúng khi nó bằng $x$ kể từ một chỉ số nào đó, vì $\{ x \}$ là một lân cận của $x$. Một dãy như vậy đi tới một dãy bằng $f(x)$ kể từ một chỉ số nào đó, và dãy này hội tụ tới $f(x)$ trong mọi không gian.
2. Theo @prop:tsp-cocountable-sequences, các dãy hội tụ của $\mathbb{R}_c$ bằng giới hạn của chúng kể từ một chỉ số nào đó, và phần 1 áp dụng được.
:::

## Bài tập

::: solution exr:tmap-finite-maps
1. $f^{-1}(\{ a \}) = \{ b \}$ không mở, nên $f$ không liên tục. Với $g$, nghịch ảnh của $\{ a \}$ và $\{ a, b \}$ là $\{ a, b \}$ và $X$, nên $g$ liên tục. Với $h$, cả hai nghịch ảnh đều là $\{ a \}$, nên $h$ liên tục.
2. Một phép đồng phôi biến tập mở khác rỗng nhỏ nhất $\{ a \}$ lên chính nó, và biến tập mở $\{ a, b \}$ có hai điểm lên chính nó. Vậy nó giữ nguyên $a$, rồi $b$, rồi $c$.
:::

::: solution exr:tmap-intervals
1. Ánh xạ này là một song ánh, và nó cùng ánh xạ ngược $s \mapsto (s - a)/(b - a)$ đều là đa thức, nên chúng liên tục.
2. Ánh xạ ngược là $s \mapsto s/(1 + s)$, và cả hai ánh xạ đều là thương của các đa thức với mẫu số khác không.
:::

::: solution exr:tmap-identity
Ánh xạ đồng nhất từ $(\mathbb{R}, \mathcal{T})$ vào $(\mathbb{R}, \mathcal{T}')$ liên tục đúng khi $\mathcal{T}' \subseteq \mathcal{T}$. Tôpô đối hữu hạn nằm trong ba tôpô kia, và mỗi tôpô nằm trong tôpô rời rạc. Tôpô thông thường và tôpô đối đếm được không so sánh được. Tập $(0, 1)$ mở trong tôpô thứ nhất nhưng không mở trong tôpô thứ hai, còn các số vô tỉ tạo thành một tập mở trong tôpô thứ hai nhưng không mở trong tôpô thứ nhất. Ngoài bốn ánh xạ đồng nhất từ một tôpô vào chính nó, các ánh xạ liên tục đi từ tôpô đối đếm được, tôpô thông thường và tôpô rời rạc vào tôpô đối hữu hạn. Chúng cũng đi từ tôpô rời rạc vào tôpô đối đếm được và tôpô thông thường.
:::

::: solution exr:tmap-sierpinski
Các tập mở của $S$ là $\varnothing$, $\{ 1 \}$ và $S$, với các nghịch ảnh $\varnothing$, $f^{-1}(1)$ và $X$. Vậy $f$ liên tục đúng khi $f^{-1}(1)$ mở. Một ánh xạ $X \to S$ được xác định bởi tập mà tại đó nó bằng $1$, nên ánh xạ $U \mapsto \chi_U$ là một song ánh từ các tập mở lên các ánh xạ liên tục.
:::

::: solution exr:tmap-pasting-proof
1. Với $F$ đóng trong $Y$, $h^{-1}(F) = \bigcup_{j=1}^{k} f_j^{-1}(F)$, trong đó $f_j$ là ánh xạ trên $A_j$. Như trong chứng minh của @thm:tmap-pasting, mỗi $f_j^{-1}(F)$ đóng trong $X$, và một hợp hữu hạn các tập đóng là tập đóng.
2. Với $V$ mở trong $Y$, $h^{-1}(V) = \bigcup_i f_i^{-1}(V)$. Tập $f_i^{-1}(V)$ mở trong $U_i$, nên nó bằng $O \cap U_i$ với một tập mở $O$ nào đó của $X$, và nó mở trong $X$. Một hợp bất kỳ các tập mở là tập mở.
:::

::: solution exr:tmap-graph-closed
1. Cho $(x, y)$ nằm ngoài đồ thị, tức là $y \ne f(x)$. Chọn hai tập mở rời nhau $V \ni y$ và $W \ni f(x)$. Khi đó $f^{-1}(W) \times V$ mở, chứa $(x, y)$, và không gặp đồ thị: nếu $(x', f(x'))$ nằm trong nó, thì $f(x')$ sẽ nằm trong $W \cap V$. Vậy phần bù của đồ thị là tập mở.
2. Đồ thị là $\{ (0, 0), (1, 1) \}$. Mỗi tập mở cơ sở $U \times V$ chứa $(1, 0)$ có $1 \in U$ và $0 \in V$, nên $V = S$, và nó chứa $(1, 1)$. Vậy phần bù của đồ thị không mở.
:::

::: solution exr:tmap-closure-image
Cho $f$ liên tục và $x \in \overline{A}$. Mỗi tập mở $V \ni f(x)$ có nghịch ảnh mở chứa $x$, nên nghịch ảnh đó gặp $A$, và $V$ gặp $f(A)$. Vậy $f(x) \in \overline{f(A)}$. Tiếp theo, giả sử dạng thứ hai đúng, và lấy $A = f^{-1}(B)$. Khi đó $f(\overline{A}) \subseteq \overline{f(A)} \subseteq \overline{B}$, nên $\overline{A} \subseteq f^{-1}(\overline{B})$. Cuối cùng, giả sử dạng thứ ba đúng, và cho $B$ đóng. Khi đó $\overline{f^{-1}(B)} \subseteq f^{-1}(B)$, nên $f^{-1}(B)$ đóng, và $f$ liên tục theo @thm:tmap-equivalent-forms.
:::

::: solution exr:tmap-open-closed-examples
1. Không mở, vì $\mathbb{R}$ đi lên $[0, \infty)$. Đóng: cho $F$ đóng và $x_n^2 \to y$ với $x_n \in F$. Dãy $(x_n)$ bị chặn, nên có một dãy con hội tụ tới một $x$ nào đó, điểm này nằm trong $F$, và $y = x^2 \in f(F)$.
2. Mở, vì một khoảng mở có độ dài nhỏ hơn $2\pi$ đi lên một cung mở, và mỗi tập mở là hợp của những khoảng như vậy. Không đóng: tập $\{ 2\pi n + 1/n : n \ge 1 \}$ đóng, vì nó không có điểm giới hạn nào, còn ảnh của nó có điểm giới hạn $(1, 0)$, điểm này không nằm trong ảnh.
3. Mở, vì $(a, b) \times (c, d)$ đi lên $(a + c, b + d)$. Không đóng: tập $\{ (x, 1/x - x) : x > 0 \}$ đóng, vì là đồ thị của một ánh xạ liên tục trên $(0, \infty)$ có giá trị dần tới $\infty$ khi $x \to 0$, còn ảnh của nó là $(0, \infty)$.
:::

::: solution exr:tmap-subbasis-order
1. Ta có $\{ \max(f, g) > a \} = \{ f > a \} \cup \{ g > a \}$ và $\{ \max(f, g) < b \} = \{ f < b \} \cap \{ g < b \}$, cả hai đều mở. Với minimum, đổi vai trò của hợp và giao.
2. Nếu $s = \sup_i f_i$, thì $\{ s > a \} = \bigcup_i \{ f_i > a \}$, một tập mở. Các ánh xạ $f_n(x) = \min(1, \max(0, nx))$ liên tục, và supremum của chúng bằng $0$ khi $x \le 0$ và bằng $1$ khi $x > 0$, một hàm không liên tục.
:::

::: solution exr:tmap-lean
Mathlib chứng minh dạng qua tập đóng là `continuous_iff_isClosed`, cho nghịch ảnh của một tập đóng là `IsClosed.preimage`, và cho ánh xạ hợp là `Continuous.comp`:

```lean
example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] (f : X → Y) :
    Continuous f ↔ ∀ s : Set Y, IsClosed s → IsClosed (f ⁻¹' s) :=
  continuous_iff_isClosed

example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {f : X → Y}
    (hf : Continuous f) {s : Set Y} (hs : IsClosed s) : IsClosed (f ⁻¹' s) :=
  hs.preimage hf

example {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]
    {f : X → Y} {g : Y → Z} (hf : Continuous f) (hg : Continuous g) : Continuous (g ∘ f) :=
  hg.comp hf
```
:::

::: solution exr:tmap-initial-proof
1. Nếu $g$ liên tục, thì các ánh xạ hợp $f_i \circ g$ cũng vậy. Ngược lại, các tập $f_i^{-1}(V)$ tạo thành một tiền cơ sở của $X$, và $g^{-1}(f_i^{-1}(V)) = (f_i \circ g)^{-1}(V)$ mở. Theo @prop:tmap-subbasis-test, $g$ liên tục.
2. Cho $\mathcal{T}$ là tôpô đầu. Ánh xạ đồng nhất $(X, \mathcal{T}') \to (X, \mathcal{T}')$ liên tục, nên mỗi $f_i$ liên tục trên $\mathcal{T}'$, và $\mathcal{T} \subseteq \mathcal{T}'$. Ánh xạ đồng nhất $g \colon (X, \mathcal{T}) \to (X, \mathcal{T}')$ có $f_i \circ g = f_i$, liên tục trên $\mathcal{T}$, nên $g$ liên tục và $\mathcal{T}' \subseteq \mathcal{T}$.
:::

::: solution exr:tmap-cofinite
1. Nếu $f$ liên tục, mỗi thớ $f^{-1}(y)$ là tập đóng, nên nó hữu hạn hoặc bằng toàn bộ $\mathbb{R}$, và trong trường hợp thứ hai $f$ là ánh xạ hằng. Ngược lại, một ánh xạ hằng thì liên tục, và nếu mỗi thớ đều hữu hạn, thì nghịch ảnh của một tập hữu hạn là một hợp hữu hạn các tập hữu hạn. Một đa thức khác hằng có trong mỗi thớ nhiều nhất là số nghiệm bằng bậc của nó.
2. Cho $f(a) \ne f(b)$, và lấy hai khoảng mở rời nhau $V \ni f(a)$ và $W \ni f(b)$. Khi đó $f^{-1}(V)$ và $f^{-1}(W)$ mở và khác rỗng trong $\mathbb{R}_f$, nên chúng có phần bù hữu hạn, và chúng gặp nhau. Một điểm nằm trong cả hai có ảnh nằm trong $V \cap W = \varnothing$, điều này không thể xảy ra.
:::

::: solution exr:tmap-interval-not-homeomorphic
1. Cho $h \colon [0, 1) \to (0, 1)$ là một phép đồng phôi. Nó thu hẹp thành một phép đồng phôi từ $(0, 1)$ lên $(0, 1) \setminus \{ h(0) \}$. Tập thứ nhất liên thông, còn tập thứ hai không phải là một khoảng, nên nó không liên thông.
2. Bỏ đi một đầu mút bất kỳ của $[0, 1]$ còn lại một khoảng, nên $[0, 1]$ có hai điểm mà khi bỏ đi thì còn lại một tập liên thông. Trong $[0, 1)$ chỉ có $0$ có tính chất này. Một phép đồng phôi giữ nguyên số các điểm như vậy.
3. Bỏ đi một điểm của $\mathbb{R}$ còn lại một tập không liên thông. Bỏ đi một điểm của $\mathbb{R}^2$ còn lại một tập trong đó hai điểm bất kỳ được nối bởi một đường gồm hai đoạn thẳng, nên nó liên thông (@thm:mcon-path-connected).
:::

::: solution exr:tmap-embedding-criterion
1. Nếu $f$ mở và $U$ mở trong $X$, thì $f(U)$ mở trong $Y$, nên $f(U) = f(U) \cap f(X)$ mở trong $f(X)$. Vậy song ánh $X \to f(X)$ là mở, và là một phép đồng phôi theo @prop:tmap-open-bijection. Trường hợp đóng cũng tương tự.
2. Ánh xạ ngược của $X \to f(X)$ là thu hẹp của $r$ lên $f(X)$, và nó liên tục. Phép bao hàm $\mathbb{R}$ thành trục của $\mathbb{R}^2$, với $r(x, y) = x$, không mở, vì trục không phải là tập mở.
:::

::: solution exr:tmap-frechet
1. Tập $X$ đóng, và $\varnothing$ đóng, vì nó không có dãy nào. Một giao các tập đóng là tập đóng. Cho $A$ và $B$ đóng, và cho một dãy của $A \cup B$ có giới hạn $x$. Chẳng hạn có vô số số hạng nằm trong $A$, và chúng tạo thành một dãy con có giới hạn $x$, nên $x \in A$. Vậy hợp hữu hạn các tập đóng là tập đóng, và các phần bù tạo thành một tôpô.
2. Cho $F$ đóng trong tập đích, và cho một dãy của $f^{-1}(F)$ có giới hạn $x$. Các ảnh nằm trong $F$ và có giới hạn $f(x)$, nên $f(x) \in F$. Vậy $f^{-1}(F)$ đóng.
3. Một dãy hội tụ bằng giới hạn của nó kể từ một chỉ số nào đó, nên mỗi tập chứa giới hạn của các dãy hội tụ của nó, và mỗi tập đều đóng. Vậy tôpô của phần 1 là rời rạc, và nó khác tôpô đối đếm được đã cho các giới hạn.
:::
