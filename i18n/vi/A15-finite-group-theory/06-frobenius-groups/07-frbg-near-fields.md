---
title: "Gần trường"
source: content/A15-finite-group-theory/06-frobenius-groups/07-frbg-near-fields.md
source_hash: "65123037"
translator: agent
reviewed_by: ""
---

Trong mỗi nhóm trong hai nhóm của Mục 6.1, có đúng một phần tử đưa một cặp có thứ tự cho trước gồm hai điểm khác nhau tới một cặp như thế cho trước. Với $G_1$, đó là các ánh xạ $x \mapsto xa + b$ của một trường. Trong trường hợp $G_2$, cái gì thay thế cho trường?

## Gần như một trường

::: definition def:frbg-near-field (Gần trường) {lean="none: Mathlib không có các gần trường"}
Một **gần trường** là một tập $K$ với một phép cộng và một phép nhân $\circ$ sao cho

1. $(K, +)$ là một nhóm abel, có phần tử không được ký hiệu là 0,
2. $(K \setminus \{0\}, \circ)$ là một nhóm, với phần tử đơn vị được gọi là 1,
3. $a \circ 0 = 0$ với mọi $a \in K$,
4. $(a + b) \circ c = a \circ c + b \circ c$ với mọi $a, b, c \in K$.
:::

Ta chỉ đòi hỏi luật phân phối phải. Một số sách đòi hỏi luật phân phối trái thay cho nó, và khi đó mọi tích được viết theo thứ tự ngược lại. Từ quy tắc 4 ta được $0 \circ c = 0$ và $(-a) \circ c = -(a \circ c)$. Vậy luật kết hợp đúng với mọi phần tử của $K$, kể cả 0. Một trường là một gần trường. Một gần trường có phép nhân giao hoán thỏa mãn cả hai luật phân phối, và nó là một trường.

::: example ex:frbg-dickson (Hai phép nhân trên cùng một tập)
Cho $q$ là một lũy thừa của một số nguyên tố lẻ. Trên trường $\mathbb{F}_{q^2}$, định nghĩa
$$
a \circ b = \begin{cases} ab & \text{nếu } b \text{ là bình phương,} \\ a^q b & \text{nếu } b \text{ không là bình phương.} \end{cases}
$$
Ánh xạ $a \mapsto a^q$ là một tự đẳng cấu của trường, và bình phương của nó là ánh xạ đồng nhất. Vậy $a \circ b = \sigma_b(a)b$, trong đó $\sigma_b$ là ánh xạ đồng nhất hoặc là tự đẳng cấu này. Luật phân phối phải là rõ ràng, và 0 là một bình phương, nên $a \circ 0 = 0$.

Phép nhân này có tính kết hợp. Với $b, c \ne 0$, phần tử $\sigma_c(b)$ là một bình phương khi và chỉ khi $b$ là một bình phương. Vậy $b \circ c = \sigma_c(b)c$ là một bình phương khi và chỉ khi cả $b$ và $c$ đều là bình phương, hoặc cả hai đều không là bình phương. Do đó $\sigma_{b \circ c} = \sigma_c\sigma_b$, và
$$
(a \circ b) \circ c = \sigma_c(\sigma_b(a)b)c = \sigma_c\sigma_b(a) \cdot \sigma_c(b)c = a \circ (b \circ c) .
$$
Phần tử đơn vị là 1. Với $a \ne 0$, phương trình $x \circ a = 1$ có nghiệm $x = \sigma_a(a^{-1})$. Vậy các phần tử khác 0 tạo thành một nhóm, và ta có một gần trường với $q^2$ phần tử.

Nó không phải là một trường. Các bình phương khác 0 tạo thành một nhóm cấp $(q^2 - 1)/2$, và số này lớn hơn $q - 1$. Vậy có một bình phương $a$ không nằm trong $\mathbb{F}_q$, và $a^q \ne a$. Cho $b$ là một phần tử không là bình phương. Khi đó $a \circ b = a^qb \ne ab = ba = b \circ a$.
:::

