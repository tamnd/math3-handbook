---
title: Phép nhân
source: content/F3-set-theory/05-ordinal-arithmetic/02-oar-multiplication.md
source_hash: "0104f6c3"
translator: agent
reviewed_by: ""
---

Với số tự nhiên, $m \cdot n$ là $m$ cộng với chính nó $n$ lần. Với số thứ tự, $\alpha \cdot \beta$ là $\alpha$ cộng với chính nó $\beta$ lần, với một cận trên nhỏ nhất tại mỗi giới hạn. Kiểu thứ tự của $\alpha \cdot \beta$ là một hàng gồm $\beta$ bản sao của $\alpha$.

## Định nghĩa

::: definition def:oar-multiplication (Phép nhân số thứ tự)
Với các số thứ tự $\alpha$ và $\beta$, tích $\alpha \cdot \beta$ được định nghĩa bằng đệ quy trên $\beta$:

1. $\alpha \cdot 0 = 0$;
2. $\alpha \cdot (\beta + 1) = \alpha \cdot \beta + \alpha$;
3. $\alpha \cdot \lambda = \sup \{\alpha \cdot \beta : \beta < \lambda\}$ với một số thứ tự giới hạn $\lambda$.

Phép toán này là **phép nhân số thứ tự**.
:::

::: lean def:oar-multiplication
:::

Như với phép cộng, @thm:tfr-recursion cho hàm $\beta \mapsto \alpha \cdot \beta$, và với số tự nhiên định nghĩa này là tích thông thường. Trường hợp 2 cho $\alpha \cdot 1 = \alpha$ và $\alpha \cdot 2 = \alpha + \alpha$, nên tên $\omega \cdot 2$ của Chương 3 giờ là tổng $\omega + \omega$. Trường hợp 3 cho

$$
2 \cdot \omega = \sup \{2 \cdot n : n < \omega\} = \sup \{0, 2, 4, \dots\} = \omega .
$$

Vậy $2 \cdot \omega = \omega$, trong khi $\omega \cdot 2 = \omega + \omega > \omega$, và phép nhân không giao hoán.

## Tích như kiểu thứ tự

::: definition def:oar-ordered-product (Tích có thứ tự)
Cho $A$ và $B$ là các thứ tự tuyến tính. *Tích có thứ tự* $A \otimes B$ của chúng là tập $A \times B$ với thứ tự

$$
(a, b) < (a', b') \iff b < b', \text{ hoặc } b = b' \text{ và } a < a' .
$$
:::

::: lean def:oar-ordered-product
:::

Thứ tự này so sánh tọa độ thứ hai trước. Vậy $A \otimes B$ là một hàng các bản sao của $A$, một bản sao $A \times \{b\}$ cho mỗi $b \in B$, theo thứ tự của $B$. Đây là thứ tự từ điển của Chương 3 với hai tọa độ đọc theo thứ tự ngược lại. Nếu $A$ và $B$ là các thứ tự tốt, thì $A \otimes B$ cũng vậy, theo @prop:wo-lex-product áp dụng cho $B \times A$.

::: proposition prop:oar-mul-type (Tích như một kiểu thứ tự)
Với các thứ tự tốt $A$ và $B$,

