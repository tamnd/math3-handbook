---
title: "Bài tập"
source: content/P5-information-theory/03-entropy-inequalities/exercises.md
source_hash: "90a5a428"
translator: agent
reviewed_by: ""
---

::: exercise exr:shea-ball {level=1}
Với một số thực $R > 0$, gọi $A$ là tập mọi điểm $(x, y, z) \in \mathbb{Z}^3$ có $x^2 + y^2 + z^2 \le R^2$.

1. Lấy $R^2 = 2$ rồi $R^2 = 3$. Đếm các điểm của $A$ và của ba hình chiếu của $A$, và tính cận $\sqrt{|A_{12}| \, |A_{13}| \, |A_{23}|}$.
2. Cho $R \to \infty$. Chỉ ra rằng tỉ số giữa $|A|$ và cận này tiến tới $\frac4{3 \sqrt\pi} = 0.752$.
:::

::: exercise exr:shea-equal-bits {level=1}
Cho $X_1 = X_2 = X_3$ là cùng một bit cân đối, được viết ba lần.

1. Tính cả hai vế của @eq:shea-han, và các số $h_k$ và $g_k$ với $k = 1, 2, 3$.
2. Với những phân phối nào của ba biến thì dấu bằng xảy ra trong @eq:shea-han?
:::

::: exercise exr:shea-family {level=1}
Năm biến có $H(X_1, X_2, X_3) \le 3$, $H(X_3, X_4, X_5) \le 3$, $H(X_1, X_4) \le 2$ và $H(X_2, X_5) \le 2$.

1. Tìm một cận trên của $H(X_1, \ldots, X_5)$ bằng @thm:shea-shearer. Cận này có đạt được không?
2. Bây giờ bỏ điều kiện về $(X_2, X_5)$. Tìm cận tốt nhất từ @cor:shea-weighted, và các biến đạt được cận đó.
:::

::: exercise exr:shea-hundred-edges {level=1}
Một đồ thị có 100 cạnh. Theo @prop:shea-triangles, số tam giác của đồ thị này có cận trên nào? Tìm một đồ thị có 100 cạnh và có ít nhất 400 tam giác.
:::

::: exercise exr:shea-loomis-whitney {level=2}
Cho $A \subset \mathbb{Z}^d$ là một tập hữu hạn khác rỗng.

1. Chỉ ra rằng một hình hộp $A = I_1 \times \cdots \times I_d$ cho đẳng thức trong @eq:shea-loomis-whitney.
2. Thay mỗi điểm của $A$ bằng một ô đơn vị. Một mặt của một ô là *tự do* nếu ở phía bên kia của mặt đó không có ô nào khác của $A$. Chỉ ra rằng có ít nhất $2 d \, |A|^{(d-1)/d}$ mặt tự do.
3. Số mặt tự do nhỏ nhất của 27 ô trong không gian ba chiều là bao nhiêu?
:::

::: exercise exr:shea-three-sums {level=2}
Cho $A$, $B$ và $C$ là các tập hữu hạn khác rỗng trong một nhóm Abel. Ký hiệu $A + B$ là tập mọi tổng $a + b$, và $A + B + C$ là tập mọi tổng $a + b + c$.

1. Chứng minh rằng $|A + B + C|^2 \le |A + B| \, |A + C| \, |B + C|$. Cố định một thứ tự trên mỗi tập trong ba tập. Với mỗi $s \in A + B + C$, lấy bộ ba $(a, b, c)$ đứng đầu tiên trong các bộ ba có tổng $s$, trong đó trước hết ta so sánh $a$, rồi $b$, rồi $c$. Xét các hình chiếu của tập các bộ ba này.
2. Tìm các tập có 2, 3 và 4 phần tử sao cho đẳng thức xảy ra.
:::

::: exercise exr:shea-dual {level=2}
Cho $S_1, \ldots, S_m \subseteq [n]$, và giả sử mỗi $i \in [n]$ nằm trong *nhiều nhất* $t$ tập trong các tập này.

1. Chứng minh rằng $\sum_{j=1}^m H(X_{S_j} \mid X_{[n] \setminus S_j}) \le t \, H(X_1, \ldots, X_n)$.
2. Kiểm tra bất đẳng thức này cho hai bit cân đối và tổng của chúng modulo 2, với ba cặp.
3. Suy ra $g_k \le g_n$ với mỗi $k$, không dùng @thm:shea-han-averages.
:::

::: exercise exr:shea-cube-boundary {level=2}
Trong đồ thị lập phương trên $\{0, 1\}^n$, hai từ kề nhau nếu chúng khác nhau tại đúng một vị trí. Cho $A \subseteq \{0, 1\}^n$ khác rỗng, và gọi $\partial A$ là tập các cạnh giữa $A$ và phần bù của $A$.

