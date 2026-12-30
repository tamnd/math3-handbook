---
title: "Bài toán thứ bảy của Hilbert"
source: content/T8-diophantine-approximation/05-gelfond-schneider/01-dgsc-opening.md
source_hash: "4243d5c0"
translator: agent
reviewed_by: ""
---

Số $2^{\sqrt2} = 2.66514\ldots$ có phải là số đại số không? Hàm $2^x$ có giá trị đại số tại mọi phân số. Tại $x = p/q$, giá trị là một nghiệm của $y^q - 2^p$. Điểm $\sqrt2$ cũng là số đại số, nhưng ta không nghĩ ra đa thức nào cho $2^{\sqrt2}$. @fig:dgsc-power cho thấy đồ thị.

Năm 1900, Hilbert đưa câu hỏi này vào danh sách các bài toán của ông. **Bài toán thứ bảy của Hilbert** yêu cầu chứng minh rằng $\alpha^\beta$ siêu việt, hoặc ít nhất là vô tỉ, nếu $\alpha \neq 0, 1$ là số đại số và $\beta$ là số đại số vô tỉ. Ông nêu $2^{\sqrt2}$ và $e^\pi$ làm ví dụ [@hilbert1902b]. Người ta kể rằng trong một bài giảng vào khoảng năm 1920, ông vẫn cho rằng bài toán này khó hơn giả thuyết Riemann [@reid1970]. Thứ tự thực tế lại khác: $2^{\sqrt2}$ được giải quyết vào năm 1930, và trường hợp tổng quát vào năm 1934.

## Định lý

Một lũy thừa với số mũ phức có nhiều giá trị. Cho $\alpha \neq 0$. Một giá trị của $\alpha^\beta$ là một số $e^{\beta\lambda}$, trong đó $\lambda$ là một số phức với $e^\lambda = \alpha$. Mỗi số $\lambda$ như vậy là một giá trị của $\log\alpha$, và hai giá trị như vậy hơn kém nhau một bội của $2\pi i$. Với $\alpha > 0$, ta viết $\log\alpha$ cho giá trị thực, trừ khi ta nói khác đi.

::: theorem thm:dgsc-main (Định lý Gelfond-Schneider) {lean="none: not in Mathlib; the integral formulas and Siegel's lemma are there"}
Cho $\alpha$ và $\beta$ là các số đại số với $\alpha \neq 0, 1$ và $\beta \notin \mathbb{Q}$. Khi đó mọi giá trị của $\alpha^\beta$ đều siêu việt.
:::

Đây là **định lý Gelfond-Schneider**. Các trường hợp loại trừ là cần thiết. Với $\alpha = 0$, không có lôgarit nào. Giá trị $1^\beta = e^{\beta \cdot 0} = 1$ là số đại số. Với $\beta = p/q$ hữu tỉ, mỗi giá trị $w$ của $\alpha^\beta$ thỏa mãn $w^q = \alpha^p$. Chứng minh chiếm phần còn lại của chương cho đến hết @sec:dgsc-proof. Nó làm việc với lôgarit $\lambda$ chứ không phải với $\alpha$, và nó chỉ cần $\lambda \neq 0$.

::: proposition prop:dgsc-logarithms (Cách phát biểu với lôgarit) {lean="none: a restatement of a theorem that is not in Mathlib"}
@thm:dgsc-main tương đương với phát biểu sau. Cho $\lambda \neq 0$ là một số phức sao cho $e^\lambda$ là số đại số, và cho $\beta$ là một số đại số không hữu tỉ. Khi đó $e^{\beta\lambda}$ siêu việt.
:::

::: proof
Giả sử phát biểu này đúng, và cho $\alpha \neq 0, 1$. Mỗi giá trị $\lambda$ của $\log\alpha$ khác không, vì $e^0 = 1 \neq \alpha$. Vậy mỗi giá trị $e^{\beta\lambda}$ của $\alpha^\beta$ siêu việt.

