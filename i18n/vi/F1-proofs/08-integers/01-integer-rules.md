---
title: Các số nguyên
source: content/F1-proofs/08-integers/01-integer-rules.md
source_hash: "62bdbe50"
translator: agent
reviewed_by: ""
---

Trong tập số tự nhiên, bạn cộng và nhân được, nhưng không phải lúc nào cũng trừ được: $3 - 5$ không phải là số tự nhiên. Một nhiệt kế chỉ $-4$ độ và một tài khoản ngân hàng đang nợ 30 euro cần các số nhỏ hơn 0. Vì thế ta thêm các số âm $-1, -2, -3, \dots$ vào $\mathbb{N}$, và ta được các số nguyên. Bạn đã tính toán với chúng từ hồi đi học. Trong mục này, ta viết ra các quy tắc mà bạn đã dùng, và ta lấy chúng làm điểm xuất phát cho các chứng minh của chương này và chương sau.

## Các quy tắc số học

::: definition def:integers (Các số nguyên)
Các **số nguyên** là các số $\dots, -3, -2, -1, 0, 1, 2, 3, \dots$, và $\mathbb{Z}$ là tập hợp của chúng. Với mọi $a, b, c \in \mathbb{Z}$, tổng $a + b$ và tích $ab$ là các số nguyên, và các quy tắc sau được thỏa mãn.

1. Thứ tự không quan trọng: $a + b = b + a$ và $ab = ba$.
2. Dấu ngoặc không quan trọng: $(a + b) + c = a + (b + c)$ và $(ab)c = a(bc)$.
3. Phép nhân phân phối với phép cộng: $a(b + c) = ab + ac$.
4. Số không và số một: $a + 0 = a$ và $a \cdot 1 = a$, và $0 \neq 1$.
5. Số đối: có một số nguyên $-a$ với $a + (-a) = 0$.
:::

::: lean def:integers
:::

Chữ $\mathbb{Z}$ lấy từ từ tiếng Đức “Zahlen”, nghĩa là các số. Ta viết $a - b$ thay cho $a + (-b)$. Các số tự nhiên $0, 1, 2, \dots$ là các số nguyên không âm, nên $\mathbb{N} \subseteq \mathbb{Z}$.

Năm quy tắc này không phải riêng của số nguyên. Các số hữu tỉ và các số thực cũng tuân theo chúng. Vì vậy các quy tắc này không thể chứng minh một sự kiện đúng với số nguyên nhưng sai với số hữu tỉ, chẳng hạn “không có số nào nằm giữa 0 và 1”. Để làm điều đó, ta cần các quy tắc về thứ tự ở dưới đây. Trước hết ta thấy rằng năm quy tắc đã đủ để chứng minh những sự kiện mà bạn vẫn dùng mà không chứng minh.

::: proposition prop:int-arith-rules (Các hệ quả đầu tiên)
Với mọi số nguyên $a$ và $b$:

1. $a \cdot 0 = 0$;
2. số đối là duy nhất: nếu $a + x = 0$ thì $x = -a$;
3. $(-1) a = -a$ và $-(-a) = a$;
4. $(-a)(-b) = ab$.
:::

::: proof
1. Theo quy tắc 4 và quy tắc 3, $a \cdot 0 = a (0 + 0) = a \cdot 0 + a \cdot 0$. Cộng $-(a \cdot 0)$ vào hai vế. Vế trái trở thành 0, và vế phải trở thành $a \cdot 0$, theo các quy tắc 2, 5 và 4. Vậy $0 = a \cdot 0$.
2. Giả sử $a + x = 0$. Cộng $-a$ vào hai vế: $(-a) + (a + x) = (-a) + 0$. Theo các quy tắc 2, 1 và 5, vế trái là $((-a) + a) + x = 0 + x = x$, và vế phải là $-a$. Vậy $x = -a$.
3. Ta có $a + (-1)a = 1 \cdot a + (-1) a = (1 + (-1)) a = 0 \cdot a = 0$, theo quy tắc 3 và phần 1. Theo phần 2, $(-1)a = -a$. Ngoài ra $(-a) + a = 0$, nên theo phần 2 với $-a$ thay cho $a$, số nguyên $a$ là số đối của $-a$, tức là $-(-a) = a$.
4. Theo phần 3 và các quy tắc 1 và 2, $(-a)(-b) = (-1)a(-1)b = (-1)(-1)ab$. Theo phần 3, $(-1)(-1) = -(-1) = 1$. Vậy $(-a)(-b) = ab$.
:::

