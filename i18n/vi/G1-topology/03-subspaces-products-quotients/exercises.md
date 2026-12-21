---
title: Bài tập
source: content/G1-topology/03-subspaces-products-quotients/exercises.md
source_hash: "09762733"
translator: agent
reviewed_by: ""
---

::: exercise exr:spq-subspace-examples {level=1}
1. Chứng tỏ rằng $\mathbb{Z}$, như một không gian con của $\mathbb{R}$, có tôpô rời rạc.
2. Cho $A = [0, 1] \cup \{ 2 \}$, một không gian con của $\mathbb{R}$. Chứng tỏ rằng $\{ 2 \}$ và $[0, 1]$ đều vừa mở vừa đóng trong $A$. Tập $\{ 1 \}$ có mở trong $A$ không?
:::

::: exercise exr:spq-open-subspace {level=1}
Cho $B \subseteq A \subseteq X$ với $A$ mở trong $X$. Chứng tỏ rằng $B$ mở trong $A$ đúng khi $B$ mở trong $X$. Đưa ra một ví dụ cho thấy điều này sai khi $A$ không mở.
:::

::: exercise exr:spq-three-factors {level=1}
1. Mô tả các tập mở cơ sở của tích $X \times Y \times Z$ của ba không gian.
2. Chứng tỏ rằng $(x, y, z) \mapsto ((x, y), z)$ là một phép đồng phôi từ $X \times Y \times Z$ lên $(X \times Y) \times Z$.
:::

::: exercise exr:spq-edge-words {level=1}
Với một hình vuông có một từ cạnh, số $V - E + F$ đếm các lớp đỉnh $V$, các cặp cạnh được dán và các cạnh tự do $E$, và một mặt, $F = 1$.

1. Tìm $V$ và $V - E + F$ cho bốn hình vuông của @fig:spq-gluing-words.
2. Vẽ hình vuông với từ $a a^{-1} b b^{-1}$ và tìm $V - E + F$. Dán các cạnh $a$, như khi kéo một khóa kéo, rồi dán các cạnh $b$. Bạn được mặt nào?
:::

::: exercise exr:spq-product-closure {level=2}
Chứng minh @prop:spq-product-closure. Trước hết, chứng tỏ rằng một điểm $x$ nằm trong bao đóng của một tập $S$ đúng khi mỗi tập mở cơ sở quanh $x$ giao $S$.
:::

::: exercise exr:spq-subspace-of-subspace {level=2}
Cho $B \subseteq A \subseteq X$. Chứng tỏ rằng tôpô của $B$ như một không gian con của không gian con $A$ là tôpô của $B$ như một không gian con của $X$. Dùng tính chất phổ dụng @thm:spq-subspace-universal, hoặc các vết của tập mở.
:::

::: exercise exr:spq-hausdorff-product {level=2}
Gọi một không gian là Hausdorff khi hai điểm khác nhau bất kỳ có các lân cận mở rời nhau. Chương 5 nghiên cứu các không gian này.

1. Chứng tỏ rằng một không gian con của một không gian Hausdorff là Hausdorff.
2. Chứng tỏ rằng một tích của các không gian Hausdorff là Hausdorff.
3. Chứng tỏ rằng $X$ là Hausdorff đúng khi đường chéo $\{ (x, x) : x \in X \}$ đóng trong $X \times X$.
:::

::: exercise exr:spq-r-mod-q {level=2}
Nhóm $\mathbb{Q}$ tác động lên $\mathbb{R}$ bằng các phép tịnh tiến, và $\mathbb{R}/\mathbb{Q}$ là tập các lớp kề $x + \mathbb{Q}$. Chứng tỏ rằng các tập mở duy nhất của $\mathbb{R}/\mathbb{Q}$ là $\varnothing$ và cả không gian. Dùng việc $\mathbb{Q}$ trù mật trong $\mathbb{R}$.
:::

::: exercise exr:spq-cone-suspension {level=2}
1. Chứng tỏ rằng nón $C S^1$ đồng phôi với hình tròn đóng $D^2$, bằng ánh xạ $(p, t) \mapsto (1 - t) p$.
2. Chứng tỏ rằng phép treo $S S^1$ đồng phôi với mặt cầu $S^2$.
:::

::: exercise exr:spq-translations {level=2}
Cho $G$ là một nhóm tôpô.

1. Chứng tỏ rằng các phép tịnh tiến phải $x \mapsto x g$ và phép lấy nghịch đảo $x \mapsto x^{-1}$ là các phép đồng phôi của $G$.
2. Chứng tỏ rằng bao đóng của một nhóm con $H$ là một nhóm con. Dùng ánh xạ $(x, y) \mapsto x y^{-1}$ và @prop:spq-product-closure.
:::

