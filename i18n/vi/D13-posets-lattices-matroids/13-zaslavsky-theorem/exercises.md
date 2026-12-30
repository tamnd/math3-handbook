---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/exercises.md
source_hash: "dc809149"
translator: agent
reviewed_by: ""
---

::: exercise exr:zsl-parking-two {level=1}
Cho $n = 2$. Với mỗi dãy trong $9$ dãy $w = (w_1, w_2)$ có $w_i \in \{1, 2, 3\}$, hãy thực hiện phép đỗ xe vòng tròn trong chứng minh của @thm:zsl-parking và tìm chỗ trống $e(w)$. Kiểm tra rằng các dãy có $e(w) = 3$ là ba hàm đỗ xe độ dài $2$, và mỗi lớp $\{w, w + 1, w + 2\}$ chứa một trong ba hàm đó.
:::

::: exercise exr:zsl-four-lines {level=1}
Bốn đường thẳng trong $\mathbb{R}^2$ có thể tạo ra chính xác $8$ miền không? Nêu một ví dụ hoặc một lý do, và kiểm tra câu trả lời bằng @eq:zsl-zaslavsky.
:::

::: exercise exr:zsl-planes {level=2}
Cho $\mathcal{A}$ là một sắp xếp gồm $m$ siêu phẳng trong $\mathbb{R}^n$. Dùng phần 1 của @lem:zsl-recursion và quy nạp để chỉ ra rằng
$$ R(\mathcal{A}) \le \binom{m}{0} + \binom{m}{1} + \dots + \binom{m}{n} . $$
Chỉ ra rằng đẳng thức xảy ra với một sắp xếp nào đó gồm $m$ siêu phẳng. Số miền lớn nhất của $m$ mặt phẳng trong $\mathbb{R}^3$ là bao nhiêu?
:::

::: exercise exr:zsl-type-b {level=2}
Cho $\mathcal{A}$ là sắp xếp trong $\mathbb{R}^n$ gồm $n^2$ siêu phẳng $x_i = 0$ với $1 \le i \le n$ và $x_i = x_j$, $x_i = -x_j$ với $1 \le i < j \le n$. Chỉ ra rằng $R(\mathcal{A}) = 2^n n!$ theo hai cách: từ dấu của các $x_i$ và thứ tự của các số $\lvert x_i \rvert$, và từ đa thức của @exr:har-type-b.
:::

::: exercise exr:zsl-catalan {level=2}
Dùng @eq:har-catalan và @thm:zsl-zaslavsky để chỉ ra rằng sắp xếp Catalan $\mathcal{C}_n$ có $n! \, C_{n-1}$ miền bị chặn tương đối, trong đó $C_n$ là số Catalan của @thm:catalan-formula. Kiểm tra giá trị $12$ với $n = 3$ trong bảng của @sec:zsl-counting.
:::

::: exercise exr:zsl-shi-bounded {level=2}
Cho $n \ge 2$. Chỉ ra rằng sắp xếp Shi $\mathcal{S}_n$ có hạng $n - 1$ và có chính xác $(n - 1)^{n-1}$ miền bị chặn tương đối. Kiểm tra giá trị $4$ với $n = 3$ trong @fig:zsl-shi.
:::

::: exercise exr:zsl-braid-faces {level=2}
Một *phân hoạch có thứ tự* của $[n]$ thành $k$ khối là một dãy $(B_1, \dots, B_k)$ gồm các tập khác rỗng, đôi một rời nhau, có hợp là $[n]$. Cho $\mathcal{B}_n$ là sắp xếp bện trong $\mathbb{R}^n$.

1. Dùng các vectơ dấu nhận giá trị $0$ của @sec:zsl-faces để chỉ ra rằng các mặt có số chiều $k$ của $\mathcal{B}_n$ tương ứng với các phân hoạch có thứ tự của $[n]$ thành $k$ khối.
2. Tìm $f_1$, $f_2$ và $f_3$ cho $\mathcal{B}_3$, và kiểm tra @eq:zsl-euler.
:::

::: exercise exr:zsl-beta-uniform {level=2}
Cho $1 \le r \le n - 1$. Chỉ ra rằng $\beta(U_{r,n}) = \binom{n-2}{r-1}$. Dùng phần 1 của @thm:zsl-beta và quy nạp theo $n$. Cũng tìm $\beta(U_{0,n})$ và $\beta(U_{n,n})$ với $n \ge 1$.
:::

::: exercise exr:zsl-beta-dual {level=2}
Cho $M$ là một matroid trên một tập $E$ với $\lvert E \rvert \ge 2$, và gọi $M^{*}$ là đối ngẫu của nó. Dùng @eq:zsl-beta-sum và @eq:mdm-dual-rank để chỉ ra rằng $\beta(M^{*}) = \beta(M)$. Tìm một matroid trên một phần tử mà với nó điều này sai.
:::

