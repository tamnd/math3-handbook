---
title: "Các cấu trúc giả hữu hạn"
source: content/F8-model-theory/03-ultraproducts/07-ulpr-pseudofinite.md
source_hash: "46ce6f91"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{K}$ vô hạn, và trường này thỏa mãn mỗi câu mà mọi trường hữu hạn đều thỏa mãn. Mục này nghiên cứu các cấu trúc có tính chất ấy.

## Vô hạn, và hữu hạn đối với mỗi câu

::: definition def:ulpr-pseudofinite (Cấu trúc giả hữu hạn)
Một **cấu trúc giả hữu hạn** là một $\mathcal{L}$-cấu trúc vô hạn $\mathfrak{M}$ sao cho mỗi $\mathcal{L}$-câu đúng trong $\mathfrak{M}$ đều có một mô hình hữu hạn. Một **trường giả hữu hạn** là một trường mà trong ngôn ngữ các vành là một cấu trúc giả hữu hạn.
:::

::: lean def:ulpr-pseudofinite
:::

Lấy phủ định, ta được: một $\mathfrak{M}$ vô hạn là giả hữu hạn khi và chỉ khi mỗi câu đúng trong mọi $\mathcal{L}$-cấu trúc hữu hạn đều đúng trong $\mathfrak{M}$. Với một trường giả hữu hạn, ta có thể chọn các mô hình hữu hạn là các trường, vì ta có thể thêm hữu hạn tiên đề của trường vào câu đang xét.

::: proposition prop:ulpr-pseudofinite-ultraproduct (Giả hữu hạn nghĩa là gần với một siêu tích)
Một $\mathcal{L}$-cấu trúc vô hạn là giả hữu hạn khi và chỉ khi cấu trúc ấy tương đương sơ cấp với một siêu tích của các $\mathcal{L}$-cấu trúc hữu hạn.
:::

::: proof
Giả sử $\mathfrak{M} \equiv \prod_{i \in I} \mathfrak{M}_i / U$ với các $\mathfrak{M}_i$ hữu hạn, và $\sigma$ đúng trong $\mathfrak{M}$. Khi đó $\{i : \mathfrak{M}_i \models \sigma\}$ nằm trong $U$, nên tập này không rỗng, và $\sigma$ có một mô hình hữu hạn.

Ngược lại, giả sử $\mathfrak{M}$ là giả hữu hạn. Với mỗi tập hữu hạn $\Delta \subseteq \operatorname{Th}(\mathfrak{M})$, hội của $\Delta$ đúng trong $\mathfrak{M}$, nên $\Delta$ có một mô hình hữu hạn. Như trong chứng minh của @thm:ulpr-elementary-class, một siêu tích $\mathfrak{N}$ của các mô hình này thỏa mãn $\mathfrak{N} \equiv \mathfrak{M}$. Tập chỉ số là tập các tập con hữu hạn của $\operatorname{Th}(\mathfrak{M})$, và ngôn ngữ có thể có cỡ tùy ý.
:::

::: lean prop:ulpr-pseudofinite-ultraproduct
:::

Vậy $\mathbb{K}$ là một trường giả hữu hạn, và đồ thị $G$ của @ex:ulpr-cycles là một cấu trúc giả hữu hạn. Một không gian vectơ vô hạn trên một trường hữu hạn $F$ là giả hữu hạn. Thật vậy, một siêu tích của các không gian $F^n$ với $n \geq 1$ theo một siêu lọc không chính là một không gian vectơ vô hạn trên $F$, và lý thuyết của các không gian vectơ vô hạn này là đầy đủ (@prop:mstr-spectra). Các mô hình của $\operatorname{DLO}$ không phải là giả hữu hạn, vì một thứ tự tuyến tính hữu hạn không rỗng có một phần tử lớn nhất.

