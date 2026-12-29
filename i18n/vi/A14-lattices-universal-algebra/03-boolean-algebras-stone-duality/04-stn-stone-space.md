---
title: "Không gian Stone"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/04-stn-stone-space.md
source_hash: "387d030e"
translator: agent
reviewed_by: ""
---

Cho $A$ là một đại số Boole. Cho $S(A)$ là tập các siêu lọc của nó, mà F2 viết là $\operatorname{Ult}(A)$, và với $a \in A$ đặt
$$ \widehat{a} = \{ U \in S(A) : a \in U \} . $$ {#eq:stn-hat}
Theo @prop:stn-prime-ultrafilter và các tiên đề của lọc, với mọi $a, b \in A$,
$$ \widehat{a \wedge b} = \widehat{a} \cap \widehat{b} , \quad \widehat{a \vee b} = \widehat{a} \cup \widehat{b} , \quad \widehat{a'} = S(A) \setminus \widehat{a} , $$ {#eq:stn-hat-laws}
với $\widehat{0} = \varnothing$ và $\widehat{1} = S(A)$. Vậy các tập $\widehat{a}$ phủ $S(A)$ và đóng đối với giao hữu hạn. Chúng lập thành một cơ sở của một tôpô trên $S(A)$ (@def:tsp-basis).

::: definition def:stn-stone-space (Không gian Stone) {lean="none: Mathlib has Order.PFilter.IsPrime and Profinite at commit fc4f59e577f and no Stone space of a Boolean algebra; the tie waits for Math3/A14/Ch03Stone.lean"}
**Không gian Stone** của một đại số Boole $A$ là tập $S(A)$ các siêu lọc của nó. Tôpô của nó có các tập $\widehat{a}$ của @eq:stn-hat làm cơ sở.
:::

Mỗi $\widehat{a}$ là mở, và nó cũng đóng, vì phần bù $\widehat{a'}$ của nó là mở. @fig:stn-basis vẽ một cặp như vậy. Tập lũy thừa của $\mathbb{N}$ cho một không gian mà G1 đã dựng.

::: figure fig:stn-basis {fig=a14-stn-basis width=0.7}
Không gian Stone $S(A)$ tách thành hai tập vừa mở vừa đóng $\widehat{a}$ và $\widehat{a'}$. Một siêu lọc $U$ chứa chỉ có đúng một trong hai phần tử $a$ và $a'$. Một phần tử nhỏ hơn $b \le a$ cho một tập vừa mở vừa đóng nhỏ hơn $\widehat{b} \subseteq \widehat{a}$.
:::

::: example ex:stn-beta-n (Không gian Stone của tập lũy thừa của tập các số tự nhiên)
Các siêu lọc của $\mathcal{P}(\mathbb{N})$ là các siêu lọc trên $\mathbb{N}$. Với $a \subseteq \mathbb{N}$, tập $\widehat{a}$ là tập cơ sở của @thm:tych-beta-n ứng với tập con $a$. Vậy $S(\mathcal{P}(\mathbb{N}))$ là không gian $\beta \mathbb{N}$ của @thm:tych-beta-n, tức là [[stone-cech-compactification|compact hóa Stone-Čech]] của $\mathbb{N}$. Các siêu lọc chính $\mathord{\uparrow} \{n\}$ lập thành một bản sao trù mật của $\mathbb{N}$. Mỗi siêu lọc chính là một điểm cô lập, vì $\widehat{\{n\}} = \{\mathord{\uparrow} \{n\}\}$. Các điểm còn lại là các siêu lọc không chính, và theo @prop:tych-beta-n-size, có $2^{\mathfrak{c}}$ siêu lọc như vậy.
:::

::: theorem thm:stn-stone-space (Không gian Stone là một không gian Boole) {lean="none: Mathlib has BooleanAlgebra, TopologicalSpace.Clopens and Order.PFilter.IsPrime at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $A$ là một đại số Boole.

1. Không gian Stone $S(A)$ là một không gian Boole.
2. Các tập con vừa mở vừa đóng của $S(A)$ chính là các tập $\widehat{a}$, và $\widehat{a} = \widehat{b}$ chỉ khi $a = b$.
3. Ánh xạ $a \mapsto \widehat{a}$ là một đẳng cấu từ $A$ lên $\operatorname{Clop} S(A)$.
:::

::: proof
Nếu $A$ là đại số một phần tử thì $S(A) = \varnothing$, $\operatorname{Clop} S(A) = \{\varnothing\}$, và cả ba khẳng định đều đúng. Cho $0 \ne 1$ trong $A$. Theo @thm:bool-stone, với giả thiết đúng nhờ @thm:bool-ultrafilter-lemma, ánh xạ $a \mapsto \widehat{a}$ là một đồng cấu đơn ánh từ $A$ vào tập lũy thừa của $S(A)$. Đặc biệt, $\widehat{b} = S(A)$ chỉ khi $b = 1$.

*Hausdorff.* Cho $U \ne V$ là hai siêu lọc. Không siêu lọc nào chứa siêu lọc kia, vì cả hai đều tối đại. Vậy có một $a \in U \setminus V$, và khi đó $a' \in V$. Hai tập mở rời nhau $\widehat{a}$ và $\widehat{a'}$ chứa $U$ và $V$.

*Không chiều.* Các tập cơ sở $\widehat{a}$ vừa mở vừa đóng.

*Compact.* Mỗi phủ mở có một phủ mịn hơn gồm các tập cơ sở. Vậy chỉ cần xét một phủ bằng các tập $\widehat{c}$ với $c$ thuộc một tập $M \subseteq A$. Giả sử không có họ con hữu hạn nào phủ $S(A)$. Với $c_1, \dots, c_n \in M$, tập $\widehat{c_1} \cup \dots \cup \widehat{c_n} = \widehat{c_1 \vee \dots \vee c_n}$ không bằng $S(A)$, nên $c_1 \vee \dots \vee c_n \ne 1$ và $c_1' \wedge \dots \wedge c_n' \ne 0$. Do đó tập $F$ các $x$ với $x \ge c_1' \wedge \dots \wedge c_n'$ với ít nhất một bộ $c_1, \dots, c_n \in M$ là một lọc thực sự; trường hợp $n = 0$ cho $1 \in F$. Theo @thm:bool-ultrafilter-lemma, có một siêu lọc $U$ chứa $F$. Với mỗi $c \in M$ ta có $c' \in U$, nên $c \notin U$ và $U \notin \widehat{c}$. Vậy các tập $\widehat{c}$ không phủ $S(A)$, điều này sai. Điều này chứng minh (1).

Với (2), cho $K$ vừa mở vừa đóng. Nó là một hợp của các tập cơ sở, vì nó mở. Nó compact, vì nó là tập đóng trong một không gian compact (@thm:tcpt-closed-subset). Vậy $K = \widehat{a_1} \cup \dots \cup \widehat{a_n} = \widehat{a_1 \vee \dots \vee a_n}$. Tính duy nhất là tính đơn ánh ở trên. Bây giờ (3) suy ra từ (2) và từ @thm:bool-stone.
:::

Các chứng minh của tính đơn ánh và của tính compact dùng bổ đề siêu lọc, nên chúng dựa trên bổ đề Zorn. G1 lưu ý rằng bổ đề siêu lọc không kéo theo tiên đề chọn (@sec:tych-choice). Theo (3), $a \le b$ khi và chỉ khi $\widehat{a} \subseteq \widehat{b}$. Định lý cho biết ảnh của ánh xạ Stone trong @thm:bool-stone là gì. Ảnh đó không phải một đại số các tập tùy ý: nó là toàn bộ đại số các tập vừa mở vừa đóng của một không gian Boole. Mọi đại số Boole đều có được theo cách này.

::: check chk:stn-stone-space

1. Trong $S(\mathcal{P}(\mathbb{N}))$, những điểm nào nằm trong $\widehat{a}$ với mỗi tập đối hữu hạn $a \subseteq \mathbb{N}$?
2. Cho $U \in S(A)$. Chứng minh rằng các tập $\widehat{a}$ với $a \in U$ lập thành một cơ sở lân cận của $U$.
:::
