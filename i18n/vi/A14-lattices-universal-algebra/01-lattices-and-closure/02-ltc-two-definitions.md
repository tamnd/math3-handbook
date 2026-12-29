---
title: "Hai định nghĩa của dàn"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/02-ltc-two-definitions.md
source_hash: "57415443"
translator: agent
reviewed_by: ""
---

Có hai cách nhìn một dàn. Dàn là một tập sắp thứ tự trong đó hai phần tử bất kỳ có một cận trên nhỏ nhất và một cận dưới lớn nhất. Dàn cũng là một tập với hai phép toán tuân theo một danh sách ngắn các luật. Mục này đưa ra cả hai định nghĩa và chứng minh rằng chúng mô tả cùng các đối tượng. Ta theo chứng minh của Burris và Sankappanavar [@burrissankappanavar1981, Chapter I, Section 1].

## Định nghĩa theo thứ tự

Ta dùng các thứ tự bộ phận của F1 (@def:partial-order), các cận trên và cận dưới (@def:upper-bound) và các cận trên nhỏ nhất (@def:least-upper-bound). Một cận trên nhỏ nhất là duy nhất khi nó tồn tại (@prop:lub-unique), và một cận dưới lớn nhất cũng vậy.

::: definition def:ltc-lattice (Dàn) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Một *dàn* là một tập sắp thứ tự bộ phận khác rỗng $(L, \le)$ trong đó hai phần tử bất kỳ $a$ và $b$ có một cận trên nhỏ nhất và một cận dưới lớn nhất. Ta viết $a \vee b$ cho cận trên nhỏ nhất và gọi nó là *hội* của $a$ và $b$. Ta viết $a \wedge b$ cho cận dưới lớn nhất và gọi nó là *giao* của $a$ và $b$.
:::

Một dàn không nhất thiết có phần tử nhỏ nhất hay phần tử lớn nhất. Khi chúng tồn tại, ta viết $0$ cho phần tử nhỏ nhất và $1$ cho phần tử lớn nhất. Với mỗi $n \ge 1$, *xích* $n$ là tập $\{0, 1, \dots, n - 1\}$ với thứ tự thông thường. Trong một xích, $a \vee b$ là phần tử lớn hơn và $a \wedge b$ là phần tử nhỏ hơn trong hai phần tử.

::: example ex:ltc-divisors (Các ước của 60)
Số $60 = 2^2 \cdot 3 \cdot 5$ có mười hai ước. Sắp thứ tự chúng theo quan hệ chia hết: $a \le b$ khi $a$ chia hết $b$. Một cận trên chung của $a$ và $b$ là một bội chung, và cận trên chung nhỏ nhất là bội chung nhỏ nhất. Vậy $a \vee b = \operatorname{lcm}(a, b)$ và, tương tự, $a \wedge b = \gcd(a, b)$. Ví dụ, $4 \vee 6 = 12$, $4 \wedge 6 = 2$ và $12 \vee 15 = 60$. @fig:ltc-divisors cho thấy mười hai ước. Chương trình `examples/A14/lattices` kiểm tra rằng mỗi cặp có một hội và một giao.
:::

::: figure fig:ltc-divisors {fig=a14-ltc-divisors width=0.55}
Mười hai ước của $60$, sắp thứ tự theo quan hệ chia hết, với $1$ ở dưới cùng và $60$ ở trên cùng. Một đoạn thẳng đi lên từ $a$ tới $b$ khi $b / a$ là một số nguyên tố. Các phần tử được đánh dấu là $12$ và $20$, hội $60$ và giao $4$ của chúng.
:::

Chương trình `order.go` trong `examples/A14/lattices/` tìm hội của hai phần tử bằng cách tìm cận trên chung nhỏ nhất của chúng.

Các nhóm con của một nhóm $G$, sắp thứ tự theo quan hệ bao hàm, lập thành một dàn (@def:cos-subgroup-lattice). Giao của hai nhóm con $H$ và $K$ là $H \cap K$. Hội là nhóm con $\langle H \cup K \rangle$ sinh bởi hợp (@def:cos-generated). Chương trình `families.go` trong `examples/A14/lattices/` đếm các nhóm con của hai nhóm nhỏ bằng cách thử mọi tập con.

Chương trình tìm được $6$ nhóm con của $S_3$, như ở @sec:ltc-opening. Với nhóm nhị diện $D_8$ gồm tám phép đối xứng của một hình vuông, chương trình tìm được $10$ nhóm con, và $6$ nhóm con trong số đó là chuẩn tắc (@def:hom-normal).

## Định nghĩa đại số

Trong một dàn, hội và giao là hai phép toán hai ngôi trên $L$. Định lý tiếp theo liệt kê các luật của chúng, và chỉ ra rằng các luật này đủ để cho lại thứ tự.

