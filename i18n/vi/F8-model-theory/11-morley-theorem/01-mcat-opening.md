---
title: "Một cỡ quyết định"
source: content/F8-model-theory/11-morley-theorem/01-mcat-opening.md
source_hash: "24e86673"
translator: agent
reviewed_by: ""
---

Trong ba hàng của bảng ở đầu chương này, mỗi cỡ không đếm được có đúng một mô hình. Với một tập, cỡ của nó quyết định tất cả. Với một không gian vectơ trên $\mathbb{Q}$ và với một trường đóng đại số có đặc số $0$, số chiều quyết định, và số chiều của một mô hình không đếm được chỉ có thể là chính cỡ của mô hình ấy. Mục này kiểm tra toàn bộ bảng và lập kế hoạch cho chứng minh rằng mọi cỡ không đếm được cho cùng một kết quả.

**Giả thiết chung.** Trong chương này, $\mathcal{L}$ là một ngôn ngữ đếm được và $T$ là một $\mathcal{L}$-lý thuyết đầy đủ có mô hình vô hạn, trừ khi ta nói khác. Vì $T$ đầy đủ, nó không có mô hình hữu hạn. Theo @cor:mstr-each-size, nó có một mô hình ở mỗi cỡ vô hạn.

::: example ex:mcat-size-table (Năm lý thuyết ở năm cỡ)
Gọi $I(T, \kappa)$ là số mô hình cỡ $\kappa$ của $T$, sai khác một đẳng cấu.

1. *Các tập vô hạn.* Một tập được xác định bởi cỡ của nó, nên mỗi ô là $1$.
2. *Các không gian vectơ khác $0$ trên $\mathbb{Q}$.* Cho $V$ có số chiều $d \geq 1$. Nếu $d$ hữu hạn hoặc bằng $\aleph_0$, thì $\lvert V \rvert = \aleph_0$. Nếu $d$ không đếm được, thì $\lvert V \rvert = d$. Vậy cỡ $\aleph_0$ có các số chiều $1, 2, 3, \dots, \aleph_0$, và mỗi cỡ không đếm được $\kappa$ có đúng một số chiều là $\kappa$.
3. *Các trường đóng đại số có đặc số $0$.* Phép đếm cũng như vậy, với bậc siêu việt $0, 1, 2, \dots, \aleph_0$ thay cho số chiều (@prop:mstr-spectra).
4. *Hai lớp vô hạn.* Cho $E$ là một quan hệ tương đương có đúng hai lớp, và cả hai lớp đều vô hạn. Một mô hình được xác định bởi các cỡ $\lambda \leq \mu$ của hai lớp, và cỡ của chính mô hình là $\mu$. Vậy $I(T, \aleph_0) = 1$ và $I(T, \aleph_1) = 2$. Với $\mu = \aleph_n$, bản số $\lambda$ là một trong các bản số $\aleph_0, \dots, \aleph_n$, nên có $n + 1$ mô hình. Với $\mu = \aleph_\omega$, có $\aleph_0$ khả năng. Lý thuyết này đầy đủ theo @thm:mstr-vaught, vì nó là $\aleph_0$-phạm trù và không có mô hình hữu hạn.
5. *Các thứ tự trù mật không có điểm đầu mút.* Theo định lý Cantor, có đúng một mô hình đếm được. Với $\kappa = \aleph_1$, có $2^{\aleph_1}$ mô hình (@exr:mstr-many-orders). Lời giải của bài tập ấy đặt các khối $D_\alpha$ với $\alpha < \omega_1$ nối tiếp nhau, và trong mỗi khối có một phép chọn giữa hai khả năng. Nếu lấy một khối cho mỗi số thứ tự $\alpha < \kappa$, cùng chứng minh ấy cho ta $2^\kappa$ mô hình cỡ $\kappa$, với mọi $\kappa$ không đếm được. Không thể có nhiều hơn, vì một ngôn ngữ đếm được có nhiều nhất $2^\kappa$ cấu trúc với miền $\kappa$.
:::

Trong ba hàng đầu, mọi ô ứng với cỡ không đếm được đều là $1$, còn trong hai hàng cuối, không ô nào trong số đó là $1$. Lý thuyết ở hàng 4 là $\aleph_0$-phạm trù, và điều này không giúp gì ở các cỡ không đếm được.

::: definition def:mcat-uncountably-categorical (Lý thuyết phạm trù ở các cỡ không đếm được)
Một **lý thuyết phạm trù ở các cỡ không đếm được** (uncountably categorical theory) là một lý thuyết đầy đủ có mô hình vô hạn, trong một ngôn ngữ đếm được, và là $\kappa$-phạm trù với mỗi bản số không đếm được $\kappa$.
:::