1. Chứng minh rằng $|\partial A| \ge |A| \log \frac{2^n}{|A|}$. Dùng một từ $X$ có phân phối đều trên $A$ và các số $H(X_i \mid X_{\setminus i})$.
2. Cố định các bit tại một số vị trí, và cho $A$ là tập mọi từ có các bit này. Chỉ ra rằng đẳng thức xảy ra.
:::

::: exercise exr:shea-triangle-families {level=2}
Cho $n \ge 3$, và cho $\mathcal{F}$ là một tập các đồ thị trên các đỉnh $1, \ldots, n$, mỗi đồ thị được xem là một tập cạnh. Giả sử $G \cap G'$ chứa một tam giác với mọi $G, G' \in \mathcal{F}$.

1. Chia các đỉnh thành hai phần có cỡ hơn kém nhau không quá 1, và gọi $E_0$ là tập mọi cặp đỉnh nằm trong cùng một phần. Chỉ ra rằng các tập $G \cap E_0$ với $G \in \mathcal{F}$ cho nhiều nhất $2^{|E_0| - 1}$ tập khác nhau.
2. Dùng tất cả các cách chia như vậy và @cor:shea-projections để chứng minh $|\mathcal{F}| \le 2^{\binom n2 - 2}$.
3. Tìm một họ $\mathcal{F}$ có $2^{\binom n2 - 3}$ đồ thị.
:::

::: exercise exr:shea-derangements {level=2}
1. Chỉ ra rằng $K_{n,n}$ cho đẳng thức trong @thm:shea-bregman.
2. Bỏ một cặp ghép hoàn hảo khỏi $K_{n,n}$, với $n \ge 2$. Phần còn lại có bao nhiêu cặp ghép hoàn hảo? So sánh với cận khi $n = 4$.
3. Chỉ ra rằng tỉ số giữa số trong phần 2 và cận này tiến tới 1 khi $n \to \infty$.
:::

::: exercise exr:shea-four-cycles {level=2}
1. Dùng @thm:shea-friedgut-kahn, chỉ ra rằng một đồ thị có $m \ge 1$ cạnh có nhiều nhất $\frac{m^2}2$ chu trình độ dài 4.
2. So sánh với $K_n$ khi $n \to \infty$.
3. Chứng minh cận tốt hơn $\frac{m (m-1)}2$ mà không dùng entropy, bằng cách xét các cặp cạnh đối.
:::

::: exercise exr:shea-sum-entropy {level=2}
Cho $X$ và $Y$ có hữu hạn giá trị trong một nhóm Abel. Hai biến này không nhất thiết độc lập.

