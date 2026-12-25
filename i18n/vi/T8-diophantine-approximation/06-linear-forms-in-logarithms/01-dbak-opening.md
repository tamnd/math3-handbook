---
title: "Các lũy thừa của 2 gần các lũy thừa của 3"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/01-dbak-opening.md
source_hash: "580e60f2"
translator: agent
reviewed_by: ""
---

Lũy thừa $2^{19} = 524288$ gần với $3^{12} = 531441$. Thương của chúng là $0.98654\ldots$. Thương $2^{84}/3^{53} = 0.99791\ldots$ gần $1$ hơn, và $2^{1054}/3^{665} = 0.999956\ldots$ còn gần hơn nữa. Một thương loại này không bao giờ bằng $1$, vì không có lũy thừa nào của $2$ với số mũ dương là một lũy thừa của $3$. Nó có thể đến gần $1$ đến mức nào?

Ta lấy lôgarit. Số $\Lambda = a\log2 - b\log3$ có thể nhỏ đến mức nào với các số nguyên dương $a$ và $b$? Ở gần $0$, các số $2^a/3^b - 1 = e^\Lambda - 1$ và $\Lambda$ gần như bằng nhau.

::: example ex:dbak-five-pairs (Năm cặp)
Với các cặp sau, $\Lambda$ nhỏ.

| $(a, b)$ | $\Lambda = a\log2 - b\log3$ | $b\,\lvert\Lambda\rvert$ |
| --- | --- | --- |
| $(8, 5)$ | $0.05211\ldots$ | $0.26$ |
| $(19, 12)$ | $-0.01355\ldots$ | $0.16$ |
| $(84, 53)$ | $-0.002088\ldots$ | $0.11$ |
| $(485, 306)$ | $0.001022\ldots$ | $0.31$ |
| $(1054, 665)$ | $-0.00004365\ldots$ | $0.029$ |

Các phân số $a/b$ là những phân số hội tụ của $\log3/\log2 = 1.58496\ldots$. Với mỗi phân số hội tụ, ta có $\lvert b\frac{\log3}{\log2} - a\rvert < \frac1b$ (@thm:cfr-error), nên $\lvert\Lambda\rvert < \frac{\log2}{b}$. Có vô hạn phân số hội tụ, vì $\log3/\log2$ vô tỉ.
:::

## Hai cận dưới

Cận dưới thứ nhất chỉ dùng việc $2^a - 3^b$ là một số nguyên khác $0$. Từ $\lvert2^a - 3^b\rvert \geq 1$ ta được $\lvert e^\Lambda - 1\rvert \geq 3^{-b}$, rồi $\lvert\Lambda\rvert > \frac12 3^{-b}$ (@exr:dbak-trivial). Cận này yếu: trong @fig:dbak-small-values, nó rơi xa khỏi các điểm ngay lập tức. Một cận có dạng $b^{-C}$ là một đường thẳng ở đó, và nó đi theo các điểm.

::: figure fig:dbak-small-values {fig=t8-dbak-small-values width=0.9}
Các giá trị $\lvert a\log2 - b\log3\rvert$ với $1 \leq b \leq 1000$, trong đó mỗi $b$ đi với $a$ tốt nhất, trên các trục lôgarit. Đường cong là $\frac12 3^{-b}$, và đường thẳng là $b^{-2}$. Các điểm lớn hơn là các cặp tốt nhất, chẳng hạn $(1054, 665)$. Trong phạm vi này, mọi điểm với $b \geq 3$ nằm phía trên đường thẳng. Định lý của chương này nói rằng một đường thẳng $b^{-C}$ nào đó có tính chất ấy với mọi $b \geq 2$.
:::