::: lean prop:int-arith-rules
:::

Phần 4 là quy tắc “âm nhân âm thành dương” khiến nhiều học sinh băn khoăn. Ở đây nó không phải là một quy ước. Nó suy ra từ luật phân phối: nếu $(-1)(-1)$ không bằng 1, thì $a(b + c) = ab + ac$ sẽ sai với một số số nguyên nào đó.

## Các quy tắc thứ tự

Bây giờ ta thêm vào điều làm cho số nguyên khác với số hữu tỉ. Ta nói một số nguyên $a$ là dương khi $a \geq 1$ theo thứ tự mà bạn đã biết, và tập các số nguyên dương là $\{1, 2, 3, \dots\}$.

::: definition def:int-order (Thứ tự của các số nguyên)
Các số nguyên dương là các số tự nhiên $1, 2, 3, \dots$. Chúng tuân theo các quy tắc sau.

6. Tổng và tích của hai số nguyên dương là số dương.
7. Với mỗi số nguyên $a$, đúng một trong ba điều sau xảy ra: $a$ dương, $a = 0$, hoặc $-a$ dương.
8. Mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất (@thm:well-ordering).

Ta viết $a < b$ khi $b - a$ dương, và $a \leq b$ khi $a < b$ hoặc $a = b$.
:::

::: lean def:int-order
:::

Quy tắc 8 là nguyên lý sắp thứ tự tốt ở Chương 7. Các số hữu tỉ tuân theo các quy tắc 6 và 7, với các số hữu tỉ dương thay cho các số nguyên dương, nhưng không tuân theo quy tắc 8: tập các số hữu tỉ dương không có phần tử nhỏ nhất (@fig:least-element). Các quy tắc 1 đến 8 cùng nhau mô tả các số nguyên, và ta không dùng sự kiện nào khác về chúng. Chương 11 xây dựng các số nguyên từ các số tự nhiên và chứng minh các quy tắc này. Mọi quy tắc về bất đẳng thức mà bạn biết đều suy ra từ 6 và 7. Sau đây là những quy tắc ta cần, cùng với chứng minh của hai trong số đó.

::: proposition prop:int-order-rules (Các quy tắc về bất đẳng thức)
Với mọi số nguyên $a$, $b$ và $c$:

1. nếu $a < b$ và $b < c$ thì $a < c$;
2. nếu $a < b$ thì $a + c < b + c$;
3. nếu $a < b$ và $c > 0$ thì $ac < bc$;
4. nếu $a < b$ và $c < 0$ thì $ac > bc$;
5. nếu $a \neq 0$ thì $a^2 > 0$; đặc biệt $1 = 1^2 > 0$.
:::

::: proof
Ta chứng minh các phần 3 và 5. Các phần còn lại có chứng minh cùng kiểu, và @exr:int-order-proofs yêu cầu bạn làm chúng.

*Phần 3.* Các số $b - a$ và $c$ đều dương, nên theo quy tắc 6, tích của chúng $(b - a) c = bc - ac$ là số dương. Tức là $ac < bc$.

*Phần 5.* Theo quy tắc 7, hoặc $a$ dương, hoặc $-a$ dương. Trong trường hợp thứ nhất, $a^2 = a \cdot a$ dương theo quy tắc 6. Trong trường hợp thứ hai, $a^2 = (-a)(-a)$ theo @prop:int-arith-rules, và số này dương theo quy tắc 6.
:::

::: lean prop:int-order-rules
:::

Phần 4 là quy tắc bạn phải đổi chiều bất đẳng thức khi nhân với một số âm: $2 < 3$, nhưng $(-1) \cdot 2 > (-1) \cdot 3$, tức là $-2 > -3$.

## Giá trị tuyệt đối