::: exercise exr:spq-lean {level=2 lean=true}
Trong Lean với Mathlib, tích của một họ không gian `X : ι → Type*` là kiểu `∀ i, X i` với tôpô tích. Thương của một kiểu theo một quan hệ `r` là `Quot r` với tôpô thương. Hãy chứng minh hai sự kiện sau, mỗi sự kiện cho một tính chất phổ dụng:

1. Một ánh xạ `f : Z → ∀ i, X i` là liên tục đúng khi mỗi ánh xạ `fun z => f z i` liên tục.
2. Ánh xạ `Quot.mk r : X → Quot r` là liên tục.
:::

::: lean exr:spq-lean
:::

::: exercise exr:spq-quotient-universal {level=3}
Chứng minh @thm:spq-quotient-universal. Với phần cuối, áp dụng phần đầu hai lần, một lần cho $f$ và $g$ và một lần cho $g$ và $f$.
:::

::: exercise exr:spq-box-fails {level=3}
Cho $x_k = (1/k, 1/k, 1/k, \dots)$ trong $\mathbb{R}^\omega$.

1. Chứng tỏ rằng $x_k \to 0$ trong tôpô tích. Tổng quát hơn, chứng tỏ rằng một dãy hội tụ trong tôpô tích đúng khi nó hội tụ theo từng tọa độ.
2. Chứng tỏ rằng $(x_k)$ không hội tụ về $0$ trong tôpô hộp, và nó không có giới hạn nào ở đó.
:::

::: exercise exr:spq-projective-plane {level=3}
Cho $D^2$ là hình tròn đơn vị đóng, với $x \sim -x$ cho $x$ trên đường tròn biên của nó và không dán gì khác. Chứng tỏ rằng $D^2/{\sim}$ đồng phôi với $\mathbb{R}P^2$. Dùng ánh xạ $(u, v) \mapsto (u, v, \sqrt{1 - u^2 - v^2})$ từ $D^2$ lên nửa trên của $S^2$. Rồi giải thích vì sao $D^2/{\sim}$ là hình vuông với từ $a b a b$.
:::

::: exercise exr:spq-closed-subgroup {level=3}
Cho $H$ là một nhóm con của một nhóm tôpô $G$.

1. Chứng tỏ rằng tập $R = \{ (x, y) \in G \times G : x^{-1} y \in H \}$ đóng khi $H$ đóng.
2. Cho $q \colon G \to G/H$ là ánh xạ thương. Chứng tỏ rằng $q \times q \colon G \times G \to G/H \times G/H$ là ánh xạ mở.
3. Suy ra rằng hai điểm khác nhau của $G/H$ có các lân cận mở rời nhau khi $H$ đóng.
:::

::: exercise exr:spq-two-origins {level=4 source=munkres2000}
Một không gian là Euclid địa phương chiều $n$ khi mỗi điểm có một lân cận mở đồng phôi với $\mathbb{R}^n$. Đa tạp được định nghĩa là các không gian Hausdorff có cơ sở đếm được và là Euclid địa phương.

1. Chứng tỏ rằng đường thẳng có hai gốc $L$ là Euclid địa phương chiều $1$ và có một cơ sở đếm được.
2. Chứng tỏ rằng $L$ không Hausdorff, nên nó không là một đa tạp.
3. Chứng tỏ rằng hai ánh xạ $\mathbb{R} \to L$ gửi $x$ vào $q(x, 1)$ và vào $q(x, 2)$ là liên tục, trùng nhau trên tập trù mật $\mathbb{R} \setminus \{ 0 \}$, và khác nhau tại $0$. Vì sao điều này không thể xảy ra với các ánh xạ vào một không gian Hausdorff?
:::

::: exercise exr:spq-tychonoff {level=4 source=tychonoff1930}
Năm 1930, Tychonoff nghiên cứu các tích $I^S$ của các bản sao của $I = [0, 1]$, mỗi phần tử của một tập $S$ một bản sao, với tôpô trong đó một tập mở cơ sở ràng buộc hữu hạn tọa độ. Đây là tôpô tích.

1. Chứng tỏ rằng một dãy $(f_k)$ các điểm của $I^S$, tức các ánh xạ $S \to I$, hội tụ về $f$ trong tôpô tích đúng khi $f_k(s) \to f(s)$ với mỗi $s \in S$.
2. Cho $S = I$. Chứng tỏ rằng tập các ánh xạ liên tục $I \to I$ không đóng trong $I^I$: tìm các ánh xạ liên tục $f_k$ hội tụ tại mỗi điểm về một ánh xạ không liên tục.
3. Chứng tỏ rằng với tôpô hộp trên $I^{\mathbb{N}}$, dãy $f_k(n) = 1/k$ không có giới hạn, dù nó hội tụ tại mỗi điểm. Vì sao điều này làm cho tôpô tích là tôpô của sự hội tụ tại từng điểm?
:::
