---
title: "Bài tập"
source: content/C5-data-analysis/07-k-means/exercises.md
source_hash: "d476032e"
translator: agent
reviewed_by: ""
---

::: exercise exr:kmc-lloyd-hand {level=1}
Sáu điểm trong mặt phẳng là $A = (0, 0)$, $B = (2, 0)$, $C = (0, 2)$, $D = (6, 0)$, $E = (6, 2)$ và $F = (8, 2)$. Hãy chạy thuật toán Lloyd với $k = 2$ từ các tâm $A$ và $B$. Hãy cho các cụm, các trung bình và $W$ sau mỗi bước cập nhật, và cho biết khi nào thuật toán dừng.
:::

::: exercise exr:kmc-wcss-hand {level=1}
Sáu điểm trên đường thẳng nằm tại 1, 2, 3, 7, 8 và 12. Hãy tìm tổng bình phương trong cụm của các phân hoạch $\{1, 2, 3\}, \{7, 8\}, \{12\}$ và $\{1, 2, 3\}, \{7, 8, 12\}$. Hãy kiểm tra giá trị thứ hai bằng @eq:kmc-pairs.
:::

::: exercise exr:kmc-silhouette-hand {level=1}
Năm điểm trên đường thẳng tạo thành các cụm $\{1, 2, 3\}$ và $\{7, 8\}$. Hãy tìm các silhouette $s(i)$ của các điểm 3 và 7.
:::

::: exercise exr:kmc-mean-gradient {level=2}
Hãy cho một chứng minh thứ hai của @prop:kmc-mean. Hãy chỉ ra rằng $f(c) = \sum_i \lVert y_i - c \rVert^2$ có gradient $2 \sum_i (c - y_i)$ và ma trận Hessian $2 m I$. Hãy kết luận rằng $f$ lồi ngặt với điểm tới hạn duy nhất tại $\bar y$, và tìm $f(c) - f(\bar y)$ từ khai triển Taylor.
:::

::: exercise exr:kmc-move-point {level=2}
Cho $A$ và $B$ là hai cụm rời nhau với $a \ge 2$ và $b \ge 1$ điểm và các trung bình $\bar a$ và $\bar b$, và cho $x$ là một điểm của $A$.

1. Hãy dùng @prop:kmc-ward để chỉ ra rằng việc chuyển $x$ từ $A$ sang $B$ làm $W$ thay đổi một lượng
$$ \frac{b}{b + 1} \lVert x - \bar b \rVert^2 - \frac{a}{a - 1} \lVert x - \bar a \rVert^2 . $$
2. Giả sử phân hoạch là tối ưu. Hãy chỉ ra rằng $\lVert x - \bar b \rVert > \lVert x - \bar a \rVert$ khi $x \ne \bar a$. Vậy mỗi điểm nằm hẳn bên trong ô Voronoi của trung bình của chính nó, chặt hơn điều mà @prop:kmc-voronoi nói.
:::

::: exercise exr:kmc-ward-pairs {level=2}
Hãy cho một chứng minh thứ hai của @prop:kmc-ward từ @eq:kmc-pairs. Hãy tách tổng kép trên $A \cup B$ thành các cặp bên trong $A$, các cặp bên trong $B$ và các cặp nằm giữa hai cụm, và tìm phần cuối bằng @eq:kmc-mean.
:::

::: exercise exr:kmc-ari-self {level=2}
Hãy chỉ ra rằng $\operatorname{ARI}(\mathcal{U}, \mathcal{U}) = 1$ với mỗi phân hoạch $\mathcal{U}$ của $n \ge 2$ điểm thành ít nhất hai cụm, không phải tất cả đều chỉ có một điểm. Sau đó hãy chỉ ra chiều ngược lại: nếu $\operatorname{ARI}(\mathcal{U}, \mathcal{V}) = 1$ và mẫu số của @eq:kmc-ari khác 0, thì $\mathcal{U} = \mathcal{V}$.
:::

::: exercise exr:kmc-lloyd-ties {level=3}
Bài tập này nói về các giới hạn của @thm:kmc-lloyd-terminates.

