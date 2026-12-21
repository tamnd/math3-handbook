---
title: Bài tập
source: content/G1-topology/07-urysohn-tietze/exercises.md
source_hash: "27a30cc1"
translator: agent
reviewed_by: ""
---

::: exercise exr:ury-metric-formula {level=1}
Trong $\mathbb{R}$, cho $A = (-\infty, 0]$ và $B = [2, 3]$. Hãy viết hàm $g(x) = d(x, A)/(d(x, A) + d(x, B))$ của @sec:ury-metric thành công thức trên mỗi khoảng, và phác họa đồ thị của nó. Tìm các tập $\{ g < r \}$ với $r = \tfrac14, \tfrac12, \tfrac34$.
:::

::: exercise exr:ury-partition-03 {level=1}
Cho $X = [0, 3]$ với phủ mở $U_1 = [0, 2)$ và $U_2 = (1, 3]$. Hãy cho một phân hoạch đơn vị $\varphi_1, \varphi_2$ phụ thuộc phủ này, với mỗi $\varphi_i$ tuyến tính trên mỗi khoảng $[0, \tfrac54]$, $[\tfrac54, \tfrac74]$ và $[\tfrac74, 3]$.
:::

::: exercise exr:ury-supports {level=1}
Tìm giá của mỗi hàm $\mathbb{R} \to \mathbb{R}$ sau.

1. $f(x) = \max(0, 1 - |x|)$.
2. $f(x) = x \sin(1/x)$ với $x \ne 0$, và $f(0) = 0$.
3. $f(x) = 0$ với $x \le 0$, và $f(x) = x^2$ với $x > 0$.
:::

::: exercise exr:ury-converse-proof {level=2}
Chứng minh @prop:ury-converse. Dùng các tập $\{ f < \tfrac12 \}$ và $\{ f > \tfrac12 \}$.
:::

::: exercise exr:ury-cr-regular {level=2}
Chứng minh phần 2 của @prop:ury-hierarchy: một không gian chính quy hoàn toàn là chính quy.
:::

::: exercise exr:ury-extend-gap {level=2}
Cho $A = \{ 0, 1 \} \cup [2, 3]$ và cho $f \colon A \to [-1, 1]$ xác định bởi $f(0) = 1$, $f(1) = -1$ và $f(x) = 2x - 5$ trên $[2, 3]$. Hãy cho một mở rộng liên tục $F \colon \mathbb{R} \to [-1, 1]$ theo phương pháp của @ex:ury-line, và một mở rộng thứ hai không tuyến tính trên khe $(0, 1)$.
:::

::: exercise exr:ury-tietze-normal {level=2}
Cho $X$ là một không gian $T_1$ trong đó mỗi hàm liên tục từ một tập đóng vào $[0, 1]$ mở rộng được thành một hàm liên tục trên $X$. Chứng minh rằng $X$ chuẩn tắc. (Dùng tập đóng $A \cup B$.)
:::

::: exercise exr:ury-sorgenfrey-cr {level=2}
Chứng minh rằng đường thẳng Sorgenfrey là chính quy hoàn toàn, với hàm bằng $0$ trên một tập cơ sở $[a, b)$ và bằng $1$ ở mọi nơi khác. Vì sao hàm này không liên tục trên $\mathbb{R}$?
:::

::: exercise exr:ury-dyadic-compute {level=2 compute=true}
Dùng chương trình của @alg:ury-dyadic trên lưới rộng $120$ và cao $60$, với các dải $A = \{ x \le 5 \}$ và $B = \{ x \ge 114 \}$.

1. Chạy nó ở độ sâu $3$ và độ sâu $6$. Chứng minh rằng hàm chỉ phụ thuộc vào $x$.
2. Chứng minh rằng nó phải thất bại ở độ sâu $7$. Mỗi tập $U_{k+1}$ chứa bao đóng của $U_k$, nên nó có ít nhất thêm một cột.
3. So sánh hàm ở độ sâu $6$ với $(x - 5)/109$, hàm mêtric của @sec:ury-metric cho khoảng cách tính theo bước.
:::

::: exercise exr:ury-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng hai tập đóng rời nhau của một không gian chuẩn tắc nằm trong các tập mở rời nhau, bằng bổ đề Urysohn `exists_continuous_zero_one_of_isClosed`. Nó cho một hàm `f : C(X, ℝ)` bằng $0$ trên tập thứ nhất, bằng $1$ trên tập thứ hai, và nhận giá trị trong $[0, 1]$.
:::

