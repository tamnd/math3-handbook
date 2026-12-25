---
title: "Các hệ quả"
source: content/T8-diophantine-approximation/05-gelfond-schneider/07-dgsc-consequences.md
source_hash: "db3733b1"
translator: agent
reviewed_by: ""
---

Số $\log2/\log3$ có siêu việt không? Đây trông như một câu hỏi về hai số chưa biết. Nhưng thương này là một số mũ: $3^{\log2/\log3} = 2$. Nếu số mũ này là số đại số vô tỉ, thì giá trị $2$ sẽ siêu việt.

::: corollary cor:dgsc-quotient (Thương của các lôgarit) {lean="none: it rests on the theorem of this chapter"}
Cho $\lambda_1$ và $\lambda_2$ là các số phức sao cho $e^{\lambda_1}$ và $e^{\lambda_2}$ là số đại số, và cho $\lambda_2 \neq 0$. Khi đó $\lambda_1/\lambda_2$ hữu tỉ hoặc siêu việt.
:::

::: proof
Đặt $\beta = \lambda_1/\lambda_2$, và giả sử thương này là số đại số vô tỉ. Theo @prop:dgsc-logarithms, số $e^{\beta\lambda_2} = e^{\lambda_1}$ siêu việt. Điều này mâu thuẫn với giả thiết.
:::

::: example ex:dgsc-log-quotients (Lôgarit của các số nguyên)
Số $\log2/\log3 = 0.63092\ldots$ là vô tỉ. Nếu nó bằng $p/q$ với các số nguyên dương, thì $2^q = 3^p$, trái với sự phân tích duy nhất. Lập luận này là sơ cấp, nhưng nó không nói gì về các số đại số bậc cao hơn. Theo @cor:dgsc-quotient, số này siêu việt. Tương tự, $\log_{10}2 = 0.30102\ldots$ siêu việt. Thương $\log8/\log4 = \frac32$ là hữu tỉ.

Bây giờ lấy $\lambda_1 = \log2$ và $\lambda_2 = i\pi$. Thương này không phải là số thực, nên nó không hữu tỉ, và nó siêu việt. Vậy $\log2/\pi$ cũng siêu việt.
:::

::: example ex:dgsc-x-to-x (Một phương trình có nghiệm siêu việt)
Hàm $x^x$ tăng khi $x \geq 1$, và $x^x = 2$ có một nghiệm ở đó, $x = 1.55961\ldots$. Giả sử nghiệm này là một phân số tối giản $p/q$. Khi đó $p^p = 2^qq^p$, nên mỗi ước nguyên tố của $q$ là ước của $p$. Do đó $q = 1$ và $p^p = 2$, điều này không thể xảy ra. Nếu $x$ là số đại số vô tỉ, thì $x^x$ sẽ siêu việt. Vậy $x$ siêu việt.
:::

## Góc

::: corollary cor:dgsc-triangle (Các góc của một tam giác) {lean="none: it rests on the theorem of this chapter"}
Cho một tam giác có độ dài ba cạnh là số đại số. Với mỗi góc $\theta$ của tam giác, tính bằng radian, $\theta/\pi$ hữu tỉ hoặc siêu việt.
:::

::: proof
Gọi $u$ và $v$ là hai cạnh kề góc này, và gọi $w$ là cạnh đối. Theo định lý côsin, $\cos\theta = (u^2 + v^2 - w^2)/(2uv)$. Đây là số đại số. Vậy $\sin\theta$ là số đại số, vì $\sin^2\theta = 1 - \cos^2\theta$. Do đó $e^{i\theta} = \cos\theta + i\sin\theta$ là số đại số. Bây giờ áp dụng @cor:dgsc-quotient cho $\lambda_1 = i\theta$ và $\lambda_2 = i\pi$.
:::

Trong tam giác có các cạnh $3$, $4$, $5$, góc nhỏ nhất có $\theta/\pi = 0.20483\ldots$. Trong các tam giác có cạnh nguyên, chỉ các góc $60$, $90$ và $120$ độ là bội hữu tỉ của $\pi$ (@exr:dgsc-integer-triangle). Vậy ở đây $\theta/\pi$ siêu việt. Nói cách khác, số đo của góc này tính bằng độ là một số siêu việt.

::: pitfall pit:dgsc-products (Chỉ các thương)
Định lý không nói gì về $\log2 \cdot \log3$ hoặc về $2^{\log3}$. Trong số thứ nhất, hai lôgarit không lập thành một thương. Trong số thứ hai, số mũ $\log3$ siêu việt. Định lý cũng không nói gì về các tổng như $2^{\sqrt2} + 2^{\sqrt3}$, vì tổng của hai số siêu việt có thể là số đại số.
:::

Còn ba lôgarit thì sao? Giả sử $\log2$, $\log3$ và $\log5$ thỏa mãn $\beta_1\log2 + \beta_2\log3 + \beta_3\log5 = 0$ với các số đại số $\beta_i$ không cùng bằng không. Với hai lôgarit, @cor:dgsc-quotient trả lời câu hỏi. Với nhiều lôgarit hơn, phương pháp của chương này không đủ, và Chương 6 có định lý Baker.

::: check chk:dgsc-consequences
1. Số $\log_49$ có siêu việt không? Còn $\log_927$ thì sao?
2. Chứng tỏ rằng $e^{\pi\sqrt3}$ siêu việt.
3. Một tam giác có các cạnh $1$, $1$, $\sqrt2$. Trường hợp nào của @cor:dgsc-triangle xảy ra?
:::
