---
title: "Bài tập"
source: content/G5-algebraic-topology/07-exact-sequences-excision/exercises.md
source_hash: "fb504e1a"
translator: agent
reviewed_by: ""
---

::: exercise exr:exc-disc-pair {level=1}
Cho $n \ge 1$. Hãy viết dãy khớp dài rút gọn của cặp $(D^n, S^{n-1})$, và dùng nó để tìm $H_k(D^n, S^{n-1})$ với mọi $k$. Hãy kiểm tra kết quả bằng @prop:exc-good-pair-quotient và $D^n / S^{n-1} \cong S^n$.
:::

::: exercise exr:exc-wedge-mv {level=1}
Cho $X = S^1 \vee S^1$ với điểm nêm $x_0$. Gọi $U$ là đường tròn thứ nhất cùng với một cung mở của đường tròn thứ hai quanh $x_0$, và gọi $V$ là đường tròn thứ hai cùng với một cung mở của đường tròn thứ nhất. Hãy tìm kiểu đồng luân của $U$, $V$ và $U \cap V$, và tính $H_n(X)$ bằng @thm:exc-mayer-vietoris. Hãy so sánh với @eq:exc-wedge.
:::

::: exercise exr:exc-euler-sphere {level=1}
Hãy tính đặc trưng Euler $\sum_k (-1)^k b_k(S^n)$ từ @thm:exc-spheres. Biên của đơn hình $(n + 1)$ chiều là một phức đơn hình có không gian đồng phôi với $S^n$. Hãy đếm các đơn hình của nó ở mỗi số chiều, và kiểm tra rằng tổng đan dấu của các số đếm cho cùng một số.
:::

::: exercise exr:exc-pair-point {level=1}
Cho $A = \{ 1, -1 \} \subseteq S^1$. Hãy dùng dãy của cặp để tính $H_n(S^1, A)$ với mọi $n$. Sau đó hãy tìm lại các nhóm từ thương $S^1 / A$ và @prop:exc-good-pair-quotient.
:::

::: exercise exr:exc-lean-exact {level=1 lean=true}
Hãy chứng minh trong Lean rằng dãy $\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2$, gồm phép nhân với $2$ rồi phép rút gọn mod $2$, là khớp tại hạng tử ở giữa. Trong Mathlib, `Function.Exact f g` nói rằng ảnh của `f` là hạt nhân của `g`, dưới dạng `∀ y, g y = 0 ↔ y ∈ Set.range f`.

```lean
import Mathlib.Algebra.Exact.Basic
import Mathlib.Data.ZMod.Basic

example : Function.Exact (fun n : ℤ => 2 * n) (fun n : ℤ => (n : ZMod 2)) := by
  sorry
```

Bổ đề `ZMod.intCast_zmod_eq_zero_iff_dvd` biến phép rút gọn mod $2$ thành tính chia hết.
:::

::: lean exr:exc-lean-exact
:::

::: exercise exr:exc-punctured-space {level=2}
Cho $n \ge 2$, và cho $X$ là $\mathbb{R}^n$ bỏ đi $k \ge 1$ điểm. Hãy chứng minh rằng $\tilde{H}_{n-1}(X) \cong \mathbb{Z}^k$, và các nhóm rút gọn khác bằng $0$. (Hãy dùng quy nạp theo $k$, với một nửa không gian mở chứa một trong các điểm.) Điều gì thay đổi khi $n = 1$?
:::

::: exercise exr:exc-knot-complement {level=2}
Cho $C \subseteq S^3$ là một đường tròn được nhúng. Hãy dùng @prop:exc-complements để tìm đồng điều của $S^3 \setminus C$. Do đó phần bù của nút tầm thường và phần bù của nút ba lá có cùng đồng điều. Hãy chứng minh từ @prop:svk-trefoil rằng các nhóm cơ bản của chúng không đẳng cấu, và kiểm tra rằng cả hai nhóm đều có abel hóa là $\mathbb{Z}$, như @thm:shom-hurewicz đòi hỏi.
:::

