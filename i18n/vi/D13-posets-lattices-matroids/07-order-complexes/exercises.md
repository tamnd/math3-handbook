---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/07-order-complexes/exercises.md
source_hash: "448b501b"
translator: agent
reviewed_by: ""
---

::: exercise exr:ocx-small {level=1}
Tính $\tilde{\chi}$ cho mỗi phức sau, từ định nghĩa và một lần nữa bằng @prop:ocx-cone hoặc @prop:ocx-gluing.

1. Một đường đi có $k \ge 1$ đỉnh và $k - 1$ đoạn thẳng.
2. Một chu trình có $k \ge 3$ đỉnh và $k$ đoạn thẳng.
3. Một tam giác tô kín, tức là đơn hình $2^{\{1, 2, 3\}}$.
:::

::: exercise exr:ocx-antichain {level=1}
Cho $A$ là một phản xích có $k \ge 0$ phần tử. Mô tả $\Delta(A)$, và tính $\tilde{\chi}(\Delta(A))$; đừng quên trường hợp $k = 0$. Cho $P$ là một tập sắp thứ tự bị chặn có độ dài $2$ mà phần thực sự của nó có $k$ phần tử. Dùng @thm:ocx-hall để tìm $\mu(\hat{0}, \hat{1})$.
:::

::: exercise exr:ocx-ordinal {level=1}
Cho $P$ và $Q$ là các tập sắp thứ tự bị chặn, mỗi tập có độ dài ít nhất $1$. Dán chúng lại: đặt $Q$ lên trên $P$, và đồng nhất phần tử lớn nhất của $P$ với phần tử nhỏ nhất của $Q$ thành một phần tử $z$. Chỉ ra rằng $z$ so sánh được với mọi phần tử của tập sắp thứ tự sau khi dán, và tìm $\mu(\hat{0}_P, \hat{1}_Q)$. Điều này cho kết quả gì với một xích có $n + 1 \ge 3$ phần tử?
:::

::: exercise exr:ocx-triangle {level=1}
Cho $\Delta = 2^{\{1, 2, 3\}}$. Vẽ tập sắp thứ tự các mặt $\mathcal{F}(\Delta)$, và vẽ phức thứ tự của nó dưới dạng một tam giác được chia thành các tam giác nhỏ. Đếm số đỉnh, số đoạn thẳng và số tam giác của nó, và kiểm tra @prop:ocx-subdivision.
:::

::: exercise exr:ocx-fence {level=1}
Hàng rào có bốn phần tử là tập sắp thứ tự $a < b > c < d$, không có quan hệ nào khác. Nó có tháo dỡ được không? Tìm phức thứ tự của nó, và kiểm tra @cor:ocx-dismantlable-euler.
:::

::: exercise exr:ocx-boundary {level=2}
Cho $n \ge 1$, và cho $\partial_n$ là phức gồm mọi tập con thực sự của $[n]$, tức là biên của đơn hình $2^{[n]}$.

1. Chỉ ra rằng $\tilde{\chi}(\partial_n) = (-1)^n$. Phức $\partial_1$ là gì?
2. Chỉ ra rằng $\partial_n$ bóc vỏ được với $n \ge 2$: lấy các mặt tối đa $[n] \setminus \{i\}$ của nó theo thứ tự $i = 1, \dots, n$, và tìm các tập hạn chế.
3. Giải thích cách phần 1 cho $\mu_{B_n}(\varnothing, [n]) = (-1)^n$ thông qua @prop:ocx-subdivision và @thm:ocx-hall.
:::

::: exercise exr:ocx-atoms {level=2}
Cho $L$ là một dàn hữu hạn trong đó $\hat{1}$ không phải là hội của các nguyên tử. Bài tập này chỉ ra rằng $\mu(\hat{0}, \hat{1}) = 0$ bằng cách tháo dỡ. Cho $Q = L \setminus \{\hat{0}, \hat{1}\}$, và với $y \in Q$ cho $g(y)$ là hội của các nguyên tử nằm dưới $y$.

