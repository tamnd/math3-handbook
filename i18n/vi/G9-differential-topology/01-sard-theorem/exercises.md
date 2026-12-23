---
title: "Bài tập"
source: content/G9-differential-topology/01-sard-theorem/exercises.md
source_hash: "cb5c3e27"
translator: agent
reviewed_by: ""
---

::: exercise exr:msrd-cubic {level=1}
Hãy tìm các điểm tới hạn và các giá trị tới hạn của $f(x, y) = x^3 - 3x + y^2$. Theo @prop:msrd-sublevel, với những $c$ nào thì tập $f \leq c$ là một đa tạp có biên?
:::

::: exercise exr:msrd-constant {level=1}
Cho $f \colon M \to N$ là ánh xạ hằng, $M \neq \varnothing$. Hãy tìm các điểm tới hạn và các giá trị tới hạn, kể cả khi $\dim N = 0$. Ánh xạ $f$ có thuộc lớp mà @thm:msrd-morse-sard đòi hỏi hay không?
:::

::: exercise exr:msrd-saddle {level=1}
Hãy tìm các giá trị chính quy của $f(x, y) = x^2 - y^2$, và mô tả mỗi tập mức. Tập mức của giá trị tới hạn có phải là một đa tạp hay không?
:::

::: exercise exr:msrd-determinant {level=1}
Xét $\det \colon \mathbb{R}^{2 \times 2} \to \mathbb{R}$. Hãy tìm các điểm tới hạn và các giá trị tới hạn. Theo định lý về tập mức chính quy, với những $c$ nào thì $\det^{-1}(c)$ là một đa tạp con, và số chiều của nó là bao nhiêu?
:::

::: exercise exr:msrd-line {level=2}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ khả vi tại mỗi điểm. Đạo hàm không nhất thiết liên tục. Hãy chứng tỏ rằng các giá trị $f(x)$ với $f'(x) = 0$ tạo thành một tập có độ đo không.
:::

::: exercise exr:msrd-square-curve {level=2}
1. Cho $\gamma \colon [0, 1] \to \mathbb{R}^2$ thuộc lớp $C^1$. Bằng cách đếm các hình vuông, hãy chứng tỏ rằng ảnh của nó có độ đo không.
2. Đưa mỗi điểm $\sum_j 2b_j 3^{-j} \in K$ tới điểm $\bigl( \sum_j b_{2j-1}2^{-j}, \sum_j b_{2j}2^{-j} \bigr)$. Hãy mở rộng ánh xạ này thành một ánh xạ liên tục từ $[0, 1]$ lên $[0, 1]^2$.
:::

::: exercise exr:msrd-middle-parts {level=2}
Cho $0 < r < \frac12$. Bắt đầu với $[0, 1]$, và với mỗi khoảng độ dài $\ell$ ta giữ lại phần đầu và phần cuối, mỗi phần có độ dài $r\ell$. Gọi $K_r$ là tập Cantor còn lại, nên $K_{1/3} = K$. Hãy chứng tỏ rằng $K_r + K_r = [0, 2]$ nếu $r \geq \frac13$, và $K_r + K_r$ có độ đo không nếu $r < \frac13$.
:::

::: exercise exr:msrd-onto {level=2}
Cho $\dim M < \dim N$ và $N \neq \varnothing$. Hãy chứng tỏ rằng không ánh xạ $M \to N$ nào thuộc lớp $C^1$ là toàn ánh. Hãy đưa ra một ví dụ cho thấy điều này sai nếu $M$ không thỏa tiên đề đếm được thứ hai.
:::

::: exercise exr:msrd-polynomial {level=2}
Hãy chứng tỏ rằng một đa thức thực một biến bậc $d \geq 1$ có nhiều nhất $d - 1$ giá trị tới hạn. Với những $d$ nào thì mỗi đa thức bậc $d$ đều có giá trị tới hạn? Hãy tìm một đa thức bậc $4$ có ba giá trị tới hạn.
:::

::: exercise exr:msrd-shifts {level=2}
Cho $f_j \colon M_j \to \mathbb{R}^n$, $j = 1, 2, \dots$, là các ánh xạ trơn từ các đa tạp trơn. Hãy chứng tỏ rằng có một $a \in \mathbb{R}^n$ sao cho $a + q$ là giá trị chính quy của mọi $f_j$ với mọi $q \in \mathbb{Q}^n$. Điều này nói gì về một hàm và các mức $a + j$ với $j \in \mathbb{Z}$ của nó?
:::

::: exercise exr:msrd-sum-of-m {level=3}
Cho $m \geq 2$. Với $0 \leq i \leq m - 1$, gọi $K_i$ là tập các tổng $\sum_{n \geq 1} \varepsilon_n 2^{i - mn}$ với $\varepsilon_n \in \{0, 1\}$.

1. Hãy chứng tỏ $K_0 + K_1 + \dots + K_{m-1} = [0, 1]$.
2. Cho $C$ là tập trong @sec:msrd-sharp. Hãy dựng một hàm tăng $g_i \colon \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^{m-1}$ với $g_i(C) = K_i$ và có các đạo hàm cấp $1, \dots, m - 1$ bằng $0$ trên $C$.
3. Hãy tìm một hàm thuộc lớp $C^{m-1}$ trên $\mathbb{R}^m$ có các giá trị tới hạn chứa $[0, 1]$.
:::

::: exercise exr:msrd-planes {level=3}
Cho $S \subseteq \mathbb{R}^3$ là một mặt trơn được nhúng. Một mặt phẳng được cho bởi một phương trình $x \cdot a = c$ với $(a, c) \in S^2 \times \mathbb{R}$.