::: example ex:ulpr-finite-orders (Một siêu tích của các thứ tự hữu hạn)
Đặt $L = \prod_{n \geq 1} L_n / U$ với $L_n = \{0 < 1 < \dots < n - 1\}$ và một siêu lọc không chính $U$. Theo @prop:fol-at-least-n, thứ tự $L$ vô hạn, nên $L$ là giả hữu hạn. Thứ tự này có một phần tử đầu tiên và một phần tử cuối cùng. Mỗi phần tử trừ phần tử cuối cùng có một phần tử kế tiếp, và mỗi phần tử trừ phần tử đầu tiên có một phần tử kề trước.

Ta gọi hai phần tử của $L$ là *gần nhau* nếu chỉ có hữu hạn phần tử nằm giữa chúng. Các phần tử gần phần tử đầu tiên tạo thành một bản sao của $\mathbb{N}$. Các phần tử gần phần tử cuối cùng tạo thành một bản sao của $\mathbb{N}$ với thứ tự ngược lại. Mỗi lớp còn lại gồm các phần tử gần nhau là một bản sao của $\mathbb{Z}$. Bây giờ giả sử $[a] < [b]$ không gần nhau, và đặt $c(n) = \lfloor (a(n) + b(n)) / 2 \rfloor$. Với mỗi $k$, ta có $b(n) - a(n) \geq 2k + 2$ với hầu hết $n$ theo $U$, nên có ít nhất $k$ phần tử nằm giữa $a(n)$ và $c(n)$, và cũng có ít nhất $k$ phần tử nằm giữa $c(n)$ và $b(n)$. Do đó $[c]$ nằm giữa $[a]$ và $[b]$ và không gần phần tử nào trong hai phần tử ấy. Vậy giữa hai lớp khác nhau luôn có một lớp thứ ba. Các bản sao của $\mathbb{Z}$ được sắp thứ tự trù mật, không có bản sao đầu tiên và không có bản sao cuối cùng.
:::

## Đơn ánh là toàn ánh

Một ánh xạ từ một tập hữu hạn vào chính nó là đơn ánh khi và chỉ khi ánh xạ ấy là toàn ánh.

::: proposition prop:ulpr-pigeonhole (Các ánh xạ định nghĩa được của một cấu trúc giả hữu hạn)
Cho $\mathfrak{M}$ là một cấu trúc giả hữu hạn, cho $D \subseteq M^k$ định nghĩa được với tham số, và cho $f \colon D \to D$ là một ánh xạ có đồ thị định nghĩa được với tham số. Khi đó $f$ là đơn ánh khi và chỉ khi $f$ là toàn ánh.
:::

::: proof
Đặt $D = \varphi(\mathfrak{M}, a)$, và cho $\psi(x, y, a)$ định nghĩa đồ thị của $f$, với một bộ $a$ chung cho mọi tham số. Gọi $\alpha(z)$ là công thức nói rằng: $\psi(x, y, z)$ là đồ thị của một ánh xạ từ tập $\varphi(x, z)$ vào chính tập ấy, và ánh xạ này là đơn ánh. Gọi $\beta(z)$ là công thức nói rằng ánh xạ này là toàn ánh. Câu $\forall z \, (\alpha(z) \to \beta(z))$ đúng trong mỗi cấu trúc hữu hạn, nên câu ấy đúng trong $\mathfrak{M}$. Do đó $f$ là toàn ánh nếu $f$ là đơn ánh. Với chiều còn lại, ta đổi chỗ “đơn ánh” và “toàn ánh”.
:::

::: lean prop:ulpr-pigeonhole
:::

::: example ex:ulpr-not-pseudofinite (Các số nguyên và các số thực)
Trong $(\mathbb{Z}, +)$, ánh xạ $x \mapsto x + x$ định nghĩa được. Ánh xạ này là đơn ánh, và ảnh của ánh xạ này là tập các số nguyên chẵn. Vậy $(\mathbb{Z}, +)$ không phải là giả hữu hạn. Nói riêng, không siêu tích nào của các nhóm $\mathbb{Z}/n$ thỏa mãn cùng các câu như $\mathbb{Z}$.

