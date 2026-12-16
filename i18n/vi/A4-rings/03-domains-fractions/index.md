---
title: Miền nguyên và trường các thương
source: content/A4-rings/03-domains-fractions/index.md
source_hash: "f11f9f55"
translator: agent
reviewed_by: ""
---

Trong các số nguyên, $6 = 2 \cdot 3$, và đây là cách duy nhất viết $6$ thành tích của hai số nguyên khác $\pm 1$, không kể thứ tự và dấu. Bây giờ thêm một căn bậc hai của $-5$ vào các số nguyên. Vành $\mathbb{Z}[\sqrt{-5}]$ gồm các số $a + b\sqrt{-5}$ với $a$ và $b$ nguyên có một tích thứ hai:
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
Vẽ $a + b\sqrt{-5}$ thành điểm $(a, b\sqrt 5)$ của mặt phẳng, như trong @fig:idom-opening. Bình phương khoảng cách từ $0$ là $a^2 + 5b^2$, và nó có tính nhân: bốn nhân tử nằm trên các đường tròn có bình phương bán kính $4$, $9$, $6$ và $6$, và $4 \cdot 9 = 6 \cdot 6 = 36$. Không có điểm nào nằm trên các đường tròn có bình phương bán kính $2$ hoặc $3$. Vậy không nhân tử nào trong bốn nhân tử tách được thêm nữa, và $6$ có hai phân tích khác nhau.

::: figure fig:idom-opening {fig=a4-idom-opening width=0.8}
Các số $a + b\sqrt{-5}$ dưới dạng các điểm $(a, b\sqrt 5)$, với các đường tròn tâm $0$ có bình phương bán kính $N = 1, 4, 5, 6, 9$. Các điểm được đánh dấu $2$, $3$, $1 + \sqrt{-5}$ và $1 - \sqrt{-5}$ nằm trên các đường tròn $N = 4$, $9$, $6$ và $6$. Không có điểm nào ở bình phương khoảng cách $2$, $3$, $7$ hoặc $8$.
:::

Vành $\mathbb{Z}[\sqrt{-5}]$ không có ước của không, giống như $\mathbb{Z}$. Các vành loại này là các miền nguyên, và chúng là chủ đề của chương này. Đó là các vành trong đó luật giản ước đúng, trong đó phân tích thành nhân tử có nghĩa, và chúng nằm bên trong một trường. Bình phương khoảng cách ở trên là chuẩn của một vành số nguyên bậc hai, công cụ chính cho phân tích thành nhân tử trong các vành này.

Chương này định nghĩa các miền nguyên và đưa ra các ví dụ đầu tiên, trong đó có các vành số nguyên bậc hai $\mathbb{Z}[\sqrt d]$. Sau đó chương nghiên cứu đặc số của một miền nguyên, là $0$ hoặc một số nguyên tố, và ánh xạ Frobenius $x \mapsto x^p$ ở đặc số $p$. Nửa sau dựng trường các thương của một miền nguyên, như các số hữu tỉ được dựng từ các số nguyên. Một tính chất phổ dụng làm cho trường này thành trường nhỏ nhất chứa miền nguyên đó. Mục cuối chỉ nghịch đảo một số phần tử, và cho các vành các thương như $\mathbb{Z}_{(p)}$.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một vành có phải là miền nguyên không, và dùng luật giản ước trong một miền nguyên;
- chứng minh rằng $\mathbb{Z}/n$ là một miền nguyên khi và chỉ khi $n$ là số nguyên tố, và một miền nguyên hữu hạn là một trường;
- tính toán trong $\mathbb{Z}[\sqrt d]$ bằng chuẩn, tìm các phần tử khả nghịch của nó, và liệt kê các phân tích của một phần tử của $\mathbb{Z}[\sqrt d]$ với $d < 0$;
- tìm đặc số của một vành, và chứng minh rằng đặc số của một miền nguyên là $0$ hoặc một số nguyên tố;
- dùng quy tắc $(a + b)^p = a^p + b^p$ ở đặc số $p$, và dùng ánh xạ Frobenius của một trường hữu hạn;
- dựng trường các thương của một miền nguyên, và tính toán trong $\mathbb{Q}(i)$ và trong $F(x)$;
- mở rộng một đồng cấu đơn ánh từ một miền nguyên vào một trường bằng tính chất phổ dụng;
- lập vành các thương $S^{-1}R$ với một tập nhân $S$, và tìm các phần tử khả nghịch và các iđêan của $\mathbb{Z}_{(p)}$.

## Kiến thức cần có

Từ Chương 1 bạn cần [[commutative-ring|vành giao hoán]], [[zero-divisor|ước của không]] và [[ring-unit|phần tử khả nghịch]], [[subring|vành con]], [[ring-homomorphism|đồng cấu vành]] và [[ideal|iđêan]]. Từ Chương 2 bạn cần [[quotient-ring|vành thương]], [[prime-ideal|iđêan nguyên tố]] và [[maximal-ideal|iđêan tối đại]], và trường $\mathbb{F}_9$ dựng bằng một [[adjoined-root|nghiệm ghép thêm]]. Từ A2, Chương 1 bạn cần [[characteristic]] và [[prime-field|trường nguyên tố]] của một trường. Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-relation|quan hệ tương đương]] và [[equivalence-class|lớp tương đương]] (Chương 6), [[binomial-coefficient|hệ số nhị thức]] (Chương 7), [[fermat-little-theorem|định lý Fermat nhỏ]] (Chương 9), và các số hữu tỉ như các lớp của các cặp số nguyên (Chương 11).
