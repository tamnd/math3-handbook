---
title: Ví dụ
source: content/A1-linear-algebra/04-spaces/02-examples.md
source_hash: "ea2bacb1"
translator: agent
reviewed_by: ""
---

Một không gian vectơ cần một tập hợp, một phép cộng, một phép nhân vô hướng, một vectơ không và các vectơ đối, và tám quy tắc phải được thỏa mãn. Trong mỗi ví dụ dưới đây, các phép toán tác động lên những con số mà đối tượng mang theo: thành phần, hệ số hoặc giá trị. Khi đó các quy tắc đúng vì chính những quy tắc ấy đúng cho số thực. Mục này điểm qua các ví dụ mà phần còn lại của tập sách sẽ dùng.

## Danh sách và bảng số

Không gian $\mathbb{R}^n$ là ví dụ đầu tiên, theo @prop:vector-arithmetic. Tập $\mathbb{R}^{m \times n}$ các ma trận cỡ $m \times n$ là ví dụ thứ hai. Các ma trận cùng cỡ cộng với nhau theo từng phần tử, và một số nhân với từng phần tử (@sec:matrices-as-maps). Vectơ không là ma trận không, và vectơ đối của $A = [a_{ij}]$ là $-A = [-a_{ij}]$. Mỗi quy tắc trong tám quy tắc là một quy tắc của số thực tại mỗi vị trí trong $mn$ vị trí. Thực ra một ma trận cỡ $m \times n$ là một danh sách $mn$ số được viết thành hình chữ nhật, và các phép toán không để ý đến hình dạng đó. Xét như một không gian vectơ, $\mathbb{R}^{2 \times 3}$ chính là $\mathbb{R}^6$ với các thành phần được xếp thành hai hàng.

Tích ma trận không đóng vai trò gì ở đây. Không gian vectơ không có phép nhân hai vectơ với nhau, và khi coi ma trận là vectơ, ta chỉ dùng tổng và bội của chúng.

## Đa thức