1. Hãy chỉ ra rằng số bước nhiều nhất bằng số $S(n, 1) + \dots + S(n, k)$ các phân hoạch thành nhiều nhất $k$ cụm.
2. Ba điểm trên đường thẳng nằm tại 0, 2 và 3. Hãy chỉ ra rằng phân hoạch $\{0, 2\}, \{3\}$ với các tâm 1 và 3 ổn định dưới thuật toán Lloyd. Hãy chỉ ra rằng $\varphi(1, 3 - \varepsilon) < \varphi(1, 3)$ với $\varepsilon > 0$ nhỏ, nên các tâm đó không phải là một cực tiểu địa phương của $\varphi$. Giả thiết nào của phần 3 của định lý không thỏa?
3. Hãy chạy thuật toán Lloyd từ các tâm 1 và $3 - \varepsilon$, và tìm nơi nó dừng.
:::

::: exercise exr:kmc-first-centre-median {level=3}
Bài tập này là một biến thể của @lem:kmc-first-centre.

1. Bài toán k-median dùng khoảng cách thay cho bình phương khoảng cách. Cho $A$ là một tập điểm khác rỗng, và $c^*$ là một điểm có $\sum_{i \in A} \lVert x_i - c \rVert$ nhỏ nhất. Cho $a$ được chọn đều từ $A$. Hãy chỉ ra rằng $E \sum_{i \in A} \lVert x_i - x_a \rVert \le 2 \sum_{i \in A} \lVert x_i - c^* \rVert$.
2. Cho $k = 1$. Hãy chỉ ra rằng khởi tạo k-means++ có $E \, \varphi(M) = 2 W_1$, và thuật toán Lloyd đạt $W_1$ sau một bước cập nhật.
:::

::: exercise exr:kmc-single-spacing {level=3}
Độ giãn cách của một phân hoạch thành $k \ge 2$ cụm là khoảng cách $e_{il}$ nhỏ nhất trên các cặp điểm thuộc các cụm khác nhau. Giả sử các khoảng cách đôi một khác nhau. Hãy chỉ ra rằng $k$ cụm của liên kết đơn có độ giãn cách lớn nhất trong mọi phân hoạch thành $k$ cụm. Hãy chỉ ra rằng độ giãn cách này là độ dài của cạnh dài thứ $(k-1)$ của cây khung nhỏ nhất. Hãy dùng @thm:kmc-single-mst.
:::

::: exercise exr:kmc-lance-williams {level=3}
1. Hãy chứng minh @thm:kmc-lance-williams cho liên kết đầy đủ và liên kết trung bình.
2. Liên kết trọng tâm dùng $d(A, B) = \lVert \bar a - \bar b \rVert^2$. Hãy chỉ ra rằng nó thỏa @eq:kmc-lance-williams với $\alpha_A = \frac{a}{a + b}$, $\alpha_B = \frac{b}{a + b}$, $\beta = -\frac{ab}{(a + b)^2}$ và $\gamma = 0$.
3. Hãy chỉ ra rằng các độ cao của liên kết trọng tâm có thể giảm, với ba điểm tại các đỉnh của một tam giác đều cạnh 1.
:::

