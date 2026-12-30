---
title: "Một mô hình duy nhất ở một cỡ"
source: content/F8-model-theory/01-structures-theories/07-mstr-vaught.md
source_hash: "4a17d2fa"
translator: agent
reviewed_by: ""
---

Một lý thuyết có một mô hình vô hạn thì có mô hình ở mọi cỡ kể từ $\lvert \mathcal{L} \rvert$ trở lên. Vì thế nó không bao giờ xác định được duy nhất một mô hình, sai khác một đẳng cấu. Điều tốt nhất ta có thể mong đợi là có đúng một mô hình ở một cỡ cho trước. Mục này chỉ ra điều gì suy ra từ đó, và đếm các mô hình trong những ví dụ chuẩn.

## Tiêu chuẩn Vaught

Nhắc lại từ @def:dfn-categorical rằng $T$ phạm trù ở cỡ $\kappa$, hay *$\kappa$-phạm trù*, nếu nó có một mô hình ở cỡ $\kappa$ và mọi mô hình ở cỡ $\kappa$ đều đẳng cấu với nhau. F2 chứng minh định lý sau đây cho các ngôn ngữ đếm được. Với @cor:mstr-each-size, cùng lập luận ấy áp dụng được cho mọi ngôn ngữ.

::: theorem thm:mstr-vaught (Tiêu chuẩn Vaught)
Cho $T$ là một tập $\mathcal{L}$-câu có mô hình và không có mô hình hữu hạn. Giả sử $T$ là $\kappa$-phạm trù với một bản số $\kappa \geq \lvert \mathcal{L} \rvert$ nào đó. Khi đó $T$ đầy đủ.
:::

::: proof
Giả sử $T$ không đầy đủ. Khi đó có một câu $\sigma$ sao cho $T \models \sigma$ không đúng và $T \models \neg \sigma$ cũng không đúng. Vậy $T \cup \{\neg \sigma\}$ có một mô hình, và $T \cup \{\sigma\}$ có một mô hình. Cả hai mô hình đều vô hạn, vì $T$ không có mô hình hữu hạn. Theo @cor:mstr-each-size, hai tập câu ấy lần lượt có các mô hình $\mathfrak{M}$ và $\mathfrak{N}$ ở cỡ $\kappa$. Đây là các mô hình của $T$, nên chúng đẳng cấu với nhau. Nhưng $\sigma$ sai trong $\mathfrak{M}$ và đúng trong $\mathfrak{N}$, mâu thuẫn.
:::

::: lean thm:mstr-vaught
:::

Điều kiện về các mô hình hữu hạn là cần thiết (@exr:mstr-finite-models).

## Đếm các mô hình

Gọi $I(T, \kappa)$ là số mô hình của $T$ ở cỡ $\kappa$, trong đó các mô hình đẳng cấu với nhau được tính là một. Ta đếm cho bốn ví dụ sẽ trở lại trong cả cuốn sách. Trong mỗi trường hợp, lý thuyết chỉ có các mô hình vô hạn.

- Lý thuyết $T_\infty$ là lý thuyết của các tập vô hạn trong ngôn ngữ không có ký hiệu nào. Các tiên đề của nó nói, với mỗi $n$, rằng có ít nhất $n$ phần tử.
- Với một trường $K$, lý thuyết $T_K$ là lý thuyết của các không gian vectơ vô hạn trên $K$ trong ngôn ngữ $\mathcal{L}_K$ của Mục 1.1. Với $K$ vô hạn, đó là các không gian khác $0$. Ta có $\lvert \mathcal{L}_K \rvert = \max(\aleph_0, \lvert K \rvert)$.
- Lý thuyết $\operatorname{DLO}$ là lý thuyết của các thứ tự tuyến tính trù mật không có điểm đầu mút.
- Lý thuyết $\operatorname{ACF}_p$ là lý thuyết của các trường đóng đại số có đặc số $p$, trong đó $p$ là một số nguyên tố hoặc $0$.

::: proposition prop:mstr-spectra (Số mô hình của bốn ví dụ)
Cho $\kappa$ là một bản số vô hạn.