::: definition def:dbak-linear-form (Dạng tuyến tính của các lôgarit)
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số khác không. Với mỗi $i$, chọn một số phức $\log\alpha_i$ sao cho $e^{\log\alpha_i} = \alpha_i$, và cố định nó. Một **dạng tuyến tính của các lôgarit** là một số
$$ \Lambda = \beta_0 + \beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n $$ {#eq:dbak-linear-form}
với các số đại số $\beta_0, \dots, \beta_n$.
:::

Trong chương này, chữ $\Lambda$ luôn chỉ một số như vậy. Trong các chương khác, nó là một dàn. Các giá trị $\log\alpha_i$ là một phần của dữ kiện, vì $\log1$ cũng có thể là $2\pi i$. Với $\beta_0 = 0$ và các số nguyên $\beta_i = b_i$, ta có $e^\Lambda = \alpha_1^{b_1}\cdots\alpha_n^{b_n}$.

## Hai định lý

Khi nào $\Lambda$ bằng không? Có những hệ thức với hệ số hữu tỉ, chẳng hạn $\log4 - 2\log2 = 0$. Các hệ số đại số không cho thêm điều gì mới.

::: theorem thm:dbak-homogeneous (Baker) {lean="none: not in the pinned Mathlib"}
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số khác không với các lôgarit cố định. Giả sử $\log\alpha_1, \dots, \log\alpha_n$ độc lập tuyến tính trên $\mathbb{Q}$. Khi đó $n + 1$ số $1, \log\alpha_1, \dots, \log\alpha_n$ độc lập tuyến tính trên trường $\overline{\mathbb{Q}}$ của các số đại số.
:::

Đây là **định lý Baker**. Baker chứng minh nó trong một loạt bài báo vào các năm 1966 và 1967 [@baker1966; @baker1967; @baker1967b]. Nói riêng, $\beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n \neq 0$ với các số đại số $\beta_i$ không cùng bằng không. Với $n = 2$, đây là định lý của Gelfond và Schneider dưới dạng @cor:dgsc-quotient. Với $n = 1$, định lý nói rằng $\log\alpha$ siêu việt nếu nó khác $0$, và đây là kết quả của Lindemann (@cor:dlwt-functions). Chứng minh chiếm các Mục 6.3 đến 6.5.

::: example ex:dbak-three-logs (Ba lôgarit và số 1)
Các số $\log2$, $\log3$ và $\log5$ độc lập tuyến tính trên $\mathbb{Q}$. Sau khi nhân với một mẫu số, một hệ thức với hệ số hữu tỉ trở thành $2^a3^b5^c = 1$ với các số nguyên. Sự phân tích duy nhất ra thừa số nguyên tố cho $a = b = c = 0$. Theo @thm:dbak-homogeneous, số
$$ \sqrt2\log2 + \sqrt3\log3 + \sqrt[3]{5}\log5 = 5.63521\ldots $$
không phải là số đại số. Phương pháp của Chương 5 không xử lý được số này, vì nó có ba lôgarit.
:::

Định lý thứ hai cho biết một dạng khác không với hệ số nguyên cách $0$ bao xa. Ở đây ta chỉ phát biểu nó, và Mục 6.6 cho hằng số của nó.

::: theorem thm:dbak-quantitative (Dạng định lượng, phát biểu mà không chứng minh) {lean="none: not in the pinned Mathlib"}
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số khác không với các lôgarit cố định. Có một số $C > 0$ tính được, chỉ phụ thuộc vào các $\alpha_i$ và vào các lôgarit này, có tính chất sau. Cho $b_1, \dots, b_n$ là các số nguyên với $\lvert b_i\rvert \leq B$, trong đó $B \geq 2$, và cho $\Lambda = b_1\log\alpha_1 + \dots + b_n\log\alpha_n$. Nếu $\Lambda \neq 0$, thì
$$ \lvert\Lambda\rvert > B^{-C} . $$ {#eq:dbak-quantitative}
:::

Cận này là một lũy thừa của $B$, còn cận thứ nhất ở trên là hàm mũ của $B$. Đây là dạng tốt nhất có thể, nếu không kể giá trị của $C$, như các phân số hội tụ trong @ex:dbak-five-pairs cho thấy. Về chứng minh, xem [@bakerwustholz1993]. @rem:dbak-first-bound có một cận yếu hơn.

::: pitfall pit:dbak-branch (Các số độc lập, các lôgarit phụ thuộc)
Điều kiện đặt lên các lôgarit, không đặt lên các số $\alpha_i$. Cho $\alpha_1 = 2$ và $\alpha_2 = -2$, với $\log\alpha_1 = \log2$ và $\log\alpha_2 = \log2 + i\pi$. Ở đây $\alpha_1^2 = \alpha_2^2$, nhưng hai lôgarit độc lập tuyến tính trên $\mathbb{Q}$: phần ảo của một hệ thức cho thấy hệ số của $\log\alpha_2$ là $0$.
:::

::: check chk:dbak-opening
1. Tính $\Lambda$ với $(a, b) = (3, 2)$. Số $2^3/3^2$ nằm bên trái hay bên phải $1$?
2. Số $\log2 + \sqrt2\log3$ có phải là số đại số không? Bạn dùng những $\beta_i$ nào?
3. Nêu một số đại số $\alpha$ khác không và hai giá trị của $\log\alpha$ độc lập tuyến tính trên $\mathbb{Q}$.
:::