Trong một trường có đặc số khác 2, ánh xạ $x \mapsto x^2$ trên các phần tử khác không không phải là đơn ánh, vì $1$ và $-1$ có cùng bình phương. Vậy trong một trường giả hữu hạn có đặc số như thế, ánh xạ này không phải là toàn ánh. Do đó $\mathbb{C}$ không phải là giả hữu hạn. Trường số thực cũng không phải là giả hữu hạn: ánh xạ $x \mapsto x / 2$ trên khoảng $(0, 1)$ là đơn ánh và không phải là toàn ánh.
:::

## Trường giả hữu hạn

::: proposition prop:ulpr-field-extensions (Các mở rộng của một trường giả hữu hạn)
Cho $K$ là một trường giả hữu hạn. Khi đó $K$ là trường hoàn chỉnh. Với mỗi $n \geq 1$, trường $K$ có một mở rộng bậc $n$, và hai mở rộng bậc $n$ bất kỳ thì đẳng cấu với nhau trên $K$.
:::

::: proof
*Hoàn chỉnh.* Các trường đặc số 0 là hoàn chỉnh. Với một số nguyên tố $p$, xét câu “nếu tổng của $p$ số hạng $1$ bằng $0$, thì mỗi phần tử là một lũy thừa bậc $p$”. Câu này đúng trong mỗi trường hữu hạn (@thm:sepn-perfect-fields), nên đúng trong $K$. Nếu $K$ có đặc số $p$, thì $K$ là hoàn chỉnh theo cùng định lý ấy.

*Các câu.* Một bộ $u = (u_0, \dots, u_{n - 1})$ đại diện cho đa thức monic $f_u = x^n + u_{n - 1} x^{n - 1} + \dots + u_0$. Với $1 \leq k < n$, một công thức nói rằng $f_u = f_v f_w$ với một bộ $v$ gồm $k$ phần tử và một bộ $w$ gồm $(n - k)$ phần tử, bằng cách so sánh các hệ số. Vậy có một công thức $\iota_n(u)$ nói rằng $f_u$ là bất khả quy. Ta viết một phần tử của $K[x] / (f_u)$ dưới dạng $t_0 + t_1 x + \dots + t_{n - 1} x^{n - 1}$ với một bộ $t$. Phép chia cho đa thức monic $f_u$ chỉ dùng phép cộng và phép nhân các hệ số. Vậy có một công thức $\rho_n(u, w, t)$ nói rằng phần tử này là một nghiệm của $f_w$ trong $K[x] / (f_u)$. Gọi $\alpha_n$ là câu $\exists u \, \iota_n(u)$, và gọi $\beta_n$ là câu
$$ \forall u \, \forall w \, \bigl( \iota_n(u) \wedge \iota_n(w) \to \exists t \, \rho_n(u, w, t) \bigr) . $$

*Các trường hữu hạn.* Giả sử $F$ có $q$ phần tử. Có một trường có $q^n$ phần tử chứa $F$ (@thm:ffld-existence, @thm:ffld-subfields, @thm:ffld-uniqueness). Trường này có bậc $n$ trên $F$, và một phần tử sinh của nhóm nhân của trường này có đa thức tối tiểu bậc $n$ trên $F$. Vậy $\alpha_n$ đúng trong $F$. Với $\beta_n$, cho $f_u$ và $f_w$ là các đa thức bất khả quy bậc $n$. Các trường $E = F[x] / (f_u)$ và $F[x] / (f_w)$ có $q^n$ phần tử. Trường thứ hai chứa một nghiệm của $f_w$, và nghiệm này thỏa mãn $x^{q^n} = x$ (@prop:ffld-roots-xq). Vậy $f_w$ chia hết $x^{q^n} - x$ trong $F[x]$. Trong $E[x]$, đa thức $x^{q^n} - x$ là một tích các nhân tử bậc nhất, nên $f_w$ có một nghiệm trong $E$. Đó chính là $\beta_n$.