::: example ex:frbg-near-field-nine (Gần trường có chín phần tử)
Với $q = 3$, quy tắc là $a \circ b = ab$ hoặc $a \circ b = a^3b$ trên $\mathbb{F}_9 = \mathbb{F}_3(i)$. Bảng trong @fig:frbg-near-field cho thấy mọi tích. Ví dụ, $i \circ (1 + i) = i^3(1 + i) = 1 - i$, và $(1 + i) \circ i = i + i^2 = -1 + i$. Vậy hai tích này đối nhau. Phần tử $-1$ là phần tử duy nhất có cấp 2. Nếu $b$ không là bình phương, thì $b \circ b = b^4 = -1$. Ngoài ra $i \circ i = (-i) \circ (-i) = -1$. Vậy nhóm $(K \setminus \{0\}, \circ)$ có sáu phần tử cấp 4. Nó là nhóm quaternion $Q_8$.

Luật phân phối trái không đúng. Ta có $(1 + i) \circ (1 + i) = -1$. Nhưng $(1 + i) \circ 1 + (1 + i) \circ i = 1 + i + (-1 + i) = 2i$.
:::

::: figure fig:frbg-near-field {fig=a15-frbg-near-field width=0.8}
Các tích $a \circ b$ trong gần trường có chín phần tử, với $a, b \ne 0$. Hàng cho $a$ và cột cho $b$. Bốn cột đầu ứng với các bình phương. Trong 24 ô được tô màu, tích này khác với tích $ab$ trong trường $\mathbb{F}_9$.
:::

## Các nhóm 2-bắc cầu chính xác

Một nhóm $G$ tác động lên một tập $X$ có ít nhất hai phần tử được gọi là 2-bắc cầu chính xác nếu nó có tính chất sau. Với mọi $x_1 \ne x_2$ và $y_1 \ne y_2$ trong $X$, có đúng một $g \in G$ với $gx_1 = y_1$ và $gx_2 = y_2$ (@def:prim-multiply-transitive). Nếu $X$ hữu hạn và có $n$ phần tử, thì $|G| = n(n - 1)$.

::: theorem thm:frbg-sharply (Gần trường và nhóm 2-bắc cầu chính xác) {lean="none: Mathlib không có các gần trường và cũng không có các nhóm Frobenius"}

1. Cho $K$ là một gần trường, hữu hạn hoặc vô hạn. Các ánh xạ $x \mapsto x \circ a + b$ với $a, b \in K$ và $a \ne 0$ tạo thành một nhóm. Nhóm này 2-bắc cầu chính xác trên $K$.
2. Cho $G$ là một nhóm hữu hạn 2-bắc cầu chính xác trên một tập $X$. Khi đó có một gần trường $K$ và một song ánh từ $X$ đến $K$ biến $G$ thành nhóm trong 1.
:::

*Kế hoạch của chứng minh phần 2.* Nhóm con ổn định $H$ của một điểm là một phần bù Frobenius, và hạt nhân $N$ di chuyển các điểm như một phép cộng. Vì $H$ bắc cầu trên các điểm còn lại, mọi phần tử của $N \setminus \{1\}$ liên hợp với nhau, và suy ra $N$ là abel. Vậy $X$ trở thành một nhóm abel. Phép nhân đến từ $H$: ta chọn một điểm $e$ cố định và đặt tên cho mỗi phần tử của $H$ theo điểm mà nó gửi $e$ tới.

::: proof
*Phần 1.* Với $a \ne 0$, ánh xạ $x \mapsto x \circ a$ là song ánh, vì nó là một phép nhân phải trong nhóm $K \setminus \{0\}$, và nó gửi 0 tới 0. Vậy mọi ánh xạ đang xét là các hoán vị của $K$. Theo luật phân phối,
$$
(x \circ a + b) \circ c + d = x \circ (a \circ c) + (b \circ c + d) .
$$
Vậy tập các ánh xạ này đóng dưới phép hợp thành. Nó chứa ánh xạ đồng nhất $x \circ 1 + 0$. Nghịch đảo của $x \mapsto x \circ a + b$ được cho bởi $a \circ c = 1$ và $d = -(b \circ c)$. Do đó các ánh xạ này tạo thành một nhóm.

Cho $x_1 \ne x_2$ và $y_1 \ne y_2$. Hai phương trình $x_i \circ a + b = y_i$ cho $(x_1 - x_2) \circ a = y_1 - y_2$. Phương trình này có đúng một nghiệm $a$ trong nhóm $K \setminus \{0\}$. Khi đó $b = y_1 - x_1 \circ a$, và cả hai phương trình đúng với cặp này.

