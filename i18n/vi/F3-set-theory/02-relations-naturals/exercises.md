---
title: Bài tập
source: content/F3-set-theory/02-relations-naturals/exercises.md
source_hash: "d95da339"
translator: agent
reviewed_by: ""
---

::: exercise exr:zrel-pairs-small {level=1}
Cho $0 = \emptyset$, $1 = \{0\}$ và $2 = \{0, 1\}$. Hãy viết mỗi cặp dưới dạng một tập bằng dấu ngoặc nhọn và các tên $0$, $1$, $2$, và cho biết số phần tử của nó.

1. $(0, 0)$, $(0, 1)$ và $(1, 0)$.
2. $(1, 2)$ và $(2, 1)$.
3. $(\{0\}, 0)$. Nó có bằng một trong các cặp ở phần 1 hoặc phần 2 không?
:::

::: exercise exr:zrel-three-four {level=1}
Hãy viết các số tự nhiên $3$ và $4$ chỉ bằng $\emptyset$ và dấu ngoặc nhọn. Sau đó tính $\bigcup 4$, $3 \cap 4$ và $4 \setminus 3$, và cho biết $3 \in 4$, $3 \subseteq 4$ và $4 \subseteq 3$ có đúng không.
:::

::: exercise exr:zrel-which-transitive {level=1}
Những tập nào sau đây là bắc cầu (@def:zrel-transitive)? Với mỗi tập không bắc cầu, hãy đưa ra một phần tử của một phần tử mà không phải là phần tử của tập.

1. $\{\{\emptyset\}\}$.
2. $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$.
3. $\{\emptyset, \{\{\emptyset\}\}\}$.
4. $\{0, 2\}$, với các số tự nhiên von Neumann.
5. $\mathcal{P}(2)$.
:::

::: exercise exr:zrel-small-relation {level=1}
Cho $A = \{0, 1, 2\}$ và $R = \{(0, 1), (1, 2), (2, 2)\}$. Hãy tính $\operatorname{dom} R$, $\operatorname{ran} R$, $R^{-1}$, $R \circ R$, $R[\{0, 1\}]$ và $R \restriction \{0\}$. $R$ có phải là một hàm từ $A$ vào $A$ không? Còn $R^{-1}$ thì sao?
:::

::: exercise exr:zrel-pair-coordinates {level=2}
Hãy đưa ra một chứng minh thứ hai của @thm:zrel-pair bằng các tọa độ. Với một cặp $p = (a, b)$, hãy chứng tỏ các sự kiện sau.

1. $\bigcap p = \{a\}$, nên $a$ là phần tử duy nhất của $\bigcap p$.
2. Nếu $\bigcup p$ có một phần tử thì $b = a$. Nếu $\bigcup p$ có hai phần tử thì $b$ là phần tử của $\bigcup p$ không nằm trong $\bigcap p$.

Sau đó giải thích vì sao phần 1 và phần 2 cho $a = c$ và $b = d$ khi $(a, b) = (c, d)$.
:::

::: exercise exr:zrel-other-pair {level=2}
Đặt $\langle a, b \rangle = \{a, \{a, b\}\}$. Hãy dùng tiên đề chính quy để chứng tỏ rằng $\langle a, b \rangle = \langle c, d \rangle$ kéo theo $a = c$ và $b = d$. (Gợi ý: nếu $a \ne c$ thì $a = \{c, d\}$ và $c = \{a, b\}$. Hãy dùng @thm:zfc-no-self-member.)
:::

::: exercise exr:zrel-union-pair {level=2}
Cho $p = (a, b)$.

1. Hãy tính $\bigcup p$, $\bigcup \bigcup p$ và $\bigcap \bigcap p$.
2. Chứng tỏ rằng $a = \bigcup \bigcap p$. Hãy tìm một công thức cùng kiểu cho $b$, bằng $\bigcup$, $\bigcap$ và $\setminus$, đúng khi $a \ne b$.
3. Cho $R$ là một quan hệ. Chứng tỏ rằng $\operatorname{dom} R \cup \operatorname{ran} R = \bigcup \bigcup R$.
:::