::: exercise exr:kmc-plusplus {level=4 source=arthur2007}
Hãy chứng minh @thm:kmc-plusplus. Cố định một phân hoạch tối ưu $\mathcal{A}$, và gọi một cụm của $\mathcal{A}$ là được phủ khi có một tâm nằm trong nó. Cho $M$ là các tâm đã có đến lúc đó, với $u > 0$ cụm chưa được phủ. Cho $U$ là các chỉ số của các điểm trong các cụm chưa được phủ, và $C$ là các chỉ số còn lại. Hãy thêm $t \le u$ tâm bằng cách lấy mẫu $D^2$, và gọi tập tâm mới là $M'$. Hãy chỉ ra bằng quy nạp theo $t$ và $u$ rằng
$$ E \, \varphi(M') \le \Bigl( \varphi_C(M) + 8 \sum_{A \subseteq U} W(A) \Bigr) (1 + H_t) + \frac{u - t}{u} \, \varphi_U(M) , $$
trong đó tổng chạy trên các cụm chưa được phủ $A$ và $H_t = 1 + \frac12 + \dots + \frac1t$. Sau đó hãy áp dụng khẳng định này sau tâm đầu tiên với $t = u = k - 1$, và dùng @lem:kmc-first-centre.
:::

::: exercise exr:kmc-kleinberg {level=4 source=kleinberg2002}
Hãy chứng minh @thm:kmc-kleinberg. Trước hết hãy chỉ ra rằng nếu $f$ bất biến theo thang đo và nhất quán, thì không có phân hoạch $\Gamma_0 = f(d_0)$ nào là một phân hoạch mịn thật sự của một phân hoạch khác $\Gamma_1 = f(d_1)$. Hãy dựng một hàm khoảng cách mà tính nhất quán áp dụng được từ cả $\Gamma_0$ lẫn $\Gamma_1$. Sau đó hãy dùng tính phong phú với phân hoạch thành các điểm đơn lẻ và phân hoạch chỉ có một cụm.
:::

::: exercise exr:kmc-seeding-compute {level=2 compute=true}
Hãy dùng chín nhóm của @sec:kmc-plusplus, với bộ sinh `NewRng(20261221)` của gói `cluster` và hàm `DiscGroups`. Hãy tìm $W^*$ và khoảng cách nhỏ nhất $\Delta$ giữa các điểm thuộc các nhóm khác nhau, và kiểm tra $\Delta^2 > 2 W^*$. Với bộ sinh `NewRng(5)`, hãy chạy thuật toán Lloyd 100 lần từ các điểm khởi tạo đều rồi 100 lần từ các điểm khởi tạo k-means++. Với mỗi cách khởi tạo, hãy in ra tỉ số trung bình và tỉ số xấu nhất của chi phí cuối cùng so với $W^*$, và số lần chạy đạt $W^*$. Hãy in thêm tỉ số trung bình của chi phí của các điểm khởi tạo trước khi chạy thuật toán Lloyd.
:::

::: exercise exr:kmc-iris-kmeans {level=1 compute=true}
Hãy chạy k-means với $k = 3$ trên 150 bông hoa diên vĩ tính bằng cm, lấy lần tốt nhất trong 20 lần chạy với các điểm khởi tạo k-means++ và bộ sinh `NewRng(3)`. Hãy in ra bảng các cụm theo loài, số hoa bị xếp sai, chỉ số Rand hiệu chỉnh và $W$. Hãy so sánh $W$ với phép cắt Ward của @sec:kmc-hierarchical.
:::

::: exercise exr:kmc-raw-penguins {level=2 compute=true}
Hãy chạy k-means với $k = 3$ trên các số đo thô của 342 con chim cánh cụt, không chuẩn hóa, lấy lần tốt nhất trong 20 lần chạy với bộ sinh `NewRng(1)`. Hãy in ra bảng các cụm theo loài, số chim bị xếp sai, chỉ số Rand hiệu chỉnh và khối lượng cơ thể trung bình của mỗi cụm. Hãy giải thích kết quả từ phương sai của các cột.
:::

::: exercise exr:kmc-penguins-two {level=1 compute=true}
Hãy chạy k-means với $k = 2$ trên dữ liệu chim cánh cụt đã chuẩn hóa, lấy lần tốt nhất trong 20 lần chạy với bộ sinh `NewRng(1)`. Hãy in ra bảng các cụm theo loài, số chim bị xếp sai so với ba loài, chỉ số Rand hiệu chỉnh và hệ số silhouette. Những loài nào chung một cụm?
:::

::: exercise exr:kmc-lean-midpoint {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh đẳng thức đứng sau @prop:kmc-mean cho hai số $a$ và $b$ với trung điểm $m = (a + b)/2$:
$$ (a - c)^2 + (b - c)^2 = (a - m)^2 + (b - m)^2 + 2 (m - c)^2 . $$
Vậy trung điểm cho tổng bình phương khoảng cách đến $a$ và $b$ nhỏ nhất. Tactic `ring` chứng minh các đẳng thức của vành giao hoán.

```lean
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

theorem kmc_midpoint (a b c : ℝ) :
    (a - c) ^ 2 + (b - c) ^ 2 = (a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2 + 2 * ((a + b) / 2 - c) ^ 2 := by
  sorry
```
:::

::: lean exr:kmc-lean-midpoint
:::

## Cùng trao đổi

- Silhouette chọn hai cụm chim cánh cụt, thống kê khoảng cách chọn năm, còn các loài nói là ba. Bạn sẽ báo cáo con số nào cho một nhà sinh học, và bạn sẽ giải thích các con số kia ra sao?
- k-means trên dữ liệu chim cánh cụt thô tìm ra các nhóm theo khối lượng cơ thể. Đó là một câu trả lời sai, hay là câu trả lời đúng cho một câu hỏi khác?
- Định lý Kleinberg nói rằng mỗi phương pháp phân cụm phải từ bỏ tính bất biến theo thang đo, tính phong phú hoặc tính nhất quán. Bạn sẽ từ bỏ tính chất nào cho dữ liệu chim cánh cụt, và tính chất nào cho dữ liệu hình vành khuyên?
