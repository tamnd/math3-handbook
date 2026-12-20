---
title: Quan hệ chia hết trong một miền nguyên
source: content/A4-rings/04-factorization-domains/01-ufd-divisibility.md
source_hash: "bc09a948"
translator: agent
reviewed_by: ""
---

Trong chương này $R$ luôn là một [[integral-domain|miền nguyên]]: một vành giao hoán với $1 \neq 0$ và không có ước của không. Luật giản ước của @prop:idom-cancellation đúng: nếu $ab = ac$ và $a \neq 0$, thì $b = c$. Ta dùng nó liên tục.

## Ước và iđêan

Với $a$ và $b$ thuộc $R$, ta nói $b$ [[divides|chia hết]] $a$, và viết $b \mid a$, khi $a = bc$ với một $c$ nào đó thuộc $R$. Đây là định nghĩa của F1 cho các số nguyên, với $R$ thay cho $\mathbb{Z}$. Mọi phần tử khả nghịch đều chia hết mọi phần tử, vì $a = u(u^{-1}a)$. Các phần tử chia hết $1$ đúng là các phần tử khả nghịch.

Quan hệ chia hết là một phát biểu về các [[principal-ideal|iđêan chính]]. Nhắc lại rằng $(a) = \{ra : r \in R\}$ là tập các bội của $a$.

::: proposition prop:ufd-divides-ideal (Quan hệ chia hết như quan hệ bao hàm của các iđêan)
Với $a$ và $b$ thuộc $R$, $b \mid a$ khi và chỉ khi $(a) \subseteq (b)$.
:::

::: proof
Nếu $a = bc$, thì mỗi bội $ra = (rc)b$ của $a$ là một bội của $b$, nên $(a) \subseteq (b)$. Ngược lại, nếu $(a) \subseteq (b)$, thì $a \in (b)$, nên $a = cb$ với một $c$ nào đó.
:::

::: lean prop:ufd-divides-ideal
:::

Vậy một ước cho một iđêan lớn hơn. Trong $\mathbb{Z}$, $2 \mid 6$ và $(6) \subseteq (2)$: các bội của 6 nằm trong các bội của 2. Thoạt nhìn chiều bao hàm có vẻ ngược, nên hãy đọc nó là “$(6)$ là một tập nhỏ hơn”.

## Phần tử liên kết

::: definition def:ufd-associates (Phần tử liên kết)
Hai phần tử $a$ và $b$ của $R$ là **liên kết**, viết $a \sim b$, khi $a = ub$ với một phần tử khả nghịch $u$ của $R$.
:::

::: lean def:ufd-associates
:::

Quan hệ $\sim$ là một quan hệ tương đương, vì các phần tử khả nghịch tạo thành một nhóm. Các phần tử liên kết chia hết lẫn nhau: $a = ub$ và $b = u^{-1}a$.

::: proposition prop:ufd-associates-ideal (Phần tử liên kết và iđêan)
Với $a$ và $b$ thuộc một miền nguyên $R$, các điều sau tương đương: $a \sim b$; $a \mid b$ và $b \mid a$; $(a) = (b)$.
:::

::: proof
Ta đã chứng minh rằng các phần tử liên kết chia hết lẫn nhau, và theo @prop:ufd-divides-ideal điều kiện thứ hai và thứ ba là như nhau. Giả sử $a = bc$ và $b = ad$. Khi đó $a = adc$. Nếu $a = 0$, thì $b = ad = 0$ và $a = 1 \cdot b$. Nếu $a \neq 0$, luật giản ước cho $dc = 1$, nên $c$ khả nghịch và $a \sim b$.
:::

::: lean prop:ufd-associates-ideal
:::

Chứng minh dùng luật giản ước. Trong một vành có ước của không, hai phần tử sinh của cùng một iđêan không nhất thiết liên kết, nhưng các vành như vậy không xuất hiện trong chương này.

::: example ex:ufd-associates (Phần tử liên kết trong ba vành)
1. Trong $\mathbb{Z}$ các phần tử khả nghịch là $\pm 1$, nên các phần tử liên kết của $n$ là $n$ và $-n$. Mỗi lớp khác không có đúng một phần tử dương.
2. Trong $F[x]$ trên một trường $F$, các phần tử khả nghịch là các hằng số khác không (A2, Chương 5). Vậy các phần tử liên kết của $f$ là các tích $cf$ với $c \neq 0$. Mỗi lớp khác không có đúng một phần tử đơn khởi.
3. Trong $\mathbb{Z}[i]$ các phần tử khả nghịch là $1$, $i$, $-1$ và $-i$ (@prop:idom-units-norm). Vậy $z$ có bốn phần tử liên kết $z$, $iz$, $-z$ và $-iz$. Phép nhân với $i$ quay mặt phẳng một phần tư vòng, nên bốn phần tử liên kết tạo thành một hình vuông quanh $0$ (@fig:ufd-associates). Đúng một trong số chúng nằm trong góc phần tư $\operatorname{Re} z > 0$, $\operatorname{Im} z \geq 0$.
:::

