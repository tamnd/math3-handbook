---
title: Trường các thương
source: content/A4-rings/03-domains-fractions/05-idom-fractions.md
source_hash: "6c43ad8e"
translator: agent
reviewed_by: ""
---

Tập sách đi kèm đã dựng các số hữu tỉ từ các số nguyên. Một số hữu tỉ là một lớp các cặp $(a, b)$ số nguyên với $b \neq 0$, và hai cặp $(a, b)$ và $(c, d)$ cho cùng một số hữu tỉ khi $ad = bc$ (@def:rat-pair). Phép dựng chỉ dùng các quy tắc của một vành giao hoán và luật giản ước. Vậy nó dùng được cho mọi miền nguyên, và nó cho một trường chứa miền nguyên đó.

## Quan hệ trên các cặp

Cho $R$ là một miền nguyên, và cho $R^{*} = R \setminus \{0\}$. Trên tập $R \times R^{*}$ các cặp $(a, b)$ với $b \neq 0$, đặt
$$ (a, b) \sim (c, d) \quad \text{khi} \quad ad = bc . $$

::: proposition prop:idom-pairs-relation (Quan hệ này là một quan hệ tương đương)
Quan hệ $\sim$ là một [[equivalence-relation|quan hệ tương đương]] trên $R \times R^{*}$.
:::

::: proof
Nó có tính phản xạ, vì $ab = ba$, và đối xứng, vì $ad = bc$ cho $cb = da$. Về tính bắc cầu, cho $ad = bc$ và $cf = de$. Nhân đẳng thức thứ nhất với $f$ và dùng đẳng thức thứ hai: $adf = bcf = bde$. Vậy $d(af - be) = 0$. Vì $d \neq 0$ và $R$ là một miền nguyên, $af = be$, và $(a, b) \sim (e, f)$.
:::

::: lean prop:idom-pairs-relation
:::

Đây đúng từng chữ là chứng minh của tập sách đi kèm. Bước duy nhất của nó vượt ra ngoài các quy tắc của vành là phép giản ước $d$. Không có nó thì quan hệ không còn bắc cầu. Trong $\mathbb{Z}/6$, cho phép mọi cặp có thành phần thứ hai khác không. Khi đó $(1, 1) \sim (3, 3)$, vì $1 \cdot 3 = 1 \cdot 3$, và $(3, 3) \sim (3, 1)$, vì $3 \cdot 1 = 3 \cdot 3 = 3$. Nhưng $(1, 1) \not\sim (3, 1)$, vì $1 \cdot 1 \neq 1 \cdot 3$. @fig:idom-pairs cho thấy các cặp trong cả hai trường hợp.

::: figure fig:idom-pairs {fig=a4-idom-pairs width=0.95}
Bên trái: các cặp số nguyên $(a, b)$ với $b \neq 0$, vẽ với $b$ theo chiều ngang và $a$ theo chiều dọc. Lớp của $\tfrac12$ là tập các điểm được đánh dấu $(1, 2)$, $(2, 4)$, $(3, 6)$ và các điểm đối của chúng, trên một đường thẳng qua $0$. Bên phải: các cặp $(a, b)$ của $\mathbb{Z}/6$ với $b \neq 0$. Các ô được tô màu là các cặp có quan hệ với $(3, 3)$. Hai trong số chúng, $(1, 1)$ và $(3, 1)$, được khoanh: chúng không có quan hệ với nhau.
:::

Ta viết $\frac{a}{b}$, hay $a/b$, cho [[equivalence-class|lớp tương đương]] của $(a, b)$. Vậy $a/b = c/d$ khi và chỉ khi $ad = bc$. Nói riêng, $a/b = ac/bc$ với mọi $c \neq 0$.

## Các phép toán

