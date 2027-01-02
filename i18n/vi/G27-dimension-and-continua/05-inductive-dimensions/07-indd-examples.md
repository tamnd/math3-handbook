---
title: "Các ví dụ"
source: content/G27-dimension-and-continua/05-inductive-dimensions/07-indd-examples.md
source_hash: "824edb2a"
translator: agent
reviewed_by: ""
---

Mục này tính chiều của một số không gian đã gặp trước đây. Một cái quạt gồm các đoạn thẳng cho ta một không gian có chiều $1$ không có những lân cận vừa mở vừa đóng nhỏ, và mặt phẳng Sorgenfrey cho ta một không gian chỉ có $\operatorname{ind}$.

## Các số hữu tỉ, các số vô tỉ và các lũy thừa của chúng

Các không gian $\mathbb{Q}$ và $\mathbb{P}$ có $\operatorname{ind} = 0$, nhờ các khoảng có đầu mút vô tỉ đối với $\mathbb{Q}$ và có đầu mút hữu tỉ đối với $\mathbb{P}$. Cũng như vậy, các khối lập phương có các đỉnh vô tỉ cho thấy $\operatorname{ind} \mathbb{Q}^n = 0$, và các khối lập phương có các đỉnh hữu tỉ cho thấy $\operatorname{ind} \mathbb{P}^n = 0$ (@exr:indd-rational-plane). Theo @thm:indd-coincidence, $\operatorname{Ind}$ và $\dim$ của các không gian này cũng bằng $0$. Một không gian mêtric đếm được cũng có chiều $0$ (@exr:indd-countable).

Không gian $\mathbb{R}^n$ có $\operatorname{ind} \mathbb{R}^n \le n$ theo @ex:indd-cubes. Định lý $\operatorname{ind} \mathbb{R}^n = n$ cần một công cụ mới, và Mục 5.9 xem xét nó.

## Quạt Cantor

Cho $v = (\frac12, 1)$ trong mặt phẳng. Quạt Cantor $F$ là hợp của các đoạn thẳng từ $v$ đến các điểm $(c, 0)$ với $c \in C$ (@fig:indd-fan).

::: figure fig:indd-fan {fig=g27-indd-fan width=0.85}
Quạt Cantor. Các đoạn thẳng nối đỉnh $v$ với các điểm của tập Cantor trên đường thẳng phía dưới; hình vẽ các đoạn thẳng đi tới các đầu mút của các đoạn ở tầng $4$. Một tập mở nhỏ quanh một điểm $p$ của một đoạn thẳng có biên giao với mỗi đoạn thẳng ở gần.
:::

::: example ex:indd-fan (Quạt Cantor bỏ đi đỉnh)
Định nghĩa $\varphi \colon C \times [0, 1) \to F \setminus \{ v \}$ bởi $\varphi(c, t) = ((1 - t) c + t/2, t)$. Đây là một song ánh liên tục với ánh xạ ngược liên tục $(x, y) \mapsto ((x - y/2)/(1 - y), y)$. Vậy $F \setminus \{ v \}$ đồng phôi với $C \times [0, 1)$.

$\operatorname{ind} (C \times [0, 1)) \le 1$. Các tập $U \times J$, với $U$ vừa mở vừa đóng trong $C$ và $J$ là một khoảng mở của $[0, 1)$, tạo thành một cơ sở. Bao đóng của $U \times J$ là $U \times \overline{J}$, nên biên của nó là $U \times (\overline{J} \setminus J)$, và tập này nằm trong $C \times \{ a, b \}$ với hai đầu mút $a, b$ của $J$. Không gian $C \times \{ a, b \}$ là hợp của hai bản sao vừa mở vừa đóng của $C$, nên nó có một cơ sở gồm các tập vừa mở vừa đóng và $\operatorname{ind} \le 0$. Theo @lem:indd-subspace, biên có $\operatorname{ind} \le 0$.

