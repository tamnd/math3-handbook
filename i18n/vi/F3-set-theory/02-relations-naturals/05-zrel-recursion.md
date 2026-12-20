---
title: Quy nạp và đệ quy trên omega
source: content/F3-set-theory/02-relations-naturals/05-zrel-recursion.md
source_hash: "bff2fd31"
translator: agent
reviewed_by: ""
---

F1 coi quy nạp là một tiên đề về $\mathbb{N}$. Trong ZF nó là một định lý về $\omega$, và chứng minh của nó chỉ có một dòng: $\omega$ là tập quy nạp nhỏ nhất. Từ quy nạp ta được rằng $\omega$ cùng với $\emptyset$ và $S$ là một hệ Peano, và khi đó định lý đệ quy của F1 đúng cho $\omega$.

## Quy nạp

::: theorem thm:zrel-omega-induction (Quy nạp trên omega)
Cho $A \subseteq \omega$. Nếu $0 \in A$, và $S(n) \in A$ với mỗi $n \in A$, thì $A = \omega$.
:::

::: proof
Các giả thiết nói rằng $A$ là tập quy nạp. Mỗi tập quy nạp đều chứa $\omega$, nên $\omega \subseteq A$. Cùng với $A \subseteq \omega$, ta được $A = \omega$.
:::

::: lean thm:zrel-omega-induction
:::

Trong thực hành, ta chứng minh một tính chất $\varphi(n)$ với mọi $n \in \omega$. Tiên đề tách cho tập $A = \{n \in \omega : \varphi(n)\}$, và định lý áp dụng cho $A$. Vậy phép quy nạp của F1 đúng với mọi tính chất mà một công thức của lý thuyết tập hợp phát biểu được. Ta đã dùng dạng này hai lần trong chứng minh của @prop:zrel-nat-transitive.

::: example ex:zrel-zero-or-successor (Mỗi số tự nhiên khác 0 là một số kế tiếp)
Gọi $A$ là tập các $n \in \omega$ với $n = 0$ hoặc $n = S(m)$ với một $m \in \omega$ nào đó. Khi đó $0 \in A$, và $S(n) \in A$ với mỗi $n \in \omega$, nên nói riêng với mỗi $n \in A$. Theo @thm:zrel-omega-induction, $A = \omega$.
:::

## Một hệ Peano

::: theorem thm:zrel-omega-peano (omega là một hệ Peano)
Đặt $s = \{(n, S(n)) : n \in \omega\}$. Khi đó $s$ là một hàm từ $\omega$ vào $\omega$, và $(\omega, 0, s)$ là một hệ Peano.
:::

::: proof
Tập $s$ được tiên đề tách cắt ra từ $\omega \times \omega$, vì $S(n) \in \omega$ với mỗi $n \in \omega$. Mỗi $n$ có đúng một số kế tiếp, nên $s$ là một hàm từ $\omega$ vào $\omega$. Ta kiểm tra ba tiên đề của @def:peano-system.

1. $s$ là đơn ánh. Cho $S(m) = S(n)$ với $m, n \in \omega$. Vì $m \in S(m) = n \cup \{n\}$, ta có $m \in n$ hoặc $m = n$. Tương tự $n \in m$ hoặc $n = m$. Nếu $m \ne n$ thì $m \in n$ và $n \in m$. Vì $m$ bắc cầu (@prop:zrel-nat-transitive), $m \in n \in m$ cho $m \in m$, điều mà @thm:zfc-no-self-member cấm. Vậy $m = n$.
2. $0$ không là một giá trị của $s$: $n \in S(n)$, nên $S(n) \ne \emptyset$.
3. Tiên đề quy nạp chính là @thm:zrel-omega-induction.
:::

::: lean thm:zrel-omega-peano
:::

Chứng minh tính đơn ánh đã dùng tiên đề chính quy, qua @thm:zfc-no-self-member. Không có tiên đề chính quy, ta vẫn chứng minh được $n \notin n$ với mỗi $n \in \omega$, bằng quy nạp (@exr:zrel-no-self-member-nat). Vậy ZF không có tiên đề chính quy cũng chứng minh được định lý này.

## Đệ quy

Định lý đệ quy của F1 nói rằng một hàm được xác định bởi giá trị của nó tại 0 và một quy tắc cho giá trị tiếp theo. Trong ZF nó được phát biểu như sau.

::: theorem thm:zrel-recursion (Định lý đệ quy trong ZF)
Cho $X$ là một tập, $a \in X$ và $g \colon X \to X$. Khi đó có đúng một hàm $f \colon \omega \to X$ với
$$ f(0) = a \quad \text{và} \quad f(S(n)) = g(f(n)) \text{ với mỗi } n \in \omega . $$
:::

