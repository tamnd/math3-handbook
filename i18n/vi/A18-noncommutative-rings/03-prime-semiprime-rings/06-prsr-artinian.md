---
title: "Trường hợp Artin và căn Jacobson"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/06-prsr-artinian.md
source_hash: "deb58160"
translator: agent
reviewed_by: ""
---

Với một vành Artin trái, căn nguyên tố chính là căn Jacobson của A6. Trong trường hợp tổng quát, một căn thứ ba nằm giữa hai căn đó, và mỗi bước trong hai bước có thể là bao hàm thực sự.

::: proposition prop:prsr-artinian (Vành Artin trái) {lean="none: Mathlib has Ring.jacobson but no prime radical of a noncommutative ring"}
Cho $R$ là một vành Artin trái. Khi đó $\operatorname{Nil}_*(R) = J(R)$, và iđêan này là iđêan trái nil lớn nhất và là iđêan nil lớn nhất của $R$. Hơn nữa, $R$ là nửa nguyên tố khi và chỉ khi $R$ là [[semisimple-ring|nửa đơn]].
:::

::: proof
Theo A6, @thm:jrad-artinian-nilpotent, [[jacobson-radical|căn Jacobson]] $J(R)$ lũy linh. Một iđêan lũy linh nằm trong mọi iđêan nguyên tố (@sec:prsr-prime-radical), nên $J(R) \subseteq \operatorname{Nil}_*(R)$. Theo @thm:prsr-prime-radical[2], $\operatorname{Nil}_*(R)$ là một iđêan nil, nên nó nằm trong $J(R)$ theo A6, @prop:jrad-nil-in-radical. Vậy $\operatorname{Nil}_*(R) = J(R)$. Cũng kết quả đó của A6 đặt mọi iđêan trái nil vào trong $J(R)$, nên $J(R)$ là iđêan trái nil lớn nhất, và cũng là iđêan nil lớn nhất.

Theo @prop:prsr-semiprime, $R$ là nửa nguyên tố khi và chỉ khi $\operatorname{Nil}_*(R) = 0$, tức là khi và chỉ khi $J(R) = 0$. Theo A6, @thm:jrad-semisimple-quotient, phần 2, điều này xảy ra khi và chỉ khi $R$ là nửa đơn.
:::

Một chứng minh thứ hai cho $J(R) \subseteq \operatorname{Nil}_*(R)$ dùng định lý Levitzki. Một vành Artin trái là Noether trái (A6, @thm:jrad-hopkins-levitzki). Vậy $\operatorname{Nil}_*(R)$ là iđêan trái nil lớn nhất theo @thm:prsr-levitzki, và nó chứa $J(R)$, vì $J(R)$ là nil theo A6, @thm:jrad-artinian-nilpotent.

## Một căn nằm giữa hai căn

::: lemma lem:prsr-nil-sum (Tổng của các iđêan nil) {lean="none: Mathlib has IsNilpotent but no lemma on sums of nil two-sided ideals"}
Cho $I$ và $K$ là các iđêan nil của một vành $R$. Khi đó $I + K$ là một iđêan nil. Vậy tổng của tất cả các iđêan nil của $R$ là một iđêan nil.
:::

::: proof
Cho $a \in I$ và $b \in K$, và cho $b^n = 0$. Khai triển $(a + b)^n$ thành một tổng của $2^n$ tích, mỗi tích có $n$ thừa số. Tích $b \cdots b$ là $b^n = 0$, và mỗi tích còn lại có một thừa số $a$, nên nó thuộc iđêan $I$. Vậy $(a + b)^n \in I$, nên $\big( (a + b)^n \big)^m = 0$ với một $m$ nào đó, và $a + b$ lũy linh.

Một phần tử của tổng của tất cả các iđêan nil thuộc một tổng của hữu hạn iđêan trong số đó. Bằng quy nạp theo số các số hạng, tổng hữu hạn này là nil.
:::