1. Ta có $I(T_\infty, \kappa) = 1$ với mọi $\kappa$.
2. Nếu $K$ là một trường hữu hạn, thì $I(T_K, \kappa) = 1$ với mọi $\kappa$.
3. Nếu $K$ là một trường có cỡ $\aleph_\alpha$, thì $I(T_K, \kappa)$ bằng $0$ với $\kappa < \aleph_\alpha$, bằng $\aleph_0 + \lvert \alpha \rvert$ với $\kappa = \aleph_\alpha$, và bằng $1$ với $\kappa > \aleph_\alpha$.
4. Ta có $I(\operatorname{DLO}, \aleph_0) = 1$, và $I(\operatorname{DLO}, \kappa) \geq 2$ với $\kappa > \aleph_0$.
5. Ta có $I(\operatorname{ACF}_p, \aleph_0) = \aleph_0$, và $I(\operatorname{ACF}_p, \kappa) = 1$ với $\kappa > \aleph_0$.

Tất cả các lý thuyết này đều đầy đủ.
:::

::: proof
*Phần 1.* Mỗi song ánh giữa hai tập có cỡ $\kappa$ là một đẳng cấu.

*Phần 2 và phần 3.* Một không gian vectơ trên $K$ được xác định, sai khác một đẳng cấu, bởi cỡ $\delta$ của một cơ sở (@thm:fld-basis-exists, @thm:fld-free-on-basis), và các $\delta$ khác nhau cho các không gian không đẳng cấu với nhau (@thm:fld-dimension-invariant). Mỗi bản số $\delta$ đều xuất hiện. Nếu $\delta$ hữu hạn, không gian có $\lvert K \rvert^\delta$ phần tử. Nếu $\delta$ vô hạn, một vectơ được cho bởi một tập hữu hạn các vectơ cơ sở cùng với một hệ số khác $0$ cho mỗi vectơ ấy, nên không gian có $\max(\lvert K \rvert, \delta)$ phần tử.

Cho $K$ hữu hạn. Một không gian vô hạn có $\delta$ vô hạn, và cỡ của nó là $\delta$. Vậy có đúng một không gian có cỡ $\kappa$, đó là không gian với $\delta = \kappa$. Bây giờ cho $\lvert K \rvert = \aleph_\alpha$. Với $\delta \geq 1$ hữu hạn, cỡ là $\aleph_\alpha$, và với $\delta$ vô hạn, cỡ là $\max(\aleph_\alpha, \delta)$. Không có cỡ nào nhỏ hơn $\aleph_\alpha$. Cỡ $\kappa > \aleph_\alpha$ đòi hỏi $\delta = \kappa$. Cỡ $\aleph_\alpha$ đạt được với $\delta = 1, 2, 3, \dots$ và với $\delta = \aleph_\beta$, trong đó $\beta \leq \alpha$. Đó là $\aleph_0 + \lvert \alpha \rvert$ khả năng.

*Phần 4.* Trường hợp đếm được là định lý Cantor (@thm:dfn-cantor). Cho $\kappa$ không đếm được. Đặt $P = \kappa \times \mathbb{Q}$ với thứ tự từ điển: $(\alpha, q) < (\beta, r)$ nếu $\alpha < \beta$, hoặc nếu $\alpha = \beta$ và $q < r$. Thứ tự này trù mật, vì mỗi tập $\{\alpha\} \times \mathbb{Q}$ trù mật và $(\alpha, q) < (\alpha, q + 1) < (\beta, r)$ với $\alpha < \beta$. Nó không có điểm đầu mút, vì không tập $\{\alpha\} \times \mathbb{Q}$ nào có điểm đầu mút. Cỡ của nó là $\kappa \cdot \aleph_0 = \kappa$. Các điểm nhỏ hơn $(\alpha, q)$ nằm trong $(\alpha + 1) \times \mathbb{Q}$. Tập này có cỡ không vượt quá $\lvert \alpha \rvert + \aleph_0 < \kappa$. Gọi $P^*$ là cùng tập đó với thứ tự ngược lại, nó cũng là một mô hình. Các điểm nhỏ hơn $(\alpha, q)$ trong $P^*$ là các điểm lớn hơn nó trong $P$. Chúng chứa $\{\beta\} \times \mathbb{Q}$ với mọi $\beta > \alpha$, nên có $\kappa$ điểm như vậy. Một đẳng cấu từ $P$ tới $P^*$ sẽ đưa các điểm nhỏ hơn một điểm tới các điểm nhỏ hơn ảnh của điểm đó, mà hai tập này có cỡ khác nhau. Vậy $P$ và $P^*$ không đẳng cấu với nhau.