$$
\operatorname{type}(A \otimes B) = \operatorname{type}(A) \cdot \operatorname{type}(B).
$$ {#eq:oar-mul-type}
:::

::: proof
Như trong @prop:oar-add-type, chỉ cần xét các số thứ tự $\alpha$ và $\beta$, bằng quy nạp trên $\beta$.

1. Tập $\alpha \otimes 0$ rỗng, có kiểu $0$.
2. Thứ tự $\alpha \otimes (\beta + 1)$ là $\alpha \otimes \beta$ theo sau bởi thêm một bản sao $\alpha \times \{\beta\}$ của $\alpha$. Vậy nó đẳng cấu với $(\alpha \otimes \beta) \oplus \alpha$, có kiểu $\alpha \cdot \beta + \alpha$ theo @prop:oar-add-type và giả thiết quy nạp.
3. Với một giới hạn $\lambda$, các tập $\alpha \otimes \beta$ với $\beta < \lambda$ là các đoạn đầu của $\alpha \otimes \lambda$, và hợp của chúng là $\alpha \otimes \lambda$. Áp dụng @lem:oar-union.
:::

::: lean prop:oar-mul-type
:::

Hai tích của phần mở đầu trông như sau. Thứ tự $2 \otimes \omega$ là $\omega$ bản sao của một cặp điểm: một hàng có điểm đầu và không có điểm cuối, trong đó mỗi điểm có một điểm tiếp theo, tức là một bản sao của $\omega$. Thứ tự $\omega \otimes 2$ là hai bản sao của $\omega$, bản này sau bản kia. @fig:oar-omega-times-two vẽ hai hàng này.

::: figure fig:oar-omega-times-two {fig=f3-oar-omega-times-two width=0.9}
Các tích $2 \cdot \omega$ và $\omega \cdot 2$. Hàng thứ nhất là $\omega$ bản sao của một cặp (các cặp được đặt trong ngoặc), và nó lại là một bản sao của $\omega$. Hàng thứ hai là hai bản sao của $\omega$; điểm đầu tiên của bản sao thứ hai có vô hạn điểm bên dưới.
:::

## Các luật của phép nhân

::: proposition prop:oar-mul-laws (Các luật của phép nhân)
Với mọi số thứ tự $\alpha$, $\beta$ và $\gamma$:

1. $0 \cdot \alpha = 0$ và $1 \cdot \alpha = \alpha = \alpha \cdot 1$;
2. $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$;
3. $\alpha \cdot (\beta + \gamma) = \alpha \cdot \beta + \alpha \cdot \gamma$ (luật phân phối bên trái);
4. nếu $\alpha > 0$ và $\beta < \gamma$, thì $\alpha \cdot \beta < \alpha \cdot \gamma$;
5. nếu $\alpha > 0$ và $\alpha \cdot \beta = \alpha \cdot \gamma$, thì $\beta = \gamma$;
6. nếu $\beta \le \gamma$, thì $\beta \cdot \alpha \le \gamma \cdot \alpha$;
7. nếu $\alpha \cdot \beta = 0$, thì $\alpha = 0$ hoặc $\beta = 0$;
8. với một tập khác rỗng $S$ các số thứ tự, $\alpha \cdot \sup S = \sup \{\alpha \cdot \beta : \beta \in S\}$.
:::

::: proof
Ta dùng @prop:oar-mul-type và phương pháp của @prop:oar-add-laws.

1. Tập $0 \times \alpha$ rỗng, và $1 \otimes \alpha$ và $\alpha \otimes 1$ là các bản sao của $\alpha$.
2. Ánh xạ $((a, b), c) \mapsto (a, (b, c))$ là một đẳng cấu từ $(\alpha \otimes \beta) \otimes \gamma$ lên $\alpha \otimes (\beta \otimes \gamma)$. Cả hai thứ tự so sánh $c$ trước, rồi $b$, rồi $a$.
3. Thứ tự $\alpha \otimes (\beta \oplus \gamma)$ là một hàng các bản sao của $\alpha$: trước hết một bản sao cho mỗi phần tử của $\beta$, rồi một bản sao cho mỗi phần tử của $\gamma$. Đó là $(\alpha \otimes \beta) \oplus (\alpha \otimes \gamma)$, sai khác một đẳng cấu.
4. Gọi $a_0 = 0$ là phần tử nhỏ nhất của $\alpha$. Nếu $\beta < \gamma$, thì $\alpha \otimes \beta$ là đoạn thực sự của $\alpha \otimes \gamma$ dưới $(0, \beta)$. Kết thúc như trong phần 3 của @prop:oar-add-laws.
5. Điều này suy ra từ phần 4, như luật giản ước bên trái của phép cộng.
6. Ánh xạ đồng nhất của $\beta \times \alpha$ là một ánh xạ tăng từ $\beta \otimes \alpha$ vào $\gamma \otimes \alpha$. Áp dụng @lem:oar-embed.
7. Một tập tích $\alpha \times \beta$ rỗng chỉ khi một trong các thừa số rỗng.
8. Với $\alpha = 0$ cả hai vế là $0$. Với $\alpha > 0$, lặp lại phần 7 của @prop:oar-add-laws, với phần 4 thay cho phần 3 của chứng minh đó.
:::

::: lean prop:oar-mul-laws
:::

Vậy $\beta \mapsto \alpha \cdot \beta$ là một hàm chuẩn tắc với $\alpha > 0$. Ba luật của số tự nhiên không còn đúng. Tính giao hoán sai, vì $2 \cdot \omega \ne \omega \cdot 2$. Luật giản ước bên phải sai, vì $1 \cdot \omega = 2 \cdot \omega$. Và luật phân phối bên phải sai:

$$
(\omega + 1) \cdot 2 = (\omega + 1) + (\omega + 1) = \omega + (1 + \omega) + 1 = \omega + \omega + 1 = \omega \cdot 2 + 1 ,
$$

trong khi $\omega \cdot 2 + 1 \cdot 2 = \omega \cdot 2 + 2$. Bước ở giữa dùng tính kết hợp và $1 + \omega = \omega$. Trong thứ tự $(\omega + 1) \otimes 2$, điểm thêm của bản sao thứ nhất của $\omega + 1$ rơi vào trước bản sao thứ hai của $\omega$, và bị hấp thụ ở đó. @fig:oar-not-right-distributive vẽ điều này.

::: figure fig:oar-not-right-distributive {fig=f3-oar-not-right-distributive width=0.9}
Luật phân phối bên phải sai. Hàng thứ nhất là $(\omega + 1) \cdot 2$, hai bản sao của $\omega + 1$. Điểm thêm của bản sao thứ nhất (tô đặc) đứng ở đầu bản sao thứ hai của $\omega$, và chỉ điểm thêm cuối cùng còn lại ở cuối. Hàng thứ hai là $\omega \cdot 2 + 2$, với hai điểm đứng sau cả hai bản sao của $\omega$.
:::

::: check chk:oar-multiplication
1. Tính $3 \cdot \omega$, $\omega \cdot 3$ và $(\omega \cdot 3) \cdot \omega$.
2. Dùng luật phân phối bên trái để viết $\omega \cdot (\omega + 2)$ thành một tổng.
3. Tính $(\omega + 2) \cdot 3$, dùng sự hấp thụ trong đẳng thức trên.
:::
