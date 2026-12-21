---
title: Một chứng minh bằng siêu lọc
source: content/G1-topology/09-tychonoff/02-tych-proof.md
source_hash: "3b74cb97"
translator: agent
reviewed_by: ""
---

Chứng minh kiểm tra tính compact bằng siêu lọc (@thm:fil-compact-ultrafilters): một không gian compact khi và chỉ khi mỗi siêu lọc trên nó hội tụ. Với một tích, nó cần thêm một sự kiện, đó là hội tụ trong một tích là hội tụ theo từng tọa độ. Viết $p_i \colon \prod_j X_j \to X_i$ cho các phép chiếu, và $p_i(\mathcal{F})$ cho bộ lọc ảnh của @eq:fil-image-filter.

::: lemma lem:tych-projection (Hội tụ trong một tích)
Một bộ lọc $\mathcal{F}$ trên $\prod_i X_i$ hội tụ tới $x$ khi và chỉ khi $p_i(\mathcal{F}) \to x_i$ với mỗi $i$.
:::

::: proof
Mỗi $p_i$ liên tục, nên $\mathcal{F} \to x$ cho $p_i(\mathcal{F}) \to x_i$ theo phần 2 của @thm:fil-closure-filters. Với chiều ngược lại, cho $N$ là một lân cận của $x$. Nó chứa một tập mở cơ sở $B = \prod_i U_i$ quanh $x$, với $U_i = X_i$ khi $i$ nằm ngoài một tập hữu hạn $\{ i_1, \dots, i_n \}$. Mỗi $U_{i_k}$ là một lân cận của $x_{i_k}$, nên nó thuộc $p_{i_k}(\mathcal{F})$, và $p_{i_k}^{-1}(U_{i_k}) \in \mathcal{F}$. Giao của $n$ tập này là $B$, nên $B \in \mathcal{F}$, và khi đó $N \in \mathcal{F}$. Vậy $\mathcal{F} \to x$.
:::

::: lean lem:tych-projection
:::

Tính hữu hạn của các tập mở cơ sở là mấu chốt của chứng minh: một bộ lọc đóng với các phép giao hữu hạn, không đóng với các phép giao vô hạn. Với tôpô hộp, bổ đề sai, và định lý cũng sai (@prop:tych-box).

## Chứng minh

::: proof (Chứng minh của @thm:tych-tychonoff)
Cho $X = \prod_i X_i$ với mỗi $X_i$ compact, và cho $\mathcal{U}$ là một siêu lọc trên $X$. Với mỗi $i$, ảnh $p_i(\mathcal{U})$ là một siêu lọc trên $X_i$ theo @prop:fil-image-ultrafilter. Không gian $X_i$ compact, nên $p_i(\mathcal{U})$ hội tụ theo @thm:fil-compact-ultrafilters. Chọn một giới hạn $x_i$ của $p_i(\mathcal{U})$ cho mỗi $i$, và đặt $x = (x_i)_{i \in I}$. Khi đó $p_i(\mathcal{U}) \to x_i$ với mỗi $i$, nên $\mathcal{U} \to x$ theo @lem:tych-projection. Mỗi siêu lọc trên $X$ hội tụ, nên $X$ compact theo @thm:fil-compact-ultrafilters.
:::

@fig:tych-projections minh họa chứng minh cho ba nhân tử. Siêu lọc trên tích được vẽ bằng một vài tập của nó, các tập này co dần về điểm $x$. Mỗi phép chiếu gửi các tập này tới các tập của siêu lọc ảnh, và chúng co dần về $x_i$.

::: figure fig:tych-projections {fig=g1-tych-projections width=0.9}
Một siêu lọc $\mathcal{U}$ trên một tích của ba khoảng, được vẽ thành một dãy lồng nhau các hộp của nó. Các phép chiếu gửi chúng tới các dãy lồng nhau các khoảng trên các nhân tử, và các khoảng này thu dần về các giới hạn $x_1$, $x_2$ và $x_3$. Điểm $x = (x_1, x_2, x_3)$ là giới hạn của $\mathcal{U}$.
:::

## Chỗ phép chọn xuất hiện

Chứng minh dùng tiên đề chọn ở hai chỗ, như @fig:tych-proof-map đánh dấu.

1. Tiêu chuẩn của @thm:fil-compact-ultrafilters: một không gian mà ở đó mỗi siêu lọc hội tụ là compact. Chứng minh của nó mở rộng một bộ lọc thành một siêu lọc nhờ bổ đề siêu lọc (@thm:club-ultrafilter-exists), mà F3 đã chứng minh bằng bổ đề Zorn.
2. Việc chọn các giới hạn $x_i$. Một không gian compact không nhất thiết Hausdorff, nên $p_i(\mathcal{U})$ có thể có nhiều giới hạn, và chứng minh chọn một giới hạn trong mỗi nhân tử cùng một lúc. Đây là một hàm chọn cho một họ các tập khác rỗng.

::: figure fig:tych-proof-map {fig=g1-tych-proof-map width=0.95}
Các bước của chứng minh định lý Tychonoff. Hai bước được tô màu dùng tiên đề chọn: bổ đề siêu lọc trong tiêu chuẩn compact, và việc chọn một giới hạn trong mỗi nhân tử. Khi các nhân tử là Hausdorff, các giới hạn là duy nhất, và bước thứ hai không cần phép chọn.
:::

Khi mỗi $X_i$ là một không gian Hausdorff, mỗi $p_i(\mathcal{U})$ có đúng một giới hạn theo phần 3 của @thm:fil-closure-filters, nên điểm $x$ được xác định mà không cần phép chọn. Khi đó tích cũng là một không gian Hausdorff.

::: proposition prop:tych-hausdorff-product (Tích của các không gian Hausdorff)
Một tích của các không gian Hausdorff là một không gian Hausdorff.
:::

::: proof
Cho $x \ne y$ trong $\prod_i X_i$. Khi đó $x_i \ne y_i$ với một $i$ nào đó. Lấy các tập mở rời nhau $U \ni x_i$ và $V \ni y_i$ trong $X_i$. Các tập $p_i^{-1}(U)$ và $p_i^{-1}(V)$ mở, rời nhau, và chứa $x$ và $y$.
:::

::: lean prop:tych-hausdorff-product
:::

Vậy với các không gian Hausdorff compact, chứng minh chỉ dùng bổ đề siêu lọc. Đây là một nguyên lý yếu hơn tiên đề chọn, và Mục 3 phát biểu rằng trường hợp này của định lý tương đương với nó.

::: check chk:tych-proof
1. Chứng minh của @lem:tych-projection dùng ở đâu sự kiện một tập mở cơ sở chỉ ràng buộc hữu hạn tọa độ?
2. Cho mỗi $X_i$ có tôpô thô. Các giới hạn của $p_i(\mathcal{U})$ là gì, và chứng minh có thể chọn bao nhiêu điểm $x$?
3. Tại sao điểm giới hạn $x$ của chứng minh là duy nhất khi mỗi $X_i$ là một không gian Hausdorff?
:::
