---
title: Đặc số
source: content/A4-rings/03-domains-fractions/03-idom-characteristic.md
source_hash: "1a6e8ebe"
translator: agent
reviewed_by: ""
---

A2 đã định nghĩa [[characteristic]] của một trường là số nguyên dương nhỏ nhất $m$ với $m \cdot 1 = 0$, hoặc $0$ nếu không có $m$ nào như vậy (@def:fld-characteristic). A2 đã chứng minh rằng số này là $0$ hoặc một số nguyên tố (@prop:fld-char-prime). Cùng định nghĩa đó dùng được cho mọi vành. Mục này xem xét nó qua đồng cấu từ $\mathbb{Z}$, và chỉ ra rằng ở đây các miền nguyên hành xử giống các trường.

## Đồng cấu từ Z

Cho $R$ là một vành. Theo @prop:rng-from-z có đúng một đồng cấu vành $\chi : \mathbb{Z} \to R$, và nó gửi $m$ tới $m \cdot 1$. Hạt nhân của nó là một iđêan của $\mathbb{Z}$, nên nó là $n\mathbb{Z}$ với đúng một số nguyên $n \geq 0$, theo @thm:rng-ideals-of-z. Với $n > 0$, $n$ là số nguyên dương nhỏ nhất với $n \cdot 1 = 0$. Với $n = 0$, không có bội dương nào của $1$ bằng $0$. Vậy $n$ là đặc số của $R$, và ta viết $n = \operatorname{char} R$:
$$ \ker(\chi : \mathbb{Z} \to R) = (\operatorname{char} R) . $$
Theo định lý đẳng cấu thứ nhất (@thm:rquo-first-isomorphism), ảnh của $\chi$ là một vành con của $R$ đẳng cấu với $\mathbb{Z}/n$. Với $n = 0$ đây là một bản sao của $\mathbb{Z}$. Mọi vành con của $R$ đều chứa $1$, và do đó chứa mọi bội $m \cdot 1$. Vậy ảnh của $\chi$ là vành con nhỏ nhất của $R$.

Nếu $\operatorname{char} R = n$ thì $n \cdot a = 0$ với mọi $a$ trong $R$, vì $n \cdot a = (n \cdot 1)a = 0 \cdot a = 0$.

::: example ex:idom-characteristics (Các đặc số)
1. $\operatorname{char} \mathbb{Z}/n = n$ với $n \geq 2$, và ảnh của $\mathbb{Z}$ là toàn bộ vành.
2. $\operatorname{char} \mathbb{Z} = \operatorname{char} \mathbb{Q} = \operatorname{char} \mathbb{R} = \operatorname{char} \mathbb{C} = 0$, và $\operatorname{char} \mathbb{Z}[\sqrt d] = 0$.
3. $\operatorname{char} \mathbb{F}_p[x] = p$, mặc dù $\mathbb{F}_p[x]$ vô hạn. Ảnh của $\mathbb{Z}$ là tập các đa thức hằng.
4. $\operatorname{char} \mathbb{F}_9 = 3$, vì $3 \cdot 1 = 0$ trong $\mathbb{F}_3$, và $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ chứa $\mathbb{F}_3$.
5. Vành không có đặc số $1$.
6. $\operatorname{char} M_n(\mathbb{Z}/6) = 6$, và $\operatorname{char}(\mathbb{Z} \times \mathbb{Z}/2) = 0$.
:::

@fig:idom-characteristic cho thấy các bội của $1$ trong ba vành. Trong $\mathbb{Z}/6$ chúng quay về $0$ sau sáu bước, trong $\mathbb{F}_7$ sau bảy bước, và trong $\mathbb{Q}$ chúng không bao giờ quay về.

::: figure fig:idom-characteristic {fig=a4-idom-characteristic width=0.9}
Các bội $m \cdot 1$ với $m = 0, 1, 2, \dots$, mỗi mũi tên là một bước $+1$. Bên trái: trong $\mathbb{Z}/6$ chúng khép lại sau sáu bước. Hai điểm rỗng là $2 \cdot 1$ và $3 \cdot 1$, với tích $6 \cdot 1 = 0$. Ở giữa: trong $\mathbb{F}_7$ chúng khép lại sau bảy bước. Bên phải: trong $\mathbb{Q}$ chúng không bao giờ khép lại.
:::

## Đặc số của một miền nguyên

Khung bên trái của @fig:idom-characteristic cho thấy vì sao $6$ không thể là đặc số của một miền nguyên. Các phần tử $2 \cdot 1$ và $3 \cdot 1$ khác không, nhưng tích của chúng là $6 \cdot 1 = 0$.

::: theorem thm:idom-characteristic (Đặc số của một miền nguyên)
Đặc số của một miền nguyên là $0$ hoặc một số nguyên tố.
:::