*Phần 5.* Gọi $k$ là trường nguyên tố, tức là $\mathbb{Q}$ hoặc $\mathbb{F}_p$. Một trường đóng đại số $F$ có đặc số $p$ được xác định, sai khác một đẳng cấu, bởi cỡ $\delta$ của một cơ sở siêu việt $B$ trên $k$ (@prop:aclo-closed-isomorphic), và $\delta$ không phụ thuộc vào $B$ (@thm:aclo-degree-invariant). Mỗi bản số $\delta$ đều xuất hiện: lấy một bao đóng đại số (@thm:aclo-existence) của một trường các hàm hữu tỉ trên $k$ theo $\delta$ biến. Trường $k(B)$ có cỡ không vượt quá $\aleph_0 + \delta$. Vậy có nhiều nhất $\aleph_0 + \delta$ đa thức trên $k(B)$, và mỗi phần tử của $F$ là một trong hữu hạn nghiệm của một trong các đa thức ấy. Vì $F$ vô hạn và chứa $B$, cỡ của nó là $\max(\aleph_0, \delta)$. Vậy cỡ $\aleph_0$ đạt được với $\delta = 0, 1, 2, \dots$ và với $\delta = \aleph_0$, còn một cỡ $\kappa$ không đếm được chỉ đạt được với $\delta = \kappa$.

*Tính đầy đủ.* Các lý thuyết này có mô hình và không có mô hình hữu hạn. Theo @thm:mstr-vaught, chỉ cần tìm một cỡ không nhỏ hơn cỡ của ngôn ngữ và có đúng một mô hình. Lấy $\aleph_0$ cho $T_\infty$, cho $T_K$ với $K$ hữu hạn, và cho $\operatorname{DLO}$. Lấy bản số kế tiếp của $\lvert K \rvert$ cho $T_K$ với $K$ vô hạn, và $\aleph_1$ cho $\operatorname{ACF}_p$.
:::

::: lean prop:mstr-spectra
:::

Vậy một câu của $\mathcal{L}_K$ không thể phân biệt một đường thẳng với một mặt phẳng trên $\mathbb{Q}$, như Mục 1.1 đã khẳng định.

## Bốn khả năng

Với một ngôn ngữ đếm được, mỗi cỡ $\aleph_0$ và $\aleph_1$ có thể có một mô hình hoặc nhiều mô hình. Các ví dụ ở trên cho thấy ba trong bốn cách kết hợp.

::: example ex:mstr-many-many (Nhiều mô hình ở cả hai cỡ)
Cho $\mathcal{L}$ có một ký hiệu quan hệ một ngôi $P$ và các hằng $c_0, c_1, c_2, \dots$. Lý thuyết $T_P$ nói rằng các $c_n$ khác nhau và nằm trong $P$, và rằng có vô hạn phần tử nằm ngoài $P$. Một mô hình được cho, sai khác một đẳng cấu, bởi số $u$ các điểm trong $P$ không có tên và số $w \geq \aleph_0$ các điểm ở ngoài $P$. Cỡ của nó là $\aleph_0 + u + w$.

- Cỡ $\aleph_0$: ta có $w = \aleph_0$ và $u \in \{0, 1, 2, \dots, \aleph_0\}$. Đó là $\aleph_0$ mô hình.
- Cỡ $\aleph_1$: hoặc $w = \aleph_1$ và $u \in \{0, 1, 2, \dots, \aleph_0, \aleph_1\}$, hoặc $w = \aleph_0$ và $u = \aleph_1$. Lại có $\aleph_0$ mô hình.

