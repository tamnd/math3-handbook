---
title: "Các trường ảo có phép chia"
source: content/T2-algebraic-number-theory/08-quadratic-fields/03-qfld-norm-euclidean.md
source_hash: "dd028431"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}[i]$ ta chia có dư, và từ đó suy ra phân tích duy nhất. Với những trường bậc hai nào thì cách làm này cũng dùng được? Trong một trường ảo, các số nguyên là một dàn trong mặt phẳng, và câu hỏi trở thành một câu hỏi về các đĩa.

## Các phần tử khả nghịch

Với $d < 0$ có ít phần tử khả nghịch. Một phần tử khả nghịch có chuẩn $1$, nên nó nằm trên đường tròn đơn vị. Các số nguyên của trường trên đường tròn đơn vị là các số $(x + y\sqrt d)/2$ với $x^2 + \lvert d \rvert y^2 = 4$. Phương trình này có $6$ nghiệm với $d = -3$ và $4$ nghiệm với $d = -4$. Với mọi $d < 0$ khác ta có $\lvert d \rvert > 4$, nên $y = 0$, và các phần tử khả nghịch là $1$ và $-1$. Tất cả các phần tử khả nghịch này là các căn của đơn vị trong @ex:nfld-quadratic-units. Các trường thực có vô hạn phần tử khả nghịch (@sec:qfld-real).

## Phép chia theo chuẩn

::: definition def:qfld-norm-euclidean (Trường Euclid theo chuẩn)
Một trường bậc hai $K$ là một **trường Euclid theo chuẩn** nếu với mọi $\alpha, \beta \in \mathcal{O}_K$ mà $\beta \neq 0$ thì có $\kappa, \rho \in \mathcal{O}_K$ với $\alpha = \kappa\beta + \rho$ và $\lvert \operatorname{N}(\rho) \rvert < \lvert \operatorname{N}(\beta) \rvert$.
:::

::: lean def:qfld-norm-euclidean
:::

Ta chia cho $\beta$. Điều kiện nói rằng mọi $\xi \in K$ có một số nguyên $\kappa$ của trường với $\lvert \operatorname{N}(\xi - \kappa) \rvert < 1$. Trong một trường Euclid theo chuẩn, mọi iđêan đều là iđêan chính, vì một phần tử khác không có $\lvert \operatorname{N} \rvert$ nhỏ nhất trong iđêan chia hết các phần tử còn lại.

Cho $d < 0$. Khi đó $\operatorname{N}(\xi - \kappa) = \lvert \xi - \kappa \rvert^2$ là bình phương của một khoảng cách trong mặt phẳng. Vậy $K$ là Euclid theo chuẩn khi và chỉ khi các đĩa đơn vị mở quanh các số nguyên của trường phủ mọi điểm của $K$. @fig:qfld-euclidean cho thấy một trường mà chúng phủ được và một trường mà chúng không phủ được.

::: figure fig:qfld-euclidean {fig=t2-qfld-euclidean width=0.95}
Các số nguyên của $\mathbb{Q}(\sqrt{-11})$ ở bên trái và của $\mathbb{Q}(\sqrt{-15})$ ở bên phải, với các đĩa đơn vị quanh chúng. Ở bên trái các đĩa phủ mặt phẳng. Ở bên phải còn lại những khe nhỏ, và điểm được đánh dấu của trường nằm trong một khe như vậy.
:::

::: theorem thm:qfld-norm-euclidean (Các trường ảo Euclid theo chuẩn) {lean="none: năm trường bậc hai ảo Euclid theo chuẩn cần một lập luận phủ cho mỗi trường và một phản ví dụ cho mọi trường khác, mà Mathlib không có"}
Một trường bậc hai ảo là Euclid theo chuẩn khi và chỉ khi biệt thức của nó là $-3$, $-4$, $-7$, $-8$ hoặc $-11$.
:::

::: proof
Các số nguyên của trường nằm trên các hàng ngang. Trên mỗi hàng chúng cách nhau $1$. Với $d = 4m$, các hàng cách nhau $\sqrt{\lvert m \rvert}$ và đứng thẳng ngay trên nhau. Với $d$ lẻ, các hàng cách nhau $\sqrt{\lvert d \rvert}/2$, và mỗi hàng bị dịch $1/2$ so với hàng kế tiếp.

*Các trường trong danh sách.* Cho $\xi \in K$. Hàng gần nhất cách $\xi$ nhiều nhất là nửa khoảng cách giữa hai hàng, và trên hàng này có một số nguyên $\kappa$ của trường với khoảng cách ngang nhiều nhất là $1/2$. Vậy $\lvert \xi - \kappa \rvert^2 \leq \frac14 + \frac{\lvert d \rvert}{16}$. Điều này đúng với $d$ lẻ và với $d = 4m$. Vế phải nhỏ hơn $1$ với $\lvert d \rvert < 12$, và điều đó bao gồm $-3, -4, -7, -8, -11$.

