---
title: "Bài tập"
source: content/N16-ergodic-theory/02-recurrence/exercises.md
source_hash: "5b2f8b63"
translator: agent
reviewed_by: ""
---

::: exercise exr:prc-permutation {level=1}
Cho $T$ là một hoán vị của một tập có $n$ điểm, và cho mỗi điểm độ đo $\frac1n$. Chứng minh rằng mỗi điểm của mỗi tập $A$ quay lại $A$ vô hạn lần. Tìm $r_A$ với $A = \{x\}$, và kiểm tra @eq:prc-kac.
:::

::: exercise exr:prc-doubling {level=1}
Tìm phân phối của thời gian quay lại $[0, \frac12)$ của ánh xạ nhân đôi, và trung bình của nó.
:::

::: exercise exr:prc-integers {level=1}
Cho $T(x) = x + 1$ trên $\mathbb{Z}$ với độ đo đếm. Bước nào trong chứng minh của @thm:prc-poincare không còn đúng? Với những tập $A$ nào thì mỗi điểm của $A$ quay lại vô hạn lần?
:::

::: exercise exr:prc-cat-square {level=1}
Ánh xạ con mèo là ergodic, như Chương 4 chứng minh. Tìm thời gian quay lại trung bình của hình vuông $S = [0, \frac14)^2$. Chứng minh rằng một phần tư của $S$ trở lại $S$ sau một bước.
:::

::: exercise exr:prc-soon-sharp {level=2}
Với mỗi $N \ge 1$ hãy tìm một hệ và một tập $A$ sao cho $\mu(A) = \frac1N$ và $\mu(A \cap T^{-n}A) = 0$ với $1 \le n < N$.
:::

::: exercise exr:prc-induced-ergodic {level=2}
Cho hệ là ergodic, khả nghịch hay không, và $\mu(A) > 0$. Chứng minh rằng $T_A$ với độ đo $\mu_A$ là ergodic.
:::

::: exercise exr:prc-differences {level=2}
Cho $\mu(A) > 0$, và cho $n_1 < n_2 < \cdots$ là các số nguyên dương. Chứng minh rằng $\mu(A \cap T^{-(n_j - n_i)}A) > 0$ với một cặp $i < j$ nào đó.
:::

::: exercise exr:prc-vdw-finite {level=2}
Suy ra @cor:prc-vdw-finite từ @thm:prc-vdw.
:::

::: exercise exr:prc-colorings {level=2}
Tìm bằng tay mọi cách tô $1, \dots, 8$ bằng R và B không có cấp số cộng ba số hạng nào cùng một màu.
:::

::: exercise exr:prc-waiting {level=3}
Cho hệ là ergodic, khả nghịch hay không, và $\mu(A) > 0$. Chứng minh rằng $\int_X r_A \, d\mu = \frac12 \int_A r_A (r_A + 1) \, d\mu$.
:::

::: exercise exr:prc-aperiodic {level=3}
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ chuẩn mà hầu mọi điểm đều không tuần hoàn. Chứng minh kết luận của @thm:prc-rokhlin. Trước hết hãy phủ hầu hết $X$ bằng đếm được tập $F_i$ mà $F_i, T^{-1}F_i, \dots, T^{-(N-1)}F_i$ đôi một rời nhau.
:::

::: exercise exr:prc-conservative {level=3}
Cho $T$ bảo toàn một độ đo σ-hữu hạn $\mu$.

1. Chứng minh rằng $T$ không tiêu tán khi và chỉ khi với mỗi $A$, hầu mọi điểm của $A$ quay lại $A$ vô hạn lần.
2. Chứng minh phần 3 của @thm:prc-hopf.
:::

::: exercise exr:prc-divergence {level=3}
Cho $T$ bảo toàn một độ đo σ-hữu hạn $\mu$, và cho $f > 0$ khả tích sao cho $\sum_{n \ge 0} f(T^n x) = \infty$ với hầu mọi $x$. Chứng minh rằng $T$ không tiêu tán.
:::

::: exercise exr:prc-cat-period {level=3}
Chương trình thấy rằng chu kỳ của ánh xạ con mèo trên lưới không quá $3N$ với $N \le 300$. Chứng minh rằng nó không quá $N^2 - 1$ với mỗi $N \ge 2$.
:::

::: exercise exr:prc-boshernitzan {level=4 source=boshernitzan1993}
Cho $X$ là một không gian mêtric có $\mathcal{H}^\beta(X) < \infty$ với một $\beta > 0$ nào đó (@def:haus-measure), và cho $T$ bảo toàn một độ đo xác suất trên các tập Borel của nó. Chứng minh rằng $\liminf_{n \to \infty} n^{1/\beta} d(T^n x, x) < \infty$ với hầu mọi $x$. Hãy dùng định lý Kac cho các mảnh của một phủ.
:::

::: exercise exr:prc-gallai {level=4 source=furstenbergweiss1978}
1. Cho $T_1, \dots, T_l$ là các phép đồng phôi giao hoán với nhau của một không gian mêtric compact khác rỗng $X$, và $\varepsilon > 0$. Chứng minh rằng có $x \in X$ và $n \ge 1$ sao cho $d(T_j^n x, x) < \varepsilon$ với $1 \le j \le l$.
2. Suy ra định lý Gallai. Cho $F \subset \mathbb{Z}^d$ hữu hạn, và tô $\mathbb{Z}^d$ bằng $r$ màu. Khi đó có $a \in \mathbb{Z}^d$ và $n \ge 1$ sao cho $a + nF$ chỉ có một màu.
:::

::: exercise exr:prc-vdw-compute {level=2 compute=true}
Viết @alg:prc-vdw thành một chương trình. Tìm $W(2, 3)$, $W(3, 3)$ và $W(2, 4)$ cùng các cách tô màu dài nhất. Sau đó cho màu R tránh các cấp số cộng $3$ số hạng và màu B tránh các cấp số cộng $k$ số hạng. Tìm $N$ nhỏ nhất mà điều này không thể làm được trên $1, \dots, N$, với $k = 4, 5, 6$.
:::

::: exercise exr:prc-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean: với một hoán vị $\sigma$ của một tập hữu hạn và mỗi điểm $x$, có một $n \ge 1$ với $\sigma^n x = x$.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một thước phim đủ dài về một chất khí lại cho thấy cảnh ban đầu, và vì sao không ai chờ điều đó.
- Thảo luận trong nhóm: sau mười lần tung không có $000$, có phải đã đến lúc $000$ xuất hiện không?
- Dạy định lý Kac bằng các cột của @fig:prc-kac, cắt từ giấy.
- Dự án: làm hoạt hình một bức ảnh của riêng bạn dưới ánh xạ con mèo, và tìm các kích thước có chu kỳ ngắn.
