---
title: "Bài tập"
source: content/G13-schemes/05-properties-of-morphisms/exercises.md
source_hash: "06767952"
translator: agent
reviewed_by: ""
---

::: exercise exr:mph-three-algebras {level=1}
Trong các đồng cấu vành $\mathbb{Z} \to \mathbb{Q}$, $\mathbb{Z} \to \mathbb{Z}[1/2]$ và $\mathbb{Z} \to \mathbb{Z}[x]/(2x)$, những đồng cấu nào cho một cấu xạ kiểu hữu hạn? Những đồng cấu nào cho một cấu xạ hữu hạn, và những đồng cấu nào cho một cấu xạ tựa hữu hạn?
:::

::: exercise exr:mph-degree-two {level=1}
Tìm các điểm đóng bậc $2$ của $\mathbb{A}^1$ trên $\mathbb{F}_3$. Với mỗi điểm, hãy cho biết hai phần tử liên hợp của $\mathbb{F}_9 = \mathbb{F}_3(i)$ với $i^2 = -1$.
:::

::: exercise exr:mph-image-localization {level=1}
Cho $T$ là một tập con nhân của một vành $A$. Tìm ảnh của $\operatorname{Spec} T^{-1}A \to \operatorname{Spec} A$. Sau đó cho $A = \mathbb{Z}$, và cho $T$ là tập các số nguyên nguyên tố cùng nhau với $10$. Ảnh có xây dựng được không?
:::

::: exercise exr:mph-affine-source {level=1}
1. Cho $f : X \to Y$ là một cấu xạ afin và $Y$ là afin. Chứng tỏ rằng $X$ là afin.
2. Cho $X$ là một lược đồ afin và $U$ là một tập mở của $X$. Chứng tỏ rằng $U$ là afin khi và chỉ khi phép bao hàm $U \to X$ là một cấu xạ afin.
3. Cho $U$ và $V$ là các tập mở afin của một lược đồ afin. Chứng tỏ rằng $U \cap V$ là afin.
:::

::: exercise exr:mph-generic-open {level=1}
Cho $X$ là một lược đồ bất khả quy với điểm tổng quát $\eta$. Chứng tỏ rằng $\eta$ nằm trong mọi tập mở khác rỗng của $X$. Cho $f : X' \to X$ là một cấu xạ với $\eta \in f(X')$. Chứng tỏ rằng $f(X')$ trù mật trong $X$. Điều ngược lại có đúng không?
:::

::: exercise exr:mph-closed-immersion-finite {level=2}
1. Chứng tỏ rằng một phép nhúng đóng là hữu hạn.
2. Cho $f : X \to Y$ là hữu hạn và $Z$ là một lược đồ con đóng của $X$. Chứng tỏ rằng $Z \to Y$ là hữu hạn.
3. Cho $Y$ là liên thông và $U$ là một tập con mở, khác rỗng và khác $Y$. Chứng tỏ rằng phép bao hàm $U \to Y$ không hữu hạn.
:::

::: exercise exr:mph-bijective {level=2}
Chứng tỏ rằng các cấu xạ sau là hữu hạn và song ánh nhưng không phải là đẳng cấu.

1. Cấu xạ $\mathbb{A}^1_k \to \operatorname{Spec} k[x, y]/(y^2 - x^3)$ với $t \mapsto (t^2, t^3)$, với một trường $k$ bất kỳ.
2. Cấu xạ $\mathbb{A}^1_k \to \mathbb{A}^1_k$ với $t \mapsto t^p$, với một trường $k$ đặc số $p$.
:::

::: exercise exr:mph-quasi-compact-base-change {level=2}
1. Cho $f : X \to S$ là tựa compact và $S' \to S$ là một cấu xạ. Chứng tỏ rằng $X_{S'} \to S'$ là tựa compact.
2. Chứng tỏ rằng các cấu xạ tựa tách được bảo toàn khi đổi cơ sở và khi lấy hợp thành.
:::

::: exercise exr:mph-pairwise-products {level=2}
Cho $k$ là một trường. Tìm ảnh của $\mathbb{A}^3_k \to \mathbb{A}^3_k$, $(x, y, z) \mapsto (xy, xz, yz)$. Nó có đóng địa phương không?
:::