::: proof
Cho $R$ là một miền nguyên với $n = \operatorname{char} R > 0$. Khi đó $n \neq 1$, vì $1 \neq 0$ trong $R$. Cho $n = ab$ với các số nguyên $1 \leq a, b \leq n$. Khi đó $(a \cdot 1)(b \cdot 1) = (ab) \cdot 1 = 0$, nên $a \cdot 1 = 0$ hoặc $b \cdot 1 = 0$. Theo cách chọn $n$, điều này cho $a = n$ hoặc $b = n$. Vậy $n$ không có ước nào khác $1$ và $n$, và $n$ là số nguyên tố.
:::

::: lean thm:idom-characteristic
:::

Một chứng minh thứ hai dùng ảnh của $\chi$. Nó là một vành con của miền nguyên $R$, nên nó là một miền nguyên, và nó đẳng cấu với $\mathbb{Z}/n$. Theo @thm:rquo-prime-maximal, khi đó $(n)$ là một iđêan nguyên tố của $\mathbb{Z}$, nên $n = 0$ hoặc $n$ là một số nguyên tố. Chứng minh cho trường trong A2 là chứng minh thứ nhất. Nó chỉ dùng nghịch đảo để chỉ ra rằng một trường không có ước của không.

Định lý không còn đúng với các vành có ước của không, như $\mathbb{Z}/6$ cho thấy. Chiều ngược lại cũng sai: $\mathbb{Z}/5 \times \mathbb{Z}/5$ có đặc số nguyên tố $5$, nhưng $(1, 0)(0, 1) = (0, 0)$.

::: pitfall pit:idom-char-not-size (Đặc số không đếm số phần tử)
Một miền nguyên có đặc số $p$ không nhất thiết hữu hạn, như $\mathbb{F}_p[x]$ cho thấy. Một vành hữu hạn thì có đặc số dương: ánh xạ $\chi$ từ vành vô hạn $\mathbb{Z}$ vào một vành hữu hạn không thể là đơn ánh.
:::

## Trường con nguyên tố

Cho $R$ là một miền nguyên có đặc số $p > 0$. Ảnh của $\chi$ là một bản sao của $\mathbb{Z}/p = \mathbb{F}_p$ bên trong $R$, và nó là một trường. Vậy mọi miền nguyên có đặc số $p$ đều chứa trường $\mathbb{F}_p$. Mọi phần tử $a$ của $R$ thỏa mãn $p \cdot a = 0$, và $R$ là một không gian vectơ trên $\mathbb{F}_p$, với tích $(m \cdot 1)a$ làm phép nhân vô hướng. Đây là cách A2 đếm số phần tử của một trường hữu hạn (@prop:fld-finite-field-size).

::: corollary cor:idom-finite-domain-size (Số phần tử của một miền nguyên hữu hạn)
Một miền nguyên hữu hạn $R$ là một trường có đặc số $p$ với một số nguyên tố $p$ nào đó, và $\lvert R \rvert = p^k$ với một $k \geq 1$ nào đó.
:::

::: proof
$R$ là một trường theo @thm:idom-finite-domain-field. Đặc số của nó dương theo @pit:idom-char-not-size, nên nó là một số nguyên tố $p$ theo @thm:idom-characteristic. Là một không gian vectơ trên $\mathbb{F}_p$ có số chiều $k$ nào đó, $R$ có $p^k$ phần tử.
:::

::: lean cor:idom-finite-domain-size
:::

Vậy không có miền nguyên nào có $6$ hoặc $10$ phần tử. Với một trường $F$, A2 gọi trường con nhỏ nhất của $F$ là [[prime-field|trường nguyên tố]] (@def:fld-prime-field). Nó là $\mathbb{F}_p$ ở đặc số $p$, và là $\mathbb{Q}$ ở đặc số $0$. Một miền nguyên $R$ có đặc số $0$ chứa một bản sao của $\mathbb{Z}$, nhưng không nhất thiết chứa $\mathbb{Q}$: $\mathbb{Z}$ là một ví dụ. @sec:idom-universal chỉ ra rằng trường các thương của một $R$ như vậy chứa $\mathbb{Q}$.

::: check chk:idom-characteristic
1. Tìm đặc số của $\mathbb{Z}/3 \times \mathbb{Z}/3$, của $\mathbb{Z}/2 \times \mathbb{Z}/3$ và của $\mathbb{Z}[i]/(3)$.
2. Cho $R$ là một vành có đặc số $10$. $R$ có phải là một miền nguyên không? $25 \cdot a$ bằng gì với $a$ trong $R$?
3. Có miền nguyên nào có $15$ phần tử không? Có $49$ phần tử không?
:::