Trên các lớp ta định nghĩa phép cộng và phép nhân quen thuộc ở trường phổ thông:
$$ \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}, \qquad \frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd} . $$ {#eq:idom-frac-ops}
Ở đây $bd \neq 0$ vì $R$ là một miền nguyên, nên các vế phải là các lớp của các cặp trong $R \times R^{*}$. Đây là chỗ thứ hai ta cần miền nguyên.

Các phép toán xác định tốt: kết quả không phụ thuộc vào các cặp mà ta chọn. Cho $a/b = a'/b'$, tức là $ab' = a'b$. Với phép nhân, $ac \cdot b'd = a'c \cdot bd$, vì cả hai vế đều bằng $ab'cd$. Với phép cộng,
$$ (ad + bc)b'd = ab'd^2 + bb'cd = a'bd^2 + bb'cd = (a'd + b'c)bd . $$
Vậy các kết quả với $(a, b)$ và với $(a', b')$ trùng nhau. Cùng lập luận đó áp dụng cho cặp thứ hai.

::: definition def:idom-field-of-fractions (Trường các thương)
Cho $R$ là một miền nguyên. **Trường các thương** của $R$ là tập $\operatorname{Frac} R$ các lớp $a/b$ với $a, b \in R$ và $b \neq 0$, với các phép toán của @eq:idom-frac-ops.
:::

::: lean def:idom-field-of-fractions
:::

::: theorem thm:idom-fraction-field (Trường các thương là một trường)
Cho $R$ là một miền nguyên.

1. $\operatorname{Frac} R$ là một trường, với phần tử không $0/1$ và phần tử đơn vị $1/1$.
2. Ánh xạ $\iota : R \to \operatorname{Frac} R$, $\iota(a) = a/1$, là một đồng cấu vành đơn ánh.
3. Mọi phần tử của $\operatorname{Frac} R$ đều bằng $\iota(a)\iota(b)^{-1}$ với các $a$ và $b \neq 0$ nào đó trong $R$.
:::

::: proof
1. Các quy tắc của một vành giao hoán đúng với các lớp, vì mỗi quy tắc là một đồng nhất thức giữa các biểu thức theo $a, b, c, d, e, f$. Chẳng hạn, cả hai vế của luật phân phối đều rút gọn về $(acf + ade)/(bdf)$, sau khi giản ước nhân tử $b$ nhờ $a/b = ac/bc$. Các phép kiểm tra là những phép kiểm tra của @prop:rat-pair-field-ops, với $R$ thay cho $\mathbb{Z}$. Tiếp theo, $1/1 \neq 0/1$, vì $1 \cdot 1 \neq 0 \cdot 1$. Cho $a/b \neq 0/1$. Khi đó $a \neq 0$, nên $b/a$ là một lớp, và $(a/b)(b/a) = ab/ba = 1/1$. Vậy $\operatorname{Frac} R$ là một trường.
2. Theo @eq:idom-frac-ops, $a/1 + c/1 = (a + c)/1$ và $(a/1)(c/1) = ac/1$, và $\iota(1) = 1/1$. Nếu $a/1 = 0/1$ thì $a \cdot 1 = 0 \cdot 1$, nên $a = 0$. Vậy hạt nhân của $\iota$ là $0$.
3. $a/b = (a/1)(1/b)$, và $1/b$ là nghịch đảo của $b/1$.
:::

::: lean thm:idom-fraction-field
:::

Như với các số hữu tỉ, ta đồng nhất $a$ với $a/1$. Khi đó $R$ là một vành con của $\operatorname{Frac} R$, và $a/b = ab^{-1}$ là một thương trong trường này.

## Ví dụ

::: example ex:idom-fraction-fields (Các trường các thương)
1. $\operatorname{Frac} \mathbb{Z} = \mathbb{Q}$. Đây là phép dựng của tập sách đi kèm.
2. Nếu $F$ là một trường thì $\operatorname{Frac} F = F$. Thật vậy, mỗi lớp $a/b$ bằng $(ab^{-1})/1$, vì $a \cdot 1 = b \cdot ab^{-1}$.
3. Với một trường $F$, $\operatorname{Frac} F[x]$ là trường $F(x)$ các thương $f/g$ của các đa thức với $g \neq 0$. Với $F = \mathbb{R}$, đây là các hàm hữu tỉ quen thuộc ở trường phổ thông, xem như các thương hình thức. A2 đã gặp $\mathbb{Q}(x)$ và $\mathbb{F}_p(x)$.
4. Cũng có $\operatorname{Frac} \mathbb{Z}[x] = \mathbb{Q}(x)$, vì $f/g = (mf)/(mg)$, và một mẫu số chung $m$ khử mọi phân số trong các hệ số.
:::

Với một vành số nguyên bậc hai, trường các thương có một dạng cụ thể. Cho $x$ và $y \neq 0$ nằm trong $\mathbb{Z}[\sqrt d]$. Khi đó $x/y = x\bar y/N(y)$, như trong @sec:idom-quadratic, và $N(y)$ là một số nguyên khác không. Vậy mọi thương đều có dạng $r + s\sqrt d$ với $r$ và $s$ hữu tỉ.

::: example ex:idom-gaussian-fractions (Trường Q(i))
Cho $\mathbb{Q}(i)$ là tập các số phức $r + si$ với $r, s \in \mathbb{Q}$. Nó là một trường con của $\mathbb{C}$: nó đóng với phép nhân, và $(r + si)^{-1} = (r - si)/(r^2 + s^2)$. Mọi thương của hai số nguyên Gauss đều nằm trong nó. Chẳng hạn,
$$ \frac{1 + 2i}{3 - i} = \frac{(1 + 2i)(3 + i)}{(3 - i)(3 + i)} = \frac{1 + 7i}{10} = \frac{1}{10} + \frac{7}{10}i . $$
Ngược lại, $r + si = (a + bi)/m$ với một mẫu số chung $m$ của $r$ và $s$. Vậy $\mathbb{Q}(i)$ là tập các thương $x/y$ với $x$, $y$ trong $\mathbb{Z}[i]$, và $\operatorname{Frac} \mathbb{Z}[i]$ là một bản sao của $\mathbb{Q}(i)$. @sec:idom-universal làm rõ điều này, và @exr:idom-frac-gaussian chứng minh nó. Tương tự, $\operatorname{Frac} \mathbb{Z}[\sqrt 2]$ là một bản sao của trường $\mathbb{Q}(\sqrt 2)$ các số thực $r + s\sqrt 2$ với $r$ và $s$ hữu tỉ.
:::

@fig:idom-tower trong @sec:idom-localization vẽ ba trong số các cặp vành này: $\mathbb{Z}$ trong $\mathbb{Q}$, $\mathbb{Z}[i]$ trong $\mathbb{Q}(i)$ và $F[x]$ trong $F(x)$.

::: pitfall pit:idom-frac-needs-domain (Chỉ miền nguyên mới có trường các thương)
Một vành có ước của không không thể nằm trong một trường, vì một vành con của một trường là một miền nguyên. Vậy phép dựng phải thất bại với $\mathbb{Z}/6$, và nó thất bại ở hai chỗ: quan hệ không bắc cầu, và tích $bd$ của hai mẫu số có thể bằng $0$. @sec:idom-localization chỉ giữ lại một số mẫu số, và nhờ đó tránh được cả hai vấn đề.
:::

::: check chk:idom-fractions
1. Trong $\operatorname{Frac} \mathbb{Z}$, những cặp nào trong các cặp $(2, 6)$, $(-1, -3)$, $(5, 15)$ và $(3, 1)$ có quan hệ với $(1, 3)$?
2. Trong $\mathbb{Q}(x)$, tính $\dfrac{1}{x} + \dfrac{1}{x + 1}$ và $\dfrac{x}{x + 1} \cdot \dfrac{x + 1}{x^2}$.
3. Viết $\dfrac{2 + i}{1 + i}$ và $\dfrac{1}{1 + \sqrt 2}$ dưới các dạng $r + si$ và $r + s\sqrt 2$.
:::