*Phần 2, hai điểm.* Nếu $|X| = 2$, thì $|G| = 2$, và $G$ gồm hai hoán vị của $X$. Đó là các ánh xạ $x \mapsto x$ và $x \mapsto x + 1$ của $\mathbb{F}_2$.

*Phần 2, hạt nhân.* Bây giờ cho $n = |X| \ge 3$. Chọn một điểm của $X$ và gọi nó là 0. Cho $H$ là nhóm con ổn định của nó. Nhóm $G$ bắc cầu, $|H| = n - 1 > 1$ và $|G : H| = n > 1$. Chỉ phần tử đơn vị giữ cố định hai điểm. Theo @prop:frbg-descriptions, $G$ là một nhóm Frobenius với phần bù $H$. Bước này dùng định lý của Frobenius, nên nó dùng việc $G$ hữu hạn. Cho $N$ là hạt nhân. Không có phần tử khác 1 nào của $N$ có điểm bất động, và $|N| = |G : H| = n$. Vậy với mỗi $x \in X$, có đúng một $n_x \in N$ với $n_x0 = x$.

Với $h \in H$, ta có $hn_xh^{-1}0 = hn_x0 = hx$, nên
$$
hn_xh^{-1} = n_{hx} .
$$ {#eq:frbg-kernel-action}
Nhóm $H$ bắc cầu trên $X \setminus \{0\}$, vì $G$ là 2-bắc cầu. Vậy mọi phần tử của $N \setminus \{1\}$ liên hợp với nhau dưới $H$, và chúng có cùng cấp. Cấp này là một số nguyên tố $p$, vì một phần tử khác 1 luôn có một lũy thừa có cấp nguyên tố. Do đó $N$ là một $p$-nhóm, và $Z(N) \ne 1$ theo @prop:act-p-group-center. Phép liên hợp bởi $H$ biến tâm này thành chính nó, nên nó chứa mọi phần tử của $N$. Vậy $N$ là abel, và $n$ là một lũy thừa của $p$.

*Phần 2, phép cộng.* Với $x, y \in X$, định nghĩa $x + y$ bởi $n_{x+y} = n_xn_y$. Khi đó $(X, +)$ là một nhóm đẳng cấu với $N$, phần tử không của nó là 0, và $n_b(x) = n_bn_x0 = x + b$. Theo @eq:frbg-kernel-action, mỗi $h \in H$ thỏa mãn $h(x + y) = hx + hy$.

*Phần 2, phép nhân.* Chọn một điểm $e \ne 0$. Với mỗi $a \ne 0$, có đúng một $h_a \in H$ với $h_a(e) = a$. Định nghĩa
$$
x \circ a = h_a(x) \quad \text{với } a \ne 0, \qquad x \circ 0 = 0 .
$$
Luật phân phối phải được thỏa mãn, vì $h_a$ cộng tính. Cho $a, b \ne 0$. Khi đó $h_bh_a(e) = h_b(a) = a \circ b$, và điểm này khác 0. Vậy $h_bh_a = h_{a \circ b}$. Vì thế ánh xạ $a \mapsto h_a$ là một song ánh từ $X \setminus \{0\}$ đến $H$ và đảo ngược thứ tự của các tích. Vậy $X \setminus \{0\}$ là một nhóm dưới $\circ$, với phần tử đơn vị $e$. Ta đã chứng minh rằng $X$ là một gần trường $K$.

*Phần 2, nhóm.* Mỗi $g \in G$ có dạng $g = n_bh_a$ với $b \in X$ và $a \ne 0$, vì $G = NH$. Đó là ánh xạ $x \mapsto h_a(x) + b = x \circ a + b$. Vậy $G$ là nhóm trong Phần 1.
:::

Chứng minh cho thấy nhiều hơn thế. Số phần tử của một gần trường hữu hạn là một lũy thừa của một số nguyên tố. Nhóm $K \setminus \{0\}$ đẳng cấu với $H$, qua ánh xạ $a \mapsto h_a^{-1}$. Theo @thm:frbg-complement-sylow, các nhóm con Sylow của nó là cyclic hoặc quaternion suy rộng.

Với $G_1$ ta được trường $\mathbb{F}_9$, và với $G_2$ ta được gần trường của @ex:frbg-near-field-nine. Trên chín điểm còn gần trường nào khác không? Theo định lý, $H$ là một nhóm gồm tám ma trận $2 \times 2$ khả nghịch trên $\mathbb{F}_3$, và nó là nhóm cyclic hoặc nhóm quaternion. Nhóm $\mathrm{GL}_2(3)$ có cấp 48, và các 2-nhóm con Sylow của nó có cấp 16. Một trong số đó gồm 16 ánh xạ $a \mapsto ba$ và $a \mapsto ba^3$ của $\mathbb{F}_9$ với $b \ne 0$. Ánh xạ $a \mapsto ba^3$ có cấp 2 nếu $b$ là bình phương, và có cấp 4 nếu không. Vậy chỉ các ánh xạ dạng $a \mapsto ba$ mới có thể có cấp 8, và có đúng một nhóm con cyclic cấp 8. Một nhóm quaternion chỉ có một phần tử cấp 2 và không có phần tử nào cấp 8. Vậy nó gồm các ánh xạ $a \mapsto ba$ với $b$ là bình phương và các ánh xạ $a \mapsto ba^3$ với $b$ không là bình phương. Vì các nhóm con Sylow liên hợp với nhau, có đúng hai nhóm 2-bắc cầu chính xác trên chín điểm, sai khác một cách đặt lại tên các điểm.

## Mọi gần trường hữu hạn

Dickson tìm ra một cách dựng tổng quát vào năm 1905 [@dickson1905]. Nó tổng quát hóa @ex:frbg-dickson. Cho $q$ là một lũy thừa của một số nguyên tố và $n \ge 1$, và giả sử

1. mỗi ước nguyên tố của $n$ là ước của $q - 1$,
2. nếu 4 là ước của $n$, thì 4 là ước của $q - 1$.

Khi đó có thể thay đổi phép nhân của $\mathbb{F}_{q^n}$ bằng các lũy thừa của tự đẳng cấu $a \mapsto a^q$ để được một gần trường. Với $n = 1$, không có gì thay đổi. Với $n = 2$, các điều kiện nói rằng $q$ lẻ, và ta được các gần trường của @ex:frbg-dickson.

Zassenhaus chứng minh rằng đó là gần như tất cả [@zassenhaus1935]. Ta phát biểu định lý của ông mà không chứng minh. Mỗi gần trường hữu hạn đến từ cách dựng của Dickson, với đúng bảy ngoại lệ. Chúng có các cấp
$$
5^2, \quad 7^2, \quad 11^2, \quad 11^2, \quad 23^2, \quad 29^2, \quad 59^2 .
$$

Ta đã gặp một ngoại lệ. Theo @ex:frbg-sl25, nhóm $\mathbb{F}_{11}^2 \rtimes \mathrm{SL}_2(5)$ là 2-bắc cầu chính xác trên 121 điểm, và nhóm nhân của gần trường ứng với nó không giải được. Ngoại lệ có 25 phần tử ứng với nhóm $\mathrm{SL}_2(3)$ (@exr:frbg-sl23).

## Các nhóm vô hạn

Phần 1 của định lý đúng cho các gần trường vô hạn. Phần 2 cần trường hợp hữu hạn, vì nó dùng hạt nhân. Mỗi nhóm 2-bắc cầu chính xác vô hạn có phải cũng là nhóm của một gần trường không? Một nhóm như thế sẽ có một nhóm con chuẩn tắc abel khác 1, đó là nhóm các ánh xạ $x \mapsto x + b$. Rips, Segev và Tent dựng được một nhóm 2-bắc cầu chính xác không có nhóm con chuẩn tắc abel nào khác 1 [@rips2017]. Vậy câu trả lời là không.

::: check chk:frbg-near-fields
1. Tính $(1 + i) \circ (1 - i)$ và $(1 - i) \circ (1 + i)$ trong gần trường có chín phần tử.
2. Có nhóm 2-bắc cầu chính xác nào trên một tập có 15 điểm không?
3. Chứng minh rằng $a \circ (-1) = -a$ trong mỗi gần trường hữu hạn.
:::
