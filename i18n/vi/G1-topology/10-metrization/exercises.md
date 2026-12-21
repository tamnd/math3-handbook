---
title: Bài tập
source: content/G1-topology/10-metrization/exercises.md
source_hash: "243ff020"
translator: agent
reviewed_by: ""
---

::: exercise exr:metz-which {level=1}
Những không gian nào sau đây là khả mêtric? Hãy cho một mêtric tương thích hoặc một tính chất của @prop:metz-necessary không thỏa.

1. $\mathbb{R}$ với tôpô đối hữu hạn.
2. Một tập không đếm được với tôpô rời rạc.
3. Không gian con $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ của $\mathbb{R}$.
4. Không gian $[0, \omega_1]$ các số thứ tự.
5. Khối lập phương Cantor $\{ 0, 1 \}^{\mathbb{N}}$.
:::

::: exercise exr:metz-intervals {level=1}
Những họ nào sau đây là hữu hạn địa phương?

1. Các khoảng $[n, n + 1]$ với $n \in \mathbb{Z}$, trong $\mathbb{R}$.
2. Các khoảng $(-n, n)$ với $n \ge 1$, trong $\mathbb{R}$.
3. Các điểm $1/n$ với $n \ge 1$, trong $\mathbb{R}$ và trong $\mathbb{R} \setminus \{ 0 \}$.
:::

::: exercise exr:metz-cantor-metric {level=1}
Trên $\{ 0, 1 \}^{\mathbb{N}}$ cho $D(x, y) = \sum_{n \ge 0} 2^{-n} |x_n - y_n|$. Chứng minh rằng $D(x, y) \le 2^{-k}$ khi $x$ và $y$ trùng nhau ở các tọa độ $0, \dots, k + 1$, và rằng $x$ và $y$ trùng nhau ở các tọa độ $0, \dots, k$ khi $D(x, y) < 2^{-k}$. Hãy mô tả quả cầu $B_D(x, 2^{-k})$ nằm giữa hai tập mở cơ sở.
:::

::: exercise exr:metz-compact {level=2}
Chứng minh rằng một không gian Hausdorff compact là khả mêtric đúng khi nó thỏa tiên đề đếm được thứ hai.
:::

::: exercise exr:metz-manifold {level=2}
Chứng minh rằng mỗi đa tạp tôpô (@def:ury-manifold) là khả mêtric. (Trước hết hãy chỉ ra rằng nó chính quy, bằng các quả cầu đóng trong các bản đồ.)
:::

::: exercise exr:metz-two-origins {level=2}
Đường thẳng có hai gốc là thương của $\mathbb{R} \times \{ 0, 1 \}$ dán $(x, 0)$ với $(x, 1)$ với mỗi $x \ne 0$. Chứng minh rằng nó thỏa tiên đề đếm được thứ hai và khả mêtric địa phương, và rằng nó không khả mêtric. Điều kiện nào của @thm:metz-urysohn không thỏa?
:::

::: exercise exr:metz-sup-metric {level=2}
Cho $(X_n, d_n)$ là các không gian mêtric với $n \ge 0$. Chứng minh rằng
$$ D'(x, y) = \sup_{n \ge 0} \frac{\min(d_n(x_n, y_n), 1)}{n + 1} $$
là một mêtric trên $\prod_n X_n$ tương thích với tôpô tích.
:::

::: exercise exr:metz-closed-paracompact {level=2}
Chứng minh rằng một không gian con đóng của một không gian paracompact là paracompact.
:::

::: exercise exr:metz-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy phát biểu và chứng minh ba định lý của chương này: định lý mêtric hóa Urysohn, định lý Stone cho các không gian mêtric và định lý Dieudonné. `T3Space` của Mathlib là một không gian chính quy theo nghĩa của @def:sax-regular. Hãy in ra các tiên đề mà các chứng minh dùng.
:::

::: lean exr:metz-lean
:::

::: exercise exr:metz-partition {level=3}
Hãy chứng minh @thm:metz-partition. Cho $X$ là Hausdorff paracompact và $(U_i)_{i \in I}$ là một phủ mở.

1. Chứng minh rằng có một phủ mở hữu hạn địa phương $(V_i)_{i \in I}$ với $\overline{V_i} \subseteq U_i$ với mỗi $i$. (Lấy một phủ mịn hơn của một phủ bởi các tập mở có bao đóng nằm trong các tập $U_i$, rồi gom các tập của phủ mịn hơn đó theo chỉ số.)
2. Áp dụng bước 1 hai lần và bổ đề Urysohn, rồi hoàn tất chứng minh như trong @thm:ury-partition.
:::

::: exercise exr:metz-sigma-compact {level=3}
Cho $X$ là một không gian Hausdorff compact địa phương là hợp của đếm được tập compact. Chứng minh rằng có các tập compact $K_1 \subseteq K_2 \subseteq \dots$ có hợp là $X$ và $K_n$ nằm trong phần trong của $K_{n + 1}$. Hãy dùng chúng, như trong @ex:metz-real-line, để chỉ ra rằng $X$ paracompact.
:::

::: exercise exr:metz-long-line {level=3}
Cho $\alpha$ là một số thứ tự đếm được, và cho $L_\alpha$ là tập các điểm của đường thẳng dài nằm dưới $(\alpha + 1, 0)$. Chứng minh rằng $L_\alpha$ mở trong $L$ và đồng phôi với $[0, 1)$. (Hãy chỉ ra rằng $L_\alpha$ là một thứ tự trù mật có phần tử nhỏ nhất, không có phần tử lớn nhất, có một tập đếm được trù mật và có cận trên nhỏ nhất, rồi so sánh nó với $[0, 1)$ nhờ @thm:dfn-cantor.)
:::

::: exercise exr:metz-urysohn-paper {level=4 source=urysohn1925a}
Hãy đọc bài báo của Urysohn về bài toán mêtric hóa. Tìm họ đếm được các hàm mà phép nhúng của ông dùng, và so sánh nó với các cặp tốt của @thm:metz-urysohn. Urysohn đặt giả thiết nào lên không gian, và bước nào của chứng minh trong Mục 2 cho phép một giả thiết yếu hơn làm cùng công việc đó?
:::

::: exercise exr:metz-rudin-paper {level=4 source=rudin1969}
Hãy đọc ghi chú của M. E. Rudin, nơi có chứng minh của @thm:metz-stone trong Mục 4. Từ cách dựng của nó, chứng minh rằng với mỗi $n$ cố định, họ $\{ V_{\alpha, n} \}_\alpha$ là rời rạc. Suy ra rằng mỗi không gian khả mêtric có một cơ sở là hợp của đếm được họ rời rạc, nửa dễ của @thm:metz-bing.
:::

::: exercise exr:metz-bing-paper {level=4 source=bing1951}
Bài báo của Bing gọi một không gian $T_1$ là chuẩn tắc theo họ (collectionwise normal) khi với mỗi họ rời rạc $(F_s)_{s \in S}$ các tập đóng có các tập mở rời nhau $U_s \supseteq F_s$. Chứng minh rằng mỗi không gian khả mêtric là chuẩn tắc theo họ. (Với $x \in F_s$, hãy dùng khoảng cách từ $x$ tới hợp của các tập $F_t$ với $t \ne s$.) Sau đó chứng minh rằng một không gian chuẩn tắc theo họ là chuẩn tắc.
:::
