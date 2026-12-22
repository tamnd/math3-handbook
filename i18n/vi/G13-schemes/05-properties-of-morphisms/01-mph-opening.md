---
title: "Những ảnh nào có thể xuất hiện"
source: content/G13-schemes/05-properties-of-morphisms/01-mph-opening.md
source_hash: "6ee34b14"
translator: agent
reviewed_by: ""
---

## Một ánh xạ của mặt phẳng

Cho $k$ là một trường và $f : \mathbb{A}^2_k \to \mathbb{A}^2_k$ là cấu xạ $(x, y) \mapsto (x, xy)$. Nó ứng với đồng cấu $k[u, v] \to k[x, y]$ với $u \mapsto x$ và $v \mapsto xy$. Trong @exr:fpr-chart-of-blowup bạn tìm thớ trên mỗi điểm $P$ của đích, đóng hay không đóng. Gọi $a$ và $b$ là các giá trị của $u$ và $v$ trong $\kappa(P)$. Thớ là $\operatorname{Spec}\kappa(P)[x, y]/(x - a, xy - b)$.

- Với $a \ne 0$ thớ là một điểm, với $y = b/a$.
- Với $a = 0$ và $b \ne 0$ thớ là rỗng.
- Với $a = b = 0$ thớ là đường thẳng $\operatorname{Spec} k[y]$.

Vậy ảnh là
$$ f(\mathbb{A}^2_k) = D(u) \cup V(u, v) . $$ {#eq:mph-opening-image}

::: example ex:mph-opening (Một ảnh không mở cũng không đóng)
Tập @eq:mph-opening-image chứa tập mở $D(u)$, và tập mở này trù mật. Nó không phải là cả mặt phẳng, nên nó không đóng. Nó có mở không? Phần bù chứa điểm $(u)$, tức là điểm tổng quát của đường thẳng $V(u)$: tại đó $a = 0$, và $b$ là tọa độ của đường thẳng. Bao đóng của điểm này là $V(u)$, và nó chứa gốc tọa độ. Gốc tọa độ nằm trong ảnh. Vậy phần bù không đóng, và ảnh không mở.

Ảnh cũng không phải là giao của một tập mở $U$ và một tập đóng $Z$. Một tập $Z$ như vậy chứa tập trù mật $D(u)$. Vậy $Z$ là mặt phẳng, và ảnh sẽ là $U$. Nhưng ảnh là hợp của hai giao như vậy, đó là $D(u)$ và $V(u, v)$.
:::

Một tập có dạng $U \cap Z$, với $U$ mở và $Z$ đóng, được gọi là *đóng địa phương*. Vậy ở đây ảnh là một hợp của hai tập đóng địa phương.

Ta có thể đếm ảnh trên một trường hữu hạn. Với $k = \mathbb{F}_p$, các điểm của $f(\mathbb{A}^2_k)$ với giá trị trong $\mathbb{F}_p$ là các cặp $(a, b)$ với $a \ne 0$ và cặp $(0, 0)$. Điều này cho $(p - 1)p + 1 = p^2 - p + 1$ cặp. Một chương trình áp dụng $f$ cho tất cả $p^2$ cặp cũng tìm được các số này.

| $p$ | $2$ | $3$ | $5$ | $7$ | $11$ | $13$ |
| --- | --- | --- | --- | --- | --- | --- |
| số cặp trong ảnh | $3$ | $7$ | $21$ | $43$ | $111$ | $157$ |

## Điều mà một hình vẽ thực che giấu

Trong @fig:mph-opening ta thấy các điểm với tọa độ thực. Với ánh xạ $f$, hình này cho câu trả lời đúng. Với ánh xạ $g : \mathbb{A}^1_{\mathbb{R}} \to \mathbb{A}^1_{\mathbb{R}}$, $t \mapsto t^2$, thì không. Các số thực là bình phương tạo thành một nửa đường thẳng. Một tập con của $\mathbb{R}$ được mô tả bằng các phương trình đa thức và các phủ định của chúng thì hữu hạn hoặc có phần bù hữu hạn. Một nửa đường thẳng không thuộc loại nào trong hai loại đó. Nhưng $g$ là toàn ánh khi ta xem nó là một ánh xạ giữa các lược đồ. Thớ trên $-1$ là $\operatorname{Spec}\mathbb{R}[t]/(t^2 + 1) = \operatorname{Spec}\mathbb{C}$, một điểm.

::: pitfall pit:mph-rational-image (Ảnh của các điểm và các điểm của ảnh)
Cho $f : X \to Y$ là một cấu xạ giữa các lược đồ trên một trường $k$. Một điểm $y$ nằm trong $f(X)$ khi thớ $X_y$ không rỗng. Nó đến từ một điểm với giá trị trong $k$ chỉ khi $X_y$ có một điểm như vậy. Trong chương này, từ ảnh có nghĩa là $f(X)$, tập mọi $y$ với $X_y \ne \varnothing$.
:::

## Các ảnh trên các số nguyên

Cùng câu hỏi đó có nghĩa trên $\mathbb{Z}$. Ta xét ba cấu xạ đến $\operatorname{Spec}\mathbb{Z}$.

1. Vành $\mathbb{Z}[x]/(2x - 1)$ là $\mathbb{Z}[1/2]$. Thớ trên một số nguyên tố lẻ $p$ là một điểm, và thớ trên $(0)$ cũng vậy. Thớ trên $2$ là phổ của $\mathbb{F}_2[x]/(-1) = 0$, nên nó rỗng. Ảnh là tập mở $D(2)$. Nó không đóng, vì nó chứa điểm tổng quát.
2. Vành $\mathbb{Z}/6$ cho hai điểm, nằm trên $2$ và $3$. Ảnh là đóng.
3. Vành $\mathbb{Q}$ cho một điểm, nằm trên $(0)$. Ảnh là $\{(0)\}$. Một tập mở khác rỗng của $\operatorname{Spec}\mathbb{Z}$ chứa tất cả các số nguyên tố trừ hữu hạn số. Vậy một tập đóng địa phương chứa $(0)$ là vô hạn, và ảnh không phải là một hợp hữu hạn của các tập đóng địa phương.

Khác biệt giữa $\mathbb{Z}[1/2]$ và $\mathbb{Q}$ là gì? Với $\mathbb{Z}[1/2]$, một phần tử mới là đủ. Với $\mathbb{Q}$, không có số hữu hạn phần tử mới nào là đủ: hữu hạn phân số chỉ có hữu hạn số nguyên tố trong các mẫu số. Đây là điều kiện của @sec:mph-finite-type, và ở đó ta chứng minh rằng nó là điều kiện duy nhất mà ta cần.

::: check chk:mph-opening
1. Tìm ảnh của $(x, y) \mapsto (x, x^2y)$ và của $(x, y) \mapsto (xy, xy^2)$, như trong @eq:mph-opening-image.
2. Cho $k = \mathbb{F}_p$ với $p$ lẻ. Có bao nhiêu cặp của $\mathbb{F}_p^2$ là ảnh của các cặp qua $(x, y) \mapsto (x, y^2)$? Ảnh của cấu xạ này giữa các lược đồ là gì?
3. Tìm ảnh của $\operatorname{Spec}\mathbb{Z}[x]/(6x^2 - 2x) \to \operatorname{Spec}\mathbb{Z}$.
4. Ảnh của $\operatorname{Spec}\mathbb{Z}_{(2)} \to \operatorname{Spec}\mathbb{Z}$ có phải là một hợp hữu hạn của các tập đóng địa phương không?
:::
