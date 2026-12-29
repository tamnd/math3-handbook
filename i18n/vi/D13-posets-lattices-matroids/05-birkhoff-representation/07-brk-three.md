---
title: "Ba dàn từ các chương trước"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/07-brk-three.md
source_hash: "e7443467"
translator: agent
reviewed_by: ""
---

Ba họ từ các chương trước mang một thứ tự tự nhiên: các cặp ghép ổn định của Chương 12 của D1, các phản xích cực đại của Chương 1 và các phân hoạch trong một hộp của Chương 4 của D2. Mục này chỉ ra rằng mỗi họ đó là một dàn phân phối. Với hai họ đầu, chứng minh đưa họ vào một tích của các xích, và hội và giao tác động trên từng tọa độ. Trong mỗi trường hợp, ta tìm các phần tử bất khả quy đối với hội trong một ví dụ nhỏ, và do đó tìm được tập sắp thứ tự mà @thm:brk-birkhoff cho.

## Cặp ghép ổn định

Ta dùng bối cảnh của Chương 12 của D1. Có $n \ge 1$ người đề nghị và $n$ người nhận. Mỗi người đề nghị có một danh sách mọi người nhận theo thứ tự ưu tiên ngặt, và mỗi người nhận có một danh sách như vậy gồm mọi người đề nghị. Một cặp ghép là một cặp ghép hoàn hảo giữa những người đề nghị và những người nhận. Với một cặp ghép $M$, ta viết $M(p)$ cho bạn ghép của người đề nghị $p$ và $M(r)$ cho bạn ghép của người nhận $r$. Một cặp ghép là ổn định khi nó không có cặp chặn nào (@def:stable-matching). Theo @thm:gale-shapley, có ít nhất một cặp ghép ổn định.

Với hai người nhận $r$ và $r'$, người đề nghị $p$ *thích $r$ ít nhất bằng* $r'$ khi $r = r'$ hoặc $p$ thích $r$ hơn $r'$. Vì các danh sách là ngặt, nên với hai người nhận bất kỳ, $p$ thích một người ít nhất bằng người kia. Với các cặp ghép $M$ và $M'$, viết $M \le M'$ khi mỗi người đề nghị $p$ thích $M'(p)$ ít nhất bằng $M(p)$. Đây là một thứ tự bộ phận. Nó có tính phản xạ và tính bắc cầu, vì mỗi danh sách là một thứ tự ngặt. Nếu $M \le M'$ và $M' \le M$, thì $M(p) = M'(p)$ với mỗi $p$, nên $M = M'$. Ta gọi nó là *thứ tự của những người đề nghị*.