1. Chỉ ra rằng $L$ có ít nhất ba phần tử, $g$ ánh xạ $Q$ vào $Q$, $g$ bảo toàn thứ tự, và $g(y) \le y$ và $g(g(y)) = g(y)$.
2. Cho $y \in Q$ với $g(y) \ne y$, và cho $y$ là tối tiểu với tính chất này. Chỉ ra rằng mọi $z < y$ trong $Q$ thỏa mãn $z \le g(y)$, nên $y$ gỡ được trong $Q$.
3. Bỏ lần lượt từng phần tử như vậy, và chỉ ra rằng $Q$ tháo dỡ được. Dùng sự kiện $g(Q)$ có một phần tử lớn nhất.
4. Kết luận rằng $\mu(\hat{0}, \hat{1}) = 0$. @cor:mfl-atoms chứng minh cùng sự kiện này bằng các nhát cắt ngang.
:::

::: exercise exr:ocx-chains {level=2}
Cho $a, b \ge 1$, và cho $P = C_a \times C_b$, trong đó $C_a = \{0 < 1 < \dots < a\}$.

1. Dùng @eq:ocx-product để chỉ ra rằng $\tilde{\chi}(\Delta(\overline{P})) = 1$ nếu $a = b = 1$, và bằng $0$ trong trường hợp còn lại.
2. Với $a = b = 1$, vẽ $\Delta(\overline{P})$. Với $a = b = 2$, tìm một danh sách tháo dỡ $\overline{P}$.
3. Đối chiếu phần 1 với @thm:mob-product và các giá trị của $\mu$ trên một xích.
:::

::: exercise exr:ocx-crown {level=2}
Vương miện là tập sắp thứ tự $a, b < c, d$, không có quan hệ nào khác. Tìm một ánh xạ bảo toàn thứ tự từ vương miện vào chính nó không có điểm bất động. Sau đó cho $P$ là vương miện được thêm một phần tử lớn nhất mới $e$. Chỉ ra rằng $P$ tháo dỡ được. Chỉ ra rằng mỗi ánh xạ bảo toàn thứ tự từ $P$ vào $P$ trùng với ánh xạ của bạn trên vương miện đều gửi $e$ tới $e$.
:::

::: exercise exr:ocx-two-triangles {level=2}

1. Cho $\Delta$ có hai mặt tối đa $123$ và $345$. Từ @def:ocx-shellable, chỉ ra rằng $\Delta$ không bóc vỏ được, nhưng $\tilde{\chi}(\Delta) \ge 0$.
2. Thêm mặt tối đa $234$. Chỉ ra rằng thứ tự $123$, $234$, $345$ là một thứ tự bóc vỏ, và tìm các tập hạn chế và $\tilde{\chi}$.
3. Cho $\Delta$ bóc vỏ được và có số chiều $d$. Chỉ ra rằng hai mặt tối đa bất kỳ được nối với nhau bởi một danh sách các mặt tối đa trong đó hai mặt kề nhau bất kỳ có chung $d$ đỉnh.
:::

::: exercise exr:ocx-boolean {level=2}
Cho $\sigma$ là một hoán vị của $[n]$, với $n \ge 1$.

1. Trong $B_n$, gán cho quan hệ phủ $S \lessdot S \cup \{a\}$ nhãn $\sigma(a)$. Chỉ ra rằng đây là một cách gán nhãn EL.
2. Tìm xích giảm duy nhất của nó.
3. Dùng cách gán nhãn này trên mỗi đoạn $[S, T]$ để tìm $\mu(S, T)$.
:::

::: exercise exr:ocx-divisors {level=2}
Cho $n = p_1^{e_1} \cdots p_k^{e_k}$ với các số nguyên tố phân biệt $p_i$ và $e_i \ge 1$.

1. Liệt kê các phần tử bất khả quy đối với hội của $D_n$ theo một thứ tự như trong @thm:ocx-lattices, và mô tả nhãn của một quan hệ phủ $d \lessdot dp$.
2. Dùng @cor:ocx-distributive để tìm $\mu(1, n)$, và so sánh với @thm:mob-divisor.
3. Với $n = 12$, viết ra các từ của ba xích tối đại, và tìm các xích giảm.
:::

::: exercise exr:ocx-partitions-compute {level=2 compute=true}

1. Dùng `SemimodularLabels`, `IrrExtension` và `CountFalling` của `examples/D13/ordercomplex` với `lattice.Partitions` để đếm các xích giảm của $\Pi_n$ với $n = 2, \dots, 6$. Bạn sẽ nhận được $1, 2, 6, 24, 120$.
2. Giải thích các số này bằng @thm:ocx-lattices và @thm:mob-partition-lattice.
3. Với $\Pi_3$, tìm hai xích giảm bằng tay.
:::

