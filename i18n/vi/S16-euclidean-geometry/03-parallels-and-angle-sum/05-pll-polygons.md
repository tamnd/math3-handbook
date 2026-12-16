---
title: Các góc của một đa giác
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/05-pll-polygons.md
source_hash: "6612047a"
translator: agent
reviewed_by: ""
---

S12 tìm tổng các góc của một đa giác bằng cách cắt nó thành các tam giác. Cách cắt dễ vẽ, nhưng một chứng minh phải nói vì sao các tam giác lấp đầy đa giác và vì sao các góc của chúng lấp đầy các góc của đa giác. Ta làm điều này cho các đa giác không có chỗ lõm.

::: definition def:pll-convex (Đa giác lồi)
Một đa giác là một **đa giác lồi** khi, với mỗi cạnh của nó, mọi đỉnh còn lại của nó nằm cùng một phía đối với đường thẳng chứa cạnh đó.
:::

Một hình chữ nhật, một lục giác đều và mọi tam giác đều là đa giác lồi. Một hình đầu mũi tên có chỗ lõm thì không: đường thẳng chứa một trong các cạnh tại chỗ lõm có các đỉnh nằm ở cả hai phía của nó.

Trong một đa giác lồi $A_1 A_2 \dots A_n$, mỗi đỉnh $A_k$ với $3 \le k \le n - 1$ nằm trong góc $\angle A_2 A_1 A_n$. Thật vậy, theo định nghĩa, $A_k$ nằm ở phía của đường thẳng $A_1 A_2$ có $A_n$, và ở phía của đường thẳng $A_n A_1$ có $A_2$. Đây là sự kiện mà chứng minh cần.

::: theorem thm:pll-polygon-sum (Tổng các góc của một đa giác lồi)
Các góc trong của một đa giác lồi có $n$ cạnh có tổng bằng $(n - 2) \cdot 180^\circ$.
:::

::: proof
Cho đa giác là $A_1 A_2 \dots A_n$. Vẽ các đường chéo $A_1 A_3, A_1 A_4, \dots, A_1 A_{n-1}$ từ đỉnh $A_1$ (@fig:pll-polygon (a)). Chúng cắt đa giác thành $n - 2$ tam giác
$$ A_1 A_2 A_3, \quad A_1 A_3 A_4, \quad \dots, \quad A_1 A_{n-1} A_n. $$
Mỗi tam giác có tổng các góc bằng $180^\circ$ theo @thm:pll-angle-sum, nên tất cả các góc của chúng có tổng bằng $(n - 2) \cdot 180^\circ$. Ta chỉ ra rằng các góc này lấp đầy đúng các góc của đa giác.

Tại $A_1$: theo sự kiện ở trên, các tia $A_1 A_3, \dots, A_1 A_{n-1}$ nằm trong góc $\angle A_2 A_1 A_n$, theo thứ tự này. Theo phép cộng góc, @def:prf-axiom-protractor, các góc của các tam giác tại $A_1$ có tổng bằng $\angle A_2 A_1 A_n$. Tại một đỉnh $A_k$ với $3 \le k \le n - 1$: hai tam giác gặp nhau ở đó, $A_1 A_{k-1} A_k$ và $A_1 A_k A_{k+1}$, và đường chéo $A_k A_1$ nằm trong góc $\angle A_{k-1} A_k A_{k+1}$ theo cùng lập luận tại đỉnh $A_k$. Vậy hai góc của chúng có tổng bằng góc của đa giác tại $A_k$. Tại $A_2$ và $A_n$ chỉ có một tam giác có đỉnh, và góc của nó là góc của đa giác. Vậy các góc của các tam giác có tổng bằng các góc của đa giác.
:::

::: figure fig:pll-polygon {fig=s16-pll-polygon width=0.87}
(a) Các đường chéo kẻ từ một đỉnh cắt một lục giác lồi thành $6 - 2 = 4$ tam giác. (b) Một ngũ giác lồi với một góc ngoài tại mỗi đỉnh. Các góc ngoài là những lần rẽ mà bạn thực hiện khi đi một vòng quanh ngũ giác.
:::

