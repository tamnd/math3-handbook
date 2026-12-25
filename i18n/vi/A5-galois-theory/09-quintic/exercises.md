---
title: Bài tập
source: content/A5-galois-theory/09-quintic/exercises.md
source_hash: "bc12955a"
translator: agent
reviewed_by: ""
---

::: exercise exr:quin-x5-6x-3-roots {level=1}
Chứng tỏ rằng $x^5 - 6x + 3$ có đúng ba nghiệm thực, và tìm một khoảng độ dài 1 có hai đầu nguyên bao quanh mỗi nghiệm.
:::

::: exercise exr:quin-x5-5x-12-irreducible {level=1}
$f = x^5 - 5x + 12$ có bất khả quy trên $\mathbb{Q}$ không? Tiêu chuẩn Eisenstein không áp dụng được cho $f$ tại số nguyên tố nào. Hãy tính $f(x - 2)$ và áp dụng tiêu chuẩn đó cho đa thức này.
:::

::: exercise exr:quin-which-transpositions {level=1}
1. Với chuyển vị $\tau$ nào trong mười chuyển vị của $S_5$ thì $(1\ 2\ 3\ 4\ 5)$ và $\tau$ sinh ra $S_5$?
2. Chứng tỏ rằng $(1\ 2\ 3\ 4\ 5\ 6)$ và $(1\ 4)$ không sinh ra $S_6$. (Tìm ba cặp điểm mà mọi phần tử của nhóm đều gửi thành các cặp trong cùng tập đó.)
:::

::: exercise exr:quin-conjugation-type {level=1}
Cho $f \in \mathbb{Q}[x]$ tách được bậc 5, với $r$ nghiệm thực. Chứng tỏ rằng $r$ là 1, 3 hoặc 5, và cho biết kiểu chu trình của phép liên hợp phức trên các nghiệm trong mỗi trường hợp.
:::

::: exercise exr:quin-x5-6x-3-group {level=2}
Chứng minh rằng nhóm Galois của $x^5 - 6x + 3$ trên $\mathbb{Q}$ là $S_5$. Bậc của trường phân rã của nó là bao nhiêu?
:::

::: exercise exr:quin-s4-not-generated {level=2}
1. Chứng tỏ rằng $(1\ 2\ 3\ 4)$ và $(1\ 3)$ sinh ra một nhóm cấp 8 trong $S_4$, nhóm các phép đối xứng của một hình vuông có các đỉnh $1, 2, 3, 4$ theo thứ tự.
2. Chứng tỏ rằng $(1\ 2\ 3\ 4)$ và $(1\ 2)$ sinh ra $S_4$.
3. Bước nào của chứng minh @prop:quin-cycle-transposition thất bại trong phần 1?
:::

::: exercise exr:quin-x5-x-1 {level=2}
Cho $f = x^5 - x - 1$.

1. Chứng tỏ rằng $f$ có đúng một nghiệm thực.
2. Giải thích vì sao chứng minh của @thm:quin-example không cho một chuyển vị nào với $f$.
3. Modulo 2, kiểm tra rằng $f = (x^2 + x + 1)(x^3 + x^2 + 1)$. Vì $f$ không có nhân tử bình phương modulo 2, định lý Dedekind (@thm:cgal-dedekind) khi đó cho một phần tử của nhóm có kiểu chu trình $(2, 3)$. Giả sử điều này và giả sử $f$ bất khả quy, hãy chứng tỏ rằng nhóm của $f$ là $S_5$.
:::

::: exercise exr:quin-x5-2-two-roots {level=2}
Cho $\alpha = \sqrt[5]{2}$ và $\zeta = e^{2\pi i/5}$. Chứng tỏ rằng $\mathbb{Q}(\alpha, \alpha\zeta)$ là trường phân rã của $x^5 - 2$, có bậc 20. Một tự đẳng cấu cố định $\alpha$ và $\alpha\zeta$ thì cố định những nghiệm nào? So sánh với @thm:quin-galois-prime.
:::

::: exercise exr:quin-cos11 {level=2}
Cho $\zeta = e^{2\pi i/11}$ và $c = \zeta + \zeta^{-1}$. Dùng $1 + \zeta + \dots + \zeta^{10} = 0$, chứng tỏ rằng $c^5 + c^4 - 4c^3 - 3c^2 + 3c + 1 = 0$. Suy ra rằng đa thức bậc năm này bất khả quy trên $\mathbb{Q}$, biết rằng $[\mathbb{Q}(\zeta) : \mathbb{Q}] = 10$.
:::

::: exercise exr:quin-septic {level=2}
Cho $f = x^7 - 18x^5 + 24x^3 + 128x - 2$ và $g = f + 2$. Kiểm tra rằng $g(\pm 1) = \pm 135$, $g(\pm 3) = \mp 1155$ và $g(\pm 5) = \pm 25515$. Suy ra rằng $f$ có ít nhất năm nghiệm thực, và $f$ bất khả quy. Biết rằng $f$ có đúng năm nghiệm thực, nhóm Galois của nó là gì?
:::

::: exercise exr:quin-compute-search {level=2 compute=true}
Dùng `RealRoots`, `Eisenstein` và `Search` của gói `examples/A5/quintic`.

1. Đếm các nghiệm thực của $x^5 - 4x + 2$, $x^5 - x - 1$ và đa thức bậc bảy của @exr:quin-septic bằng dãy Sturm.
2. Chạy `Search(20)`. Nó liệt kê các đa thức $x^5 + ax + b$ với $\lvert a\rvert, \lvert b\rvert \le 20$ là đa thức Eisenstein tại một số nguyên tố nào đó và có đúng ba nghiệm thực. Có bao nhiêu đa thức như vậy? Vì sao mỗi đa thức có nhóm $S_5$?
3. Bỏ điều kiện Eisenstein, có bao nhiêu tam thức trong số này có ba nghiệm thực? Mỗi tam thức đó có bất khả quy không?
:::