::: exercise exr:zrel-transitive-union {level=2}
Chứng tỏ rằng ba điều kiện sau trên một tập $x$ là tương đương: $x$ bắc cầu; $\bigcup x \subseteq x$; $x \subseteq \mathcal{P}(x)$. Sau đó chứng tỏ rằng nếu $x$ bắc cầu thì $S(x)$ và $\mathcal{P}(x)$ bắc cầu. Hãy dùng điều này để đưa ra một chứng minh bằng quy nạp rằng mỗi số tự nhiên đều bắc cầu.
:::

::: exercise exr:zrel-no-self-member-nat {level=2}
Đừng dùng tiên đề chính quy trong bài tập này. Hãy chứng minh bằng quy nạp theo $n$ rằng $n \notin n$ với mỗi $n \in \omega$. (Gợi ý: nếu $S(n) \in S(n)$ thì $S(n) \in n$ hoặc $S(n) = n$. Hãy dùng tính bắc cầu của $n$, mà chứng minh của @prop:zrel-nat-transitive chỉ ra không cần tiên đề chính quy.)
:::

::: exercise exr:zrel-codes {level=2 compute=true}
Hãy dùng mã Ackermann của @sec:zfc-hereditarily-finite và @alg:zrel-nat và @alg:zrel-pair.

1. Hãy tính mã của các số tự nhiên $0$ tới $4$, và số chữ số thập phân trong mã của $5$.
2. Hãy tính mã của các cặp $(0, 0)$, $(0, 1)$, $(1, 0)$, $(1, 1)$ và $(0, 2)$.
3. Chứng tỏ rằng mã của $(2, 3)$ là $2^8 + 2^{2056}$, và tìm số chữ số thập phân của nó.
:::

::: exercise exr:zrel-recursion-proof {level=3}
Hãy viết đầy đủ chứng minh thứ hai của @thm:zrel-recursion theo ba bước của @sec:zrel-recursion. Gọi một hàm $h$ là một xấp xỉ nếu tập xác định của nó là $S(k)$ với một $k \in \omega$ nào đó, $h(0) = a$, và $h(S(j)) = g(h(j))$ với mỗi $j \in k$.

1. Hãy chứng minh bằng quy nạp theo $k$ rằng với mỗi $k$ có đúng một xấp xỉ có tập xác định $S(k)$.
2. Hãy chứng minh rằng hai xấp xỉ trùng nhau trên giao của các tập xác định của chúng.
3. Gọi $H$ là tập các xấp xỉ. Chứng tỏ rằng $H$ là một tập, rằng $f = \bigcup H$ là một hàm từ $\omega$ vào $X$, rằng nó thỏa hai quy tắc, và rằng nó là hàm duy nhất như vậy.
:::

::: exercise exr:zrel-subset-member {level=3}
Hãy chứng minh rằng với $m, n \in \omega$, $m \subsetneq n$ kéo theo $m \in n$. (Gợi ý: thứ tự trên $\omega$ là toàn phần (@prop:nq-nat-order). Hãy dùng @prop:zrel-order-membership.)
:::

::: exercise exr:zrel-transitive-subsets {level=3}
1. Chứng tỏ rằng mỗi phần tử của một số tự nhiên là một số tự nhiên.
2. Cho $X \subseteq \omega$ là một tập bắc cầu. Hãy chứng minh rằng $X = \omega$ hoặc $X \in \omega$. (Gợi ý: nếu $X \ne \omega$, gọi $n$ là phần tử nhỏ nhất của $\omega \setminus X$, và chứng tỏ rằng $X = n$.)
3. Hãy suy ra rằng các số tự nhiên đúng là các tập bắc cầu $x \subseteq \omega$ với $x \ne \omega$.
:::