::: exercise exr:ocx-fano {level=3}
Cho $G$ là phức thứ tự của các không gian con thực sự khác không của $\mathbb{F}_2^3$, một đồ thị có $14$ đỉnh và $21$ đoạn thẳng, như trong @sec:ocx-hall.

1. Chỉ ra rằng mỗi đỉnh của $G$ nằm trên đúng ba đoạn thẳng.
2. Chỉ ra rằng $G$ không có chu trình nào có ít hơn sáu đoạn thẳng, và tìm một chu trình có sáu đoạn thẳng.
3. Chỉ ra rằng $G$ liên thông. Một đồ thị liên thông có $V$ đỉnh và $E$ đoạn thẳng có một cây khung gồm $V - 1$ đoạn thẳng. Dùng điều này để giải thích rằng $-\tilde{\chi}(G) = E - V + 1 = 8$ là số đoạn thẳng nằm ngoài một cây khung, mỗi đoạn thẳng đó khép kín một chu trình, và tìm lại $\mu$.
:::

::: exercise exr:ocx-beta-boolean {level=3}
Cho $n \ge 1$, và cho $S = \{s_1 < \dots < s_k\} \subseteq [n-1]$.

1. Chỉ ra rằng $\alpha_{B_n}(S)$ là hệ số đa thức $\binom{n}{s_1, s_2 - s_1, \dots, n - s_k}$.
2. Dùng @prop:ocx-rank-selection và @ex:ocx-boolean-labels để chỉ ra rằng $\beta_{B_n}(S)$ là số hoán vị của $[n]$ có tập điểm giảm $S$.
3. Kiểm tra phần 2 với $n = 4$ và $S = \{2\}$, một lần từ phần 1 và một lần bằng một danh sách các hoán vị.
:::

::: exercise exr:ocx-closure {level=3}
Cho $Q$ là một tập sắp thứ tự hữu hạn, và cho $f : Q \to Q$ là một ánh xạ bảo toàn thứ tự sao cho $f(y) \ge y$ với mọi $y$. Cho $\operatorname{Fix}(f)$ là tập các điểm bất động của $f$.

1. Chỉ ra rằng với mọi $N$ đủ lớn, $f^{N}$ bảo toàn thứ tự, $f^{N}(y) \ge y$, và $f^{N}(f^{N}(y)) = f^{N}(y)$. Chỉ ra rằng $f^{N}(Q) = \operatorname{Fix}(f)$.
2. Cho $g = f^N$ như trong phần 1, và cho $y$ là tối đại trong các phần tử có $g(y) \ne y$. Chỉ ra rằng $y$ có một phần tử phủ trên duy nhất là $g(y)$.
3. Chỉ ra rằng $\tilde{\chi}(\Delta(Q)) = \tilde{\chi}(\Delta(\operatorname{Fix}(f)))$. Khi nào $\operatorname{Fix}(f)$ rỗng?
4. Cho $L$ là một dàn hữu hạn, và cho $x \in Q = L \setminus \{\hat{0}, \hat{1}\}$ sao cho $x \vee y \ne \hat{1}$ với mọi $y \in Q$. Dùng $f(y) = x \vee y$ để chỉ ra rằng $\mu(\hat{0}, \hat{1}) = 0$. Một phần tử $x$ như vậy không có phần bù, nên đây là một trường hợp riêng của @thm:mfl-crapo.
:::

::: exercise exr:ocx-lean {level=2 lean=true}
Trong Lean, chỉ ra rằng biên của một tam giác có đặc trưng Euler rút gọn bằng $-1$. Các mặt là các tập con của `Fin 3` có nhiều nhất hai phần tử, và một mặt có $k$ phần tử góp $(-1)^{k-1}$.

```lean
import Mathlib

/-- The faces of the boundary of a triangle: the subsets of `Fin 3` with at most two elements. -/
def boundaryFaces : Finset (Finset (Fin 3)) :=
  Finset.univ.filter (fun s => s.card ≤ 2)

/-- The reduced Euler characteristic: a face with `k` elements adds `(-1) ^ (k - 1)`. -/
def redEuler (faces : Finset (Finset (Fin 3))) : ℤ :=
  -(∑ s ∈ faces, (-1 : ℤ) ^ s.card)

theorem redEuler_boundaryFaces : redEuler boundaryFaces = -1 := by
  sorry
```
:::
