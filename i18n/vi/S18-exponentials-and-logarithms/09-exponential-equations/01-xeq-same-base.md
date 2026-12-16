---
title: "Cùng một cơ số ở hai vế"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/01-xeq-same-base.md
source_hash: "96a98d37"
translator: agent
reviewed_by: ""
---

Một số phương trình mũ không cần công cụ mới nào. Phương trình $2^x = 32$ có nghiệm $x = 5$, vì $32 = 2^5$. Trong mục này ta biến ý tưởng đó thành một phương pháp và chứng minh rằng nó cho ta mọi nghiệm.

## Phương trình mũ

::: definition def:xeq-equation (Phương trình mũ)
Một **phương trình mũ** là một phương trình mà ẩn xuất hiện ở số mũ, như $2^x = 32$, $3 \cdot 2^x = 50$ hay $4^x - 6 \cdot 2^x + 8 = 0$.
:::

Phương trình $x^2 = 9$ không phải là phương trình mũ: ở đó ẩn là cơ số. Sự khác biệt này quan trọng. Phương trình $x^2 = 9$ có hai nghiệm, $3$ và $-3$. Phương trình $2^x = 8$ chỉ có một nghiệm, vì hàm số $x \mapsto 2^x$ là đơn ánh.

## So sánh các số mũ

::: proposition prop:xeq-compare (Hai lũy thừa bằng nhau của cùng một cơ số)
Cho $b > 0$ với $b \ne 1$. Với mọi số thực $s$ và $t$,
$$ b^s = b^t \quad \text{khi và chỉ khi} \quad s = t. $$
:::

::: proof
Nếu $s = t$ thì $b^s = b^t$. Ngược lại, với $b > 1$ hàm số $x \mapsto b^x$ là đơn ánh theo @thm:expf-shape, nên $b^s = b^t$ cho $s = t$. Với $0 < b < 1$ ta có $\frac{1}{b} > 1$ và $b^x = \left(\frac{1}{b}\right)^{-x}$. Vậy $b^s = b^t$ cho $\left(\frac{1}{b}\right)^{-s} = \left(\frac{1}{b}\right)^{-t}$, rồi $-s = -t$, và do đó $s = t$.
:::

Cơ số 1 bị loại ra vì một lý do chính đáng: $1^s = 1^t$ với mọi $s$ và $t$. Vậy phương pháp là thế này. Viết cả hai vế dưới dạng lũy thừa của cùng một cơ số $b \ne 1$, rồi cho các số mũ bằng nhau. Mỗi bước cho một phương trình tương đương, nên ta không mất nghiệm nào và cũng không thêm nghiệm nào.

::: example ex:xeq-four-eight
Giải $4^{x + 1} = 8^x$.

Cả 4 và 8 đều là lũy thừa của 2: $4 = 2^2$ và $8 = 2^3$. Theo quy tắc của lũy thừa,
$$ 4^{x + 1} = \left(2^2\right)^{x + 1} = 2^{2x + 2} \qquad \text{và} \qquad 8^x = \left(2^3\right)^x = 2^{3x}. $$
Vậy phương trình là $2^{2x + 2} = 2^{3x}$. Theo @prop:xeq-compare nó tương đương với $2x + 2 = 3x$, nên $x = 2$. Thử lại: $4^3 = 64$ và $8^2 = 64$. @fig:xeq-four-eight cho thấy hai đường cong.
:::

::: figure fig:xeq-four-eight {fig=s18-xeq-four-eight width=0.65}
Các đường cong $y = 4^{x + 1}$ và $y = 8^x$ cắt nhau tại một điểm, $(2, 64)$. Bên trái điểm đó đường cong thứ nhất cao hơn, và bên phải thì đường cong thứ hai cao hơn.
:::

::: example ex:xeq-roots
Giải (a) $9^x = \frac{1}{27}$ và (b) $25^x = 5\sqrt{5}$.

(a) $9^x = 3^{2x}$ và $\frac{1}{27} = 3^{-3}$. Vậy $2x = -3$ và $x = -\frac{3}{2}$.

(b) $25^x = 5^{2x}$ và $5\sqrt{5} = 5^1 \cdot 5^{1/2} = 5^{3/2}$, với một [[rational-exponent|số mũ hữu tỉ]] từ Chương 2. Vậy $2x = \frac{3}{2}$ và $x = \frac{3}{4}$.
:::

::: example ex:xeq-quadratic-exponent
Giải $2^{x^2 - 3x} = \frac{1}{4}$.

Viết $\frac{1}{4} = 2^{-2}$. Khi đó $x^2 - 3x = -2$, nên $x^2 - 3x + 2 = (x - 1)(x - 2) = 0$. Các nghiệm là $x = 1$ và $x = 2$. Ở đây phương trình mũ có hai nghiệm, vì số mũ $x^2 - 3x$ nhận giá trị $-2$ hai lần. @fig:xeq-quadratic-exponent cho thấy điều này.
:::

::: figure fig:xeq-quadratic-exponent {fig=s18-xeq-quadratic-exponent width=0.65}
Đường cong $y = 2^{x^2 - 3x}$ và đường thẳng $y = \frac{1}{4}$. Chúng cắt nhau tại $x = 1$ và $x = 2$. Điểm thấp nhất của đường cong ở $x = \frac{3}{2}$, với độ cao $2^{-9/4} \approx 0.21$.
:::

::: pitfall pit:xeq-different-bases (Số mũ của những cơ số khác nhau)
Lan giải $4^{x + 1} = 8^x$ như sau: “Hai vế bằng nhau, nên các số mũ bằng nhau: $x + 1 = x$. Điều này sai, nên phương trình vô nghiệm.” Nhưng @prop:xeq-compare cần cùng một cơ số ở hai vế. Các cơ số 4 và 8 khác nhau, và $4^3 = 8^2$ cho thấy những số mũ khác nhau vẫn có thể cho những lũy thừa bằng nhau. Trước hết hãy viết cả hai vế với cơ số 2, như trong @ex:xeq-four-eight.
:::

## Tích và tổng của các lũy thừa

Các quy tắc tính lũy thừa thường đưa một phương trình về dạng $b^s = b^t$.

::: example ex:xeq-product
Giải $2^x \cdot 4^{x - 1} = 32$.

Vế trái là $2^x \cdot 2^{2x - 2} = 2^{3x - 2}$, theo quy tắc của tích. Vế phải là $2^5$. Vậy $3x - 2 = 5$ và $x = \frac{7}{3}$.
:::

::: example ex:xeq-common-factor
Giải $3^{x + 2} + 3^x = 90$.

Ở đây vế trái là một tổng các lũy thừa, và quy tắc của tích không áp dụng cho một tổng. Nhưng $3^{x + 2} = 9 \cdot 3^x$, nên vế trái là $9 \cdot 3^x + 3^x = 10 \cdot 3^x$. Phương trình trở thành $10 \cdot 3^x = 90$, nên $3^x = 9 = 3^2$ và $x = 2$.
:::

Không phải phương trình nào cũng giải được bằng phương pháp này. Phương trình $2^x = 5$ hỏi số mũ biến 2 thành 5, và không có lũy thừa đơn giản nào của 2 bằng 5. Theo @thm:expf-range có đúng một nghiệm, nằm giữa 2 và 3. Mục tiếp theo đặt tên cho nó.

::: check chk:xeq-same-base
1. Giải $5^{2x - 1} = 125$ và $\left(\frac{1}{2}\right)^x = 16$.
2. Giải $27^x = 9^{x + 2}$.
3. Giải $3^{x^2} = 81$.
4. Giải $2^{x + 3} - 2^x = 56$.
:::
