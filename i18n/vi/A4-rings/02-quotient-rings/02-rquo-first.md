---
title: Định lý đẳng cấu thứ nhất
source: content/A4-rings/02-quotient-rings/02-rquo-first.md
source_hash: "8d4ee528"
translator: agent
reviewed_by: ""
---

Một vành thương được định nghĩa bằng các lớp, và các lớp thì khó hình dung. Định lý đẳng cấu thứ nhất gọi tên một thương bằng một vành mà ta đã biết. Công cụ là một đồng cấu có hạt nhân là iđêan đó.

## Ánh xạ đi ra từ một thương

::: proposition prop:rquo-universal (Ánh xạ đi ra từ một vành thương)
Cho $I$ là một iđêan của $R$, và cho $\varphi : R \to S$ là một đồng cấu vành với $I \subseteq \ker \varphi$. Khi đó có đúng một đồng cấu vành $\bar\varphi : R/I \to S$ với $\bar\varphi(a + I) = \varphi(a)$ với mọi $a$ trong $R$.
:::

::: proof
Theo @prop:hom-universal, áp dụng cho các nhóm cộng, quy tắc $\bar\varphi(a + I) = \varphi(a)$ cho một đồng cấu nhóm được xác định tốt. Nói ngắn gọn, nếu $a + I = b + I$ thì $a - b \in I \subseteq \ker\varphi$, nên $\varphi(a) = \varphi(b)$. Ánh xạ $\bar\varphi$ cũng giữ các tích và phần tử đơn vị:
$$ \bar\varphi(\bar a \bar b) = \bar\varphi(\overline{ab}) = \varphi(ab) = \varphi(a)\varphi(b) = \bar\varphi(\bar a)\bar\varphi(\bar b), \qquad \bar\varphi(\bar 1) = \varphi(1) = 1 . $$
Quy tắc ấn định giá trị của $\bar\varphi$ trên mỗi lớp, nên $\bar\varphi$ là ánh xạ duy nhất như vậy.
:::

::: lean prop:rquo-universal
:::

Nói bằng lời: một đồng cấu triệt tiêu $I$ thì phân tích qua $R/I$. Đẳng thức $\bar\varphi \circ \pi = \varphi$ là một tam giác các ánh xạ, và @fig:rquo-first-iso vẽ tam giác này.

## Định lý

::: theorem thm:rquo-first-isomorphism (Định lý đẳng cấu thứ nhất cho vành)
Cho $\varphi : R \to S$ là một đồng cấu vành. Khi đó $\ker\varphi$ là một iđêan của $R$, ảnh $\varphi(R)$ là một vành con của $S$, và ánh xạ
$$ \bar\varphi : R/\ker\varphi \to \varphi(R), \qquad \bar\varphi(a + \ker\varphi) = \varphi(a), $$
là một đẳng cấu vành.
:::

::: proof
Hạt nhân là một iđêan theo @thm:rng-kernel-ideal. Ảnh chứa $\varphi(1) = 1$, và đóng với phép trừ và phép nhân, vì $\varphi(a) - \varphi(b) = \varphi(a - b)$ và $\varphi(a)\varphi(b) = \varphi(ab)$. Vậy nó là một vành con theo @prop:rng-subring-test. Theo @prop:rquo-universal với $I = \ker\varphi$, ánh xạ $\bar\varphi$ là một đồng cấu vành, và nó là toàn ánh lên $\varphi(R)$. Nó là đơn ánh, vì $\bar\varphi(a + \ker\varphi) = 0$ nghĩa là $a \in \ker\varphi$, tức là $a + \ker\varphi$ là lớp không. Một đồng cấu vành song ánh là một [[ring-isomorphism|đẳng cấu vành]].
:::

::: lean thm:rquo-first-isomorphism
:::