Tại mỗi đỉnh của một đa giác lồi, hãy kéo dài một cạnh qua đỉnh đó, tất cả theo cùng một chiều đi quanh đa giác, như trong @fig:pll-polygon (b). Góc giữa phần kéo dài và cạnh tiếp theo là một góc ngoài của đa giác. Nó kề bù với góc trong.

::: corollary cor:pll-exterior-sum (Các góc ngoài có tổng bằng $360^\circ$)
Các góc ngoài của một đa giác lồi, mỗi đỉnh một góc, có tổng bằng $360^\circ$.
:::

::: proof
Tại mỗi đỉnh, góc trong và góc ngoài có tổng bằng $180^\circ$, nên tất cả chúng cộng lại bằng $n \cdot 180^\circ$. Các góc trong có tổng bằng $(n - 2) \cdot 180^\circ$ theo @thm:pll-polygon-sum. Vậy các góc ngoài có tổng bằng $n \cdot 180^\circ - (n - 2) \cdot 180^\circ = 360^\circ$.
:::

Kết quả này không phụ thuộc vào $n$. Nếu bạn đi một vòng quanh đa giác, tại mỗi đỉnh bạn rẽ một góc bằng góc ngoài, và cuối cùng bạn quay mặt về hướng ban đầu: một vòng quay trọn vẹn.

::: corollary cor:pll-regular (Các góc của một đa giác đều)
Trong một đa giác đều có $n$ cạnh, mỗi góc trong bằng $\dfrac{(n - 2) \cdot 180^\circ}{n}$ và mỗi góc ngoài bằng $\dfrac{360^\circ}{n}$.
:::

Ở đây một đa giác đều là một đa giác lồi có mọi cạnh bằng nhau và mọi góc bằng nhau, giống các đa giác đều của S7. Công thức suy ra từ @thm:pll-polygon-sum và @cor:pll-exterior-sum, vì $n$ góc bằng nhau.

::: example ex:pll-how-many-sides
Mỗi góc trong của một đa giác đều bằng $150^\circ$. Nó có bao nhiêu cạnh? Mỗi góc ngoài bằng $180^\circ - 150^\circ = 30^\circ$, và theo @cor:pll-regular, $\frac{360^\circ}{n} = 30^\circ$. Vậy $n = 12$. Với các góc trong: $(n - 2) \cdot 180 = 150n$ cho $30n = 360$, cùng một đáp số.
:::

::: example ex:pll-pentagon-ratio
Các góc của một ngũ giác lồi tỉ lệ với $2 : 3 : 3 : 4 : 6$. Tổng các góc bằng $3 \cdot 180^\circ = 540^\circ$, và $2 + 3 + 3 + 4 + 6 = 18$ phần, nên một phần bằng $30^\circ$. Các góc là $60^\circ$, $90^\circ$, $90^\circ$, $120^\circ$ và $180^\circ$. Nhưng một góc $180^\circ$ không phải là một góc của đa giác: hai cạnh ở đó sẽ nằm trên một đường thẳng. Vậy không có ngũ giác lồi nào có các góc theo tỉ lệ này. Một phép tính có thể cho một đáp số mà hình không cho phép, và bước cuối cùng của một lời giải là kiểm tra đáp số.
:::

::: remark rem:pll-non-convex (Đa giác có chỗ lõm)
@thm:pll-polygon-sum đúng với mọi đa giác, lồi hay không, nếu góc tại một chỗ lõm được đo như một góc phản, lớn hơn $180^\circ$. Chứng minh khó hơn, vì một đường chéo kẻ từ một đỉnh có thể đi ra ngoài đa giác. Nó cần sự kiện rằng mọi đa giác đều có một đường chéo nằm bên trong nó. @exr:pll-dart làm trường hợp của một tứ giác.
:::

::: check chk:pll-polygons
1. Tìm tổng các góc của một bát giác lồi, và mỗi góc của một bát giác đều.
2. Một đa giác đều có thể có một góc ngoài bằng $25^\circ$ không? Bằng $24^\circ$ thì sao?
3. Trong chứng minh của @thm:pll-polygon-sum, ta dùng sự kiện đa giác lồi ở đâu?
:::