::: exercise exr:mph-integral-not-finite-type {level=2}
1. Cho $L$ là trường sinh trên $\mathbb{Q}$ bởi các căn bậc hai của mọi số nguyên tố. Chứng tỏ rằng $\operatorname{Spec} L \to \operatorname{Spec}\mathbb{Q}$ là nguyên và không có kiểu hữu hạn.
2. Cho $k$ là một trường và $R$ là hợp của các vành $k[x^{1/2^n}]$ với $n \ge 0$. Chứng tỏ rằng $\operatorname{Spec} R \to \operatorname{Spec} k[x]$ là nguyên. Chứng tỏ rằng thớ của nó trên $x = 0$ là một điểm, và vành của thớ này không phải là Noether.
:::

::: exercise exr:mph-normal-double-cover {level=2}
Cho $k$ là một trường với $2 \ne 0$, cho $g \in k[x]$ là một đa thức không phải là bình phương trong $k[x]$, và $A = k[x, y]/(y^2 - g)$.

1. Chứng tỏ rằng $A$ là một miền nguyên, và trường các thương của nó có cơ sở $1, y$ trên $k(x)$.
2. Chứng tỏ rằng $A$ là đóng nguyên khi và chỉ khi $g$ không chia hết cho bình phương $q^2$ của bất kỳ đa thức khác hằng $q$ nào.
3. Suy ra rằng đường cong có điểm lùi $y^2 = x^3$ không chuẩn tắc, và vành của nó không có tính phân tích duy nhất. Đường tròn $x^2 + y^2 = 1$ có chuẩn tắc không?
:::

::: exercise exr:mph-count-images {level=2 compute=true}
Cho $h : \mathbb{A}^2 \to \mathbb{A}^2$ là $(x, y) \mapsto (xy, x^2y + x)$ với các tọa độ $u, v$ trên đích.

1. Viết một chương trình tìm tập các cặp $h(x, y)$ với $x, y \in \mathbb{F}_p$, với $p \le 13$.
2. Tìm ảnh dưới dạng một hợp hữu hạn của các tập đóng địa phương bằng @alg:mph-image. So sánh nó với các cặp của phần 1, và tìm một công thức cho số cặp.
3. Làm như vậy với $(x, y) \mapsto (x^2, xy)$ và $p$ lẻ. Vì sao các số không khớp nhau?
:::

::: exercise exr:mph-lean {level=2 lean=true}
Phát biểu và chứng minh phần 3 của @prop:mph-finite-local trong Lean: một cấu xạ giữa các lược đồ là hữu hạn khi và chỉ khi nó là nguyên và có kiểu hữu hạn địa phương. Từ “địa phương” không tạo ra khác biệt nào, vì một cấu xạ nguyên là afin và do đó là tựa compact.
:::

::: lean exr:mph-lean
:::

::: exercise exr:mph-normal-not-geometric {level=3}
Cho $k$ là một trường đặc số $p$ và $a \in k$ là một phần tử không phải là một lũy thừa bậc $p$. Cho $K = k(\alpha)$ với $\alpha^p = a$.

1. Cho $p$ lẻ và $X = \operatorname{Spec} k[x, y]/(y^2 - x^p + a)$. Chứng tỏ rằng $X$ là chuẩn tắc, và $X_K$ là nguyên nhưng không chuẩn tắc.
2. Cho $p = 2$ và $X = \operatorname{Spec} k[x, y]/(x^2 - y^3 - a)$. Chứng tỏ điều tương tự.
:::

::: exercise exr:mph-specialization {level=3}
Một tập con $C$ của một lược đồ $X$ là *ổn định qua đặc biệt hóa* nếu $\overline{\{x\}} \subseteq C$ với mỗi $x \in C$.

1. Cho $X$ là một lược đồ Noether và $C$ là một tập xây dựng được và ổn định qua đặc biệt hóa. Chứng tỏ rằng $C$ là đóng.
2. Cho $f : X \to Y$ là một cấu xạ kiểu hữu hạn với $Y$ là Noether. Chứng tỏ rằng $f(X)$ là đóng khi và chỉ khi nó ổn định qua đặc biệt hóa.
3. Tìm một tập con của $\mathbb{A}^1_k$ ổn định qua đặc biệt hóa và không đóng, với mỗi trường $k$.
:::