::: proposition prop:brk-stable (Các cặp ghép ổn định lập thành một dàn phân phối) {lean="none: Mathlib has no stable matchings; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cố định $n \ge 1$ và các danh sách của $n$ người đề nghị và $n$ người nhận. Tập các cặp ghép ổn định, với thứ tự của những người đề nghị, là một dàn phân phối. Với các cặp ghép ổn định $M$ và $M'$:

1. hội $M \vee M'$ cho mỗi người đề nghị $p$ người nhận mà $p$ thích hơn trong hai người $M(p)$ và $M'(p)$, và giao $M \wedge M'$ cho $p$ người mà $p$ ít thích hơn;
2. trong $M \vee M'$, mỗi người nhận $r$ nhận người đề nghị mà $r$ ít thích hơn trong hai người $M(r)$ và $M'(r)$, và trong $M \wedge M'$, người nhận $r$ nhận người mà $r$ thích hơn.
:::

::: proof
*Hai cặp ghép ổn định.* Cho $M$ và $M'$ là ổn định, và cho $p$ là một người đề nghị thích $r = M(p)$ hơn $M'(p)$. Ta chỉ ra rằng $r$ thích $M'(r)$ hơn $p$. Vì $M'(p) \ne r$, nên cũng có $M'(r) \ne p$. Giả sử $r$ thích $p$ hơn $M'(r)$. Khi đó $p$ và $r$ đều thích người kia hơn bạn ghép của mình trong $M'$. Như vậy $(p, r)$ là một cặp chặn của $M'$, điều này không thể xảy ra. Vì danh sách của $r$ là ngặt, nên $r$ thích $M'(r)$ hơn $p$.

*Hội là một cặp ghép.* Gọi $N(p)$ là người nhận mà $p$ thích hơn trong hai người $M(p)$ và $M'(p)$. Giả sử hai người đề nghị $p \ne q$ có $N(p) = N(q) = r$. Vì $M$ và $M'$ là các cặp ghép, nên $r$ không thể đồng thời là $M(p)$ và $M(q)$, cũng không thể đồng thời là $M'(p)$ và $M'(q)$. Vậy ta có thể giả thiết rằng $r = M(p) = M'(q)$. Khi đó $M'(p) \ne r$, và do đó $p$ thích $r = M(p)$ hơn $M'(p)$. Theo bước thứ nhất, $r$ thích $M'(r) = q$ hơn $p$. Tương tự, $q$ thích $r = M'(q)$ hơn $M(q)$, và bước thứ nhất, với $M$ và $M'$ đổi vai cho nhau, chỉ ra rằng $r$ thích $M(r) = p$ hơn $q$. Hai sự ưu tiên này mâu thuẫn với nhau. Vậy $N$ nhận $n$ giá trị khác nhau trên $n$ người đề nghị, và nó là một cặp ghép hoàn hảo.

*Mỗi người nhận nhận bạn ghép kém hơn.* Cho $r$ là một người nhận. Nếu $M(r) = M'(r)$, thì không có gì phải chứng minh. Trong trường hợp còn lại, đặt $p = N(r)$, và giả sử $N(p) = M(p) = r$; trường hợp $N(p) = M'(p)$ cũng như vậy. Khi đó $M'(p) \ne r$, nên $p$ thích $M(p)$ hơn $M'(p)$. Theo bước thứ nhất, $r$ thích $M'(r)$ hơn $p = M(r)$. Vậy $N(r)$ là bạn ghép mà $r$ ít thích hơn.

*Hội là ổn định.* Giả sử $(p, r)$ là một cặp chặn của $N$. Người đề nghị $p$ thích $r$ hơn $N(p)$, và do đó thích $r$ hơn cả $M(p)$ lẫn $M'(p)$. Người nhận $r$ thích $p$ hơn $N(r)$, và $N(r)$ là $M(r)$ hoặc $M'(r)$; giả sử $N(r) = M(r)$. Khi đó $r \ne M(p)$, $p$ thích $r$ hơn $M(p)$, và $r$ thích $p$ hơn $M(r)$. Vậy $(p, r)$ là một cặp chặn của $M$, điều này không thể xảy ra. Trường hợp $N(r) = M'(r)$ cho một cặp chặn của $M'$ theo cùng cách đó.

*Cận trên nhỏ nhất.* Theo định nghĩa của $N$, ta có $M \le N$ và $M' \le N$. Cho $K$ là một cặp ghép ổn định với $M \le K$ và $M' \le K$. Mỗi người đề nghị $p$ thích $K(p)$ ít nhất bằng $M(p)$ và $M'(p)$, và do đó ít nhất bằng $N(p)$. Vậy $N \le K$, và $N = M \vee M'$.

*Giao.* Định nghĩa cặp ghép ổn định không thay đổi khi những người đề nghị và những người nhận đổi vai cho nhau. Áp dụng bốn bước đầu với các vai đã đổi. Chúng chỉ ra rằng cặp ghép $W$, trong đó mỗi người nhận nhận bạn ghép mà người đó thích hơn trong hai người $M(r)$ và $M'(r)$, là ổn định. Trong $W$, mỗi người đề nghị nhận bạn ghép mà người đó ít thích hơn trong hai người $M(p)$ và $M'(p)$. Vậy $W \le M$ và $W \le M'$. Nếu $K$ ổn định với $K \le M$ và $K \le M'$, thì mỗi $p$ thích $W(p)$ ít nhất bằng $K(p)$, nên $K \le W$, và $W = M \wedge M'$. Điều này chứng minh Phần 1 và Phần 2.

*Luật phân phối.* Hai cặp ghép ổn định bất kỳ đều có hội và giao, nên các cặp ghép ổn định lập thành một dàn. Cho $M_1$, $M_2$, $M_3$ là ổn định, và cố định một người đề nghị $p$. Viết $x$, $y$, $z$ cho $M_1(p)$, $M_2(p)$, $M_3(p)$, và viết $u \vee v$ và $u \wedge v$ lần lượt cho người nhận mà $p$ thích hơn và ít thích hơn trong hai người $u$ và $v$. Theo Phần 1, bạn ghép của $p$ trong $M_1 \wedge (M_2 \vee M_3)$ là $x \wedge (y \vee z)$, và trong $(M_1 \wedge M_2) \vee (M_1 \wedge M_3)$ là $(x \wedge y) \vee (x \wedge z)$. Danh sách của $p$ là một xích, nên ta có thể giả thiết rằng $p$ thích $z$ ít nhất bằng $y$. Khi đó $y \vee z = z$, và bạn ghép thứ nhất là $x \wedge z$. Ngoài ra $p$ thích $x \wedge y$ không hơn $x \wedge z$, nên bạn ghép thứ hai cũng là $x \wedge z$. Hai cặp ghép cho mỗi người đề nghị cùng một bạn ghép, nên chúng bằng nhau. Đây là luật của @def:dml-distributive.
:::

Các bước của chứng minh cũng cho thấy những người nhận nhìn thứ tự như thế nào. Nếu $M \le M'$, thì $M \vee M' = M'$, và theo Phần 2, mỗi người nhận thích $M(r)$ ít nhất bằng $M'(r)$. Ngược lại, giả thiết rằng mỗi người nhận thích $M(r)$ ít nhất bằng $M'(r)$. Theo Phần 2, $M \vee M'$ cho mỗi người nhận $M'(r)$, nên $M \vee M' = M'$ và $M \le M'$. Vậy thứ tự của những người nhận là đảo ngược của thứ tự của những người đề nghị. Dàn này hữu hạn và khác rỗng, nên nó có một phần tử lớn nhất. Trong phần tử đó, mỗi người đề nghị nhận người nhận tốt nhất trong số những người nhận mà người đó có trong các cặp ghép ổn định. Theo @exr:match-gs-optimal, đây là cặp ghép mà @alg:gale-shapley tìm ra. Tương tự, phần tử nhỏ nhất cho mỗi người nhận bạn ghép tốt nhất trong số những bạn ghép mà người đó có trong các cặp ghép ổn định.

::: example ex:brk-stable (Bốn người đề nghị và bốn người nhận)
Cho những người đề nghị là $A$, $B$, $C$, $D$ và những người nhận là $1$, $2$, $3$, $4$, với các danh sách sau, người tốt nhất đứng đầu:
$$ \begin{array}{llll} A\colon 1, 3, 2, 4 & B\colon 3, 1, 2, 4 & C\colon 4, 2, 3, 1 & D\colon 2, 4, 3, 1 \\ 1\colon D, C, A, B & 2\colon A, C, B, D & 3\colon C, A, D, B & 4\colon B, C, D, A \end{array} $$
Một chương trình thử cả $24$ cặp ghép hoàn hảo và tìm được sáu cặp ghép ổn định, là các cặp ghép $M_1, \dots, M_6$ của @fig:brk-stable. Có thể kiểm tra hai cặp ghép trong số đó bằng tay một cách dễ dàng. Trong $M_6 = \{A1, B3, C4, D2\}$, mỗi người đề nghị có lựa chọn đầu tiên của mình, nên không người đề nghị nào nằm trong một cặp chặn. Trong $M_1 = \{A2, B4, C3, D1\}$, mỗi người nhận có lựa chọn đầu tiên của mình. Lấy $M_3 = \{A1, B4, C2, D3\}$ và $M_4 = \{A3, B2, C4, D1\}$. Các bạn ghép tốt hơn của $A$, $B$, $C$, $D$ là $1$, $2$, $4$, $3$, nên $M_3 \vee M_4 = \{A1, B2, C4, D3\} = M_5$. Các bạn ghép kém hơn cho $M_3 \wedge M_4 = \{A3, B4, C2, D1\} = M_2$. Trong $M_5$, người nhận $1$ có $A$, và giữa hai bạn ghép của người đó, $A$ trong $M_3$ và $D$ trong $M_4$, người đó ít thích $A$ hơn, đúng như Phần 2 nói.

Các cặp ghép phủ đúng một cặp ghép là $M_2$, $M_3$, $M_4$ và $M_6$. Trong tập sắp thứ tự bốn phần tử này, $M_2$ nằm dưới $M_3$ và $M_4$, hai cặp ghép không so sánh được, và cả hai nằm dưới $M_6$. Tập sắp thứ tự này có sáu tập dưới: $\varnothing$, $\{M_2\}$, $\{M_2, M_3\}$, $\{M_2, M_4\}$, $\{M_2, M_3, M_4\}$ và tập gồm cả bốn phần tử. Vậy dàn của sáu cặp ghép ổn định là $J$ của tập sắp thứ tự này, đúng như @thm:brk-birkhoff nói.
:::

::: figure fig:brk-stable {fig=d13-brk-stable width=0.65}
Sáu cặp ghép ổn định của @ex:brk-stable theo thứ tự của những người đề nghị, với phần tử lớn nhất ở trên cùng. Mỗi cặp ghép được viết bằng bốn cặp của nó. Các cặp ghép được tô màu $M_2$, $M_3$, $M_4$ và $M_6$ là các phần tử bất khả quy đối với hội.
:::

Phương thức `Join` của `examples/D13/downsets` tính hội của hai cặp ghép. Một cặp ghép được lưu bằng danh sách `m`, trong đó `m[p]` là người nhận của người đề nghị `p`. Phần tử `RankP[p][r]` là vị trí của `r` trong danh sách của `p`, nên giá trị nhỏ hơn có nghĩa là người nhận tốt hơn:

```go file=examples/D13/downsets/stable.go region=join
c := make([]int, pr.N)
for p := range pr.N {
    c[p] = a[p]
    if pr.RankP[p][b[p]] < pr.RankP[p][a[p]] {
        c[p] = b[p]
    }
}
```

Các phép thử tạo $200$ bài toán với $5$ người đề nghị và các danh sách theo thứ tự ngẫu nhiên. Với mỗi bài toán, chúng tìm mọi cặp ghép ổn định và so sánh chúng với một phép thử trên cả $120$ cặp ghép hoàn hảo. Sau đó chúng kiểm tra Phần 1 và Phần 2, cận trên nhỏ nhất, luật phân phối và phần tử lớn nhất. Chúng cũng kiểm tra ví dụ ở trên.

## Các phản xích cực đại

Cho $P$ là một tập sắp thứ tự hữu hạn. Trong @sec:dlw-maximum, $\mathfrak{A}(P)$ là tập các phản xích cực đại của $P$, với $A \preceq B$ khi mỗi phần tử của $A$ nhỏ hơn hoặc bằng một phần tử nào đó của $B$. Theo @thm:dlw-maximum-antichains, nó là một dàn: hội của $A$ và $B$ là tập $\operatorname{Max}(A \cup B)$ các phần tử tối đại của $A \cup B$, và giao là tập $\operatorname{Min}(A \cup B)$ các phần tử tối tiểu của nó. Chương 1 nói rằng dàn này là dàn phân phối và để phần chứng minh lại cho chương này.

::: proposition prop:brk-maximum (Các phản xích cực đại lập thành một dàn phân phối) {lean="none: Mathlib has no lattice of maximum antichains; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Khi đó $\mathfrak{A}(P)$ là một dàn phân phối. Nếu $P \ne \varnothing$, đặt $w = w(P)$ và cho $C_1, \dots, C_w$ là một phân hoạch thành xích của $P$. Khi đó mỗi phản xích cực đại $A$ cắt mỗi $C_i$ tại đúng một phần tử $a_i$, và ánh xạ $A \mapsto (a_1, \dots, a_w)$ là một đồng cấu dàn đơn ánh từ $\mathfrak{A}(P)$ tới tích $C_1 \times \dots \times C_w$ của các xích.
:::

::: proof
Nếu $P = \varnothing$, thì phản xích duy nhất là $\varnothing$, nên $\mathfrak{A}(P)$ có một phần tử, và một dàn có một phần tử là dàn phân phối. Cho $P \ne \varnothing$. Theo @thm:dlw-dilworth, có một phân hoạch thành $w$ xích. Một phản xích cắt một xích tại nhiều nhất một phần tử. Một phản xích cực đại $A$ có $w$ phần tử, và chúng nằm trong $w$ xích $C_i$, nhiều nhất một phần tử trong mỗi xích. Vậy mỗi $C_i$ chứa đúng một phần tử của $A$. Viết $a_i(A)$ cho phần tử này. Khi đó $A = \{a_1(A), \dots, a_w(A)\}$, nên ánh xạ $\Phi(A) = (a_1(A), \dots, a_w(A))$ là đơn ánh.

*Thứ tự.* Ta chỉ ra rằng $A \preceq B$ khi và chỉ khi $a_i(A) \le a_i(B)$ với mọi $i$. Nếu $a_i(A) \le a_i(B)$ với mọi $i$, thì mỗi phần tử của $A$ nhỏ hơn hoặc bằng một phần tử của $B$. Ngược lại, cho $A \preceq B$, cố định $i$, và đặt $a = a_i(A)$ và $b = a_i(B)$. Cả hai nằm trong xích $C_i$, nên chúng so sánh được. Giả sử $b < a$. Vì $A \preceq B$, nên có $b' \in B$ với $a \le b'$. Khi đó $b < b'$, và cả hai nằm trong phản xích $B$, điều này không thể xảy ra. Vậy $a \le b$.

*Hội và giao.* Đặt $U = A \vee B = \operatorname{Max}(A \cup B)$. Vì $A \preceq U$ và $B \preceq U$, nên bước trên cho $a_i(A) \le a_i(U)$ và $a_i(B) \le a_i(U)$. Ngoài ra $a_i(U)$ nằm trong $U \subseteq A \cup B$ và trong $C_i$, và các phần tử duy nhất của $A \cup B$ trong $C_i$ là $a_i(A)$ và $a_i(B)$. Vậy $a_i(U)$ là phần tử lớn hơn trong hai phần tử $a_i(A)$ và $a_i(B)$. Tương tự, với $D = \operatorname{Min}(A \cup B) \subseteq A \cup B$, phần tử $a_i(D)$ là phần tử nhỏ hơn trong hai phần tử đó. Vậy $\Phi$ biến hội và giao thành hội và giao trong tích, nơi chúng tác động trên từng tọa độ.

*Luật phân phối.* Cho $A, B, E \in \mathfrak{A}(P)$ và cố định $i$. Viết $x$, $y$, $z$ cho $a_i(A)$, $a_i(B)$, $a_i(E)$ trong xích $C_i$. Như trong chứng minh của @prop:brk-stable, trong một xích có $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$. Vậy $\Phi(A \wedge (B \vee E))$ và $\Phi((A \wedge B) \vee (A \wedge E))$ bằng nhau ở mọi tọa độ. Vì $\Phi$ là đơn ánh, nên $A \wedge (B \vee E) = (A \wedge B) \vee (A \wedge E)$.
:::

@exr:brk-antichains chỉ ra rằng mọi dàn phân phối hữu hạn đều là $\mathfrak{A}(Q)$ với một tập sắp thứ tự $Q$ nào đó.

Trong @ex:dlw-swap, $\mathfrak{A}(P)$ cho các số từ $1$ tới $10$ là một hình vuông có bốn phần tử. Các phần tử bất khả quy đối với hội của nó là hai phản xích ở giữa $A = \{5, 6, 7, 8, 9\}$ và $B = \{4, 6, 7, 9, 10\}$, và chúng không so sánh được. Vậy $\mathfrak{A}(P)$ là $J$ của một phản xích có hai phần tử. Trong @ex:dlw-three-three, $\mathfrak{A}(P)$ là lưới của hai xích có ba phần tử. Các phần tử bất khả quy đối với hội của nó là $\{a_2, b_1\} \prec \{a_3, b_1\}$ và $\{a_1, b_2\} \prec \{a_1, b_3\}$, tức là hai xích có hai phần tử, và lưới đó là $J(2 + 2)$.

## Phân hoạch trong một hộp

Trong Chương 4 của D2, một phân hoạch $\lambda = (\lambda_1, \lambda_2, \dots)$ nằm vừa hộp $a \times b$ khi nó có nhiều nhất $a$ phần và mỗi phần nhiều nhất là $b$. Biểu đồ của nó là tập các ô $(i, j)$ với $1 \le j \le \lambda_i$, trong đó $i$ là hàng, đếm từ trên xuống, và $j$ là cột. Gọi $L(a, b)$ là tập các phân hoạch này, sắp theo quan hệ bao hàm giữa các biểu đồ. Vậy $\lambda \le \mu$ khi $\lambda_i \le \mu_i$ với mọi $i$.

Các ô của hộp lập thành tập sắp thứ tự $[a] \times [b]$, với $(i, j) \le (i', j')$ khi $i \le i'$ và $j \le j'$. Ta khẳng định rằng các biểu đồ chính là các tập dưới của tập sắp thứ tự này. Cho $\lambda$ nằm vừa hộp, cho $(i, j)$ là một ô của biểu đồ của nó, và cho $i' \le i$ và $j' \le j$. Khi đó $j' \le j \le \lambda_i \le \lambda_{i'}$, nên $(i', j')$ là một ô của biểu đồ. Ngược lại, cho $D$ là một tập dưới, và gọi $\lambda_i$ là số ô của nó ở hàng $i$. Vì $D$ là một tập dưới, nên hàng $i$ của $D$ là tập các ô $(i, 1), \dots, (i, \lambda_i)$. Mỗi ô $(i + 1, j)$ của $D$ kéo theo ô $(i, j)$ của $D$, nên $\lambda_{i+1} \le \lambda_i$. Vậy $D$ là biểu đồ của phân hoạch $(\lambda_1, \dots, \lambda_a)$.

Vậy $L(a, b)$ đẳng cấu với $J([a] \times [b])$, và theo @sec:brk-down-sets, nó là một dàn phân phối. Hội của hai phân hoạch lấy phần lớn hơn ở mỗi hàng, và giao lấy phần nhỏ hơn. Các mục ở trên cho các tính chất chính của nó:

- theo @thm:qan-partitions-in-box tại $q = 1$, $L(a, b)$ có $\binom{a + b}{a}$ phần tử, và số phần tử có hạng $k$ là hệ số của $q^k$ trong hệ số nhị thức Gauss $\binom{a + b}{a}_q$;
- hạng của $\lambda$ là số ô $\lvert \lambda \rvert$ của nó, và độ dài của $L(a, b)$ là $ab$;
- theo @prop:brk-principal, các phần tử bất khả quy đối với hội là các biểu đồ $\mathord{\downarrow} (i, j)$, tức là các hình chữ nhật gồm $i$ hàng, mỗi hàng $j$ ô;
- theo @prop:brk-maximal-chains, các xích tối đại tương ứng với các mở rộng tuyến tính của $[a] \times [b]$.

::: example ex:brk-box (Hộp có $2$ hàng và $3$ cột)
Các phân hoạch trong hộp $2 \times 3$ là mười cặp $(\lambda_1, \lambda_2)$ với $3 \ge \lambda_1 \ge \lambda_2 \ge 0$, khớp với $\binom{5}{2} = 10$. @fig:brk-box vẽ chúng. Các hạng từ $0$ tới $6$ lần lượt có $1, 1, 2, 2, 2, 1, 1$ phần tử. Sáu hình chữ nhật $(1)$, $(2)$, $(3)$, $(1, 1)$, $(2, 2)$ và $(3, 3)$ là các phần tử bất khả quy đối với hội, và chúng lập thành một tập sắp thứ tự đẳng cấu với $[2] \times [3]$. Dàn có $5$ xích tối đại, vì $[2] \times [3]$ có $5$ mở rộng tuyến tính.
:::

::: figure fig:brk-box {fig=d13-brk-box width=0.45}
Mười phân hoạch trong hộp có $2$ hàng và $3$ cột, mỗi phân hoạch được vẽ bằng biểu đồ của nó, theo thứ tự bao hàm. Phân hoạch rỗng ở dưới cùng. Sáu hình chữ nhật có khung dày tô màu là các phần tử bất khả quy đối với hội.
:::

::: check chk:brk-three

1. Trong @ex:brk-stable, tìm một cặp chặn của cặp ghép $\{A1, B2, C3, D4\}$.
2. Tìm $\mathfrak{A}(P)$ cho một xích $P$ có ba phần tử và cho một phản xích $P$ có ba phần tử.
3. Vẽ $L(1, 3)$, và tìm tập sắp thứ tự $Q$ sao cho $L(1, 3) \cong J(Q)$.
:::
