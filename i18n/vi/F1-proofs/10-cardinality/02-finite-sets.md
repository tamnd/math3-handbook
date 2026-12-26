---
title: Tập hữu hạn
source: content/F1-proofs/10-cardinality/02-finite-sets.md
source_hash: "9da07ba5"
translator: agent
reviewed_by: ""
---

Khi đếm các phần tử của một tập, bạn chỉ vào từng phần tử một và nói “một, hai, ba, bốn, năm”. Việc đếm dựng nên một song ánh từ $\{1, 2, 3, 4, 5\}$ tới tập đó. Nếu một người bạn đếm cùng tập đó theo một thứ tự khác, người bạn đó cũng dừng ở năm. Điều này trông hiển nhiên, nhưng nó là một định lý, và mục này chứng minh nó. Chứng minh dựa vào sự kiện: $n + 1$ đồ vật không bao giờ xếp vừa vào $n$ chỗ mà không có hai đồ vật chung một chỗ.

## Tập hữu hạn và tập vô hạn

::: definition def:finite-set (Tập hữu hạn)
Một tập $A$ là **hữu hạn** nếu $A \approx \{1, 2, \dots, n\}$ với một $n \in \mathbb{N}$ nào đó. Với $n = 0$, tập $\{1, \dots, n\}$ là tập rỗng. Một tập không hữu hạn là **vô hạn**.
:::

::: lean def:finite-set
:::

Như vậy $\{a, e, i, o, u\}$ là hữu hạn, vì nó cùng lực lượng với $\{1, 2, 3, 4, 5\}$, và tập rỗng là hữu hạn. Để chỉ ra một tập là vô hạn, bạn phải chỉ ra rằng nó không cùng lực lượng với tập nào trong các tập $\{1, \dots, n\}$. Ta làm điều này cho $\mathbb{N}$ ở cuối mục.

## Không có đơn ánh từ n + 1 phần tử vào n phần tử

::: theorem thm:no-injection-succ (Không có đơn ánh từ n + 1 phần tử vào n phần tử)
Với mỗi $n \in \mathbb{N}$, không có hàm đơn ánh nào từ $\{1, \dots, n + 1\}$ tới $\{1, \dots, n\}$.
:::

::: proof
Ta dùng quy nạp theo $n$ (@thm:induction).

Bước cơ sở, $n = 0$. Không có hàm nào cả từ $\{1\}$ tới $\varnothing$, vì phần tử 1 cần có một giá trị.

Bước quy nạp. Cho $n \in \mathbb{N}$, và giả sử không có hàm đơn ánh nào từ $\{1, \dots, n + 1\}$ tới $\{1, \dots, n\}$. Giả sử $f \colon \{1, \dots, n + 2\} \to \{1, \dots, n + 1\}$ là đơn ánh. Ta dựng một hàm đơn ánh $g$ từ $\{1, \dots, n + 1\}$ tới $\{1, \dots, n\}$, trái với giả thiết. Có hai trường hợp.

Trường hợp 1: không có $k \leq n + 1$ nào với $f(k) = n + 1$. Khi đó lấy $g$ là $f$ trên $\{1, \dots, n + 1\}$. Các giá trị của nó nằm trong $\{1, \dots, n\}$, và nó là đơn ánh vì $f$ là đơn ánh.

Trường hợp 2: có một $k \leq n + 1$ với $f(k) = n + 1$. Vì $f$ là đơn ánh, $k$ này là duy nhất, và $f(n + 2) \neq n + 1$. Định nghĩa $g$ trên $\{1, \dots, n + 1\}$ bởi $g(k) = f(n + 2)$ và $g(i) = f(i)$ với $i \neq k$. Như vậy $g$ chính là $f$, trừ việc phần tử $k$ nhận giá trị của $n + 2$. Mỗi giá trị của $g$ là một giá trị $f(i)$ với $i \neq k$, và giá trị đó khác $n + 1$, nên các giá trị của $g$ nằm trong $\{1, \dots, n\}$. Giả sử $g(i) = g(j)$ với $i \neq j$. Nếu cả $i$ lẫn $j$ đều khác $k$, thì $f(i) = f(j)$, nên $i = j$, mâu thuẫn. Nếu $i = k$, thì $f(n + 2) = g(k) = g(j) = f(j)$ với $j \leq n + 1$, nên $j = n + 2$, lại mâu thuẫn. Trường hợp $j = k$ cũng vậy. Vậy $g$ là đơn ánh.