Không điểm nào có những lân cận vừa mở vừa đóng nhỏ. Cho $W$ vừa mở vừa đóng trong $F \setminus \{ v \}$ và $p = \varphi(c, t) \in W$. Cung $\varphi(\{ c \} \times [0, 1))$ liên thông, và nó giao với $W$ theo một tập vừa mở vừa đóng khác rỗng của cung, nên nó nằm trong $W$. Bao đóng của nó chứa $(c, 0)$ và $v$, hai điểm cách nhau hơn $1$. Vậy $W$ có đường kính lớn hơn $1$, và $p$ không có lân cận vừa mở vừa đóng nào nằm trong hình cầu $B(p, \frac12)$. Vậy $\operatorname{ind} (F \setminus \{ v \}) = 1$, và theo @thm:indd-coincidence, cũng có $\dim (F \setminus \{ v \}) = 1$.

Tại mỗi điểm, không gian là tích của một không gian 0 chiều và một đoạn. Hãy so sánh với không gian Erdős (@prop:indd-erdos): nó cũng có $\operatorname{ind} = 1$ và không có những lân cận vừa mở vừa đóng nhỏ tại điểm nào, nhưng nó không chứa cung nào, vì nó hoàn toàn không liên thông. Toàn bộ quạt $F$ cũng có chiều $1$ (@exr:indd-fan-vertex).
:::

## Đường thẳng và mặt phẳng Sorgenfrey

Đường thẳng Sorgenfrey $\mathbb{R}_{\ell}$ có các khoảng nửa mở $[a, b)$ làm một cơ sở (@ex:tsp-sorgenfrey). Mỗi khoảng như vậy vừa mở vừa đóng: phần bù của nó $(-\infty, a) \cup [b, \infty)$ là một hợp của các khoảng nửa mở. Vậy $\mathbb{R}_{\ell}$ có một cơ sở gồm các tập vừa mở vừa đóng, nó chính quy, và $\operatorname{ind} \mathbb{R}_{\ell} = 0$. Nó là một không gian Lindelöf (@prop:sax-sorgenfrey). Vậy theo @prop:indd-zero, phần 3 và phần 2, nó chuẩn tắc và $\operatorname{Ind} \mathbb{R}_{\ell} = \dim \mathbb{R}_{\ell} = 0$. Nó không khả mêtric: nó khả li nhưng không thỏa tiên đề đếm được thứ hai (@prop:sax-sorgenfrey), trong khi một không gian mêtric khả li thì thỏa tiên đề đếm được thứ hai (@thm:sax-second-countable).

::: example ex:indd-sorgenfrey-plane (Mặt phẳng Sorgenfrey)
Mặt phẳng Sorgenfrey $\mathbb{R}_{\ell}^2$ có cơ sở gồm các hình chữ nhật $[a, b) \times [c, d)$. Mỗi hình chữ nhật như vậy vừa mở vừa đóng, vì phần bù của nó là hợp của các tập mở $((-\infty, a) \cup [b, \infty)) \times \mathbb{R}$ và $\mathbb{R} \times ((-\infty, c) \cup [d, \infty))$. Vậy $\operatorname{ind} \mathbb{R}_{\ell}^2 = 0$. Không gian này chính quy, và không chuẩn tắc (@prop:sax-sorgenfrey-plane). Sorgenfrey đã chỉ ra rằng $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$ không chuẩn tắc [@sorgenfrey1947]. Vậy trong cuốn sách này, $\operatorname{Ind} \mathbb{R}_{\ell}^2$ và $\dim \mathbb{R}_{\ell}^2$ không được định nghĩa. Vậy tích của hai không gian chuẩn tắc có $\operatorname{Ind} = 0$ thậm chí có thể không chuẩn tắc.
:::

::: check chk:indd-examples
1. Chỉ ra rằng $\varphi(c, t)$ nằm trên đoạn thẳng từ $(c, 0)$ đến $v$.
2. Vì sao biên của $U \times J$ trong $C \times [0, 1)$ có nhiều nhất hai “lớp”?
3. Vì sao $[0, 1)$ đóng trong $\mathbb{R}_{\ell}$?
:::