Giá trị tuyệt đối của một số nguyên $a$ là $\lvert a \rvert = a$ nếu $a \geq 0$ và $\lvert a \rvert = -a$ nếu $a < 0$. Vậy $\lvert 7 \rvert = 7$, $\lvert -7 \rvert = 7$ và $\lvert 0 \rvert = 0$. Giá trị tuyệt đối không bao giờ âm, và $\lvert ab \rvert = \lvert a \rvert \lvert b \rvert$: hãy kiểm tra bốn trường hợp về dấu của $a$ và $b$. Với $a \neq 0$, ta có $\lvert a \rvert \geq 1$, vì $\lvert a \rvert$ là một số nguyên dương.

Giá trị tuyệt đối là khoảng cách từ $a$ đến 0 trên trục số, và $\lvert a - b \rvert$ là khoảng cách từ $a$ đến $b$.

::: proposition prop:int-no-zero-divisors (Không có ước của không)
Cho $a$ và $b$ là các số nguyên.

1. Nếu $ab = 0$ thì $a = 0$ hoặc $b = 0$.
2. Nếu $ab = ac$ và $a \neq 0$ thì $b = c$.
:::

::: proof
1. Ta chứng minh mệnh đề phản đảo. Giả sử $a \neq 0$ và $b \neq 0$. Khi đó $\lvert a \rvert$ và $\lvert b \rvert$ dương, nên $\lvert ab \rvert = \lvert a \rvert \lvert b \rvert$ dương theo quy tắc 6. Vì $\lvert 0 \rvert = 0$ không dương, nên $ab \neq 0$.
2. Từ $ab = ac$ ta được $a(b - c) = ab - ac = 0$. Vì $a \neq 0$, phần 1 cho $b - c = 0$, tức là $b = c$.
:::

::: lean prop:int-no-zero-divisors
:::

Phần 2 là quy tắc giản ước. Nhờ nó, bạn giải được $3x = 12$ bằng cách “chia cho 3”, dù nói chung các số nguyên không có phép chia. Không có giả thiết $a \neq 0$ thì quy tắc sai: $0 \cdot 2 = 0 \cdot 5$, nhưng $2 \neq 5$.

::: example ex:int-between (Không có số nguyên nào nằm giữa 0 và 1)
Ta chứng minh rằng không có số nguyên $n$ nào với $0 < n < 1$. Một số $n$ như vậy sẽ dương, do đó là một số tự nhiên với $n \geq 1$, mâu thuẫn với $n < 1$. Chứng minh này dùng nghĩa của từ “dương” trong @def:int-order: các số nguyên dương là các số tự nhiên từ 1 trở đi. Từ đó suy ra rằng với mỗi số nguyên $a$, không có số nguyên nào nằm thực sự giữa $a$ và $a + 1$: nếu $a < n < a + 1$ thì $0 < n - a < 1$.

Khẳng định tương tự là sai với số hữu tỉ. Số $\frac12$ nằm giữa 0 và 1. Vì vậy không có chứng minh nào chỉ dùng các quy tắc 1 đến 7 chứng minh được nó, vì các quy tắc 1 đến 7 cũng đúng với số hữu tỉ.
:::

::: pitfall pit:int-negative-factor
Một lỗi hay gặp là nhân một bất đẳng thức với một số mà bạn không biết dấu. Từ $a < b$, bạn không thể kết luận $ac < bc$ trừ khi bạn biết $c > 0$. Chẳng hạn, $1 < 2$ nhưng $1 \cdot (-3) > 2 \cdot (-3)$. Trong một chứng minh, trước khi nhân hai vế của một bất đẳng thức với $c$, hãy viết ra vì sao $c$ dương, hoặc chia thành các trường hợp $c > 0$, $c = 0$ và $c < 0$.
:::

::: check chk:div-integers
1. Quy tắc nào trong các quy tắc 1 đến 8 không đúng với các số tự nhiên? Quy tắc nào không đúng với các số hữu tỉ?
2. Hãy dùng các quy tắc để chứng minh rằng $(a + b)^2 = a^2 + 2ab + b^2$ với mọi số nguyên $a$ và $b$. Hãy gọi tên từng quy tắc mà bạn dùng.
3. Hãy chứng minh rằng nếu $a \leq b$ và $c \leq d$ thì $a + c \leq b + d$.
:::