Năm 1954, Łoś hỏi liệu một lý thuyết đầy đủ trong một ngôn ngữ đếm được, nếu phạm trù ở một cỡ không đếm được, có phạm trù ở mọi cỡ không đếm được hay không [@los1954]. Morley chứng minh điều đó trong luận án năm 1962 của ông, và bài báo xuất hiện năm 1965 [@morley1965]. Ta sẽ chứng minh nhiều hơn. Hai tính chất tiếp theo không nói gì về tính phạm trù, và kết hợp lại, chúng tương đương với nó. Tính chất thứ nhất là $T$ ω-ổn định. Tính chất thứ hai là không tập định nghĩa được vô hạn nào giữ nguyên trong khi mô hình chứa nó lớn lên.

## Kế hoạch của chứng minh

@fig:mcat-plan cho thấy bốn bước. Giả sử $T$ phạm trù ở một cỡ không đếm được $\kappa$.

::: figure fig:mcat-plan {fig=f8-mcat-plan width=0.95}
Bốn bước của chứng minh và các kết quả mà mỗi bước dùng đến. Bước thứ nhất và bước thứ ba dùng giả thiết rằng $T$ phạm trù ở một cỡ không đếm được. Hai bước còn lại chỉ dùng kết quả của các bước ở trên chúng. Hình vẽ bỏ bớt các kết quả của những chương trước, trừ một kết quả cho mỗi bước.
:::

1. *Ít kiểu.* Một dãy không phân biệt được có kiểu thứ tự $\kappa$ sinh ra một mô hình cỡ $\kappa$ trong đó số các kiểu được thực hiện trên mỗi tập đếm được chỉ là đếm được. Nếu $T$ không ω-ổn định, thì cũng có một mô hình cỡ $\kappa$ trong đó số các kiểu được thực hiện trên một tập đếm được nào đó là không đếm được. Vậy $T$ là ω-ổn định.
2. *Các mô hình nguyên tố.* Trong một lý thuyết ω-ổn định, mỗi tập con $A$ của một mô hình có một mô hình nguyên tố trên nó. Mô hình này được dựng theo từng bước, và mỗi bước thêm một phần tử có kiểu cô lập. Một ánh xạ xác định trên $A$ mở rộng được dọc theo các bước.
3. *Không có hai cỡ.* Giả sử một tập định nghĩa được vô hạn nào đó giữ nguyên trong một mô hình lớn hơn. Khi đó ta dựng được một mô hình cỡ $\kappa$ trong đó tập này đếm được. Nhưng cũng có một mô hình cỡ $\kappa$ trong đó mỗi tập định nghĩa được vô hạn có cỡ $\kappa$. Vậy điều giả sử không thể xảy ra.
4. *Số chiều.* Từ hai tính chất trên, ta tìm được một công thức cực tiểu mạnh $\varphi(x, a)$ có tham số trong mô hình nguyên tố. Cho $\mathfrak{M}$ có cỡ $\lambda > \aleph_0$. Theo bước 3, tập $\varphi(\mathfrak{M}, a)$ có cỡ $\lambda$, nên mỗi cơ sở của nó cũng có cỡ $\lambda$. Lại theo bước 3, $\mathfrak{M}$ là nguyên tố trên tập này. Vậy một song ánh giữa hai cơ sở mở rộng được thành một đẳng cấu giữa hai mô hình.

Bước 4 không còn dùng đến cỡ $\kappa$ nữa. Bước này đúng với mỗi $\lambda$ không đếm được, và vì thế một cỡ quyết định mọi cỡ khác.

::: example ex:mcat-plan-fields (Các bước trong một trường hợp đã biết)
Với $\operatorname{ACF}_0$, mỗi bước đều quen thuộc.

1. Lý thuyết này ω-ổn định, nhờ phép đếm các iđêan nguyên tố (@ex:morr-stable-examples).
2. Mô hình nguyên tố trên một tập con $A$ của một trường $K$ là bao đóng đại số của $\mathbb{Q}(A)$ trong $K$. Đó là @ex:mcat-acf-prime.
3. Mỗi tập con định nghĩa được vô hạn của $K$ có phần bù hữu hạn (@cor:acfm-line), nên nó lớn lên khi $K$ lớn lên.
4. Công thức $x = x$ là cực tiểu mạnh và không cần tham số. Một cơ sở chính là một cơ sở siêu việt.

Trong trường hợp này, $K$ bằng chính tập cực tiểu mạnh của nó. Nói chung, mô hình lớn hơn tập ấy, như trong @ex:mcat-group-four, và bước 2 lấp phần còn thiếu.
:::

::: check chk:mcat-opening

1. Cho $T$ là lý thuyết của một quan hệ tương đương có đúng ba lớp, và cả ba lớp đều vô hạn. Tìm $I(T, \aleph_0)$ và $I(T, \aleph_1)$.
2. Vì sao trong hàng của các không gian vectơ trên $\mathbb{Q}$, cỡ $\aleph_0$ có nhiều mô hình, còn cỡ $\aleph_1$ chỉ có một?
3. Những bước nào trong bốn bước dùng giả thiết rằng $T$ phạm trù ở một cỡ không đếm được nào đó?
:::
