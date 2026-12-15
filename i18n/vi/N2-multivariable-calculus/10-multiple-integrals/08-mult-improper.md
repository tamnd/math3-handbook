---
title: Tích phân suy rộng và tích phân Lebesgue
source: content/N2-multivariable-calculus/10-multiple-integrals/08-mult-improper.md
source_hash: "2aeeb753"
translator: agent
reviewed_by: ""
---

Tích phân của chương này cần một hàm bị chặn trên một tập bị chặn. Như trong N1 (@def:improper-integral), ta có thể đi xa hơn nhờ giới hạn. Ta chỉ làm điều này cho các hàm không âm, khi nó an toàn, và chỉ trình bày ngắn gọn.

## Tích phân suy rộng

Cho $f \ge 0$ liên tục trên $\mathbb{R}^2$. Các tích phân của $f$ trên các hình vuông $Q_a = [-a, a]^2$ tăng theo $a$. Nếu chúng bị chặn, chúng có giới hạn khi $a \to \infty$, và ta định nghĩa
$$ \iint_{\mathbb{R}^2} f \, dA = \lim_{a \to \infty} \iint_{Q_a} f \, dA . $$
Các hình tròn cho cùng giới hạn. Hình tròn $D_a$ bán kính $a$ tâm tại gốc tọa độ nằm trong $Q_a$, và $Q_a$ nằm trong $D_{a\sqrt2}$. Vì $f \ge 0$,
$$ \iint_{D_a} f \, dA \le \iint_{Q_a} f \, dA \le \iint_{D_{a\sqrt2}} f \, dA , $$
nên các tích phân trên các hình tròn và trên các hình vuông có cùng giới hạn, hoặc cả hai cùng dần tới vô cùng. Cùng lập luận đó đúng với hai họ miền tăng bất kỳ phủ kín mặt phẳng, mà mỗi miền nằm trong một thành viên của họ kia.

::: example ex:mult-gaussian (Hàm Gauss trên mặt phẳng)
Cho $f(x, y) = e^{-x^2 - y^2} = e^{-x^2} e^{-y^2}$. Trên hình vuông $Q_a$, @ex:mult-product cho
$$ \iint_{Q_a} e^{-x^2 - y^2} \, dA = \Big( \int_{-a}^a e^{-x^2} \, dx \Big)^2 \to \big( \sqrt{\pi} \big)^2 = \pi , $$
theo tích phân Gauss của N1 (@thm:gaussian-integral). Vậy $\iint_{\mathbb{R}^2} e^{-x^2 - y^2} \, dA = \pi$. Chương 11 tính cùng tích phân này trên các hình tròn $D_a$ trong tọa độ cực, nơi việc tính dễ dàng, và do đó cho một chứng minh thứ hai rằng $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$.
:::

Cũng các giới hạn đó xử lý được một hàm không bị chặn gần một điểm. Ví dụ, với $f(x, y) = (x^2 + y^2)^{-p/2}$ trên hình tròn đơn vị bỏ đi gốc tọa độ, ta khoét đi một hình tròn nhỏ $D_\varepsilon$ và cho $\varepsilon \to 0$. Chương 11 chứng minh rằng giới hạn hữu hạn khi và chỉ khi $p < 2$.

::: pitfall pit:mult-improper-sign
Với các hàm đổi dấu, giới hạn có thể phụ thuộc vào các miền ta dùng, và các tích phân lặp có thể khác nhau, như @pit:mult-fubini-unbounded đã cho thấy. Trường hợp an toàn là một hàm có giá trị tuyệt đối với tích phân suy rộng hữu hạn. Trong trường hợp đó, tích phân suy rộng của chính hàm không phụ thuộc vào các miền, và các tích phân lặp bằng nhau. Trong @pit:mult-fubini-unbounded, giá trị tuyệt đối có tích phân vô hạn gần gốc tọa độ.
:::

## Tích phân Lebesgue thay đổi những gì

Tích phân của chương này là tích phân Riemann nhiều biến. Nó đủ cho các hàm liên tục trên các miền có biên mỏng, và đủ cho tập này. Nhưng nó có những hạn chế quan trọng trong giải tích và trong xác suất, và tích phân Lebesgue loại bỏ chúng. Tập N6 Độ đo xây dựng tích phân đó. Dưới đây là những gì thay đổi.

::: remark rem:mult-lebesgue (Tích phân Lebesgue)
Lebesgue đo các tập bằng đếm được hộp thay vì hữu hạn hộp. Mỗi tập có độ đo không (@rem:mult-measure-zero) đều không đáng kể, nên hàm bằng 1 tại các điểm hữu tỉ của hình vuông có tích phân bằng 0. Nhiều tập hơn có thể tích, và nhiều hàm hơn khả tích. Hàm ở trên là một ví dụ: nó bị chặn, nhưng không liên tục tại điểm nào của hình vuông, nên theo tiêu chuẩn của @rem:mult-measure-zero nó không có tích phân theo nghĩa Riemann. Giới hạn hoạt động tốt: nếu $f_k \to f$ tại mỗi điểm và $|f_k| \le g$ với $\int g$ hữu hạn, thì $\int f_k \to \int f$. Các hàm không bị chặn và các tập không bị chặn không cần giới hạn riêng. Định lý Fubini đúng với mọi hàm khả tích trên $\mathbb{R}^{m+k}$, và định lý Tonelli cho phép mọi thứ tự với các hàm không âm. Mathlib dùng tích phân này. Ở đó, định lý Fubini là `MeasureTheory.integral_prod`, và việc đổi thứ tự là `MeasureTheory.integral_integral_swap`. Với các hàm liên tục trên các hộp, cả hai tích phân cho cùng một số, nên mọi phép tính của chương này vẫn đúng.
:::

::: check chk:mult-improper
1. Dùng $\iint_{\mathbb{R}^2} e^{-x^2 - y^2} \, dA = \pi$ để tìm $\iint_{\mathbb{R}^2} e^{-(x^2 + 4y^2)} \, dA$.
2. Chứng minh rằng $\iint_{[1,\infty)^2} \frac{dA}{x^2 y^2}$ hữu hạn và tìm giá trị của nó.
:::