1. Chỉ ra rằng $H(X + Y) \le H(X) + H(Y)$. Khi nào dấu bằng xảy ra?
2. Nêu một ví dụ cho thấy bất đẳng thức $H(X + Y) \ge H(X)$ có thể sai.
3. Cho $X$ và $Y$ độc lập. Chỉ ra rằng $H(X + Y) = H(X)$ khi và chỉ khi phân phối $p$ của $X$ thỏa mãn $p(x + y - y') = p(x)$ với mọi $x$ và mọi giá trị $y, y'$ của $Y$ có xác suất dương.
:::

::: exercise exr:shea-paths {level=3}
Cho $G$ là một đồ thị có $n$ đỉnh và $m \ge 1$ cạnh. Một *hành trình* có $k$ bước là một danh sách các đỉnh $(x_0, \ldots, x_k)$ trong đó $x_{i-1}$ và $x_i$ luôn kề nhau.

1. Chứng minh rằng $G$ có ít nhất $\frac{8 m^3}{n^2}$ hành trình có 3 bước. Bắt đầu với một cặp ngẫu nhiên các đỉnh kề nhau $(X_1, X_2)$ có phân phối đều, rồi chọn $X_0$ là một đỉnh kề ngẫu nhiên của $X_1$, và $X_3$ là một đỉnh kề ngẫu nhiên của $X_2$.
2. Tổng quát hóa cho $k \ge 1$ bước, và chỉ ra rằng một đồ thị có các bậc bằng nhau đạt được cận của bạn.
3. Cho $G$ là đường đi có 4 đỉnh. Tính số hành trình có 3 bước, cận dưới, và cận trên từ @thm:shea-friedgut-kahn.
:::

::: exercise exr:shea-kahn-weights {level=3}
Cho $G$ như trong @thm:shea-kahn, và cho $\lambda > 0$. Chứng minh rằng
$$ \sum_I \lambda^{|I|} \le \left( 2 (1 + \lambda)^d - 1 \right)^{N/(2d)} , $$
trong đó tổng lấy theo mọi tập độc lập $I$ của $G$. Chỉ ra rằng các bản sao rời nhau của $K_{d,d}$ cho đẳng thức. Hãy chọn $I$ với xác suất tỉ lệ với $\lambda^{|I|}$.
:::

::: exercise exr:shea-latin {level=3}
Một *hình vuông Latin* cấp $n$ là một bảng có $n$ hàng và $n$ cột sao cho mỗi số trong các số $1, \ldots, n$ xuất hiện đúng một lần trong mỗi hàng và đúng một lần trong mỗi cột. Gọi $L_n$ là số các hình vuông này.

1. Điền bảng theo từng hàng, và dùng @thm:shea-bregman để chỉ ra rằng $L_n \le \prod_{r=1}^n (r!)^{n/r}$. So sánh với $L_4 = 576$.
2. Suy ra rằng $\frac{\ln L_n}{n^2} \le \ln n - 2 + \delta_n$ với $\delta_n \to 0$. Vậy tính trung bình, mỗi vị trí trong $n^2$ vị trí có không quá khoảng $\frac n{e^2}$ lựa chọn.
:::

::: exercise exr:shea-zhao {level=4 source=zhao2010}
Cho $G$ là một đồ thị có $N$ đỉnh, trong đó mỗi đỉnh có bậc $d \ge 1$. Đồ thị $G \times K_2$ có hai bản sao $v_1$ và $v_2$ của mỗi đỉnh $v$ của $G$. Các cạnh là $u_1 v_2$ và $u_2 v_1$ với mỗi cạnh $uv$ của $G$.

1. Chỉ ra rằng $G \times K_2$ thỏa mãn các điều kiện của @thm:shea-kahn.
2. Cho $P$ và $Q$ là các tập độc lập của $G$, và $W = P \cup Q$. Chỉ ra rằng có thể tách $W$ thành hai tập độc lập của $G$.
3. Với mỗi tập $W$ có thể tách được, cố định một cách tách $W = W_1 \cup W_2$. Đặt $P' = (P \cap W_1) \cup (Q \cap W_2)$ và $Q' = (Q \cap W_1) \cup (P \cap W_2)$. Chỉ ra rằng các bản sao $v_1$ của $v \in P'$ và $v_2$ của $v \in Q'$ tạo thành một tập độc lập của $G \times K_2$, và có thể tìm lại $(P, Q)$ từ tập này.
4. Kết luận rằng $i(G)^2 \le i(G \times K_2)$, và chứng minh @thm:shea-zhao.
:::

::: exercise exr:shea-cubic-list {level=3 compute=true}
Liệt kê mọi đồ thị hai phía có nhiều nhất 12 đỉnh trong đó mỗi đỉnh có bậc 3, lấy một đồ thị từ mỗi lớp các đồ thị đẳng cấu.

1. Có bao nhiêu lớp với 6, 8, 10 và 12 đỉnh?
2. Những số tập độc lập nào xuất hiện? So sánh số lớn nhất với @thm:shea-kahn.
:::

::: exercise exr:shea-lean-projections {level=3 lean=true}
Chứng minh $|A|^2 \le |A_{12}| \, |A_{13}| \, |A_{23}|$ trong Lean, không dùng entropy. Gọi $c(b)$ là số điểm của $A$ nằm phía trên $b \in A_{12}$. Bất đẳng thức Cauchy và Schwarz (`sq_sum_le_card_mul_sum_sq`) cho $|A|^2 \le |A_{12}| \sum_b c(b)^2$. Tổng này đếm các cặp điểm có cùng hình chiếu. Tìm một đơn ánh từ các cặp này vào $A_{13} \times A_{23}$.

```lean
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

open Finset

theorem card_sq_le_projections {α β γ : Type*} [DecidableEq α] [DecidableEq β]
    [DecidableEq γ] (A : Finset (α × β × γ)) :
    A.card ^ 2 ≤ (A.image fun p => (p.1, p.2.1)).card *
      (A.image fun p => (p.1, p.2.2)).card *
      (A.image fun p => (p.2.1, p.2.2)).card := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Dùng các viên đường hình lập phương để cho thấy vì sao một tập các ô có các hình chiếu 4, 6 và 9 không thể có 15 ô. Bước nào cần entropy, và bước nào có thể nhìn thấy?
- **Thảo luận.** Ba bảng, mỗi bảng có 1000 hàng, được nối với nhau như trong @ex:shea-tables. Cận là 31622 hàng, nhưng kết quả trong thực tế thường ngắn hơn nhiều. Các bảng trong thực tế có gì mà trường hợp xấu nhất không có?
- **Dự án.** Lấy một bảng có nhiều cột, chẳng hạn các câu trả lời của một cuộc khảo sát công khai. Tính $h_1, \ldots, h_6$ cho 6 câu trong số các câu hỏi. Việc giảm từ $h_1$ xuống $h_6$ nói gì về các câu hỏi?
