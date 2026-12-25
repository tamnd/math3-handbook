---
title: "Dạng trên các số nguyên"
source: content/T5-local-fields/12-hasse-minkowski/08-lhmk-integral.md
source_hash: "63e3437c"
translator: agent
reviewed_by: ""
---

Định lý Hasse-Minkowski nói về các dạng trên một trường. Điều gì còn đúng với các số nguyên? Bây giờ “tại mỗi chỗ” có nghĩa là trên $\mathbb{R}$ và trên các vành $\mathbb{Z}_p$. Hai dạng có hệ số nguyên tương đương trên một vành $R$ nếu một ma trận khả nghịch với các hệ số trong $R$ biến dạng này thành dạng kia. Với các dạng hai biến, T2 có những ví dụ nhỏ nhất.

::: proposition prop:lhmk-genus-example (Tương đương tại mỗi chỗ nhưng không tương đương trên các số nguyên) {lean="none: chứng minh cần sự tương đương địa phương của các dạng trên các số nguyên p-adic, mà thư viện này chưa phát biểu"}
Các dạng
$$ f = x^2 + xy + 6y^2 \quad \text{và} \quad g = 2x^2 + xy + 3y^2 $$
tương đương trên $\mathbb{R}$ và trên $\mathbb{Z}_p$ với mỗi số nguyên tố $p$. Chúng tương đương trên $\mathbb{Q}$. Chúng không tương đương trên $\mathbb{Z}$.
:::

::: proof
Cả hai dạng có biệt thức $b^2 - 4ac = 1 - 24 = -23$ theo nghĩa của T2. Biệt thức này bằng $-4$ lần định thức.

*Trên $\mathbb{Z}$.* Dạng $f$ nhận giá trị $1$. Ta có $8g = (4x + y)^2 + 23y^2$. Nếu $g(x, y) = 1$ thì $y = 0$ và $16x^2 = 8$, và điều này không thể xảy ra. Vậy $g$ không nhận giá trị $1$, và hai dạng không tương đương.

*Trên $\mathbb{R}$.* Cả hai dạng xác định dương.

*Trên $\mathbb{Z}_p$.* Ta có $g(2, -1) = 8 - 2 + 3 = 9$ và $g(1, -1) = 2 - 1 + 3 = 4$. Với $p \neq 3$, đặt $e = (2, -1)$ và $u = 3$. Với $p = 3$, đặt $e = (1, -1)$ và $u = 2$. Trong cả hai trường hợp, $g(e) = u^2$ với $u$ là phần tử khả nghịch của $\mathbb{Z}_p$. Vì $e$ nguyên thủy, có một cơ sở $(e, e')$ của $\mathbb{Z}_p^2$ với định thức $1$. Cơ sở $(u^{-1}e, ue')$ cũng có định thức $1$. Trong cơ sở này, $g$ có dạng
$$ X^2 + \beta XY + \gamma Y^2 , \qquad \beta^2 - 4\gamma = -23 , \qquad \beta, \gamma \in \mathbb{Z}_p . $$
Bây giờ $\beta - 1$ thuộc $2\mathbb{Z}_p$: với $p$ lẻ, điều này không đòi hỏi gì, và với $p = 2$, số $\beta^2 = 4\gamma - 23$ là số lẻ. Ta thay $X$ bằng $X - \frac{\beta - 1}2Y$. Hệ số ở giữa mới là $1$. Biệt thức vẫn là $-23$, nên hệ số cuối là $6$. Đó là $f$.

*Trên $\mathbb{Q}$.* Điều này suy ra từ @thm:lhmk-equivalence. Ta cũng có thể thấy trực tiếp: $g\left(\frac12, -\frac12\right) = 1$. Vậy $g$ biểu diễn $1$ trên $\mathbb{Q}$, và lập luận với $u = 1$ và một cơ sở hữu tỉ dùng được.
:::