Đây là @thm:hom-first-isomorphism cho các nhóm cộng, thêm một dòng về các tích. Để đồng nhất một thương $R/I$, hãy tìm một đồng cấu $\varphi$ từ $R$ vào một vành đã biết, tìm ảnh của nó, và chứng minh rằng hạt nhân của nó đúng bằng $I$. Bao hàm $I \subseteq \ker\varphi$ thường chỉ là một phép kiểm tra trên các phần tử sinh của $I$. Bao hàm còn lại cần một lập luận, và phép chia có dư thường cung cấp lập luận đó.

::: figure fig:rquo-first-iso {fig=a4-rquo-first-iso width=0.95}
Bên trái: tam giác của @thm:rquo-first-isomorphism. Ánh xạ $\varphi$ từ $R$ tới $S$ bằng ánh xạ thương $\pi$ theo sau bởi đẳng cấu $\bar\varphi$ lên ảnh. Bên phải: trường hợp phép lấy giá trị tại $i$, với $\mathbb{R}[x]/(x^2 + 1)$ ở giữa và $\mathbb{C}$ ở bên phải.
:::

## Các số phức

::: example ex:rquo-complex (Các số phức như một thương)
Cho $\varphi : \mathbb{R}[x] \to \mathbb{C}$ là phép lấy giá trị tại $i$, $\varphi(f) = f(i)$. Nó là một đồng cấu vành, vì tổng và tích của các đa thức được tính theo cùng các quy tắc như tổng và tích của các giá trị của chúng.

Ảnh là toàn bộ $\mathbb{C}$, vì $\varphi(a + bx) = a + bi$.

Hạt nhân chứa $x^2 + 1$, vì $i^2 + 1 = 0$, nên nó chứa iđêan $(x^2 + 1)$. Ngược lại, cho $f(i) = 0$. Chia: $f = q(x^2 + 1) + a + bx$ với $a$ và $b$ thực. Khi đó $0 = f(i) = q(i) \cdot 0 + a + bi$, nên $a = b = 0$, và $f$ là một bội của $x^2 + 1$. Vậy $\ker\varphi = (x^2 + 1)$, và
$$ \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}, \qquad a + b\alpha \mapsto a + bi . $$
:::

Điều này giải thích tích trong @ex:rquo-reals-mod-x2. Một số phức là một lớp các đa thức thực, và $i$ là lớp của $x$. @fig:rquo-complex so sánh hai phía. Thương là cách gọn gàng nhất để dựng $\mathbb{C}$ từ $\mathbb{R}$: nó không cần hình học và không cần một căn bậc hai của $-1$ cho trước. @sec:rquo-adjoin dùng cùng ý tưởng để dựng một nghiệm của mọi đa thức bất khả quy.

::: figure fig:rquo-complex {fig=a4-rquo-complex width=0.95}
Bên trái: các lớp $a + b\alpha$ của $\mathbb{R}[x]$ modulo $x^2 + 1$, vẽ tại các điểm $(a, b)$, với một lớp $p$ và tích $\alpha p$. Bên phải: các số phức tương ứng $a + bi$. Trong cả hai hình, phép nhân với $\alpha$, hay với $i$, là một phép quay một phần tư vòng.
:::

## Thêm ví dụ

::: example ex:rquo-evaluation (Phép lấy giá trị tại một điểm)
Cho $F$ là một trường và $a \in F$. Phép lấy giá trị $f \mapsto f(a)$ là một đồng cấu từ $F[x]$ lên $F$, vì một hằng số $c$ đi tới $c$. Phép chia cho $x - a$ cho $f = q \cdot (x - a) + f(a)$, nên $f(a) = 0$ khi và chỉ khi $x - a$ chia hết $f$. Vậy hạt nhân là $(x - a)$, và
$$ F[x]/(x - a) \cong F . $$
:::