1. Cố định $a$. Hãy chứng tỏ rằng với hầu hết mọi $c$, mặt phẳng cắt $S$ theo một đường cong trơn hoặc không cắt $S$.
2. Hãy chứng tỏ rằng các cặp $(a, c)$ có mặt phẳng tiếp xúc với $S$ tại một điểm nào đó có độ đo không trong $S^2 \times \mathbb{R}$.
:::

::: exercise exr:msrd-one-more {level=3}
1. Cho $F \colon M \to \mathbb{R}^N$ là một phép dìm đơn ánh. Hãy chứng tỏ rằng $M$ có một phép nhúng vào $\mathbb{R}^{N+1}$ có ảnh đóng, với $N$ tọa độ đầu là $F$.
2. Hãy chứng tỏ rằng $\mathbb{R}^2 \setminus \{0\}$ có một phép nhúng vào $\mathbb{R}^2$, nhưng không có phép nhúng nào vào $\mathbb{R}^2$ có ảnh đóng.
:::

::: exercise exr:msrd-dense-embeddings {level=3}
Cho $M$ là một đa tạp trơn $n$ chiều compact, $N \geq 2n + 1$, $f \colon M \to \mathbb{R}^N$ trơn và $\varepsilon > 0$. Hãy chứng tỏ rằng có một phép nhúng trơn $F \colon M \to \mathbb{R}^N$ sao cho $|F(p) - f(p)| < \varepsilon$ với mọi $p$.
:::

::: exercise exr:msrd-connected {level=3}
Cho $U \subseteq \mathbb{R}^m$ là một tập mở, $f \colon U \to \mathbb{R}$ là một hàm và $A \subseteq U$ là một tập liên thông gồm các điểm tới hạn của $f$.

1. Cho $f$ thuộc lớp $C^m$ với $m \geq 1$. Hãy chứng tỏ $f$ không đổi trên $A$.
2. Giả sử $f$ chỉ thuộc lớp $C^1$, và $A$ là ảnh của một đường cong liên tục có độ dài hữu hạn. Hãy chứng tỏ $f$ không đổi trên $A$.
:::

::: exercise exr:msrd-hoelder {level=4 source=norton1986}
Cho $k \geq 1$ và $0 < \beta \leq 1$. Một hàm thuộc lớp $C^{k,\beta}$ nếu nó thuộc lớp $C^k$ và mỗi điểm có một lân cận mà trên đó $|D(x) - D(y)| \leq c|x - y|^\beta$ với mỗi đạo hàm riêng $D$ cấp $k$, trong đó $c$ là một hằng số. Cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^{k,\beta}$ trên một tập mở $U \subseteq \mathbb{R}^m$, và cho $A$ là một tập các điểm tới hạn của $f$. Giả sử với mỗi $\varepsilon > 0$ có đếm được các tập $D_j$ phủ $A$ sao cho $\sum_j (\operatorname{diam} D_j)^{k+\beta} < \varepsilon$. Hãy chứng tỏ $f(A)$ có độ đo không.
:::

::: exercise exr:msrd-random {level=2 compute=true}
Gọi $f(x, y)$ là tổng của các số hạng $a_{kl} \cos(kx + ly) + b_{kl} \sin(kx + ly)$ lấy theo các số nguyên $k, l$ với $0 < |k| + |l| \leq 3$, trong đó từ hai cặp $(k, l)$ và $(-k, -l)$ chỉ lấy một cặp. Có $24$ hệ số, và chúng là các số ngẫu nhiên độc lập có phân phối chuẩn. Hãy dùng @alg:msrd-critical-values cho $100$ hàm như vậy trên mặt xuyến.

1. Các hàm này có bao nhiêu điểm tới hạn?
2. Hiệu nhỏ nhất giữa hai giá trị tới hạn của cùng một hàm là bao nhiêu?
3. Vì sao số điểm tới hạn là số chẵn nếu mọi điểm tới hạn đều không suy biến?
:::

::: exercise exr:msrd-lean {level=2 lean=true}
Mathlib có trường hợp $m = n$ của @thm:msrd-morse-sard với tên `addHaar_image_eq_zero_of_det_fderivWithin_eq_zero`. Hãy dùng nó để chứng minh rằng một hàm một biến ánh xạ các không điểm của đạo hàm của nó tới một tập có độ đo không.

```lean
open MeasureTheory in
example {f : ℝ → ℝ} {s : Set ℝ} (h : ∀ x ∈ s, HasDerivWithinAt f 0 s x) :
    volume (f '' s) = 0 := by
  sorry
```
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn đã biết giải tích vì sao các độ cao mà tại đó một con đường nằm ngang không lấp đầy khoảng nào. Hãy dùng một hình vẽ với các bước ngắn.
2. Tập các điểm tới hạn có thể lớn, còn tập các giá trị tới hạn luôn nhỏ. Những ví dụ nào của chương này cho thấy rõ nhất sự khác nhau đó?
3. Hàm của Whitney đi lên dọc theo một cung gồm các điểm tới hạn (@fig:msrd-whitney-arc). Một người đi dọc theo cung trên đồ thị có nhận ra điều đó hay không? Độ dài của cung nói lên điều gì?

Dự án: hãy viết một chương trình vẽ các đường đi trong @fig:msrd-whitney-arc đến bước $6$, tô màu theo giá trị của hàm. Hãy đo các thương $|f(x) - f(y)|/|x - y|$ cho các cặp điểm nằm trong những hình vuông khác nhau, và so sánh chúng với cận trong @sec:msrd-sharp.