::: figure fig:ufd-associates {fig=a4-ufd-associates width=0.75}
Bốn phần tử liên kết của $3 + 2i$ trong $\mathbb{Z}[i]$: $3 + 2i$, $i(3 + 2i) = -2 + 3i$, $-3 - 2i$ và $2 - 3i$. Chúng là các đỉnh của một hình vuông tâm $0$. Góc phần tư được tô đậm chứa đúng một phần tử liên kết của mỗi số nguyên Gauss khác không.
:::

Trong mỗi vành này, ta chọn một dạng chuẩn cho mỗi lớp các phần tử liên kết: số nguyên dương, đa thức đơn khởi, số nguyên Gauss trong góc phần tư được tô đậm. Khi đó một phát biểu như “phân tích là duy nhất sai khác các phần tử liên kết” trở thành “phân tích thành các dạng chuẩn là duy nhất, sai khác một phần tử khả nghịch đứng trước”.

## Ước chung lớn nhất

::: definition def:ufd-gcd (Ước chung lớn nhất)
Cho $a$ và $b$ là các phần tử của $R$. Một phần tử $d$ của $R$ là một **ước chung lớn nhất** của $a$ và $b$ khi $d \mid a$ và $d \mid b$, và mọi ước chung $c$ của $a$ và $b$ đều chia hết $d$.
:::

::: lean def:ufd-gcd
:::

“Lớn nhất” ở đây có nghĩa là “lớn nhất theo quan hệ chia hết”, không phải “lớn nhất về độ lớn”. Nếu $d$ và $d'$ đều là ước chung lớn nhất, thì $d \mid d'$ và $d' \mid d$, nên $d \sim d'$ theo @prop:ufd-associates-ideal. Vậy một ước chung lớn nhất là duy nhất sai khác các phần tử liên kết, và ta viết $\gcd(a, b)$ cho một ước bất kỳ trong số đó. Trong $\mathbb{Z}$, $\gcd(12, 18)$ là $6$ hoặc $-6$, và F1 chọn số dương.

Định nghĩa không nói rằng ước chung lớn nhất tồn tại, và trong một số miền nguyên nó không tồn tại.

::: example ex:ufd-no-gcd (Hai phần tử không có ước chung lớn nhất)
Trong $\mathbb{Z}[\sqrt{-5}]$ cho $a = 6$ và $b = 2(1 + \sqrt{-5})$. Cả $2$ và $1 + \sqrt{-5}$ đều chia hết $a$ và $b$, vì $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Giả sử $d$ là một ước chung lớn nhất của $a$ và $b$. Ta dùng chuẩn $N(x + y\sqrt{-5}) = x^2 + 5y^2$, là hàm có tính nhân (@prop:idom-norm-multiplicative).

- $d$ chia hết $6$ và $2 + 2\sqrt{-5}$, nên $N(d)$ chia hết $N(6) = 36$ và $N(2 + 2\sqrt{-5}) = 24$. Vậy $N(d)$ chia hết 12.
- $2 \mid d$ và $(1 + \sqrt{-5}) \mid d$, nên $4 \mid N(d)$ và $6 \mid N(d)$. Vậy 12 chia hết $N(d)$.

Do đó $N(d) = 12$. Nhưng $x^2 + 5y^2 = 12$ không có nghiệm nguyên: $y = 0$ cho $x^2 = 12$, $y = \pm 1$ cho $x^2 = 7$, và $\lvert y \rvert \geq 2$ cho chuẩn ít nhất là 20. Vậy $6$ và $2 + 2\sqrt{-5}$ không có ước chung lớn nhất.
:::

Các mục sau chỉ ra rằng ước chung lớn nhất tồn tại trong các vành tốt của chương này, và trong một miền iđêan chính chúng thỏa mãn đẳng thức Bézout.

::: check chk:ufd-divisibility
1. Liệt kê các phần tử liên kết của $2 - i$ trong $\mathbb{Z}[i]$, và tìm phần tử nằm trong góc phần tư $\operatorname{Re} z > 0$, $\operatorname{Im} z \geq 0$.
2. $1 + i$ có chia hết $3 + 5i$ trong $\mathbb{Z}[i]$ không? $2 + i$ có chia hết nó không?
3. Trong $\mathbb{Q}[x]$, những phần tử nào liên kết với $2x^2 - 4$? Phần tử nào là đơn khởi?
4. Chứng minh rằng $(1 + i) = (1 - i)$ như các iđêan của $\mathbb{Z}[i]$.
:::
