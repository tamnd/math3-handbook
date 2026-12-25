---
title: "Bài tập"
source: content/G13-schemes/06-separated-and-proper/exercises.md
source_hash: "a3f310f5"
translator: agent
reviewed_by: ""
---

::: exercise exr:vlc-limits {level=1}
Tìm các giới hạn của $(t^2 : t : 1)$ và $(1/t : 1/t^2 : 1)$ trong $\mathbb{P}^2$ tại $t = 0$ và tại $t = \infty$.
:::

::: exercise exr:vlc-reduction {level=1}
Rút gọn điểm $(6 : 10 : 15)$ của $\mathbb{P}^2(\mathbb{Q})$ modulo $2$, $3$ và $5$. Sau đó tìm một điểm có các phép rút gọn $(1 : 1 : 0)$ modulo $2$ và $(0 : 1 : 1)$ modulo $3$.
:::

::: exercise exr:vlc-diagonal-line {level=1}
1. Tìm iđêan của đường chéo của $\mathbb{A}^1_k$ trong $\mathbb{A}^1_k \times_k \mathbb{A}^1_k = \operatorname{Spec} k[x, y]$.
2. Cho $k = \mathbb{R}$, và cho $P$ là điểm $(x^2 + 1)$ của $\mathbb{A}^1_{\mathbb{R}}$. Tìm mọi điểm của tích nằm trên cặp $(P, P)$. Những điểm nào trong số đó nằm trên đường chéo?
:::

::: exercise exr:vlc-closed-immersion {level=1}
Chứng tỏ từ @def:vlc-proper rằng một phép nhúng đóng là riêng. Khi nào thì một phép nhúng mở là riêng?
:::

::: exercise exr:vlc-composition {level=2}
Cho $f : X \to Y$ và $g : Y \to Z$ là tách. Chứng tỏ rằng $g \circ f$ là tách. Hãy viết đường chéo của $X$ trên $Z$ thành hợp thành của hai cấu xạ.
:::

::: exercise exr:vlc-two-planes {level=2}
Dán hai bản sao $U_1$ và $U_2$ của $\mathbb{A}^2_k$ dọc theo phần bù của các gốc tọa độ bằng ánh xạ đồng nhất. Gọi kết quả là $X$.

1. Chứng tỏ rằng $U_1 \cap U_2$ không phải là afin, và $X$ không tách trên $k$.
2. Tìm một biểu đồ định giá cho $X \to \operatorname{Spec} k$ có hai phép nâng.
3. Cấu xạ $X \to \operatorname{Spec} k$ có tựa tách không?
:::

::: exercise exr:vlc-open-point {level=2}
Cho $R$ là một vành định giá rời rạc với trường các thương $K$. Chứng tỏ rằng $\operatorname{Spec} K \to \operatorname{Spec} R$ có kiểu hữu hạn và tựa hữu hạn, và nó không phải là riêng. Nó có kiểu hữu hạn với mỗi vành định giá $R$ không?
:::

::: exercise exr:vlc-proper-affine {level=2}
Cho $A$ là một vành sao cho $\operatorname{Spec} A$ là riêng trên một trường $k$. Chứng tỏ rằng $A$ có số chiều hữu hạn trên $k$. Hãy xét ảnh của $\operatorname{Spec} A$ trong $\mathbb{P}^1_k$ qua một phần tử $a \in A$.
:::

::: exercise exr:vlc-image {level=2}
Cho $X$ riêng trên $S$, cho $Y$ tách trên $S$, và cho $u : X \to Y$ là một $S$-cấu xạ.

1. Chứng minh bằng tiêu chuẩn định giá rằng $u(X)$ là đóng. Dùng @thm:vlc-closed-image chứ không dùng @prop:vlc-image.
2. Cho $S = \operatorname{Spec} k$ và cho $Y$ là afin và có kiểu hữu hạn trên $k$. Chứng tỏ rằng $u(X)$ là một tập hữu hạn.
:::

::: exercise exr:vlc-cancel {level=3}
Cho $f : X \to Y$ và $g : Y \to Z$ là các cấu xạ sao cho $g \circ f$ là riêng và $g$ là tách. Chứng tỏ rằng $f$ là riêng. Sau đó đưa ra một ví dụ với $g \circ f$ riêng, $g$ không tách và $f$ không riêng.
:::

::: exercise exr:vlc-g7 {level=3}
Cho $k$ là đóng đại số.