Bây giờ giả sử @thm:dgsc-main đúng, và cho $\lambda$ và $\beta$ như trong phát biểu. Nếu $e^\lambda \neq 1$, thì $e^{\beta\lambda}$ là một giá trị của $\alpha^\beta$ với $\alpha = e^\lambda$, và định lý áp dụng được. Nếu $e^\lambda = 1$, thì $\lambda = 2\pi ik$ với một số nguyên $k \neq 0$. Số $e^{\beta\pi i}$ là một giá trị của $(-1)^\beta$, nên nó siêu việt. Ta có
$$ e^{\beta\lambda} = \bigl(e^{\beta\pi i}\bigr)^{2k} . $$
Nếu số này là số đại số, thì nghịch đảo của nó cũng vậy, và $e^{\beta\pi i}$ là một nghiệm của $x^{2\lvert k\rvert} - c$ với một số đại số $c$. Khi đó nghiệm này là số đại số (@prop:aclo-qbar-closed), mâu thuẫn.
:::

Cách phát biểu với lôgarit chứa thêm một trường hợp. Cơ số có thể là $\alpha = 1$ nếu ta lấy một lôgarit khác $0$, chẳng hạn $\lambda = 2\pi i$. Vậy $e^{2\pi i\sqrt2}$ siêu việt. Số này là một giá trị của $1^{\sqrt2}$.

::: example ex:dgsc-first-values (Ba số)
Số $2^{\sqrt2}$ siêu việt, với $\alpha = 2$ và $\beta = \sqrt2$. Số $\sqrt2^{\sqrt2} = 1.63252\ldots$ là căn bậc hai của nó, và số này siêu việt vì cùng lý do. Với $e^\pi$, lấy $\lambda = i\pi$ và $\beta = -i$. Khi đó $e^\lambda = -1$ và $\beta\lambda = \pi$, nên $e^\pi = 23.14069\ldots$ là một giá trị của $(-1)^{-i}$. Số mũ $-i$ đại số và không hữu tỉ, nên $e^\pi$ siêu việt.
:::

## Vì sao các tích phân của Chương 4 không giúp được

Viết $2^{\sqrt2} = e^{\sqrt2\log2}$. Định lý Lindemann-Weierstrass cần một số mũ đại số. Nhưng $\log2$ siêu việt, và $\sqrt2\log2$ cũng vậy (@cor:dlwt-functions). Như @pit:dlwt-exponent đã nói, ở đây định lý đó không cho biết gì.

Ta có thể sửa lại chứng minh không? Tích phân Hermite @eq:dliu-hermite-identity cho các giá trị $F(\alpha_k)$ của một đa thức tại các số mũ. Chúng chỉ là số đại số khi các số mũ là số đại số. Với số mũ $\sqrt2\log2$, ta sẽ được các đa thức của số chưa biết $\log2$, và không bất đẳng thức nào cho số đại số áp dụng được cho chúng.

Ý tưởng mới là nhìn vào hai hàm chứ không phải vào một số. Giả sử $\gamma = 2^{\sqrt2}$ là số đại số. Khi đó các hàm $x$ và $2^x$ có giá trị đại số tại *mọi* điểm $s + t\sqrt2$ với $s$ và $t$ nguyên, vì $2^{s + t\sqrt2} = 2^s\gamma^t$. Vậy một đa thức của $x$ và $2^x$ có giá trị đại số tại nhiều điểm. Ta chứng tỏ rằng như vậy là quá nhiều. Một hàm như thế thì nhỏ nếu nó có nhiều không điểm, còn một số đại số khác không thì không thể quá nhỏ. Ý tưởng này có hai phiên bản. Schneider dùng $x$ và $\alpha^x$ tại các điểm $s + t\beta$. Ta làm điều đó trong @sec:dgsc-real cho các số thực. Gelfond dùng $\alpha^x$ và $\alpha^{\beta x}$ tại các số nguyên, cùng với các đạo hàm. Chứng minh ấy, trong @sec:dgsc-gelfond và @sec:dgsc-proof, cho toàn bộ định lý.

Cả hai chứng minh cần một cận dưới cho các số đại số. Chứng minh của Gelfond còn cần các nghiệm nguyên nhỏ của những phương trình tuyến tính.

::: check chk:dgsc-opening
1. Những số nào là giá trị của $1^{\sqrt2}$, và số nào trong số đó là số đại số?
2. Số $(\sqrt3)^{1/\sqrt3}$ có siêu việt không? Còn $8^{\log_23}$ thì sao?
3. Số $i^{\sqrt[3]{2}}$ có siêu việt với mọi giá trị của lũy thừa này không?
:::