Với số tự nhiên $n \ge 0$, gọi $\mathcal{P}_n$ là tập các đa thức
$$ p(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n $$
với các hệ số thực $a_0, \dots, a_n$. Bậc của $p$ là số $k$ lớn nhất có $a_k \neq 0$, nên $\mathcal{P}_n$ chứa các đa thức có bậc không quá $n$ và đa thức không, đa thức có mọi hệ số bằng 0. Hai đa thức cộng với nhau theo từng hệ số, và một số nhân với từng hệ số:
$$ (p + q)(x) = (a_0 + b_0) + (a_1 + b_1)x + \dots + (a_n + b_n)x^n, \qquad (cp)(x) = ca_0 + ca_1 x + \dots + ca_n x^n . $$
Tổng và bội lại thuộc $\mathcal{P}_n$. Một đa thức của $\mathcal{P}_n$ được xác định bởi danh sách hệ số $(a_0, a_1, \dots, a_n)$ của nó trong $\mathbb{R}^{n+1}$, và hai phép toán tác động lên các danh sách này đúng như các phép toán của $\mathbb{R}^{n+1}$. Vì vậy tám quy tắc đúng trong $\mathcal{P}_n$ vì chúng đúng trong $\mathbb{R}^{n+1}$, và $\mathcal{P}_n$ là một không gian vectơ.

::: example ex:polynomial-sum (Tổng của hai đa thức)
Lấy $p(x) = 1 + x - x^2$ và $q(x) = -2 + x^2$ trong $\mathcal{P}_2$. Tổng của chúng là $(p + q)(x) = -1 + x$, một đa thức bậc 1, vẫn thuộc $\mathcal{P}_2$. Viết theo danh sách hệ số, tổng này là $(1, 1, -1) + (-2, 0, 1) = (-1, 1, 0)$. Hình (a) của @fig:polynomial-space vẽ ba đồ thị. Tại mỗi $x$, độ cao của $p + q$ bằng tổng độ cao của $p$ và $q$.
:::

::: figure fig:polynomial-space {fig=a1-polynomial-space width=0.95}
Đa thức xem như vectơ. (a) Hai parabol $p(x) = 1 + x - x^2$ và $q(x) = -2 + x^2$ có tổng là đường thẳng $p + q$, cũng thuộc $\mathcal{P}_2$. (b) Các bội $2p$, $p/2$ và $-p$ kéo giãn đồ thị của $p$ lên và xuống so với trục $x$.
:::

Tập $\mathcal{P}$ gồm mọi đa thức, với bậc tùy ý, cũng là một không gian vectơ. Hai đa thức của $\mathcal{P}$ có bậc không quá $n$ với một $n$ nào đó, nên cả hai cùng nằm trong $\mathcal{P}_n$, và ở đó ta có thể cộng chúng và kiểm tra các quy tắc. Mỗi $\mathcal{P}_n$ nằm trong $\mathcal{P}$, và $\mathcal{P}_0 \subseteq \mathcal{P}_1 \subseteq \mathcal{P}_2 \subseteq \cdots$. Không gian $\mathcal{P}$ không phải là một $\mathbb{R}^k$ trá hình, với bất kỳ $k$ nào: Chương 5 chỉ ra rằng nó quá lớn.

## Hàm số

Các hệ số của đa thức cho ta một cách cộng đa thức. Các giá trị cho ta một cách khác. Giá trị của $p + q$ tại $x$ là $p(x) + q(x)$, và cách cộng này dùng được cho mọi hàm số nhận giá trị thực, không riêng gì đa thức. Cho $S$ là một tập hợp. Ta ký hiệu $\mathcal{F}(S)$ là tập mọi hàm số $f$ từ $S$ vào $\mathbb{R}$. Với $f$ và $g$ thuộc $\mathcal{F}(S)$ và một số thực $c$, tổng $f + g$ và bội $cf$ là các hàm số có giá trị
$$ (f + g)(s) = f(s) + g(s), \qquad (cf)(s) = c\,f(s) \qquad \text{với mỗi } s \text{ thuộc } S. $$ {#eq:pointwise}
Ta nói các phép toán tác động theo từng điểm. Vectơ không của $\mathcal{F}(S)$ là hàm số không, có giá trị 0 tại mọi điểm, và vectơ đối của $f$ là hàm số $-f$ có giá trị $(-f)(s) = -f(s)$.

::: proposition prop:function-space (Các hàm số lập thành một không gian vectơ)
Với mỗi tập hợp $S$, tập $\mathcal{F}(S)$ các hàm số từ $S$ vào $\mathbb{R}$, cùng với các phép toán @eq:pointwise, hàm số không và các hàm đối $-f$, là một không gian vectơ.
:::

::: proof
Tổng và bội trong @eq:pointwise là các hàm số từ $S$ vào $\mathbb{R}$, nên chúng thuộc $\mathcal{F}(S)$. Hai hàm số bằng nhau khi chúng có cùng giá trị tại mỗi điểm. Vì vậy mỗi quy tắc là một khẳng định về các giá trị tại mỗi điểm $s$, và tại đó nó là một quy tắc của số thực. Chẳng hạn, quy tắc 7 đòi hỏi $c(f + g) = cf + cg$. Tại điểm $s$, vế trái có giá trị $c\,(f(s) + g(s))$, vế phải có giá trị $c\,f(s) + c\,g(s)$, và hai giá trị này bằng nhau theo luật phân phối của số thực. Quy tắc 3 tại $s$ là $f(s) + 0 = f(s)$, và quy tắc 4 là $f(s) + (-f(s)) = 0$. Các quy tắc còn lại được kiểm tra tương tự.
:::

Mệnh đề đúng với mọi tập $S$, dù nhỏ hay lớn. Khi $S = \{1, 2, \dots, n\}$, một hàm số trên $S$ là một danh sách $n$ giá trị, và @sec:r-n đã đọc các vectơ của $\mathbb{R}^n$ theo cách này. Khi đó các phép toán @eq:pointwise chính là các phép toán của $\mathbb{R}^n$, nên $\mathbb{R}^n$ chính là $\mathcal{F}(\{1, \dots, n\})$. Khi $S$ là đoạn $[0, 1]$, một vectơ là một hàm số trên cả đoạn, và đồ thị của nó là một đường cong. @fig:function-space đặt hai trường hợp cạnh nhau.

::: figure fig:function-space {fig=a1-function-space width=0.95}
Hai vectơ của không gian hàm. (a) Một hàm số trên tập $\{1, 2, 3\}$ có ba giá trị, ở đây là 2, $-1$ và 1.5, nên nó là vectơ $(2, -1, 1.5)$ của $\mathbb{R}^3$. (b) Một hàm số $f$ trên đoạn $[0, 1]$ có giá trị tại mỗi điểm trong vô số điểm. Bội $2f$ nhân đôi mỗi giá trị.
:::

Tương tự, $\mathbb{R}^{m \times n}$ là $\mathcal{F}(S)$ với $S$ là tập các cặp $(i, j)$ có $1 \le i \le m$ và $1 \le j \le n$, còn $\mathcal{P}_n$ nằm trong $\mathcal{F}(\mathbb{R})$, vì mỗi đa thức là một hàm số trên đường thẳng thực. Hai đa thức khác nhau có giá trị khác nhau tại một điểm nào đó, nên hai cách cộng đa thức, theo hệ số và theo giá trị, cho cùng một đa thức.

## Dãy số

Một dãy số thực $(a_0, a_1, a_2, \dots)$ là một hàm số trên tập $\{0, 1, 2, \dots\}$: nó biến $k$ thành $a_k$. Theo @prop:function-space, các dãy số lập thành một không gian vectơ. Các dãy cộng với nhau theo từng số hạng và một số nhân với từng số hạng, như trong hình thứ ba của @fig:spaces-opening. Một dãy số là một vectơ có vô hạn thành phần.

::: example ex:fibonacci-sum (Các dãy theo quy tắc Fibonacci)
Dãy Fibonacci $(0, 1, 1, 2, 3, 5, 8, 13, \dots)$ và dãy Lucas $(2, 1, 3, 4, 7, 11, 18, 29, \dots)$ đều tuân theo quy tắc
$$ a_{k+2} = a_{k+1} + a_k \qquad \text{với } k = 0, 1, 2, \dots $$ {#eq:fibonacci-rule}
Tổng của chúng là $(2, 2, 4, 6, 10, 16, 26, 42, \dots)$, và tổng này cũng tuân theo quy tắc đó: $4 = 2 + 2$, $6 = 4 + 2$, $10 = 6 + 4$. Đây không phải chuyện tình cờ. Nếu $\mathbf{a}$ và $\mathbf{b}$ tuân theo @eq:fibonacci-rule thì
$$ a_{k+2} + b_{k+2} = (a_{k+1} + a_k) + (b_{k+1} + b_k) = (a_{k+1} + b_{k+1}) + (a_k + b_k), $$
nên $\mathbf{a} + \mathbf{b}$ tuân theo quy tắc đó. Tương tự, $c\mathbf{a}$ cũng tuân theo, và dãy không cũng vậy.
:::

Như vậy tập các dãy tuân theo @eq:fibonacci-rule đóng với hai phép toán. Mục sau chỉ ra rằng một tập như vậy tự nó là một không gian vectơ, không cần kiểm tra lại tám quy tắc. Điều tương tự đúng cho tập nghiệm của một hệ thuần nhất $A\mathbf{x} = \mathbf{0}$ (@prop:homogeneous-closed). Trong mỗi trường hợp, tập hợp nằm trong một không gian vectơ lớn hơn và đóng với các phép toán của không gian đó. Những tập như vậy là chủ đề của @sec:subspaces.

Thư viện Lean của cuốn sách viết $\mathcal{F}(S)$ thành kiểu `S → ℝ` các hàm của Lean. Mathlib đã biến nó thành một môđun trên $\mathbb{R}$, với các phép toán @eq:pointwise, và định lý gắn kèm dựng tám quy tắc từ môđun đó.

::: lean prop:function-space
:::

::: check chk:examples
1. Trong $\mathcal{P}_3$, hãy tính $2(1 - x + x^3) - 3(x - x^2)$. Danh sách hệ số của nó trong $\mathbb{R}^4$ là gì?
2. Cho $S = \{a, b\}$ là một tập có hai điểm. $\mathcal{F}(S)$ thực chất là không gian nào của Chương 1?
3. Dãy $(1, 3, 4, 7, 11, \dots)$ tuân theo @eq:fibonacci-rule. Hãy viết nó thành tổng của một bội của dãy Fibonacci và một bội của dãy Lucas.
:::
