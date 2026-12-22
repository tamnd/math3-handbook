---
title: "Một nghiệm của $x^2 - x + 1$"
source: content/A7-commutative-algebra/05-integral-extensions/01-intx-opening.md
source_hash: "84fc7399"
translator: agent
reviewed_by: ""
---

A4 đã nghiên cứu các vành số nguyên bậc hai $\mathbb{Z}[\sqrt d]$ của @def:idom-quadratic-ring, với chuẩn $N(a + b\sqrt d) = a^2 - db^2$ của @def:idom-norm. Với $d = -3$, vành $\mathbb{Z}[\sqrt{-3}]$ có hai cách phân tích
$$ 4 = 2 \cdot 2 = (1 + \sqrt{-3})(1 - \sqrt{-3}) $$ {#eq:intx-four}
thành các phần tử bất khả quy, như A4, @sec:ufd-failure, đã chỉ ra. A4, @rem:idom-other-rings, đã gợi ý một vành tốt hơn. Đặt
$$ \omega = \frac{1 + \sqrt{-3}}{2} , \qquad \omega^2 = \frac{1 + 2\sqrt{-3} - 3}{4} = \omega - 1 . $$ {#eq:intx-omega}
Vậy $\omega$ là một nghiệm của $x^2 - x + 1$. A4 thì dùng nghiệm $(-1 + \sqrt{-3})/2 = \omega - 1$ của $x^2 + x + 1$, và cả hai cho cùng một vành.

## Vì sao $\omega$ hành xử như một số nguyên

Hệ thức $\omega^2 = \omega - 1$ cho phép ta viết lại mọi lũy thừa của $\omega$ dưới dạng $a + b\omega$ với $a$ và $b$ nguyên. Vậy vành $\mathbb{Z}[\omega]$ gồm các đa thức hệ số nguyên theo $\omega$ chính là tập các số này, một lưới trong mặt phẳng (@fig:intx-opening). Như một nhóm abel, nó được sinh bởi $1$ và $\omega$. Số liên hợp $\bar\omega = 1 - \omega$ thỏa $\omega + \bar\omega = 1$ và $\omega\bar\omega = 1$, nên
$$ N(a + b\omega) = (a + b\omega)(a + b\bar\omega) = a^2 + ab + b^2 $$
là một số nguyên. Trong $\mathbb{Z}[\omega]$, hai cách phân tích của @eq:intx-four trở thành một. Thật vậy, $1 + \sqrt{-3} = 2\omega$ và $1 - \sqrt{-3} = 2\bar\omega$, còn $\omega$ là phần tử khả nghịch với nghịch đảo $\bar\omega$. Vậy $(1 + \sqrt{-3})(1 - \sqrt{-3}) = 2 \cdot 2 \cdot \omega\bar\omega$ chính là cách phân tích $2 \cdot 2$, chỉ sai khác các phần tử khả nghịch. A4, @exr:ufd-eisenstein-integers, chỉ ra rằng $\mathbb{Z}[\omega]$ là một miền Euclid, nên nó có sự phân tích duy nhất.

Số $\tfrac12$ thì khác. Các lũy thừa $2^{-k}$ của nó có mẫu số ngày càng lớn, và nhóm con của $\mathbb{Q}$ do chúng sinh ra không hữu hạn sinh. Sự khác biệt nằm ở hệ số cao nhất. Số $\omega$ là nghiệm của một đa thức có hệ số cao nhất bằng $1$, còn $\tfrac12$ là nghiệm của $2x - 1$. Trong @sec:intx-closure, ta sẽ thấy rằng nó không là nghiệm của đa thức monic hệ số nguyên nào.

## Số nguyên của trường số

Một trường số là một mở rộng hữu hạn $K$ của $\mathbb{Q}$. Dedekind lấy làm số nguyên của trường này những số của $K$ là nghiệm của những đa thức monic có hệ số nguyên [@dedekind1871]. Trong $\mathbb{Q}(\sqrt{-3})$, đó là các số $a + b\omega$, chứ không chỉ các số $a + b\sqrt{-3}$. Trong $\mathbb{Q}(\sqrt{-5})$, đó là các số $a + b\sqrt{-5}$, và A4 đã chỉ ra rằng sự phân tích duy nhất không đúng ở đó. Các iđêan của Dedekind khôi phục nó cho mọi trường số, một chủ đề của Chương 10.

Chương này làm việc với một cặp vành bất kỳ $A \subseteq B$ thay cho $\mathbb{Z} \subseteq K$. Các vành đều giao hoán và có đơn vị $1$, như ở mọi nơi trong cuốn sách này. @sec:intx-integral định nghĩa các phần tử nguyên và chứng minh rằng chúng tạo thành một vành. @sec:intx-closure tìm bao đóng nguyên của $\mathbb{Z}$ trong mỗi trường bậc hai. @sec:intx-going-up và @sec:intx-going-down so sánh các iđêan nguyên tố của $B$ với các iđêan nguyên tố của $A$, và @sec:intx-gaussian đọc các kết quả cho $\mathbb{Z} \subset \mathbb{Z}[i]$. @sec:intx-finite dùng dạng vết để chứng minh rằng bao đóng nguyên của một miền Noether đóng nguyên trong một mở rộng tách được hữu hạn là một môđun hữu hạn.

::: check chk:intx-opening
1. Chứng minh rằng $\omega^3 = -1$, và viết $\omega^5$ dưới dạng $a + b\omega$.
2. Tìm một đa thức monic có hệ số nguyên nhận $(1 + \sqrt 5)/2$ làm nghiệm.
3. Viết $7$ thành tích của hai phần tử của $\mathbb{Z}[\omega]$ có chuẩn $7$.
:::