Trong cả hai trường hợp ta đều gặp mâu thuẫn. Do đó $f$ không tồn tại, và phát biểu đúng với $n + 1$.
:::

::: lean thm:no-injection-succ
:::

Trường hợp thứ hai là cốt lõi của chứng minh. Phần tử $k$ dùng giá trị cao nhất $n + 1$, nên ta cho $k$ nhận giá trị của phần tử cuối cùng $n + 2$ thay vào đó, rồi bỏ $n + 2$ đi. Khi đó giá trị cao nhất được giải phóng, và bài toán nhỏ đi một đơn vị.

::: corollary cor:card-no-injection (Không có đơn ánh vào một tập nhỏ hơn)
Nếu $m > n$, thì không có hàm đơn ánh nào từ $\{1, \dots, m\}$ tới $\{1, \dots, n\}$.
:::

::: proof
Nếu $f$ là một hàm như vậy, thì thu hẹp của $f$ lên $\{1, \dots, n + 1\}$ là đơn ánh, vì $n + 1 \leq m$. Điều này mâu thuẫn với @thm:no-injection-succ.
:::

::: lean cor:card-no-injection
:::

## Số phần tử

::: corollary cor:card-well-defined (Cỡ của một tập hữu hạn được xác định tốt)
Nếu $A \approx \{1, \dots, m\}$ và $A \approx \{1, \dots, n\}$, thì $m = n$.
:::

::: proof
Theo @prop:card-equinumerous-equivalence, $\{1, \dots, m\} \approx \{1, \dots, n\}$. Giả sử $m \neq n$, chẳng hạn $m > n$. Khi đó một song ánh từ $\{1, \dots, m\}$ tới $\{1, \dots, n\}$ là đơn ánh, trái với @cor:card-no-injection. Trường hợp $m < n$ cũng vậy, với song ánh ngược.
:::

::: lean cor:card-well-defined
:::

::: definition def:cardinality-finite (Số phần tử của một tập hữu hạn)
Cho $A$ là một tập hữu hạn. Số $n \in \mathbb{N}$ duy nhất với $A \approx \{1, \dots, n\}$ là số phần tử, hay **lực lượng**, của $A$. Ta viết $\lvert A \rvert = n$.
:::

::: lean def:cardinality-finite
:::

Đây là $\lvert A \rvert$ của Chương 4, giờ đã có định nghĩa. Đếm một tập là dựng một song ánh từ $\{1, \dots, n\}$ tới nó, và @cor:card-well-defined nói rằng mọi lần đếm cùng một tập đều cho cùng một $n$. Theo @prop:card-equinumerous-equivalence, hai tập hữu hạn cùng lực lượng khi và chỉ khi chúng có cùng số phần tử.

Định lý cũng có một dạng quen thuộc. Nếu bạn bỏ 10 lá thư vào 9 ngăn thư, thì có một ngăn nhận hai lá thư. @fig:pigeonhole vẽ trường hợp đáng chú ý nhỏ nhất.

::: corollary cor:card-pigeonhole (Nguyên lý chuồng bồ câu)
Cho $A$ và $B$ là các tập hữu hạn với $\lvert A \rvert > \lvert B \rvert$. Khi đó mỗi hàm $f \colon A \to B$ có hai phần tử khác nhau $a \neq a'$ với $f(a) = f(a')$.
:::

::: proof
Đặt $m = \lvert A \rvert$ và $n = \lvert B \rvert$, và lấy các song ánh $u \colon \{1, \dots, m\} \to A$ và $v \colon B \to \{1, \dots, n\}$. Nếu $f$ là đơn ánh, thì theo @prop:comp-injective, $v \circ f \circ u$ là một hàm đơn ánh từ $\{1, \dots, m\}$ tới $\{1, \dots, n\}$, với $m > n$. Điều này mâu thuẫn với @cor:card-no-injection.
:::

