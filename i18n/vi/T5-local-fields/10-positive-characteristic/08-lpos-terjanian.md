---
title: "Một dạng có 18 biến"
source: content/T5-local-fields/10-positive-characteristic/08-lpos-terjanian.md
source_hash: "a569ff48"
translator: agent
reviewed_by: ""
---

Emil Artin dự đoán rằng $\mathbb{Q}_p$ là một trường $C_2$. Có những căn cứ tốt cho điều này. Với $d = 2$, kết quả đã được biết từ thời Hasse, và năm 1952 Lewis chứng minh trường hợp $d = 3$ [@lewis1952]. Năm 1966, Terjanian viết ra một dạng bậc $4$ có $18 > 4^2$ biến trên $\mathbb{Q}_2$ chỉ có nghiệm tầm thường [@terjanian1966]. Để kiểm tra điều đó, ta chỉ cần các lớp thặng dư modulo $16$.

## Dạng Terjanian

Ta bắt đầu với một dạng bậc $4$ có ba biến:
$$ h(x, y, z) = x^2yz + xy^2z + xyz^2 + x^2y^2 + y^2z^2 + z^2x^2 - x^4 - y^4 - z^4 . $$ {#eq:lpos-terjanian-block}

::: lemma lem:lpos-terjanian (Lớp thặng dư của khối) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $x, y, z \in \mathbb{Z}_2$. Nếu ít nhất một trong các số này lẻ thì $h(x, y, z) \equiv 3 \pmod 4$. Nếu cả ba đều chẵn thì $h(x, y, z) \equiv 0 \pmod{16}$.
:::

::: proof
Phát biểu thứ hai suy ra ngay từ bậc $4$. Với phát biểu thứ nhất, ta viết $h = xyz(x + y + z) + (x^2y^2 + y^2z^2 + z^2x^2) - (x^4 + y^4 + z^4)$. Bình phương của một số lẻ bằng $1$ modulo $4$, còn bình phương của một số chẵn bằng $0$. Dạng này đối xứng theo $x$, $y$ và $z$, nên ta chỉ cần biết có bao nhiêu thành phần lẻ.

- *Có đúng một số lẻ.* Khi đó $xyz$ chia hết cho $4$, và $h \equiv 0 + 0 - 1 = -1$.
- *Có đúng hai số lẻ, chẳng hạn $x$ và $y$.* Khi đó $z$ và $x + y + z$ chẵn, và số hạng đầu chia hết cho $4$. Vậy $h \equiv 0 + 1 - 2 = -1$.
- *Cả ba số đều lẻ.* Mỗi số bằng $1$ hoặc $-1$ modulo $4$. Nếu số lượng các số bằng $-1$ là chẵn thì $xyz \equiv 1$ và $x + y + z \equiv 3$. Nếu số lượng các số bằng $-1$ là lẻ thì $xyz \equiv -1$ và $x + y + z \equiv 1$. Trong cả hai trường hợp, tích bằng $-1$. Vậy $h \equiv -1 + 3 - 3 = -1$.
:::

Ba khối cho một dạng có chín biến, và hai bản sao của nó với các thừa số $1$ và $4$ cho $18$ biến (@fig:lpos-terjanian):
$$ \begin{aligned} f(x_1, \dots, x_9) &= h(x_1, x_2, x_3) + h(x_4, x_5, x_6) + h(x_7, x_8, x_9) , \\ F(x_1, \dots, x_{18}) &= f(x_1, \dots, x_9) + 4f(x_{10}, \dots, x_{18}) . \end{aligned} $$ {#eq:lpos-terjanian}

::: theorem thm:lpos-terjanian (Dạng Terjanian) {lean="none: chứng minh cần bổ đề về các lớp thặng dư của khối, mà thư viện này chưa phát biểu"}
Dạng $F$ bậc $4$ có $18$ biến chỉ có nghiệm tầm thường trong $\mathbb{Q}_2$. Vậy $\mathbb{Q}_2$ không phải là một trường $C_2$.
:::

::: proof
Trước hết ta xét $f$ tại một điểm của $\mathbb{Z}_2^9$ có ít nhất một thành phần lẻ. Gọi $k$ là số khối có thành phần lẻ, khi đó $1 \leq k \leq 3$. Theo bổ đề, $f \equiv 3k \pmod 4$, và số này là $3$, $2$ hoặc $1$. Vậy $f \not\equiv 0 \pmod 4$.

Giả sử $F$ có một nghiệm không tầm thường. Ta nhân nó với một lũy thừa của $2$ và được một nghiệm $(u, v)$ với $u, v \in \mathbb{Z}_2^9$ và có ít nhất một thành phần lẻ. Modulo $4$, ta có $0 = F(u, v) \equiv f(u)$, nên mọi thành phần của $u$ đều chẵn. Khi đó $f(u)$ chia hết cho $16$. Do đó $4f(v) = -f(u)$ chia hết cho $16$, và $f(v)$ chia hết cho $4$. Vậy mọi thành phần của $v$ cũng chẵn, và ta có mâu thuẫn.
:::

::: figure fig:lpos-terjanian {fig=t5-lpos-terjanian width=0.95}
Dạng Terjanian có $18$ biến, chia thành sáu khối. Ba khối ở trên có thừa số $1$ và ba khối ở dưới có thừa số $4$. Một khối có thành phần lẻ cho $3$ modulo $4$, và một khối có mọi thành phần chẵn cho $0$ modulo $16$. Ba khối là chưa đủ để trở về $0$ modulo $4$, còn bốn khối thì đủ.
:::

Ở đây có hai sự kiện cùng góp phần. Bình phương của một số lẻ bằng $1$ modulo $4$, nên $h$ chỉ có một giá trị modulo $4$ tại các điểm có một thành phần lẻ. Còn nếu mọi thành phần đều chẵn thì giá trị của $f$ nhảy tới một bội của $16$. Nhờ vậy ta có thể thêm một bản sao thứ hai với thừa số $4$. Ví dụ tiếp theo cho thấy ta có thể đi xa đến đâu.

::: example ex:lpos-more-copies (Vì sao không lấy nhiều bản sao hơn?)
Với bốn khối, $f$ sẽ có giá trị $4 \cdot 3 \equiv 0 \pmod 4$ tại một điểm có các thành phần lẻ, và chứng minh không còn đúng. Với bản sao thứ ba $16f$, chứng minh cũng không còn đúng. Với $u$ chẵn, ta có $f(u) = 16f(\frac u2)$. Phần này ở cùng mức với bản sao thứ ba, và hai phần đó có tất cả sáu khối. Vậy phương pháp này dừng lại ở $3 \cdot 3 \cdot 2 = 18$ biến. Với $\mathbb{F}_2((t))$, một dạng bậc $4$ có $17$ biến có một nghiệm không tầm thường theo @thm:lpos-lang.
:::

## Hầu hết các số nguyên tố

Giả thuyết Artin là sai, nhưng nó không xa sự thật.

::: theorem thm:lpos-ax-kochen (Định lý Ax-Kochen, phát biểu không chứng minh) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Với mỗi $d \geq 1$, có một tập hữu hạn $S_d$ các số nguyên tố có tính chất sau. Nếu $p \notin S_d$ thì mỗi dạng bậc $d$ trên $\mathbb{Q}_p$ có nhiều hơn $d^2$ biến đều có một nghiệm không tầm thường trong $\mathbb{Q}_p$.
:::

Ax và Kochen chứng minh định lý này năm 1965 [@axkochen1965], một năm trước ví dụ của Terjanian. Chứng minh dùng các công cụ của lôgic. Nó so sánh trường $\mathbb{Q}_p$ với $\mathbb{F}_p((t))$ cho mọi $p$ cùng một lúc. Xét một phát biểu về các trường có định giá mà ta viết được trong một ngôn ngữ bậc nhất. Phát biểu này đúng trong $\mathbb{Q}_p$ với hầu hết $p$ khi và chỉ khi nó đúng trong $\mathbb{F}_p((t))$ với hầu hết $p$. Với một $d$ cố định, phát biểu “mỗi dạng bậc $d$ có $d^2 + 1$ biến đều có một nghiệm không tầm thường” thuộc loại này. Trong $\mathbb{F}_p((t))$, nó đúng với mọi $p$ theo @thm:lpos-lang. Tập $S_2$ là rỗng, và $S_3$ cũng vậy. Ta đã thấy rằng $2 \in S_4$.

Vậy khi $p$ tăng, hai họ trường có trường thặng dư $\mathbb{F}_p$ càng ngày càng giống nhau. Còn có một cách thứ hai để chúng trở nên giống nhau, với một $p$ cố định.

## Các căn bậc cao tùy ý

Trong $\mathbb{Q}_p$, ta thêm một căn bậc $p$ của $p$, một căn bậc $p$ của căn này, và cứ như thế. Trong $\mathbb{F}_p((t))$, ta làm điều tương tự với $t$. Đặt
$$ K_\infty = \bigcup_n \mathbb{Q}_p(p^{1/p^n}) , \qquad E_\infty = \bigcup_n \mathbb{F}_p((t))(t^{1/p^n}) . $$ {#eq:lpos-towers}
Ở đây $p^{1/p^{n + 1}}$ là một nghiệm của $x^p = p^{1/p^n}$, và tương tự đối với $t$.

::: example ex:lpos-same-residue-rings (Các vành giống nhau modulo $p$ và modulo $t$)
Đa thức $x^{p^n} - p$ là một đa thức Eisenstein. Vậy vành các số nguyên của $\mathbb{Q}_p(p^{1/p^n})$ là $\mathbb{Z}_p[x]/(x^{p^n} - p)$ theo @thm:lunr-eisenstein. Tương tự, vành các số nguyên của $\mathbb{F}_p((t))(t^{1/p^n})$ là $\mathbb{F}_p[[t]][x]/(x^{p^n} - t)$. Ta lấy thương của vành thứ nhất theo $p$ và của vành thứ hai theo $t$:
$$ \mathbb{Z}_p[x]/(x^{p^n} - p,\ p) \cong \mathbb{F}_p[x]/(x^{p^n}) \cong \mathbb{F}_p[[t]][x]/(x^{p^n} - t,\ t) . $$
Vậy hai vành thương đẳng cấu với nhau. Với $n = 0$, điều này chỉ nói rằng hai trường thặng dư bằng nhau. Với $n$ lớn hơn, phần chung $\mathbb{F}_p[x]/(x^{p^n})$ là một đoạn dài của một vành chuỗi lũy thừa.
:::

Khi qua giới hạn, phần chung này xác định mọi mở rộng hữu hạn.

::: theorem thm:lpos-fontaine-wintenberger (Định lý Fontaine-Wintenberger, phát biểu không chứng minh) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Các nhóm Galois tuyệt đối của $K_\infty$ và của $E_\infty$ đẳng cấu với nhau như các nhóm tôpô.
:::

Định lý này có từ năm 1979 [@fontainewintenberger1979]. Trường $E_\infty$ là một mở rộng thuần túy không tách được của $\mathbb{F}_p((t))$, và hai trường này có cùng một nhóm Galois tuyệt đối. Vậy nhóm của $\mathbb{F}_p((t))$ là một nhóm con đóng của nhóm của $\mathbb{Q}_p$. Năm 2012, Scholze mở rộng phép so sánh này từ các trường sang các không gian, dưới tên gọi phép nghiêng [@scholze2012]. T14 trình bày lý thuyết này. Vành $R$ trong @prop:lwit-tilt là bước đầu tiên của nó.

::: check chk:lpos-terjanian
1. Hãy tính $h(1, 0, 0)$, $h(1, 1, 0)$, $h(1, 1, 1)$ và $h(1, 1, -1)$.
2. Dạng $f$ có chín biến có một nghiệm không tầm thường trong $\mathbb{Q}_2$ không? Nó có một nghiệm như vậy trong $\mathbb{R}$ không?
3. Trường $\mathbb{R}$ có phải là một trường $C_r$ với một $r$ nào đó không?
:::