1. Chứng minh @prop:vlc-g7. Trước hết chứng tỏ rằng $(Y \times_k Y)_0$ là tích của tiền đa tạp $Y_0$ với chính nó, với cùng các tập đóng.
2. Cho $Y$ là rút gọn và riêng trên $k$. Chứng tỏ rằng $Y_0$ là một đa tạp đầy đủ.
:::

::: exercise exr:vlc-dvr-not-enough {level=3}
Cho $V$ là hợp của các vành $k[x^{1/n}]_{(x^{1/n})}$ với $n \ge 1$, bên trong hợp $K$ của các trường $k(x^{1/n})$.

1. Chứng tỏ rằng $V$ là một vành định giá với nhóm giá trị $\mathbb{Q}$, và $j : \operatorname{Spec} K \to \operatorname{Spec} V$ là một phép nhúng mở có kiểu hữu hạn.
2. Chứng tỏ rằng mỗi biểu đồ định giá cho $j$ với một vành định giá rời rạc có đúng một phép nâng.
3. Chứng tỏ rằng $j$ không phải là riêng. Trong @sec:vlc-valuative-proper ta đã nói rằng các vành định giá rời rạc là đủ trên một cơ sở tốt. Giả thiết nào của phát biểu này không đúng ở đây?
:::

::: exercise exr:vlc-plane {level=3}
Chứng tỏ rằng cấu xạ $(x : y) : \mathbb{A}^2_k \setminus \{0\} \to \mathbb{P}^1_k$ không thác triển được lên $\mathbb{A}^2_k$. Chứng minh của @thm:vlc-extend không dùng được ở bước nào?
:::

::: exercise exr:vlc-valuations {level=3}
Chứng tỏ rằng $x \mapsto \mathcal{O}_{\mathbb{P}^1_k, x}$ là một song ánh từ các điểm của $\mathbb{P}^1_k$ đến các vành định giá của $k(t)$ chứa $k$. Ở đây bản thân $k(t)$ cũng được tính là một vành định giá. Điểm nào cho nó?
:::

::: exercise exr:vlc-curves-isomorphic {level=3}
Cho $C$ và $C'$ là các đường cong chuẩn tắc riêng trên $k$, với các trường hàm đẳng cấu trên $k$. Chứng tỏ rằng $C$ và $C'$ đẳng cấu trên $k$.
:::

::: exercise exr:vlc-quasi-finite {level=4 source=grothendieck1966}
Cho $Y$ là một lược đồ Noether và $f : X \to Y$ là một cấu xạ riêng tựa hữu hạn. Dùng @thm:mph-zariski, chứng tỏ rằng $f$ là hữu hạn. Đưa ra một ví dụ về một cấu xạ tựa hữu hạn, toàn ánh, tách mà không hữu hạn.
:::

::: exercise exr:vlc-random {level=2 compute=true}
Viết một chương trình tìm một vectơ gồm các số nguyên không có nhân tử chung cho một điểm của $\mathbb{P}^n(\mathbb{Q})$. Với $100$ điểm ngẫu nhiên của $\mathbb{P}^3(\mathbb{Q})$ và mọi số nguyên tố nhỏ hơn $30$, rút gọn vectơ này và so sánh nó với kết quả của @alg:vlc-reduce. Vì sao bạn phải so sánh các điểm chứ không phải các vectơ?
:::

::: exercise exr:vlc-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng một phép nhúng đóng các lược đồ là riêng. Không dùng một instance có sẵn cho các cấu xạ riêng: hãy đưa ra ba phần của định nghĩa.
:::

::: lean exr:vlc-lean
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao “mỗi dãy có nhiều nhất một giới hạn” và “đường chéo là đóng” nói cùng một điều cho một không gian mêtric. Điều gì thay cho dãy khi ta xét các lược đồ?
2. Một số hữu tỉ có một mẫu số, nhưng một điểm hữu tỉ của $\mathbb{P}^1$ là một điểm nguyên. Làm sao cả hai điều đều đúng được?
3. Một lược đồ riêng trên một trường có những tính chất nào của một đa tạp compact? Hình dung nào về một tập compact là sai ở đây?

Dự án: chọn một điểm hữu tỉ của $\mathbb{P}^2(\mathbb{Q})$ và một đường cong phẳng bậc ba trên $\mathbb{Z}$ đi qua nó. Rút gọn điểm và đường cong modulo các số nguyên tố nhỏ hơn $30$, và đánh dấu các số nguyên tố mà tại đó điểm rút gọn là kỳ dị trên đường cong rút gọn.