::: lean cor:card-pigeonhole
:::

Phát biểu trên là **nguyên lý chuồng bồ câu**. Đó là dạng của “không có đơn ánh từ một tập lớn hơn” cho các tập hữu hạn, và nó có nhiều ứng dụng trông rất bất ngờ.

::: figure fig:pigeonhole {fig=f1-pigeonhole width=0.55}
Một hàm từ một tập năm phần tử tới một tập bốn phần tử. Luôn có hai mũi tên kết thúc ở cùng một phần tử; ở đây đó là các mũi tên từ 2 và 5, được tô màu.
:::

::: example ex:card-pigeonhole-socks (Tất và ngày sinh)
1. Một ngăn kéo đựng tất đen, tất trắng và tất xám. Nếu bạn lấy bốn chiếc tất trong bóng tối, thì có hai chiếc cùng màu: hàm “chiếc tất tới màu của nó” đi từ một tập 4 phần tử tới một tập 3 phần tử.
2. Trong một nhóm 367 người, có hai người cùng ngày sinh, vì một năm có nhiều nhất 366 ngày.
3. Trong 6 số nguyên bất kỳ, có hai số có hiệu chia hết cho 5. Hàm “số nguyên tới số dư của nó khi chia cho 5” đi từ 6 số nguyên tới 5 số dư $0, 1, 2, 3, 4$. Hai số nguyên có cùng số dư $r$ là $5q + r$ và $5q' + r$, và hiệu của chúng là $5(q - q')$.
:::

::: example ex:card-pigeonhole-points (Năm điểm trong một hình vuông)
Đặt năm điểm trong một hình vuông cạnh 2. Khi đó có hai điểm cách nhau không quá $\sqrt{2}$. Cắt hình vuông thành bốn hình vuông cạnh 1. Năm điểm nằm trong bốn hình vuông nhỏ: theo nguyên lý chuồng bồ câu, có hai điểm nằm trong cùng một hình vuông nhỏ, và hai điểm của một hình vuông cạnh 1 cách nhau không quá đường chéo $\sqrt{2}$ của nó. (Một điểm nằm trên đường cắt thì thuộc hai hình vuông nhỏ; hãy xếp nó vào một trong hai.)
:::

## Tập con của tập hữu hạn

::: proposition prop:card-subset-finite (Tập con của tập hữu hạn)
Cho $A$ là một tập hữu hạn và $S \subseteq A$. Khi đó $S$ hữu hạn và $\lvert S \rvert \leq \lvert A \rvert$. Nếu $\lvert S \rvert = \lvert A \rvert$, thì $S = A$.
:::

::: proof
Trước hết cho $A = \{1, \dots, n\}$. Ta dùng quy nạp theo $n$. Với $n = 0$, tập con duy nhất là $S = \varnothing = A$, có 0 phần tử.

Giả sử phát biểu đúng với $\{1, \dots, n\}$, và cho $S \subseteq \{1, \dots, n + 1\}$. Nếu $n + 1 \notin S$, thì $S \subseteq \{1, \dots, n\}$. Theo giả thiết, $S$ hữu hạn với $\lvert S \rvert \leq n < n + 1$. Nếu $n + 1 \in S$, đặt $S' = S \setminus \{n + 1\}$, một tập con của $\{1, \dots, n\}$. Theo giả thiết, $S'$ hữu hạn, với $k = \lvert S' \rvert \leq n$. Lấy một song ánh $b \colon \{1, \dots, k\} \to S'$ và mở rộng nó bằng $b(k + 1) = n + 1$. Hàm mở rộng là một song ánh từ $\{1, \dots, k + 1\}$ tới $S$, nên $\lvert S \rvert = k + 1 \leq n + 1$. Nếu $\lvert S \rvert = n + 1$, thì trường hợp thứ nhất không xảy ra, và trong trường hợp thứ hai $k = n$, nên $S' = \{1, \dots, n\}$ theo giả thiết và $S = \{1, \dots, n + 1\}$.