::: example ex:rquo-integer-adjoin (Các vành $\mathbb{Z}[i]$ và $\mathbb{Z}[\sqrt 2]$)
Phép lấy giá trị tại $\sqrt 2$ ánh xạ $\mathbb{Z}[x]$ vào $\mathbb{R}$, và ảnh của nó là $\mathbb{Z}[\sqrt 2] = \{a + b\sqrt 2 : a, b \in \mathbb{Z}\}$. Hạt nhân chứa $x^2 - 2$. Vì $x^2 - 2$ là đa thức đơn khởi, phép chia cho nó thực hiện được trên $\mathbb{Z}$: $f = q \cdot (x^2 - 2) + a + bx$ với $a$ và $b$ nguyên. Nếu $f(\sqrt 2) = 0$ thì $a + b\sqrt 2 = 0$. Vì $\sqrt 2$ vô tỉ, $b = 0$ và khi đó $a = 0$. Vậy
$$ \mathbb{Z}[x]/(x^2 - 2) \cong \mathbb{Z}[\sqrt 2] . $$
Cùng lập luận với phép lấy giá trị tại $i$ cho $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$, vì $a + bi = 0$ buộc $a = b = 0$.
:::

::: example ex:rquo-gaussian-z5 (Số nguyên Gauss modulo $2 + i$)
Định nghĩa $\varphi : \mathbb{Z}[i] \to \mathbb{Z}/5$ bởi $\varphi(a + bi) = \overline{a + 3b}$. Trong $\mathbb{Z}/5$ ta có $\bar 3^2 = \bar 9 = -\bar 1$, nên $\bar 3$ đóng vai trò của $i$. Ánh xạ giữ các tổng, và với các tích
$$ \varphi\bigl((a + bi)(c + di)\bigr) = \overline{ac - bd + 3(ad + bc)}, \qquad \varphi(a + bi)\varphi(c + di) = \overline{ac + 3(ad + bc) + 9bd} . $$
Hai vế bằng nhau vì $9bd \equiv -bd \pmod 5$. Ánh xạ là toàn ánh, vì $\varphi(a) = \bar a$.

Hạt nhân chứa $2 + i$, vì $2 + 3 = 5$. Ngược lại, cho $a + 3b \equiv 0 \pmod 5$. Khi đó $a - 2b$ cũng là một bội của 5, chẳng hạn $5k$. Lúc này
$$ a + bi = b(2 + i) + (a - 2b) = b(2 + i) + (2 + i)(2 - i)k , $$
vì $(2 + i)(2 - i) = 5$. Vậy $a + bi \in (2 + i)$, hạt nhân là $(2 + i)$, và
$$ \mathbb{Z}[i]/(2 + i) \cong \mathbb{Z}/5 . $$
Đây là vành của năm màu trong @fig:rquo-opening. Lớp của $a + bi$ là lớp của $a + 3b$ modulo 5, cũng là lớp của $a - 2b$.
:::

Mỗi vành $R$ nhận đúng một đồng cấu từ $\mathbb{Z}$, cụ thể là $k \mapsto k \cdot 1$. Hạt nhân của nó là $n\mathbb{Z}$ với một $n \geq 0$ duy nhất, theo @thm:rng-ideals-of-z. Vậy ảnh của nó, vành con nhỏ nhất của $R$, là một bản sao của $\mathbb{Z}/n$ hoặc của $\mathbb{Z}$. Số $n$ là [[characteristic]] của $R$.

::: pitfall pit:rquo-image-not-target (Ảnh, không phải đích)
Định lý đồng nhất $R/\ker\varphi$ với ảnh của $\varphi$, không phải với $S$. Phép lấy giá trị tại $i$ ánh xạ $\mathbb{Z}[x]$ vào $\mathbb{C}$ với hạt nhân $(x^2 + 1)$, nhưng thương là $\mathbb{Z}[i]$, không phải $\mathbb{C}$.
:::

::: check chk:rquo-first
1. Dùng phép lấy giá trị tại $0$ để đồng nhất $\mathbb{Q}[x]/(x)$.
2. $a + bi \mapsto \overline{a + 2b}$ có phải là một đồng cấu vành từ $\mathbb{Z}[i]$ tới $\mathbb{Z}/5$ không? Hạt nhân của nó là gì?
3. Cho $\varphi : \mathbb{R}[x] \to \mathbb{R} \times \mathbb{R}$, $\varphi(f) = (f(0), f(1))$. Nêu một phần tử bậc 2 của hạt nhân.
:::
