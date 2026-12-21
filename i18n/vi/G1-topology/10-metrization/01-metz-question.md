---
title: Câu hỏi mêtric hóa
source: content/G1-topology/10-metrization/01-metz-question.md
source_hash: "97644cf4"
translator: agent
reviewed_by: ""
---

Chương 1 đã gặp các tôpô đến từ một mêtric và các tôpô không đến từ mêtric nào (@ex:tsp-not-metrizable). Bây giờ ta đặt tên cho tính chất này.

::: definition def:metz-metrizable (Không gian khả mêtric)
Một không gian tôpô $(X, \mathcal{T})$ là **khả mêtric** khi có một mêtric $d$ trên $X$ mà các tập mở của nó đúng là các tập của $\mathcal{T}$. Một mêtric như vậy được gọi là tương thích với $\mathcal{T}$.
:::

::: lean def:metz-metrizable
:::

Một không gian khả mêtric có nhiều mêtric tương thích. Nếu $d$ là một mêtric như vậy thì $2d$ và $\min(d, 1)$ cũng vậy, vì chúng có cùng các tập mở. Vậy một mêtric là cấu trúc thêm vào, còn tính khả mêtric là một tính chất của tôpô. Một phép đồng phôi chuyển một mêtric tương thích thành một mêtric tương thích, nên một không gian đồng phôi với một không gian khả mêtric thì khả mêtric.

::: example ex:metz-first (Các không gian khả mêtric)
1. Không gian $\mathbb{R}^n$ là khả mêtric, với mêtric Euclid hoặc với mêtric $\max_i |x_i - y_i|$.
2. Một không gian rời rạc là khả mêtric với mêtric rời rạc, trong đó mỗi quả cầu $B(x, 1)$ là $\{ x \}$.
3. Một không gian con $A$ của một không gian khả mêtric $X$ là khả mêtric. Nếu $d$ tương thích với $X$ thì thu hẹp của $d$ lên $A$ tương thích với $A$, vì $B_A(a, r) = B(a, r) \cap A$.
4. Khối lập phương $[0, 1]^{\mathbb{N}}$ với tôpô tích là khả mêtric. Chương 9 đã chỉ ra rằng nó đồng phôi với khối lập phương Hilbert của N3, vốn là một không gian mêtric.
:::

## Một không gian khả mêtric phải như thế nào

Các tính chất của không gian mêtric chỉ phụ thuộc vào các tập mở thì chuyển sang mọi không gian khả mêtric.

::: proposition prop:metz-necessary (Các điều kiện cần)
Một không gian khả mêtric $X$ là Hausdorff, chuẩn tắc và thỏa tiên đề đếm được thứ nhất. Ngoài ra ba tính chất sau tương đương với nhau đối với $X$: nó thỏa tiên đề đếm được thứ hai, nó khả li, nó là một không gian Lindelöf.
:::

::: proof
Cố định một mêtric tương thích $d$. Với $x \ne y$ đặt $r = d(x, y)$; các quả cầu $B(x, r/2)$ và $B(y, r/2)$ rời nhau, nên $X$ là Hausdorff. Nó chuẩn tắc theo @thm:sax-metric-normal. Mỗi tập mở $U$ chứa $x$ chứa một quả cầu $B(x, r)$, và do đó chứa $B(x, 2^{-n})$ khi $2^{-n} < r$. Vậy các quả cầu $B(x, 2^{-n})$ tạo thành một cơ sở lân cận đếm được tại $x$. Khẳng định cuối là phần 2 của @thm:sax-second-countable.
:::

::: lean prop:metz-necessary
:::

Mỗi tính chất trong @prop:metz-necessary cho một phép thử. Một không gian không có một trong các tính chất đó thì không khả mêtric. @fig:metz-necessary đặt ba không gian như vậy vào hình.

::: figure fig:metz-necessary {fig=g1-metz-necessary width=0.85}
Các không gian Hausdorff, với các không gian chuẩn tắc và các không gian thỏa tiên đề đếm được thứ nhất là hai miền giao nhau. Các không gian khả mêtric nằm trong cả hai miền. Đường thẳng Sorgenfrey $\mathbb{R}_\ell$ nằm trong cả hai miền và không khả mêtric. Các không gian $[0, \omega_1]$ và $[0, 1]^{\mathbb{R}}$ chuẩn tắc và không thỏa tiên đề đếm được thứ nhất, còn mặt phẳng Moore thỏa tiên đề đếm được thứ nhất và không chuẩn tắc.
:::

::: example ex:metz-not-metrizable (Các không gian không khả mêtric)
1. Đường thẳng Sorgenfrey khả li và không thỏa tiên đề đếm được thứ hai (@prop:sax-sorgenfrey). Một không gian khả mêtric khả li thì thỏa tiên đề đếm được thứ hai, nên đường thẳng Sorgenfrey không khả mêtric. Nó vẫn qua được các phép thử khác: nó chuẩn tắc và thỏa tiên đề đếm được thứ nhất.
2. Không gian $[0, \omega_1]$ các số thứ tự là compact và Hausdorff, nên nó chuẩn tắc. Nó không thỏa tiên đề đếm được thứ nhất tại $\omega_1$. Giả sử $W_1, W_2, \dots$ là các lân cận của $\omega_1$. Mỗi $W_n$ chứa một khoảng $(\gamma_n, \omega_1]$ với $\gamma_n$ đếm được. Cận trên đúng $\gamma$ của các số thứ tự $\gamma_n$ là đếm được, nên $(\gamma + 1, \omega_1]$ là một lân cận của $\omega_1$ không chứa $W_n$ nào.
3. Tích $[0, 1]^{\mathbb{R}}$ là compact theo @thm:tych-tychonoff và Hausdorff, nên nó chuẩn tắc. Nó không thỏa tiên đề đếm được thứ nhất, theo lập luận của @exr:sax-rr-not-first. Mục 3 chứng minh điều này cho mọi tích không đếm được.
4. Mặt phẳng Moore thỏa tiên đề đếm được thứ nhất và không chuẩn tắc (@prop:sax-moore-plane).
:::

Không gian con $[0, \omega_1)$ của mục 2 thỏa tiên đề đếm được thứ nhất và chuẩn tắc, nhưng vẫn không khả mêtric. Nó compact theo dãy và không compact (@prop:tcpt-omega-one). Trong một không gian mêtric hai tính chất này tương đương theo @thm:cpt-sequential-equivalence, nên không mêtric nào cho tôpô của nó.

Vậy các điều kiện của @prop:metz-necessary là chưa đủ. Các mục tiếp theo tìm những điều kiện đủ. Điều kiện đầu tiên là một cơ sở đếm được.

::: check chk:metz-question
1. Một không gian $T_1$ hữu hạn có khả mêtric không? Hãy cho một mêtric tương thích.
2. Một không gian $X$ thỏa tiên đề đếm được thứ nhất và chuẩn tắc, có một tập đếm được trù mật và không có cơ sở đếm được. $X$ có thể khả mêtric không?
3. Không gian con $\mathbb{Q}$ của đường thẳng Sorgenfrey có khả mêtric không? (Một không gian chính quy đếm được có một cơ sở đếm được khi nó thỏa tiên đề đếm được thứ nhất.)
:::