Không cỡ nào có đúng một mô hình, nên ta không thể áp dụng tiêu chuẩn Vaught cho chính $T_P$. Nhưng một câu $\sigma$ chỉ chứa hữu hạn hằng, chẳng hạn một số trong các hằng $c_0, \dots, c_{k - 1}$. Trong ngôn ngữ gồm $P$ và $k$ hằng này, gọi $T_{P,k}$ là lý thuyết nói rằng $k$ hằng ấy khác nhau và nằm trong $P$, và rằng có vô hạn phần tử nằm trong $P$ và vô hạn phần tử nằm ngoài $P$. Lý thuyết $T_{P,k}$ suy ra từ $T_P$. Nó không có mô hình hữu hạn và có đúng một mô hình đếm được. Vậy nó đầy đủ và quyết định $\sigma$. Do đó $T_P$ đầy đủ.
:::

::: example ex:mstr-spectra-table (Bảng các phổ)
Hàm $\kappa \mapsto I(T, \kappa)$ là *phổ* của $T$. Với hai cỡ vô hạn nhỏ nhất, mệnh đề và ví dụ vừa rồi cho bảng sau.

| Lý thuyết | $\aleph_0$ | $\aleph_1$ | Điều gì xác định một mô hình |
|---|---|---|---|
| các tập vô hạn | $1$ | $1$ | cỡ của nó |
| các không gian vectơ vô hạn trên $\mathbb{F}_q$ | $1$ | $1$ | số chiều của nó |
| các không gian vectơ trên $\mathbb{Q}$, khác $0$ | $\aleph_0$ | $1$ | số chiều của nó |
| các không gian vectơ trên $K$ với $\lvert K \rvert = \aleph_1$, khác $0$ | $0$ | $\aleph_0$ | số chiều của nó |
| $\operatorname{ACF}_p$ | $\aleph_0$ | $1$ | bậc siêu việt của nó |
| $\operatorname{DLO}$ | $1$ | $2^{\aleph_1}$ | không có bất biến nào đơn giản như vậy |
| $T_P$ | $\aleph_0$ | $\aleph_0$ | hai số $u$ và $w$ |

Giá trị $2^{\aleph_1}$ trong bảng là giá trị lớn nhất có thể có đối với một ngôn ngữ đếm được (@exr:mstr-many-orders). @fig:mstr-spectra xếp các lý thuyết trong một ngôn ngữ đếm được theo hai cột ấy.
:::

::: figure fig:mstr-spectra {fig=f8-mstr-spectra width=0.95}
Bốn khả năng của các lý thuyết đầy đủ trong một ngôn ngữ đếm được. Các cột: một hoặc nhiều mô hình ở cỡ $\aleph_0$. Các hàng: một hoặc nhiều mô hình ở cỡ $\aleph_1$. Mỗi ô có một ví dụ với hai số mô hình.
:::

## Cột mốc

Trong bảng, mỗi lý thuyết có đúng một mô hình ở cỡ $\aleph_1$ cũng có đúng một mô hình ở mỗi cỡ lớn hơn. Łoś đưa ra các ví dụ thuộc loại này năm 1954. Ông hỏi liệu một lý thuyết có đúng một mô hình ở một cỡ không đếm được nào đó có luôn có đúng một mô hình ở mỗi cỡ lớn hơn, và cả ở mỗi cỡ không đếm được nhỏ hơn, hay không [@los1954]. Morley trả lời năm 1965 [@morley1965].

*Định lý Morley.* Cho $T$ là một lý thuyết đầy đủ trong một ngôn ngữ đếm được. Nếu $T$ là $\kappa$-phạm trù với một $\kappa$ không đếm được nào đó, thì nó là $\kappa$-phạm trù với mỗi $\kappa$ không đếm được.

Chương 11 chứng minh định lý này. Chứng minh tìm trong mỗi mô hình một phần giống như một tập không có cấu trúc, một không gian vectơ hoặc một trường: phần ấy có một số chiều, và số chiều xác định mô hình.

::: check chk:mstr-vaught
1. Lý thuyết $T_{\mathbb{Q}}$ có bao nhiêu mô hình ở cỡ $\aleph_2$? Còn $T_{\mathbb{R}}$ thì sao, nếu $\lvert \mathbb{R} \rvert = \aleph_2$?
2. Lý thuyết của các nhóm vô hạn trong đó $x + x = 0$ với mọi $x$ là đầy đủ. Phần nào của @prop:mstr-spectra cho thấy điều này?
3. Vì sao @thm:mstr-vaught không áp dụng được cho $T_K$ với $\lvert K \rvert = \aleph_1$ và $\kappa = \aleph_0$?
:::