::: exercise exr:quin-lean-s5 {level=2 lean=true}
Mathlib chứng minh rằng $S_n$ không giải được với $n \ge 5$ trong bổ đề `Equiv.Perm.not_isSolvable`, bổ đề này nhận một kiểu $X$ và một chứng minh của $5 \le \#X$ như một lực lượng. Dùng nó để chứng minh mệnh đề sau.

```lean
example (n : ℕ) (hn : 5 ≤ n) : ¬ Group.IsSolvable (Equiv.Perm (Fin n)) := by
  sorry
```
:::

::: lean exr:quin-lean-s5
:::

::: exercise exr:quin-transitive-transposition {level=3}
Cho $p$ là một số nguyên tố và $G \subseteq S_p$ là một nhóm con bắc cầu chứa một chuyển vị. Chứng tỏ rằng $G = S_p$. (Viết $i \sim j$ khi $i = j$ hoặc $(i\ j) \in G$. Chứng tỏ rằng $\sim$ là một quan hệ tương đương, $G$ hoán vị các lớp của nó, và các lớp có cùng cỡ.)
:::

::: exercise exr:quin-cycle-gcd {level=3}
Cho $n \ge 2$, $\sigma = (1\ 2\ \dots\ n)$ và $1 \le a < b \le n$. Chứng tỏ rằng $\sigma$ và $(a\ b)$ sinh ra $S_n$ đúng khi $\gcd(b - a, n) = 1$.
:::

::: exercise exr:quin-solvable-prime {level=3}
Cho $p$ là một số nguyên tố và $G \subseteq S_p$ là một nhóm con bắc cầu giải được.

1. Cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$. Chứng tỏ rằng $N$ là nhóm abel, và mọi phần tử của $N$ khác $e$ có cùng một cấp nguyên tố $q$. (Số hạng không tầm thường cuối cùng của dãy dẫn xuất của $N$ chuẩn tắc trong $G$.)
2. Chứng tỏ rằng các quỹ đạo của $N$ có cùng cỡ, nên $N$ bắc cầu. Suy ra $q = p$ và $\lvert N\rvert = p$.
3. Suy ra $G$ nằm trong chuẩn hóa tử của một nhóm con cấp $p$, tức là nhóm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/p$, và chỉ phần tử đơn vị của $G$ cố định hai điểm.
:::

::: exercise exr:quin-general-discriminant {level=3}
Cho $t_1, \dots, t_n$ là các biến trên $K$ có đặc số 0, và $\delta = \prod_{i < j}(t_i - t_j)$. Chứng tỏ rằng $\sigma(\delta) = \operatorname{sgn}(\sigma)\delta$ với $\sigma \in S_n$. Suy ra trường cố định của $A_n$ trong $K(t_1, \dots, t_n)$ là $E(\delta)$ với $E = K(e_1, \dots, e_n)$, và $\delta^2 \in E$.
:::

::: exercise exr:quin-abel1826b {level=4 source=abel1826b}
Abel [@abel1826b] đã chứng minh rằng đa thức bậc năm tổng quát không giải được bằng căn thức. Hãy chấp nhận bổ đề của ông: mọi căn trong một công thức cho một nghiệm là một hàm hữu tỉ của các nghiệm $t_1, \dots, t_5$. Giả sử thêm rằng $K$ chứa các căn của đơn vị, và viết $E = K(e_1, \dots, e_5)$.

1. Cho $r \in K(t_1, \dots, t_5)$ với $r^p = u \in E$ cho một số nguyên tố $p$, và $r \notin E$. Chứng tỏ rằng mỗi $\sigma \in S_5$ gửi $r$ thành $\zeta^{k(\sigma)}r$ với một căn bậc $p$ của đơn vị $\zeta$, và $\sigma \mapsto k(\sigma)$ là một đồng cấu lên $\mathbb{Z}/p$.
2. Suy ra $p = 2$ và $r$ là tích của $\delta$ với một phần tử của $E$, với $\delta$ như trong @exr:quin-general-discriminant.
3. Lặp lại lập luận trên $E(\delta)$ với $A_5$ thay cho $S_5$. Vì sao tháp dừng ở $E(\delta)$, trường không chứa $t_1$? So sánh với @fig:quin-tower-fails.
:::

::: exercise exr:quin-ruffini1799 {level=4 source=ruffini1799}
Ruffini [@ruffini1799] đưa ra chứng minh đầu tiên rằng đa thức bậc năm tổng quát không giải được bằng căn thức. Ông giả sử, không chứng minh, rằng mọi căn trong một lời giải là một hàm hữu tỉ của các nghiệm. Abel chứng minh bước này năm 1826.

1. Chứng tỏ rằng bước này đúng với công thức nghiệm bậc hai: $\sqrt{b^2 - 4c}$ là $\pm(t_1 - t_2)$ với các nghiệm $t_1, t_2$ của $x^2 + bx + c$.
2. Với $x^3 - 2$, căn $\sqrt[3]{2}$ nằm trong trường phân rã. Hãy cho một tháp căn của $\sqrt[3]{2}$ trên $\mathbb{Q}$ có đỉnh không nằm trong trường phân rã của $x^3 - 2$.
3. Giải thích @prop:kumm-radical-galois-closure và tiêu chuẩn Galois tránh lỗ hổng trong chứng minh của Ruffini như thế nào.
:::