::: exercise exr:exc-four-lemma {level=2}
Xét biểu đồ @eq:exc-five-rows với các hàng khớp.

1. Giả sử $f_2$ và $f_4$ là toàn ánh và $f_5$ là đơn ánh. Hãy chứng minh rằng $f_3$ là toàn ánh.
2. Giả sử $f_2$ và $f_4$ là đơn ánh và $f_1$ là toàn ánh. Hãy chứng minh rằng $f_3$ là đơn ánh.
3. Các hàng $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ và $0 \to \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ có các hạng tử ở hai đầu đẳng cấu, nhưng các hạng tử ở giữa không đẳng cấu. Vì sao @prop:exc-five-lemma không áp dụng được?
:::

::: exercise exr:exc-disc-local {level=2}
Hãy tính các nhóm đồng điều địa phương $H_k(D^n, D^n - x)$ của đĩa đóng tại một điểm $x$ với $|x| < 1$ và tại một điểm với $|x| = 1$. Hãy kết luận rằng một phép đồng phôi từ $D^n$ lên chính nó gửi $S^{n-1}$ lên $S^{n-1}$, và $D^n$ không đồng phôi với $\mathbb{R}^n$.
:::

::: exercise exr:exc-rp2-mv {level=2}
Hãy viết $\mathbb{R}P^2$ là hợp của một dải Möbius mở $U$ và một đĩa mở $V$, với $U \cap V$ là một hình vành khăn mở. Hãy tính $H_n(\mathbb{R}P^2)$ bằng @thm:exc-mayer-vietoris, và so sánh với @eq:exc-two-cell.
:::

::: exercise exr:exc-subdivide-compute {level=2 compute=true}
Hãy dùng các hàm `Subdivide` và `Betti` của gói Go `mayervietoris`. Hãy chia biên của một tứ diện, mặt xuyến $7$ đỉnh và mặt phẳng xạ ảnh $6$ đỉnh, mỗi cái hai lần. Hãy liệt kê số đơn hình ở mỗi số chiều và các số Betti ở mỗi mức. Hãy kiểm tra các số đếm mặt của @alg:exc-subdivide và đặc trưng Euler.
:::

::: exercise exr:exc-mv-compute {level=2 compute=true}
Hãy dùng hàm `Sequence` của gói Go `mayervietoris`. Hãy tách mặt phẳng xạ ảnh $6$ đỉnh thành sao của một đỉnh và tập đóng gồm các tam giác không chứa đỉnh này. Hãy báo cáo các số $b_n$ của ba mảnh và các hạng $\varphi_n$, và kiểm tra @eq:exc-mv-ranks. Hãy giải thích vì sao các số Betti hữu tỉ không thể nhìn thấy $H_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$.
:::

::: exercise exr:exc-natural {level=3}
Hãy chứng minh ý 2 của @thm:exc-long-exact. Trước hết hãy chứng minh rằng $\beta_*$ và $\gamma_*$ giao hoán với $i_*$ và $j_*$. Sau đó hãy theo dõi một phần tử qua phép dựng @eq:exc-connecting ở cả hai hàng, và chứng minh rằng các lựa chọn ở hàng thứ hai không làm thay đổi lớp.
:::

::: exercise exr:exc-mv-from-excision {level=3}
Cho $A, B \subseteq X$ có phần trong phủ $X$. Hãy chứng minh ý 1 của @thm:exc-mayer-vietoris từ định lý cắt bỏ, không dùng các xích nhỏ. Hãy dùng ánh xạ từ dãy của cặp $(B, A \cap B)$ tới dãy của cặp $(X, A)$. Theo @thm:exc-excision, cứ ba ánh xạ thì có một ánh xạ là đẳng cấu. Hãy chứng minh rằng một ánh xạ như vậy giữa các dãy khớp dài cho một dãy khớp dài có dạng của @thm:exc-mayer-vietoris.
:::