*Kết luận.* Các câu $\alpha_n$ và $\beta_n$ đúng trong $K$. Theo $\alpha_n$, có một đa thức bất khả quy $f_u$ bậc $n$, và $K[x] / (f_u)$ là một mở rộng bậc $n$. Cho $E$ và $E'$ là các mở rộng bậc $n$. Vì $K$ là hoàn chỉnh, cả hai đều tách được, nên $E \cong K[x] / (f_u)$ và $E' \cong K[x] / (f_w)$ trên $K$ với các đa thức bất khả quy $f_u$ và $f_w$ bậc $n$ nào đó (@thm:sepn-primitive-element). Theo $\beta_n$, đa thức $f_w$ có một nghiệm trong $E$. Nghiệm này cho một đồng cấu $E' \to E$ trên $K$. Đồng cấu ấy là đơn ánh, và cả hai trường có bậc $n$ trên $K$, nên đồng cấu ấy là một đẳng cấu.
:::

::: lean prop:ulpr-field-extensions
:::

Vậy $\mathbb{K}$ có đúng một mở rộng ở mỗi bậc.

James Ax tìm ra một tính chất thứ ba làm cho mô tả này trọn vẹn. Một đa thức nhiều biến có một không điểm trong một trường hữu hạn nếu trường ấy lớn và đa thức không phân tích được thành nhân tử, kể cả trên các trường lớn hơn. Các cận của Serge Lang và André Weil làm cho khẳng định này trở nên chính xác [@langweil1954]. Trong một trường vô hạn thỏa mãn cùng các câu ấy, không còn cận nào.

::: theorem thm:ulpr-ax-pseudofinite (Ax) {lean="none: định lý được phát biểu mà không chứng minh, và Mathlib không có định lý này"}
Một trường $K$ là giả hữu hạn khi và chỉ khi $K$ có ba tính chất sau.

1. Trường $K$ là hoàn chỉnh.
2. Với mỗi $n \geq 1$, trường $K$ có đúng một mở rộng bậc $n$, sai khác một đẳng cấu trên $K$.
3. Nếu các đa thức $f_1, \dots, f_m \in K[x_1, \dots, x_r]$ sinh ra một iđêan nguyên tố của $\overline{K}[x_1, \dots, x_r]$, thì chúng có một không điểm chung trong $K^r$.
:::

Ta phát biểu định lý này mà không chứng minh. Định lý là của Ax [@ax1968]. Tài liệu [@chatzidakis2009, Mục 3 và 4] suy ra định lý từ các cận của Lang và Weil và từ những kết quả khác được trích dẫn. Với $m = 1$ và $r = 2$, tính chất thứ ba nói rằng một đa thức trong $K[x, y]$ có một không điểm trong $K^2$ nếu đa thức ấy bất khả quy trong $\overline{K}[x, y]$. Một trường hữu hạn $F$ có $q$ phần tử không có tính chất này: đa thức $(x^q - x) y - 1$ bất khả quy trên $\overline{F}$, và không có không điểm nào trong $F^2$. Ví dụ này không mâu thuẫn với các cận, vì bậc của đa thức lớn hơn $q$.

::: check chk:ulpr-pseudofinite
1. Cấu trúc $(\mathbb{N}, <)$ có phải là giả hữu hạn không? Một tập vô hạn không có cấu trúc nào thêm có phải là giả hữu hạn không?
2. Nhóm $(\mathbb{Q}, +)$ có phải là giả hữu hạn không? Hãy xét các nhóm $\mathbb{Z}/p$ với các số nguyên tố $p$.
3. Trường $\mathbb{Q}$ có phải là một trường giả hữu hạn không?
:::