::: exercise exr:zrel-finite-sequences {level=3}
Một dãy hữu hạn các số tự nhiên là một hàm $f \colon n \to \omega$ với một $n \in \omega$ nào đó. Gọi $\omega^{<\omega}$ là lớp các dãy hữu hạn các số tự nhiên.

1. Chứng tỏ rằng $\omega^{<\omega}$ là một tập, bằng tiên đề tách từ $\mathcal{P}(\omega \times \omega)$.
2. Hãy đưa ra một chứng minh thứ hai bằng tiên đề thay thế và tiên đề hợp, từ các tập $\omega^n$.
3. Hãy viết các dãy hữu hạn $f$ với $f \subseteq 2 \times 2$ dưới dạng tập các cặp. Có bao nhiêu dãy như vậy?
:::

::: exercise exr:zrel-kuratowski-order {level=4 source=kuratowski1921}
Bài báo năm 1921 của Kuratowski [@kuratowski1921] mô tả một thứ tự trên một tập $M$ bằng một họ $\mathcal{M}$ các tập con của $M$. Trong các điều kiện của ông có các điều kiện sau: (a) hai thành viên bất kỳ của $\mathcal{M}$ so sánh được theo $\subseteq$; (b) với $x, y \in M$ phân biệt, có một thành viên của $\mathcal{M}$ chứa một trong hai phần tử mà không chứa phần tử kia. Sau đó ông đặt $x < y$ khi có một thành viên của $\mathcal{M}$ chứa $y$ mà không chứa $x$.

1. Cho $\mathcal{M}$ thỏa (a) và (b). Chứng tỏ rằng $<$ là một thứ tự toàn phần ngặt trên $M$: nó không phản xạ, bắc cầu, và hai phần tử phân biệt bất kỳ đều so sánh được.
2. Cho $<$ là một thứ tự toàn phần ngặt trên một tập hữu hạn $M$, và gọi $\mathcal{M}$ là họ các đoạn cuối $\{y \in M : x \le y\}$ với $x \in M$. Chứng tỏ rằng $\mathcal{M}$ thỏa (a) và (b) và cho lại thứ tự $<$.
3. Ở phần sau của bài báo, Kuratowski lấy cặp có thứ tự với $a$ đứng trước là họ $\{\{a, b\}, \{a\}\}$. Chứng tỏ rằng đây là cặp Kuratowski $(a, b)$, và rằng nó là họ các đoạn đầu $\{y : y \le x\}$ của thứ tự có $a < b$.
:::

::: exercise exr:zrel-dedekind-chains {level=4 source=dedekind1888}
Dedekind [@dedekind1888] làm việc với một ánh xạ $\varphi \colon S \to S$. Một phần $K \subseteq S$ là một xích nếu $\varphi[K] \subseteq K$, và xích $A_0$ của một phần $A$ là giao của mọi xích chứa $A$. Ta gọi một tập $N$ là một *hệ Dedekind* nếu có một ánh xạ đơn ánh $\varphi \colon N \to N$ và một phần tử $e \in N \setminus \varphi[N]$ sao cho $N$ là xích của $\{e\}$. Thuật ngữ của Dedekind là *einfach unendlich*.

1. Chứng tỏ rằng $\omega$ là một hệ Dedekind, với ánh xạ $s$ và $e = 0$. Hãy so sánh xích của $\{0\}$ với @def:zrel-omega.
2. Gọi $S$ là vô hạn Dedekind nếu có một ánh xạ đơn ánh $\varphi \colon S \to S$ với $\varphi[S] \ne S$. Chứng tỏ rằng $S$ vô hạn Dedekind khi và chỉ khi $S$ có một tập con là một hệ Dedekind.
3. Để chỉ ra rằng có một tập vô hạn, Dedekind dùng toàn thể mọi thứ có thể là đối tượng của tư duy của ông. Vì sao ZF không dùng được lập luận này? Tiên đề nào thay thế nó?
:::