Bây giờ cho $A$ là một tập hữu hạn bất kỳ với $\lvert A \rvert = n$, và cho $u \colon A \to \{1, \dots, n\}$ là một song ánh. Khi đó $u$ cho một song ánh từ $S$ tới tập con $u(S)$ của $\{1, \dots, n\}$. Theo phần đầu, $u(S)$ hữu hạn với nhiều nhất $n$ phần tử, nên $S$ cũng vậy. Nếu $\lvert S \rvert = n$, thì $u(S) = \{1, \dots, n\}$, và vì $u$ là một song ánh, $S = A$.
:::

::: lean prop:card-subset-finite
:::

::: proposition prop:card-finite-proper-subset (Một tập hữu hạn lớn hơn các tập con thực sự của nó)
Một tập hữu hạn không cùng lực lượng với bất kỳ tập con thực sự nào của chính nó.
:::

::: proof
Cho $A$ hữu hạn và $S \subsetneq A$. Theo @prop:card-subset-finite, $S$ hữu hạn và $\lvert S \rvert \leq \lvert A \rvert$, và dấu bằng sẽ cho $S = A$. Vậy $\lvert S \rvert < \lvert A \rvert$, và $S \not\approx A$, theo @cor:card-well-defined.
:::

::: lean prop:card-finite-proper-subset
:::

::: proposition prop:card-nat-infinite (Các số tự nhiên lập thành một tập vô hạn)
Tập $\mathbb{N}$ là vô hạn. Tổng quát hơn, một tập $A$ là vô hạn nếu có một hàm đơn ánh $f \colon \mathbb{N} \to A$.
:::

::: proof
Hàm $n \mapsto n + 1$ là một song ánh từ $\mathbb{N}$ lên tập con thực sự $\mathbb{N} \setminus \{0\}$ của nó, như trong @ex:card-hilbert-hotel. Nếu $\mathbb{N}$ hữu hạn, điều này sẽ mâu thuẫn với @prop:card-finite-proper-subset. Với phát biểu thứ hai, $f$ là một song ánh từ $\mathbb{N}$ tới tập con $f(\mathbb{N})$ của $A$. Nếu $A$ hữu hạn, thì $f(\mathbb{N})$ hữu hạn theo @prop:card-subset-finite, và do đó $\mathbb{N}$ cũng hữu hạn.
:::

::: lean prop:card-nat-infinite
:::

Vậy $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$ là vô hạn, vì mỗi tập đều chứa $\mathbb{N}$. Năm 1888, Richard Dedekind lật ngược @prop:card-finite-proper-subset và dùng nó làm định nghĩa: một tập là vô hạn khi nó cùng lực lượng với một tập con thực sự của chính nó. Hai định nghĩa này trùng nhau, nhưng chứng minh rằng mỗi tập vô hạn theo nghĩa của ta đều chứa một bản sao của $\mathbb{N}$ cần đến một dạng của tiên đề chọn (@exr:card-infinite-countable-subset).

::: pitfall pit:card-pigeonhole-direction
Nguyên lý chuồng bồ câu nói rằng có một chuồng nhận hai con bồ câu. Nó không nói đó là chuồng nào, và nó không nói rằng chuồng nào cũng có một con. Với 5 con bồ câu và 4 chuồng, có thể có ba chuồng trống.
:::

::: pitfall pit:card-finite-counting
“Đếm từng phần tử một” không phải là một chứng minh rằng một tập là hữu hạn, vì việc đếm phải dừng lại. Một tập là hữu hạn khi có một song ánh với một tập $\{1, \dots, n\}$ nào đó. Chẳng hạn, tập các số nguyên tố không có song ánh nào như vậy, theo @thm:infinitely-many-primes, dù bạn đếm được một triệu phần tử đầu tiên của nó.
:::

::: check chk:card-finite
1. Bước nào trong chứng minh @thm:no-injection-succ dùng việc $f$ là đơn ánh để chỉ ra $f(n + 2) \neq n + 1$?
2. Dùng nguyên lý chuồng bồ câu để chỉ ra rằng trong 13 người bất kỳ, có hai người sinh cùng tháng.
3. Vì sao tập $\{n^2 \mid n \in \mathbb{N}\}$ là vô hạn?
:::