::: theorem thm:ltc-two-definitions (Hai định nghĩa của dàn) {lean="none: Mathlib builds a lattice from the laws with Lattice.mk' at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
1. Cho $(L, \le)$ là một dàn. Với mọi $a, b, c \in L$, hội và giao thỏa mãn các luật
$$ \begin{aligned} a \vee b &= b \vee a, & a \wedge b &= b \wedge a, \\ a \vee (b \vee c) &= (a \vee b) \vee c, & a \wedge (b \wedge c) &= (a \wedge b) \wedge c, \\ a \vee (a \wedge b) &= a, & a \wedge (a \vee b) &= a, \end{aligned} $$ {#eq:ltc-laws}
và $a \le b$ khi và chỉ khi $a \wedge b = a$, và khi và chỉ khi $a \vee b = b$.
2. Cho $L$ là một tập khác rỗng với hai phép toán hai ngôi $\vee$ và $\wedge$ thỏa mãn các luật @eq:ltc-laws. Khi đó $a \wedge b = a$ khi và chỉ khi $a \vee b = b$. Quan hệ $a \le b$, định nghĩa bởi $a \wedge b = a$, là một thứ tự bộ phận trên $L$. Trong thứ tự này, $a \vee b$ là cận trên nhỏ nhất và $a \wedge b$ là cận dưới lớn nhất của $a$ và $b$.
3. Hai cách xây dựng là ngược của nhau. Từ một thứ tự, phần 1 cho hai phép toán, và phần 2 cho lại cùng thứ tự đó. Từ hai phép toán, phần 2 cho một thứ tự, và phần 1 cho lại cùng các phép toán đó.
:::

Các luật của @eq:ltc-laws là luật giao hoán, luật kết hợp và luật hấp thụ. Nhiều sách cũng liệt kê luật lũy đẳng $a \vee a = a$ và $a \wedge a = a$. Chứng minh chỉ ra rằng chúng suy ra từ luật hấp thụ.

::: proof
*Phần 1.* Tập $\{a, b\}$ bằng tập $\{b, a\}$, nên chúng có cùng cận trên nhỏ nhất, và $a \vee b = b \vee a$. Với luật kết hợp, ta chứng minh rằng $a \vee (b \vee c)$ là cận trên nhỏ nhất của $\{a, b, c\}$. Nó là một cận trên của $a$. Nó cũng ở trên $b \vee c$, nên ở trên $b$ và $c$. Nếu $u$ là một cận trên của $a$, $b$ và $c$, thì $u$ là một cận trên của $b$ và $c$, nên $b \vee c \le u$. Khi đó $u$ là một cận trên của $a$ và $b \vee c$, nên $a \vee (b \vee c) \le u$. Tương tự, $(a \vee b) \vee c$ là cận trên nhỏ nhất của $\{a, b, c\}$. Theo @prop:lub-unique, hai phần tử này bằng nhau.

Với luật hấp thụ, $a \wedge b \le a$. Vậy $a$ là một cận trên của $\{a, a \wedge b\}$, và mỗi cận trên của tập này ở trên $a$. Vậy $a \vee (a \wedge b) = a$. Các luật cho giao được chứng minh giống hệt, chỉ cần lật ngược thứ tự.

Nếu $a \le b$, thì $b$ là một cận trên của $\{a, b\}$ và mỗi cận trên ở trên $b$, nên $a \vee b = b$. Nếu $a \vee b = b$, thì $a \le a \vee b = b$. Vậy $a \le b$ khi và chỉ khi $a \vee b = b$. Tương tự, $a \le b$ khi và chỉ khi $a \wedge b = a$.

*Phần 2.* Trước hết ta chứng minh luật lũy đẳng. Theo luật hấp thụ thứ hai với $b = a$, ta có $a \wedge (a \vee a) = a$. Theo luật hấp thụ thứ nhất với $b = a \vee a$, ta có $a \vee (a \wedge (a \vee a)) = a$. Thay đẳng thức thứ nhất vào đẳng thức thứ hai: $a \vee a = a$. Tương tự, $a \wedge a = a$.

Nếu $a \wedge b = a$, thì $a \vee b = (a \wedge b) \vee b = b \vee (b \wedge a) = b$, theo luật giao hoán và luật hấp thụ thứ nhất. Nếu $a \vee b = b$, thì $a \wedge b = a \wedge (a \vee b) = a$ theo luật hấp thụ thứ hai. Vậy hai điều kiện là tương đương.

Quan hệ $\le$ có tính phản xạ, vì $a \wedge a = a$. Nó có tính phản đối xứng: nếu $a \wedge b = a$ và $b \wedge a = b$, thì $a = a \wedge b = b \wedge a = b$. Nó có tính bắc cầu: nếu $a \wedge b = a$ và $b \wedge c = b$, thì
$$ a \wedge c = (a \wedge b) \wedge c = a \wedge (b \wedge c) = a \wedge b = a . $$ {#eq:ltc-transitive}

Bây giờ $a \vee (a \vee b) = (a \vee a) \vee b = a \vee b$, nên $a \le a \vee b$ theo sự tương đương ở trên. Tương tự, $b \le b \vee a = a \vee b$. Vậy $a \vee b$ là một cận trên của $a$ và $b$. Cho $u$ là một cận trên khác, nên $a \vee u = u$ và $b \vee u = u$. Khi đó $(a \vee b) \vee u = a \vee (b \vee u) = a \vee u = u$, nên $a \vee b \le u$. Vậy $a \vee b$ là cận trên nhỏ nhất. Chứng minh cho giao cũng như vậy, với $\wedge$ thay cho $\vee$.

*Phần 3.* Bắt đầu với một thứ tự dàn $\le$, và lập các phép toán của phần 1. Thứ tự của phần 2 được định nghĩa bởi $a \wedge b = a$, và theo phần 1 điều này đúng khi và chỉ khi $a \le b$. Vậy thứ tự là như cũ. Bây giờ bắt đầu với hai phép toán thỏa mãn @eq:ltc-laws, và lập thứ tự của phần 2. Theo phần 2, cận trên nhỏ nhất của $a$ và $b$ trong thứ tự này là $a \vee b$, và cận dưới lớn nhất là $a \wedge b$. Vậy phần 1 cho lại cùng các phép toán.
:::

Vậy ta có thể gọi một tập với hai phép toán thỏa mãn @eq:ltc-laws là một dàn, và ta có thể chuyển qua lại giữa hai cách nhìn vào bất kỳ lúc nào. Chương 6 xem các dàn là các đại số theo nghĩa của F2 (@def:fol-structure), với hai ký hiệu phép toán $\vee$ và $\wedge$.

## Tính đối ngẫu

Hãy lật ngược thứ tự của một dàn $L$: đặt $a \le' b$ khi $b \le a$. Kết quả là một dàn, *đối ngẫu* của $L$, trong đó hội và giao đổi chỗ cho nhau. Các luật @eq:ltc-laws giữ nguyên dạng khi đổi chỗ như vậy. Vậy các bước ở trên có ghi “tương tự” suy ra được nhờ tính đối ngẫu.

## Dàn con, đồng cấu và đoạn

::: definition def:ltc-sublattice (Dàn con) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Một *dàn con* của một dàn $L$ là một tập con khác rỗng $M \subseteq L$ sao cho $a \vee b \in M$ và $a \wedge b \in M$ với mọi $a, b \in M$.
:::

Một tập con của một dàn có thể là một dàn trong thứ tự của $L$ mà vẫn không phải là một dàn con. Các hội của nó có thể khác các hội của $L$. @sec:ltc-knaster-tarski đưa ra một ví dụ có năm phần tử.

::: definition def:ltc-homomorphism (Đồng cấu dàn) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Cho $L$ và $M$ là các dàn. Một *đồng cấu dàn* là một ánh xạ $f : L \to M$ với $f(a \vee b) = f(a) \vee f(b)$ và $f(a \wedge b) = f(a) \wedge f(b)$ với mọi $a, b \in L$. Một *đẳng cấu dàn* là một đồng cấu dàn song ánh.
:::

::: definition def:ltc-down-set (Tập dưới, tập trên và đoạn) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự bộ phận. Một *tập dưới* của $P$ là một tập con $D$ sao cho $x \le d$ và $d \in D$ kéo theo $x \in D$. Một *tập trên* là một tập con $U$ sao cho $u \le x$ và $u \in U$ kéo theo $x \in U$. Với $a \in P$, ta viết $\mathord{\downarrow} a = \{x : x \le a\}$ và $\mathord{\uparrow} a = \{x : a \le x\}$. Với $a \le b$, *đoạn* $[a, b]$ là tập $\{x : a \le x \le b\}$.
:::

Một đoạn $[a, b]$ của một dàn là một dàn con: nếu $a \le x, y \le b$, thì $a \le x \wedge y \le x \vee y \le b$. Các tập $\mathord{\downarrow} a$ và $\mathord{\uparrow} a$ cũng là các dàn con.

## Các phân hoạch của một tập có bốn phần tử

Một *phân hoạch* của một tập $X$ là một tập gồm các tập con khác rỗng, đôi một rời nhau của $X$, gọi là các *khối*, có hợp là $X$ (@thm:equivalence-partition). Một phân hoạch $\pi$ *mịn hơn* một phân hoạch $\sigma$ khi mỗi khối của $\pi$ nằm trong một khối của $\sigma$. Khi đó ta viết $\pi \le \sigma$. Theo @thm:equivalence-partition, các phân hoạch của $X$ tương ứng với các quan hệ tương đương trên $X$, và $\pi \le \sigma$ khi và chỉ khi quan hệ của $\pi$ là một tập con của quan hệ của $\sigma$.

::: example ex:ltc-partitions (Dàn phân hoạch của bốn điểm)
Cho $X = \{1, 2, 3, 4\}$. Có $15$ phân hoạch của $X$. Một phân hoạch có một khối, sáu phân hoạch có ba khối, và một phân hoạch có bốn khối. Bảy phân hoạch có hai khối: bốn phân hoạch có dạng $3 + 1$ và ba phân hoạch có dạng $2 + 2$. @fig:ltc-partitions cho thấy chúng, sắp thứ tự theo quan hệ mịn hơn. Phân hoạch nhỏ nhất có bốn khối một điểm, và phân hoạch lớn nhất có một khối.

Giao $\pi \wedge \sigma$ có các khối là các tập khác rỗng $B \cap C$, với $B$ là một khối của $\pi$ và $C$ là một khối của $\sigma$. Hội thì không dễ như vậy. Hai điểm $x$ và $y$ nằm trong một khối của $\pi \vee \sigma$ khi và chỉ khi có một dãy điểm
$$ x = z_0, z_1, \dots, z_k = y $$ {#eq:ltc-chain}
trong đó mỗi cặp điểm kề nhau $z_{i-1}, z_i$ nằm trong một khối của $\pi$ hoặc trong một khối của $\sigma$. Để chứng minh điều này, cho $\rho$ là quan hệ “một dãy nối $x$ và $y$”. Đây là một quan hệ tương đương: dãy với $k = 0$ cho tính phản xạ, dãy đảo ngược cho tính đối xứng, và hai dãy nối đuôi nhau cho tính bắc cầu. Cả $\pi$ và $\sigma$ đều mịn hơn phân hoạch của $\rho$, nhờ các dãy với $k = 1$. Nếu cả $\pi$ và $\sigma$ đều mịn hơn một phân hoạch $\tau$, thì mỗi bước của một dãy ở trong một khối của $\tau$, nên cả dãy cũng vậy. Vậy $\rho$ cho cận trên chung nhỏ nhất.

Ví dụ,
$$ \{1, 2\}\{3\}\{4\} \vee \{1\}\{2, 3\}\{4\} = \{1, 2, 3\}\{4\} , $$ {#eq:ltc-join-one}
nhờ dãy $1, 2, 3$. Ngoài ra,
$$ \{1, 2\}\{3, 4\} \vee \{1, 3\}\{2, 4\} = \{1, 2, 3, 4\} , $$ {#eq:ltc-join-two}
nhờ dãy $1, 2, 4, 3$. Trong trường hợp thứ hai, hợp của hai quan hệ tương đương cho $1$ quan hệ với $2$ và $2$ quan hệ với $4$, nhưng không cho $1$ quan hệ với $4$. Vậy hợp không có tính bắc cầu.
:::

::: figure fig:ltc-partitions {fig=a14-ltc-partitions width=0.95}
Mười lăm phân hoạch của $\{1, 2, 3, 4\}$, sắp thứ tự theo quan hệ mịn hơn. Phân hoạch có bốn khối ở dưới cùng, và phân hoạch có một khối ở trên cùng. Các hàng có $1$, $6$, $7$ và $1$ phân hoạch. Các phân hoạch được đánh dấu là hai phân hoạch của @eq:ltc-join-two và hội của chúng.
:::

Chương trình `families.go` tính hội bằng các dãy của @eq:ltc-chain. Phép thử của nó khớp với phép tìm kiếm của `order.go` trên cả $15 \cdot 15$ cặp.

::: check chk:ltc-two-definitions

1. Trong các ước của $60$, tính $10 \vee 12$, $10 \wedge 12$ và $(4 \vee 6) \wedge 10$.
2. Chứng minh rằng luật hấp thụ $a \vee (a \wedge b) = a$ không đúng với các phép toán $a \vee b = a + b$ và $a \wedge b = ab$ trên các số tự nhiên. Những luật nào trong các luật @eq:ltc-laws đúng?
3. Tính $\{1, 2\}\{3\}\{4\} \vee \{3, 4\}\{1\}\{2\}$ và $\{1, 2, 3\}\{4\} \wedge \{1, 4\}\{2, 3\}$ trong dàn phân hoạch của bốn điểm.
:::