::: exercise exr:mph-dimension-closed-point {level=3}
Cho $X = \operatorname{Spec}\mathbb{Z}_{(p)}[x]$.

1. Chứng tỏ rằng $\dim X = 2$, và $x_0 = (px - 1)$ là một điểm đóng của $X$ với $\dim\mathcal{O}_{X,x_0} = 1$.
2. Tìm một điểm đóng $x_1$ với $\dim\mathcal{O}_{X,x_1} = 2$.
3. Chứng tỏ rằng các tập con đóng $Z = \{x_0\}$ và $Z = \{x_1\}$ cho các giá trị khác nhau của $\dim Z + \operatorname{codim}(Z, X)$. Giả thiết nào của @prop:mph-dimension không đúng?
:::

::: exercise exr:mph-finitely-many-points {level=3}
Cho $X$ là một lược đồ kiểu hữu hạn trên $\mathbb{Z}$ và $q$ là một lũy thừa của một số nguyên tố.

1. Chứng tỏ rằng $X$ chỉ có hữu hạn điểm đóng mà trường thặng dư có $q$ phần tử.
2. Cho $X$ là một lược đồ con đóng của $\mathbb{A}^m_{\mathbb{Z}}$ và $q = p^n$. Chứng tỏ rằng có nhiều nhất $q^m/n$ điểm như vậy.
3. Với $X = \mathbb{A}^1_{\mathbb{Z}}$, tìm các số này với $q = 2, 3, 4, 5, 7, 8, 9$.
:::

::: exercise exr:mph-ax {level=4 source=ax1969}
Cho $k$ là một trường đóng đại số, $X$ là một lược đồ kiểu hữu hạn trên $k$ và $f : X \to X$ là một $k$-cấu xạ đơn ánh. Chứng tỏ rằng $f$ là toàn ánh.

1. Chứng tỏ rằng $X$ và $f$ đến từ một vành nhỏ. Có một vành con $A \subseteq k$ hữu hạn sinh trên $\mathbb{Z}$, một lược đồ $X_0$ kiểu hữu hạn trên $A$ và một $A$-cấu xạ $f_0 : X_0 \to X_0$. Phép đổi cơ sở sang $k$ cho $X$ và $f$.
2. Cho $k$ là một bao đóng đại số của $\mathbb{F}_p$. Dùng các tập hữu hạn gồm các điểm có giá trị trong $\mathbb{F}_{q^n}$.
3. Trong trường hợp tổng quát, cho $E$ là tích thớ của $f_0$ với chính nó, và $C \subseteq E$ là phần bù của ảnh của đường chéo $X_0 \to E$. Chứng tỏ rằng $C$ là xây dựng được và không có điểm nào trên điểm tổng quát của $\operatorname{Spec} A$.
4. Giả sử rằng $f$ không là toàn ánh. Tìm một điểm đóng $s$ của $\operatorname{Spec} A$ sao cho thớ của $f_0$ trên $s$ mâu thuẫn với phần 2.

Có phải mỗi $k$-cấu xạ toàn ánh $X \to X$ đều là đơn ánh không?
:::

## Cùng trao đổi

1. “Ảnh của một ánh xạ đa thức được cho bởi các phương trình và các điều kiện khác không.” Giải thích câu này cho một người bạn bằng ánh xạ $(x, y) \mapsto (x, xy)$. Với các số thực, câu này sai ở đâu?
2. Xét một cấu xạ hữu hạn, một cấu xạ tựa hữu hạn và một cấu xạ với các thớ vô hạn. Mô tả điều có thể xảy ra với một điểm của thớ khi điểm của cơ sở di chuyển.
3. Bạn biết được gì về một phương trình trên $\mathbb{Z}$ từ các nghiệm của nó trong đặc số $0$? Bạn không biết được gì?

Dự án: chọn ba đa thức trong $\mathbb{Z}[x, y]$. Đếm các điểm đóng bậc $1$, $2$ và $3$ trên các số nguyên tố nhỏ hơn $20$. So sánh các số này với các số của đường thẳng, và mô tả sự khác nhau.