::: exercise exr:exc-brouwer-variant {level=3}
1. Cho $Y \subseteq \mathbb{R}^n$ compact, lồi và có một điểm trong. Hãy chứng minh rằng mỗi ánh xạ $Y \to Y$ có một điểm bất động.
2. Cho $g \colon D^n \to \mathbb{R}^n$ liên tục với $g(x) = x$ với $x \in S^{n-1}$. Hãy chứng minh rằng $g(x) = 0$ với một $x$ nào đó.
3. Hãy chứng minh rằng ý 2 vẫn đúng khi thay $g(x) = x$ bằng $g(x) \cdot x > 0$ với $x \in S^{n-1}$.
:::

::: exercise exr:exc-boundary-maps {level=3}
Cho $M$ là một đa tạp $n$ chiều có biên, với tập các điểm biên $\partial M$.

1. Hãy chứng minh rằng $\partial M$ đóng trong $M$, và nó là một đa tạp $(n-1)$ chiều không có điểm biên.
2. Cho $f \colon M \to N$ là một phép đồng phôi giữa các đa tạp có biên. Hãy chứng minh rằng thu hẹp của $f$ là một phép đồng phôi $\partial M \to \partial N$.
3. Hãy chứng minh rằng hình vành khăn đóng $S^1 \times [0, 1]$ và dải Möbius đóng không đồng phôi. Hãy so sánh biên của chúng.
:::

::: exercise exr:exc-brouwer-domain {level=4 source=brouwer1912}
Brouwer phát biểu định lý bất biến miền cho các đa tạp. Cho $M$ và $N$ là các đa tạp $n$ chiều không có điểm biên, và cho $f \colon M \to N$ liên tục và đơn ánh.

1. Hãy chứng minh rằng $f$ là ánh xạ mở, nên nó là một phép đồng phôi lên một tập con mở của $N$.
2. Cho $M$ compact và khác rỗng, và cho $N$ liên thông. Hãy chứng minh rằng $f$ là toàn ánh.
3. Hãy kết luận rằng $S^n$ không nhúng được vào $\mathbb{R}^n$, và không có đa tạp $n$ chiều nào nhúng được vào một đa tạp $m$ chiều với $m < n$.
:::

::: exercise exr:exc-eilenberg-steenrod {level=4 source=eilenbergsteenrod1952}
Một lý thuyết đồng điều theo nghĩa của Eilenberg và Steenrod cho các nhóm $h_n(X, A)$ với mỗi cặp và các đồng cấu $f_*$ với mỗi ánh xạ giữa các cặp, một cách hàm tử, cùng với một ánh xạ tự nhiên $\partial \colon h_n(X, A) \to h_{n-1}(A, \varnothing)$. Các tiên đề là: các ánh xạ đồng luân giữa các cặp cảm sinh cùng các ánh xạ; dãy của mỗi cặp là khớp; định lý cắt bỏ đúng như trong @thm:exc-excision; và $h_n(\text{point}) = 0$ với $n \ne 0$.

1. Chỉ dùng các tiên đề, hãy tính $h_n(D^k, S^{k-1})$ và $h_n(S^k)$ theo $G = h_0(\text{point})$.
2. Hãy chứng minh rằng các tiên đề cho một dãy Mayer-Vietoris cho một mặt cầu được phủ bởi hai chỏm mở. (Hãy dùng @exr:exc-mv-from-excision.)
3. Cho $X$ là một phức Delta hữu hạn. Hãy chứng minh rằng $h_n(X^k, X^{k-1})$ là tổng trực tiếp của các bản sao của $h_n(D^k, S^{k-1})$, mỗi bản sao cho một đơn hình $k$ chiều. Hãy theo bước đầu tiên của chứng minh @thm:shom-simplicial-singular, và kiểm tra rằng nó chỉ dùng các tiên đề.
:::
