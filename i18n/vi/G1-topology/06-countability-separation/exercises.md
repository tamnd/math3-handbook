---
title: Bài tập
source: content/G1-topology/06-countability-separation/exercises.md
source_hash: "76c03025"
translator: agent
reviewed_by: ""
---

::: exercise exr:sax-finite-five {level=1}
Trên $X = \{ a, b, c \}$ lấy năm tôpô sau, cho bởi các tập mở của chúng:

1. mọi tập con;
2. $\varnothing$ và $X$;
3. $\varnothing$, $\{ a \}$ và $X$;
4. $\varnothing$, $\{ a \}$, $\{ a, b \}$ và $X$;
5. $\varnothing$, $\{ a \}$, $\{ b, c \}$ và $X$.

Với mỗi tôpô, hãy cho biết nó có là không gian $T_0$ và không gian $T_1$ không, các điểm và tập đóng có nằm trong các tập mở rời nhau không, và các tập đóng rời nhau có như vậy không.
:::

::: exercise exr:sax-cofinite-meet {level=1}
Cho $X$ là một tập vô hạn với tôpô đối hữu hạn. Chứng minh rằng hai tập mở khác rỗng bất kỳ của $X$ đều giao nhau. Suy ra $X$ là một không gian $T_1$ nhưng không là không gian Hausdorff.
:::

::: exercise exr:sax-sorgenfrey-sequences {level=1}
Chứng minh rằng $x_n \to x$ trong đường thẳng Sorgenfrey khi và chỉ khi $x_n \to x$ trong $\mathbb{R}$ và $x_n \ge x$ với mọi $n$ đủ lớn. Trong các dãy $1/n$, $-1/n$ và $(-1)^n/n$, dãy nào hội tụ về $0$ trong đường thẳng Sorgenfrey?
:::

::: exercise exr:sax-t1-closed-proof {level=2}
Chứng minh @prop:sax-t1-closed.
:::

::: exercise exr:sax-subspace-regular {level=2}
Cho $A$ là một không gian con của một không gian chính quy $X$. Chứng minh rằng $A$ chính quy. (Các tập đóng của $A$ là các tập $F \cap A$ với $F$ đóng trong $X$.)
:::

::: exercise exr:sax-second-countable-proof {level=2}
Chứng minh phần 1 của @thm:sax-second-countable. Với tính chất Lindelöf, cho $\mathcal{U}$ là một phủ mở, và với mỗi tập cơ sở nằm trong một tập nào đó của $\mathcal{U}$, hãy chọn một tập như vậy.
:::

::: exercise exr:sax-rr-not-first {level=2}
Cho $\mathbb{R}^{\mathbb{R}}$ là tích của các bản sao của $\mathbb{R}$, mỗi bản sao ứng với một số thực, với tôpô tích. Chứng minh rằng nó không đếm được thứ nhất tại hàm không. Suy ra nó không khả mêtric.
:::

::: exercise exr:sax-closed-subspace-normal {level=2}
Chứng minh rằng một không gian con đóng của một không gian chuẩn tắc là chuẩn tắc. Sau đó chứng minh rằng không gian con mở gồm các điểm có $y > 0$ của mặt phẳng Moore là chuẩn tắc, dù mặt phẳng Moore không chuẩn tắc.
:::

::: exercise exr:sax-k-line-row {level=2}
Tìm hàng của bảng trong @fig:sax-table cho không gian của @ex:sax-k-line.
:::

::: exercise exr:sax-classify-compute {level=2 compute=true}
Dùng chương trình của @alg:sax-classify.

1. Chạy nó trên bốn điểm, và kiểm tra các số đếm $355$, $219$, $1$, $15$ và $255$ của @fig:sax-finite.
2. Chứng minh rằng một không gian hữu hạn tách các điểm khỏi các tập đóng khi và chỉ khi các tập $U_x$ là các khối của một phân hoạch của không gian. (Nếu $y \in U_x$ và $x \notin U_y$, hãy tách $y$ khỏi bao đóng của $\{ x \}$.) Suy ra các số đếm là các số Bell $1, 2, 5, 15, 52$.
:::

::: exercise exr:sax-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng mỗi tập hữu hạn của một không gian $T_1$ là đóng, và một không gian có một phép nhúng đóng vào một không gian chuẩn tắc là chuẩn tắc. Các phát biểu là `s.Finite → IsClosed s` dưới `[T1Space X]`, và `Topology.IsClosedEmbedding f → NormalSpace X` cho `f : X → Y` dưới `[NormalSpace Y]`. `NormalSpace` của Mathlib không chứa điều kiện $T_1$.
:::

::: lean exr:sax-lean
:::

::: exercise exr:sax-well-ordered-1c {level=3}
Chứng minh rằng $[0, \omega_1)$ đếm được thứ nhất, và $[0, \omega_1]$ không đếm được thứ nhất tại điểm $\omega_1$.
:::

::: exercise exr:sax-moore-regular {level=3}
Chứng minh rằng mặt phẳng Moore là chính quy. (Tại một điểm của trục, hãy chứng minh rằng bao đóng của tập cơ sở bán kính $r/2$ nằm trong tập cơ sở bán kính $r$.)
:::

::: exercise exr:sax-lindelof-compact-product {level=3}
Cho $X$ là một không gian Lindelöf và $K$ là một không gian compact. Chứng minh rằng $X \times K$ là một không gian Lindelöf. (Dùng bổ đề ống, @thm:tcpt-tube.) Vì sao điều này không mâu thuẫn với @prop:sax-sorgenfrey-plane?
:::

::: exercise exr:sax-jones {level=4 source=jones1937}
Jones phát biểu bổ đề của ông cho các không gian khả li và chuẩn tắc. Hãy đọc phát biểu đó trong bài báo của ông. Giả sử $2^{\aleph_1} > 2^{\aleph_0}$, một mệnh đề mà các tiên đề của lý thuyết tập hợp không quyết định được. Chứng minh rằng khi đó mỗi tập con đóng rời rạc của một không gian chuẩn tắc khả li là đếm được. Bước nào của chứng minh @thm:sax-jones dùng việc $D$ đóng?
:::

::: exercise exr:sax-sorgenfrey {level=4 source=sorgenfrey1947}
Sorgenfrey định nghĩa đường thẳng của ông trong một ghi chú ngắn về tích. Hãy đọc nó. Sau đó chứng minh rằng mặt phẳng Sorgenfrey không chuẩn tắc mà không dùng bổ đề Jones. Cho $A$ là tập các điểm $(x, -x)$ với $x$ hữu tỉ và $B$ là tập các điểm như vậy với $x$ vô tỉ. Giả sử $U \supseteq A$ và $V \supseteq B$ rời nhau và mở. Với mỗi $x$ vô tỉ, chọn $n$ sao cho $[x, x + 1/n) \times [-x, -x + 1/n) \subseteq V$, và cho $K_n$ là tập các $x$ ứng với $n$ này. Dùng @thm:baire-category để tìm một $n$ và một khoảng trong đó $K_n$ trù mật, rồi đi đến một mâu thuẫn.
:::
