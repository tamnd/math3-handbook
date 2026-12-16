---
title: "Lôgarit: một số mũ có tên riêng"
source: content/S18-exponentials-and-logarithms/07-logarithms/02-logd-definition.md
source_hash: "0307944c"
translator: agent
reviewed_by: ""
---

Số $x$ với $2^x = 10$ tồn tại và là duy nhất, theo @thm:logd-exists. Nó xứng đáng có một cái tên, vì ta không thể viết nó bằng căn và phân số. Tên của nó là lôgarit cơ số 2 của 10.

## Định nghĩa

::: definition def:logd-log (Lôgarit)
Cho $b > 0$ với $b \ne 1$, và cho $y > 0$. **Lôgarit** cơ số $b$ của $y$ là số thực duy nhất $x$ với $b^x = y$. Ta viết nó là $\log_b y$. Vậy
$$\log_b y = x \quad \text{nghĩa là} \quad b^x = y.$$
:::

Số $b$ là **cơ số của lôgarit**, cũng như nó là cơ số của lũy thừa. Bản thân lôgarit là một số mũ: $\log_b y$ là số mũ biến $b$ thành $y$. Đọc $\log_2 10$ là “lôgarit cơ số 2 của 10”, hoặc “log cơ số 2 của 10”.

@fig:logd-scales cho thấy định nghĩa dưới dạng hai thang số. Trên thang trên là các lũy thừa $2^x$. Trên thang dưới là các số mũ của chúng. Lôgarit cơ số 2 đọc một số trên thang trên và cho số nằm ngay dưới nó.

::: figure fig:logd-scales {fig=s18-logd-scales width=1}
Hai thang số. Thang trên cho các lũy thừa $\frac{1}{4}, \frac{1}{2}, 1, 2, 4, 8, 16$, và thang dưới cho các số mũ của chúng $-2, -1, 0, 1, 2, 3, 4$. Lôgarit cơ số 2 đi xuống: $\log_2 8 = 3$ và $\log_2 \frac{1}{4} = -2$. Số 10 nằm phía trên $\log_2 10 \approx 3.32$.
:::

::: example ex:logd-compute
Tính mỗi lôgarit. Trong mỗi trường hợp, hãy viết số đó dưới dạng một lũy thừa của cơ số.

(a) $\log_2 32 = 5$, vì $2^5 = 32$.

(b) $\log_3 \frac{1}{9} = -2$, vì $3^{-2} = \frac{1}{9}$.

(c) $\log_{10} 0.001 = -3$, vì $10^{-3} = 0.001$.

(d) $\log_4 8 = \frac{3}{2}$, vì $4^{3/2} = \left(\sqrt{4}\right)^3 = 8$.

(e) $\log_{1/2} 8 = -3$, vì $\left(\frac{1}{2}\right)^{-3} = 2^3 = 8$.

(f) $\log_5 \sqrt{5} = \frac{1}{2}$, vì $5^{1/2} = \sqrt{5}$.
:::

Lôgarit biến một câu nói về lũy thừa thành một câu nói về số mũ: $2^5 = 32$ nói cùng một điều với $\log_2 32 = 5$. Vì $b^0 = 1$ và $b^1 = b$, mọi cơ số đều cho $\log_b 1 = 0$ và $\log_b b = 1$.

## Hai quy tắc triệt tiêu nhau

Định nghĩa cho ngay hai quy tắc. Chúng nói rằng lũy thừa và lôgarit triệt tiêu nhau.

::: proposition prop:logd-cancel (Lũy thừa và lôgarit triệt tiêu nhau)
Cho $b > 0$ với $b \ne 1$.

(a) Với mọi $y > 0$, $b^{\log_b y} = y$.

(b) Với mọi số thực $x$, $\log_b b^x = x$.
:::

::: proof
(a) Theo @def:logd-log, $\log_b y$ là số mà lũy thừa với cơ số $b$ của nó bằng $y$. Vậy $b^{\log_b y} = y$.