::: proof
Theo @thm:zrel-omega-peano, $(\omega, 0, s)$ là một hệ Peano, nên @thm:recursion-theorem của F1 cho đúng một hàm $f$ như vậy. Chứng minh của định lý đó là một chứng minh trong ZF. Các tập đóng của chứng minh đó là tập con của $\omega \times X$, nên chúng là phần tử của tập $\mathcal{P}(\omega \times X)$. Tập các tập đóng được tiên đề tách cắt ra từ $\mathcal{P}(\omega \times X)$, và giao của chúng là một tập theo @prop:zfc-intersection-set. Mỗi bước khác là một bước logic hoặc một lần dùng các tiên đề Peano.
:::

::: lean thm:zrel-recursion
:::

Chứng minh của F1 dựng $f$ từ trên xuống, như tập các cặp nhỏ nhất tuân theo hai quy tắc. Một chứng minh thứ hai dựng $f$ từ dưới lên, như hợp của các mảnh hữu hạn của nó. Ta gọi một hàm $h$ là một *xấp xỉ* nếu tập xác định của nó là $S(k)$ với một $k \in \omega$ nào đó, nếu $h(0) = a$, và nếu $h(S(i)) = g(h(i))$ với mỗi $i \in k$. Vậy một xấp xỉ là một mảnh của $f$ trên $\{0, 1, \dots, k\}$. @fig:zrel-recursion-approx cho thấy các xấp xỉ với $a = 1$ và $g(x) = 2x$.

::: figure fig:zrel-recursion-approx {fig=f3-zrel-recursion-approx width=0.85}
Các xấp xỉ của hàm $f$ với $f(0) = 1$ và $f(S(n)) = 2 f(n)$. Xấp xỉ $f_k$ là tập các cặp $(i, 2^i)$ với $i \le k$. Mỗi hàng là một tập con của hàng tiếp theo, và hợp của tất cả các hàng, tức là hàng cuối, là $f$.
:::

Chứng minh thứ hai có ba bước, và @exr:zrel-recursion-proof yêu cầu bạn viết chúng ra đầy đủ.

1. Với mỗi $k \in \omega$ có đúng một xấp xỉ $f_k$ có tập xác định $S(k)$. Hãy chứng minh điều này bằng quy nạp theo $k$: $f_0 = \{(0, a)\}$, và $f_{S(k)} = f_k \cup \{(S(k), g(f_k(k)))\}$.
2. Hai xấp xỉ trùng nhau ở chỗ cả hai cùng xác định, nên $f_j \subseteq f_k$ khi $j \in k$.
3. Các xấp xỉ là phần tử của $\mathcal{P}(\omega \times X)$, nên chúng lập thành một tập $H$ theo tiên đề tách. Hợp $f = \bigcup H$ là một hàm có tập xác định $\omega$, và nó thỏa hai quy tắc.

Chứng minh thứ hai là chứng minh tổng quát hóa được. Trong Chương 4 tập xác định là một số thứ tự thay cho $\omega$. Ở đó bước tại một giới hạn không có một giá trị liền trước duy nhất, và hợp của các mảnh là con đường duy nhất để đi tiếp.

## Đệ quy với một hàm lớp

Đôi khi không có tập $X$ nào chứa trước mọi giá trị. Cái tháp của Mục 1.5 có $F(0) = \omega$ và $F(S(n)) = \mathcal{P}(F(n))$, và quy tắc $x \mapsto \mathcal{P}(x)$ là một hàm lớp trên mọi tập. Chứng minh thứ hai vẫn dùng được với một thay đổi. Mỗi xấp xỉ là một tập, vì tập xác định của nó hữu hạn, và công thức “$h$ là một xấp xỉ có tập xác định $S(k)$” xác định đúng một $h$ cho mỗi $k$. Tiên đề thay thế cho tập $H$ của các xấp xỉ này, và $\bigcup H$ là hàm $F$. Vậy @thm:zrel-recursion đúng với các hàm lớp $g$, với tiên đề thay thế thay cho tập $X$. Đây là công thức mà Mục 1.5 đã hứa.

::: check chk:zrel-recursion
1. Hãy chứng minh bằng quy nạp rằng $0 \in n$ với mỗi $n \in \omega$ khác $0$.
2. Cho $f(0) = 0$ và $f(S(n)) = S(S(f(n)))$. Hãy viết các xấp xỉ $f_0$, $f_1$, $f_2$ dưới dạng tập các cặp.
3. Chứng minh của @thm:zrel-omega-peano dùng tính bắc cầu của $m$ ở đâu?
:::