*Các biệt thức chẵn không có trong danh sách.* Cho $d = 4m$. Vì $m \equiv 2, 3 \pmod 4$ và $m \neq -1, -2$, ta có $m \leq -5$. Tâm $\xi = (1 + \sqrt m)/2$ của một hình chữ nhật có khoảng cách $\geq \frac12$ tới mọi cột và $\geq \frac12\sqrt{\lvert m \rvert}$ tới mọi hàng. Vậy $\operatorname{N}(\xi - \kappa) \geq (1 + \lvert m \rvert)/4 \geq 3/2$ với mọi số nguyên $\kappa$ của trường.

*Các biệt thức lẻ không có trong danh sách.* Cho $D = \lvert d \rvert$. Các biệt thức cơ bản lẻ nằm giữa $-12$ và $0$ là $-3, -7, -11$, nên $D \geq 15$. Lấy điểm
$$ \xi = \frac12 + \frac{D - 1}{4D}\sqrt d , \qquad \operatorname{Im}\xi = \frac{D - 1}{4\sqrt D} . $$ {#eq:qfld-center}
Nó có cùng khoảng cách $R$ tới $0$, tới $1$ và tới $(1 + \sqrt d)/2$, vì
$$ R^2 = \frac14 + \frac{(D - 1)^2}{16D} = \frac{(D + 1)^2}{16D} = \Bigl(\frac{\sqrt D}{2} - \frac{D - 1}{4\sqrt D}\Bigr)^2 . $$
Mọi số nguyên của trường trên hàng của $0$ có khoảng cách ngang ít nhất $\frac12$ tới $\xi$, nên khoảng cách của chúng ít nhất là $R$. Mọi hàng khác có khoảng cách dọc ít nhất $\frac{\sqrt D}{2} - \operatorname{Im}\xi = R$ tới $\xi$, hoặc một khoảng cách lớn hơn nếu ở phía dưới. Vậy mọi số nguyên của trường có khoảng cách ít nhất $R$ tới $\xi$. Bây giờ $R \geq 1$ có nghĩa là $D + 1 \geq 4\sqrt D$, hay $\sqrt D \geq 2 + \sqrt 3$, và điều này đúng với $D \geq 14$. Vậy $\operatorname{N}(\xi - \kappa) \geq 1$ với mọi $\kappa$.
:::

Với $d = -15$ ta được $R^2 = 256/240 = 16/15$. Các đĩa hụt điểm $\frac12 + \frac{7}{30}\sqrt{-15}$ một khoảng nhỏ (@fig:qfld-euclidean).

## Iđêan chính mà không có phép chia

Định lý chỉ nói về chuẩn. Liệu một hàm khác có đo được các số dư? Với $d = -19$ câu trả lời là không. Ta sẽ thấy trong @ex:qfld-class-numbers rằng trường này chỉ có các iđêan chính. Nhưng @exr:ufd-motzkin chứng tỏ, theo Motzkin [@motzkin1949], rằng vành của nó không có hàm Euclid thuộc bất cứ loại nào.

Trong các trường thực, chuẩn của $\xi - \kappa$ có thể nhỏ trong khi $\xi$ và $\kappa$ ở xa nhau, nên có nhiều trường có phép chia hơn. Có đúng $16$ trường bậc hai thực Euclid theo chuẩn, và ta phát biểu danh sách trong @exr:qfld-real-euclidean. Trường $\mathbb{Q}(\sqrt{14})$ không nằm trong số đó, nhưng Harper đã chứng minh rằng $\mathbb{Z}[\sqrt{14}]$ có một hàm Euclid khác [@harper2004].

::: check chk:qfld-norm-euclidean
1. Trong $\mathbb{Q}(\sqrt{-7})$, chia $5$ cho $1 + \sqrt{-7}$ với một số dư có chuẩn nhỏ hơn $8$.
2. Tìm một điểm của $\mathbb{Q}(\sqrt{-5})$ có khoảng cách theo chuẩn ít nhất $1$ tới mọi số nguyên của trường. @thm:qfld-norm-euclidean nói gì với $d = -20$?
3. Với $\mathbb{Z}[\sqrt{-3}]$, một vành nhỏ hơn $\mathcal{O}_K$, tìm một điểm của $K$ có khoảng cách theo chuẩn đúng bằng $1$ tới các phần tử gần nhất. Vì sao định lý không mâu thuẫn với điều này?
:::