(b) Số $b^x$ dương, nên lôgarit của nó tồn tại. Theo @def:logd-log, $\log_b b^x$ là số mũ duy nhất $t$ với $b^t = b^x$. Số $t = x$ có tính chất này, và theo @thm:logd-exists chỉ có một số như vậy. Vậy $\log_b b^x = x$.
:::

@fig:logd-machines cho thấy hai quy tắc như hai cỗ máy đặt nối tiếp nhau. Máy thứ nhất nâng $b$ lên lũy thừa bằng số đầu vào. Máy thứ hai lấy lôgarit cơ số $b$. Cùng nhau chúng trả lại số đầu vào, theo thứ tự nào cũng vậy.

::: figure fig:logd-machines {fig=s18-logd-machines width=1}
Lũy thừa và lôgarit triệt tiêu nhau. (a) Số đầu vào 3 đi vào máy “$2$ mũ”, và 8 đi ra; máy “$\log_2$” biến 8 trở lại thành 3. (b) Theo thứ tự kia, 10 trở thành $\log_2 10 \approx 3.32$, và $2^{3.32\ldots}$ lại bằng 10.
:::

::: example ex:logd-cancel
(a) $5^{\log_5 7} = 7$, theo phần (a).

(b) $\log_3 3^{\sqrt{2}} = \sqrt{2}$, theo phần (b).

(c) $\log_2 \sqrt[5]{2} = \log_2 2^{1/5} = \frac{1}{5}$.

(d) $\log_{10} 10^{2.5} = 2.5$. Ở đây $10^{2.5} = 316.2\ldots$, nên $\log_{10} 316.2 \approx 2.5$.
:::

## Lôgarit và phương trình

Với định nghĩa này, ta có thể giải mọi phương trình $b^x = y$ với $y > 0$ chỉ trong một dòng: $x = \log_b y$. Câu trả lời cho câu hỏi mở đầu là $x = \log_2 10 = 3.3219\ldots$

::: example ex:logd-solve
(a) Giải $2^x = 10$. Nghiệm là $x = \log_2 10$.

(b) Giải $\log_3 x = 4$. Theo định nghĩa, $x = 3^4 = 81$.

(c) Giải $\log_x 49 = 2$, với cơ số $x > 0$ và $x \ne 1$. Theo định nghĩa, $x^2 = 49$. Cơ số phải dương, nên $x = 7$.

(d) Giải $\log_2 (x - 1) = 3$. Theo định nghĩa, $x - 1 = 2^3 = 8$, nên $x = 9$. Thử lại: $\log_2 8 = 3$.
:::

::: pitfall pit:logd-divide
Một học sinh viết: “$\log_2 8 = 4$, vì $8 \div 2 = 4$.” Bạn ấy đọc lôgarit như một phép chia. Nhưng lôgarit hỏi cần bao nhiêu thừa số 2 để được 8, và $2 \cdot 2 \cdot 2 = 8$. Vậy $\log_2 8 = 3$. Tương tự, $\log_3 81 = 4$, không phải 27.
:::

::: pitfall pit:logd-no-log
Một học sinh viết: “$\log_2 0 = 0$ và $\log_2 (-8) = -3$.” Cả hai số đó đều không tồn tại. Không lũy thừa nào của 2 bằng 0, và không lũy thừa nào của 2 là số âm (@thm:logd-exists). Lôgarit $\log_b y$ chỉ tồn tại khi $y > 0$. Nhưng bản thân một lôgarit có thể âm, như $\log_2 \frac{1}{8} = -3$.
:::

::: check chk:logd-definition
1. Tính $\log_7 49$, $\log_2 \frac{1}{16}$, $\log_{10} 1$ và $\log_{27} 3$.
2. Viết $6^3 = 216$ dưới dạng lôgarit, và $\log_4 2 = \frac{1}{2}$ dưới dạng lũy thừa.
3. Rút gọn $7^{\log_7 12}$ và $\log_6 6^{-4}$.
4. Giải $\log_5 x = -1$ và $\log_x 16 = 4$.
:::