::: exercise exr:zsl-compute {level=2 compute=true}
Viết một chương trình tìm các miền của một sắp xếp trong $\mathbb{R}^3$ có các phương trình hữu tỉ, theo các vectơ dấu của chúng. Chương trình phải quyết định bằng số học chính xác xem một hệ bất phương trình tuyến tính chặt có nghiệm hay không. Chạy nó trên năm sắp xếp sau trong $\mathbb{R}^3$, với $1 \le i < j \le 3$ trong mỗi trường hợp:

- sắp xếp bện $\mathcal{B}_3$, $x_i - x_j = 0$;
- sắp xếp Shi $\mathcal{S}_3$, $x_i - x_j = 0$ và $x_i - x_j = 1$;
- sắp xếp Catalan $\mathcal{C}_3$, $x_i - x_j = -1$, $0$ và $1$;
- sắp xếp Linial, $x_i - x_j = 1$;
- sắp xếp nửa thứ tự, $x_i - x_j = -1$ và $x_i - x_j = 1$.

Kiểm tra rằng số miền lần lượt là $6$, $16$, $30$, $7$ và $19$.
:::

::: exercise exr:zsl-pak-stanley {level=4 source=stanley2007}
Bài tập này chứng minh @thm:zsl-pak-stanley. Cho $R$ là một miền của $\mathcal{S}_n$, cho $x \in R$, và đặt $\lambda = \lambda(R)$. Với $a \in [n]$, đặt
$$ C_a = \{ b < a : x_b < x_a \} \cup \{ b > a : x_b < x_a - 1 \} . $$

1. Chỉ ra rằng $\lambda_a = \lvert C_a \rvert$ với mỗi $a$.
2. Chỉ ra rằng $\lambda_a$ không vượt quá số các $b$ có $x_b < x_a$. Suy ra rằng $\lambda + (1, \dots, 1)$ là một hàm đỗ xe.
3. Chỉ ra rằng nếu $s \in C_a$, thì $C_s \cup \{s\} \subseteq C_a$. Suy ra rằng nếu $\lambda_s$ là số hạng lớn nhất của $\lambda$, thì $s$ không nằm trong tập $C_a$ nào.
4. Gọi $s$ là chỉ số nhỏ nhất có số hạng lớn nhất $\lambda_s$. Đặt $z_b = x_b$ với $b < s$ và $z_b = x_b + 1$ với $b > s$. Chỉ ra rằng $C_s$ là tập gồm $\lambda_s$ chỉ số $b \neq s$ có $z_b$ nhỏ nhất. Bằng quy nạp theo $n$, chỉ ra rằng $\lambda$ xác định $R$.
5. Suy ra rằng ánh xạ của @thm:zsl-pak-stanley là một song ánh.
:::

::: exercise exr:zsl-lean {level=2 lean=true}
Trong Lean, chứng minh rằng các điểm $1, 2, \dots, n$, gồm $n$ điểm, cắt đường thẳng $\mathbb{R}$ thành $n + 1$ miền. Trong dạng dưới đây, mỗi điểm $x$ nằm ngoài các điểm đó được gửi tới số các điểm nằm hẳn bên dưới $x$. Khẳng định là số này nhận chính xác các giá trị $0, 1, \dots, n$.

```lean
import Mathlib

theorem regions_of_points (n : ℕ) :
    Set.range (fun x : {x : ℝ // ∀ j < n, x ≠ (j : ℝ) + 1} =>
      ((Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < x)).card) = Set.Iic n := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao ba đường thẳng đi qua một điểm tạo ra $6$ miền và ba đường thẳng ở vị trí tổng quát tạo ra $7$ miền, bằng các đa thức của @sec:zsl-opening.
- *Dạy lại cho người khác.* Trình bày trên bảng cách một đường thẳng mới trong @fig:zsl-add cắt các miền cũ làm hai, và vì sao các miền bị cắt tương ứng với các miền của đường thẳng mới.
- Chứng minh của @thm:zsl-zaslavsky không bao giờ vẽ một miền nào. Thảo luận xem những phần nào của chứng minh cần đến các số thực, và vì sao cùng phép đếm đó không đúng trên $\mathbb{C}$.
- Dự án: Dùng `Regions` và `ShiLabel` của `examples/D13/regions` để gán nhãn cho $125$ miền của $\mathcal{S}_4$. Kiểm tra rằng mỗi hàm đỗ xe độ dài $4$ xuất hiện đúng một lần.