::: lean exr:ury-lean
:::

::: exercise exr:ury-manifold-proof {level=3}
Chứng minh @thm:ury-manifold-embedding với ánh xạ $F$ của @sec:ury-partitions.

1. Chứng minh rằng $\varphi_i h_i$, đặt bằng $0$ bên ngoài $U_i$, liên tục trên $X$. Dùng các tập mở $U_i$ và $X \setminus \operatorname{supp} \varphi_i$ cùng @thm:tmap-pasting.
2. Chứng minh rằng $F$ đơn ánh. Nếu $F(x) = F(y)$, hãy lấy $i$ với $\varphi_i(x) > 0$.
3. Kết luận bằng @thm:tcpt-homeomorphism.
:::

::: exercise exr:ury-cube-proof {level=3}
Chứng minh @thm:ury-cube-embedding.

1. Chứng minh rằng $[0, 1]^J$ chính quy hoàn toàn, và suy ra chiều dễ.
2. Cho $X$ chính quy hoàn toàn, và cho $e$ là ánh xạ của @sec:ury-completely-regular. Chứng minh rằng $e$ đơn ánh.
3. Cho $U$ mở trong $X$ và $x \in U$. Chọn $f$ với $f(x) = 0$ và $f = 1$ ngoài $U$. Chứng minh rằng $e(U)$ chứa tập các điểm $e(y)$ có $p_f(e(y)) < 1$. Suy ra $e$ là một phép nhúng.
:::

::: exercise exr:ury-moore-cr {level=3}
Chứng minh rằng mặt phẳng Moore là chính quy hoàn toàn. Với một điểm $p = (a, 0)$ của trục và tập cơ sở $\{ p \} \cup D$, trong đó $D$ là đĩa mở bán kính $\varepsilon$ quanh $(a, \varepsilon)$, đặt $f(p) = 0$ và
$$ f(u, v) = \min \Big( 1, \frac{(u - a)^2 + v^2}{2 \varepsilon v} \Big) $$
tại các điểm khác của mặt phẳng phía trên trục, và $f = 1$ tại các điểm khác của trục. Chứng minh rằng $f$ liên tục, rằng $f < 1$ đúng trên $\{ p \} \cup D$, và xét các điểm phía trên trục.
:::

::: exercise exr:ury-urysohn-paper {level=4 source=urysohn1925}
Bổ đề Urysohn xuất hiện trong chuyên khảo của ông về lực lượng của các tập liên thông, được công bố năm 1925, sau khi ông mất vào tháng 8 năm 1924. Ông dùng nó để đếm các điểm của một không gian liên thông.

1. Cho $X$ là một không gian chuẩn tắc liên thông có hai điểm $x \ne y$. Chứng minh rằng $X$ có ít nhất $\mathfrak{c}$ điểm. Dùng một hàm Urysohn cho $\{ x \}$ và $\{ y \}$, và chứng minh rằng nó là toàn ánh lên $[0, 1]$.
2. Suy ra một không gian chính quy liên thông đếm được có nhiều nhất một điểm. Dùng @thm:sax-lindelof-normal.
3. Urysohn cũng đưa ra một không gian Hausdorff liên thông đếm được. Vì sao điều này không mâu thuẫn với phần 2?
:::

::: exercise exr:ury-tietze-paper {level=4 source=tietze1915}
Bài báo năm 1915 của Tietze chứng minh định lý mở rộng cho một tập đóng của một không gian mêtric $X$. Mêtric cho một chứng minh ngắn bằng một công thức. Cho $A$ là một tập đóng khác rỗng của $X$ và cho $f \colon A \to [1, 2]$ liên tục. Đặt $F = f$ trên $A$ và
$$ F(x) = \inf_{a \in A} \frac{f(a)\, d(x, a)}{d(x, A)} \qquad \text{với } x \notin A . $$

1. Chứng minh rằng $1 \le F \le 2$.
2. Chứng minh rằng $F$ liên tục trên tập mở $X \setminus A$.
3. Cho $a_0 \in A$ và $\varepsilon > 0$. Chứng minh rằng $|F(x) - f(a_0)| < \varepsilon$ với $x$ gần $a_0$. Tách cận dưới đúng thành các điểm $a$ gần $a_0$ và các điểm xa nó.
:::