Vậy một dạng trên $\mathbb{Z}$ thuộc về hai tập hợp. Lớp của nó gồm các dạng tương đương với nó trên $\mathbb{Z}$. [[genus-of-forms|Giống]] của nó gồm các dạng tương đương với nó trên $\mathbb{R}$ và trên mỗi $\mathbb{Z}_p$. Trong T2, ta đã định nghĩa giống của một dạng hai biến bằng các đặc trưng (@def:qfld-genus). Với một biệt thức cơ bản $d$, hai định nghĩa là một: các đặc trưng cho biết một dạng biểu diễn những phần tử khả nghịch nào trên $\mathbb{Z}_p$ với các số nguyên tố $p \mid d$. Theo @thm:qfld-genus, có $2^{t - 1}$ giống khi $t$ là số các ước nguyên tố của $d$. Với $d = -23$, có một giống. T2 chỉ cho phép các phép đổi biến có định thức $1$, và khi đó giống này có ba lớp, là lớp của $f$, của $g$ và của $2x^2 - xy + 3y^2$. Phép đổi biến $y \mapsto -y$ biến $g$ thành dạng cuối cùng. Vậy với định nghĩa của ta, có hai lớp, là lớp của $f$ và lớp của $g$.

::: example ex:lhmk-genus-values (Giống cho biết gì về các giá trị)
Cho $p \neq 23$ là một số nguyên tố lẻ với $\left(\frac p{23}\right) = 1$. Khi đó $p$ là giá trị của $f$ hoặc của $g$ theo @cor:qfld-genus-primes. Không đồng dư thức nào cho biết đó là dạng nào. Các số nguyên tố đầu tiên như vậy là
$$ 3, 13, 29, 31, 41, 47, 59, 71, 73, 101 , $$
và trong số đó, chỉ có $59 = f(5, 2)$ và $101 = f(1, 4)$ là giá trị của $f$. Lý thuyết trường các lớp của T6 cho biết lý do: $f$ nhận giá trị $p$ khi và chỉ khi $x^3 - x - 1$ có ba nghiệm modulo $p$.
:::

Trên $\mathbb{Q}$, hai dạng này là một, và mỗi số nguyên tố như vậy là một giá trị của $f$ trên $\mathbb{Q}$. Không phải lúc nào ta cũng bỏ được mẫu số. Trong @lem:lhmk-davenport-cassels, chính điều kiện về các điểm gần cho phép làm việc này, và $f$ không thỏa mãn điều kiện ấy.

Định lý nói gì về các số nguyên? Có ba điều đáng nhớ.

- Một nghiệm trên $\mathbb{Q}$ trở thành một nghiệm trên $\mathbb{Z}$ sau khi nhân với một mẫu số chung. Vậy đối với câu hỏi về nghiệm, không có gì khác nhau.
- Nếu $Q$ biểu diễn $a$ trên $\mathbb{R}$ và trên mỗi $\mathbb{Z}_p$ thì có một dạng trong giống của $Q$ biểu diễn $a$ trên $\mathbb{Z}$. Ta phát biểu điều này mà không chứng minh. Nếu giống này chỉ có một lớp thì chính $Q$ biểu diễn $a$. Dạng $x^2 + y^2 + z^2$ thuộc trường hợp này.
- Một giống chỉ có hữu hạn lớp. Với các dạng không xác định có hạng ít nhất là $3$, thường chỉ có một lớp. Với các dạng xác định, số lớp tăng theo biệt thức và theo hạng.

::: pitfall pit:lhmk-genus (Ba kiểu tương đương)
Tương đương trên $\mathbb{Z}$ kéo theo tương đương trên mọi $\mathbb{Z}_p$ và $\mathbb{R}$, và điều này kéo theo tương đương trên $\mathbb{Q}$. Không thể đảo ngược phép kéo theo nào trong hai phép này. Các dạng $f$ và $g$ cho thấy điều này với phép thứ nhất. Với phép thứ hai, lấy $x^2 + y^2$ và $x^2 + 4y^2$. Chúng tương đương trên $\mathbb{Q}$, nhưng trên $\mathbb{Z}_2$, ma trận của dạng thứ nhất có định thức $1$ và ma trận của dạng thứ hai có định thức $4$.
:::

::: check chk:lhmk-integral
1. Chứng tỏ rằng $x^2 + 5y^2$ và $2x^2 + 2xy + 3y^2$ có cùng biệt thức. Chúng có tương đương trên $\mathbb{Q}$ không?
2. Tìm một vectơ hữu tỉ mà tại đó $x^2 + xy + 6y^2$ nhận giá trị $3$.
3. Phương trình $x^2 + xy + 6y^2 = 2$ có nghiệm trong $\mathbb{Z}_2$ không? Còn trong $\mathbb{Z}$ thì sao?
:::