Tổng của tất cả các iđêan nil là iđêan nil lớn nhất của $R$. Ta gọi nó là căn nil trên và viết $\operatorname{Nil}^*(R)$; Chương 12 nghiên cứu căn này. Căn nguyên tố là một iđêan nil (@thm:prsr-prime-radical), và một iđêan nil nằm trong $J(R)$ (A6, @prop:jrad-nil-in-radical). Vậy
$$ \operatorname{Nil}_*(R) \subseteq \operatorname{Nil}^*(R) \subseteq J(R) . $$ {#eq:prsr-radical-chain}
Với một vành Artin trái, ba căn này bằng nhau, theo @prop:prsr-artinian. Với một vành Noether trái, hai căn đầu bằng nhau, theo @thm:prsr-levitzki. Trong một vành giao hoán, hai căn đầu cũng bằng nhau: cả hai đều là tập các phần tử lũy linh (@sec:prsr-prime-radical).

## Mỗi bước có thể là bao hàm thực sự

::: example ex:prsr-local (Một căn không nil)
Cho $p$ là một số nguyên tố, và cho $\mathbb{Z}_{(p)}$ là vành các thương $a/b$ với $a, b \in \mathbb{Z}$ và $p \nmid b$. Đây là một miền giao hoán, nên $\operatorname{Nil}_*(\mathbb{Z}_{(p)}) = \operatorname{Nil}^*(\mathbb{Z}_{(p)}) = 0$. Nó là một [[local-ring|vành địa phương]] với $J(\mathbb{Z}_{(p)}) = p\mathbb{Z}_{(p)}$ (A6, @sec:jrad-examples). Vậy bước thứ hai của @eq:prsr-radical-chain là bao hàm thực sự.
:::

Bước thứ nhất chỉ có thể là bao hàm thực sự trong các vành không giao hoán và không Noether trái. Những vành như vậy có tồn tại. Chẳng hạn, Greenfeld dựng các đại số nguyên tố có iđêan lũy linh địa phương khác không, và các iđêan như vậy là nil [@greenfeld2017]. Ví dụ của chúng tôi là một vành các từ. Chúng tôi đã tự kiểm tra nó, và chúng tôi đưa ra một chứng minh đầy đủ.

Cho $v(i)$ là số mũ của $2$ trong số nguyên $i \geq 1$, nên $v(1) = 0$, $v(2) = 1$, $v(12) = 2$. Từ thước kẻ là từ vô hạn
$$ w = w_1 w_2 w_3 \cdots , \qquad w_i = x_{v(i)} , $$
trên các chữ cái $x_0, x_1, x_2, \dots$, nên $w = x_0 x_1 x_0 x_2 x_0 x_1 x_0 x_3 x_0 \cdots$. Một đoạn của $w$ là một từ hữu hạn $w_i w_{i+1} \cdots w_j$ với $i \leq j$, hoặc là từ rỗng $1$. Ta dùng hai sự kiện.

(F1) Các chữ cái $x_j$ với $j > m$ nằm ở các vị trí $i$ chia hết cho $2^{m+1}$. Mỗi dãy $2^{m+1}$ vị trí liên tiếp đều chứa một vị trí như vậy. Vậy một đoạn trên các chữ cái $x_0, \dots, x_m$ có độ dài không quá $2^{m+1} - 1$.

(F2) Cho $u = w_i \cdots w_j$ là một đoạn trên các chữ cái $x_0, \dots, x_m$, và cho $t \geq 0$. Với $i \leq s \leq j$, ta có $v(s) \leq m$, nên $v(s + t 2^{m+1}) = v(s)$. Vậy $u$ cũng nằm ở các vị trí từ $i + t 2^{m+1}$ đến $j + t 2^{m+1}$.

Chương trình của chúng ta xác nhận (F1) với $m < 10$. Nó cũng xác nhận (F2) cho $273$ đoạn có độ dài không quá $8$ bắt đầu trong $512$ vị trí đầu tiên, bên trong $4096$ chữ cái đầu tiên của $w$.

::: example ex:prsr-ruler (Một vành nguyên tố có một iđêan nil khác không)
Cho $k$ là một trường, và cho $R$ là không gian vectơ có cơ sở là các đoạn của $w$. Tích của hai đoạn $u$ và $u'$ là từ $u u'$ nếu từ này là một đoạn của $w$, và là $0$ trong trường hợp ngược lại. Một từ nằm bên trong một đoạn cũng là một đoạn, nên cả $(u u') u''$ và $u (u' u'')$ đều là $u u' u''$ nếu từ này là một đoạn, và là $0$ trong trường hợp ngược lại. Vậy $R$ là một vành với phần tử đơn vị $1$ là từ rỗng. Cho $I$ là không gian con sinh bởi các đoạn khác rỗng. Nó là một iđêan, và $R/I \cong k$. Ta chỉ ra rằng $\operatorname{Nil}_*(R) = 0$ và $\operatorname{Nil}^*(R) = J(R) = I$.

$R$ là nguyên tố. Cho $a, b \in R$ khác không, $a = \sum a_p p$ và $b = \sum b_q q$, với tổng lấy trên các đoạn $p$ và $q$. Chọn $p_0$ có độ dài lớn nhất với $a_{p_0} \neq 0$, và $q_0$ có độ dài lớn nhất với $b_{q_0} \neq 0$. Nếu $p_0$ hoặc $q_0$ là từ rỗng, đặt $u = 1$; khi đó $p_0 u q_0$ là một đoạn. Trong trường hợp ngược lại, cho $p_0$ nằm ở các vị trí từ $i$ đến $i'$, và cho $m$ là một cận trên của các chỉ số của các chữ cái trong $q_0$. Theo (F2), $q_0$ cũng nằm ở các vị trí bắt đầu tại một $j > i'$ nào đó. Cho $u$ là đoạn ở các vị trí từ $i' + 1$ đến $j - 1$. Khi đó $p_0 u q_0$ là một đoạn. Trong $a u b = \sum a_p b_q \, p u q$, một số hạng $p u q$ bằng $p_0 u q_0$ có $|p| + |q| = |p_0| + |q_0|$, nên $|p| = |p_0|$ và $|q| = |q_0|$, và khi đó $p = p_0$ và $q = q_0$. Vậy $p_0 u q_0$ có hệ số $a_{p_0} b_{q_0} \neq 0$, và $a R b \neq 0$. Do đó $\operatorname{Nil}_*(R) = 0$.

$I$ là nil. Cho $f \in I$, và cho $m$ là một cận trên của các chỉ số của các chữ cái trong các đoạn có mặt trong $f$. Mỗi số hạng của $f^n$ là một tích của $n$ đoạn khác rỗng trên các chữ cái $x_0, \dots, x_m$. Nếu số hạng đó khác $0$, thì nó là một đoạn có độ dài ít nhất $n$ trên các chữ cái này. Theo (F1), $f^n = 0$ với $n \geq 2^{m+1}$.

Vậy $I \subseteq \operatorname{Nil}^*(R) \subseteq J(R) \neq R$. Vì $R/I \cong k$ là một trường, $I$ là một iđêan tối đại, nên $I = \operatorname{Nil}^*(R) = J(R)$.
:::

Nói riêng, $I$ là nil nhưng không lũy linh, vì một iđêan lũy linh nằm trong $\operatorname{Nil}_*(R) = 0$. Theo @thm:prsr-levitzki, $R$ không là Noether trái.

@fig:prsr-radicals so sánh vành này với $\mathbb{Z}_{(p)}$ và với các vành Artin trái.

::: figure fig:prsr-radicals {fig=a18-prsr-radicals width=0.9}
Dây chuyền $\operatorname{Nil}_*(R) \subseteq \operatorname{Nil}^*(R) \subseteq J(R)$ trong ba vành. Với một vành Artin trái, ba căn bằng nhau. Với vành các từ của @ex:prsr-ruler, bước thứ nhất là bao hàm thực sự, và với $\mathbb{Z}_{(p)}$, bước thứ hai là bao hàm thực sự.
:::

::: check chk:prsr-artinian

1. Tìm $\operatorname{Nil}_*$, $\operatorname{Nil}^*$ và $J$ của vành tam giác $T_k$ trên một trường $k$.
2. Tìm ba vị trí đầu tiên của $x_2$ trong $w$, và đoạn dài nhất trên các chữ cái $x_0$ và $x_1$.
3. Trong $\mathbb{Z}_{(p)}$, chỉ ra rằng $1 + p$ là một phần tử khả nghịch.
:::
