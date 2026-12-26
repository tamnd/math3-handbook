---
title: Các tiên đề Peano và định lý đệ quy
source: content/F1-proofs/11-n-to-q/01-peano-axioms.md
source_hash: "01e797e4"
translator: agent
reviewed_by: ""
---

Chương 7 đã liệt kê bốn tính chất của số tự nhiên (@def:natural-numbers) rồi dùng số học của trường phổ thông. Mục này giữ lại bốn tính chất đó và bỏ đi phần còn lại. Ta lấy một tập có một phần tử đầu và một bước, và hỏi điều gì suy ra được từ các tính chất này và không gì khác. Câu trả lời là: toàn bộ số học. Công cụ biến các tính chất thành số học là định lý đệ quy, và chứng minh của nó là công việc chính của mục này.

## Hệ Peano

::: definition def:peano-system (Hệ Peano)
Một **hệ Peano** là một tập $P$ cùng với một phần tử $z \in P$ và một hàm $s \colon P \to P$ sao cho:

1. $s$ là đơn ánh;
2. $z$ không là một giá trị của $s$: $s(n) \neq z$ với mỗi $n \in P$;
3. nếu một tập $S \subseteq P$ chứa $z$, và chứa $s(n)$ mỗi khi nó chứa $n$, thì $S = P$.

Ta gọi $z$ là phần tử đầu và $s$ là hàm liền sau của hệ. Tính chất 3 là tiên đề quy nạp.
:::

::: lean def:peano-system
:::

Tập $\mathbb{N}$ với phần tử đầu 0 và hàm $n \mapsto n + 1$ là một hệ Peano: ba tính chất chính là các tính chất 3, 2 và 4 của @def:natural-numbers. Những tập khác với những tên gọi khác cũng là hệ Peano. Các số chẵn $\{0, 2, 4, \dots\}$ với phần tử đầu 0 và bước $n \mapsto n + 2$ tạo thành một hệ Peano, và các số $\{1, 2, 3, \dots\}$ với phần tử đầu 1 và bước $n \mapsto n + 1$ cũng vậy. Trong mỗi trường hợp, hình ảnh là chuỗi ở hàng (a) của @fig:peano-chain: một chấm đầu tiên, một mũi tên tới chấm tiếp theo, và cứ thế không bao giờ dừng.

::: figure fig:peano-chain {fig=f1-peano-chain width=1.0}
Một hệ Peano và ba hệ, mỗi hệ vi phạm một tiên đề. (a) Chuỗi $0 \to 1 \to 2 \to \cdots$. (b) Bước đưa 3 trở lại 1, nên $s$ không là đơn ánh. (c) Bước đưa 2 trở lại 0, nên phần tử đầu là một số liền sau. (d) Một chuỗi thứ hai gồm các nửa nằm bên cạnh chuỗi thứ nhất. Không chuỗi bước nào xuất phát từ 0 tới được nó, nên tiên đề quy nạp không đúng.
:::

Mỗi tiên đề trong ba tiên đề đều cần thiết. Các hàng (b), (c) và (d) của @fig:peano-chain, mỗi hàng vi phạm một tiên đề và giữ nguyên hai tiên đề còn lại.

::: example ex:nq-not-peano (Ba hệ không phải là hệ Peano)
1. Cho $P = \{0, 1, 2, 3\}$ với $z = 0$ và $s(0) = 1$, $s(1) = 2$, $s(2) = 3$, $s(3) = 1$. Phần tử đầu 0 không là một giá trị của $s$. Tiên đề quy nạp đúng: một tập chứa 0 và đóng với $s$ thì chứa 1, 2 và 3. Nhưng $s(0) = s(3)$, nên $s$ không là đơn ánh.
2. Cho $P = \{0, 1, 2\}$ với $z = 0$ và $s(0) = 1$, $s(1) = 2$, $s(2) = 0$. Ở đây $s$ là một song ánh và tiên đề quy nạp đúng, nhưng $0 = s(2)$.
3. Cho $T$ là tập của @sec:natural-numbers: các số $0, 1, 2, \dots$ và các nửa $\frac12, \frac32, \frac52, \dots$, với $z = 0$ và $s(x) = x + 1$. Khi đó $s$ là đơn ánh và 0 không là một giá trị của $s$. Tập $\mathbb{N} \subseteq T$ chứa 0 và đóng với $s$, nhưng $\mathbb{N} \neq T$, nên tiên đề quy nạp không đúng.
:::

Có tồn tại một hệ Peano không? Ta không chứng minh được điều đó từ ba tiên đề, vì chúng mô tả một hệ chứ không xây dựng một hệ. Trong cuốn sách này, ta coi các số tự nhiên của Chương 7 là đã cho, nên một hệ Peano tồn tại. Lý thuyết tập hợp xây dựng một hệ Peano từ tiên đề vô hạn của nó, với tập rỗng là phần tử đầu và $s(n) = n \cup \{n\}$ là bước. Phần ghi chú của chương nói thêm về điều này.

Từ đây trở đi, $(\mathbb{N}, 0, s)$ là một hệ Peano, và ta không dùng gì khác về $\mathbb{N}$. Ta đặt tên các phần tử $1 = s(0)$, $2 = s(1)$, $3 = s(2)$, và cứ thế. Nguyên lý quy nạp (@thm:induction) vẫn đúng với $s(k)$ thay cho $k + 1$, với cùng chứng minh. Sau đây là một cách dùng đầu tiên của nó.

::: lemma lem:nq-zero-or-successor (Mỗi số khác 0 là một số liền sau)
Với mỗi $n \in \mathbb{N}$, hoặc $n = 0$, hoặc $n = s(m)$ với một $m \in \mathbb{N}$ nào đó.
:::

::: proof
Gọi $S$ là tập các số $n$ bằng 0 hoặc là một giá trị của $s$. Khi đó $0 \in S$. Với mỗi $n \in S$, số $s(n)$ là một giá trị của $s$, nên $s(n) \in S$. Theo tiên đề quy nạp, $S = \mathbb{N}$.
:::

::: lean lem:nq-zero-or-successor
:::

## Định lý đệ quy

Chương 7 đã định nghĩa các dãy bằng đệ quy và chứng minh rằng mỗi phép đệ quy có nhiều nhất một nghiệm (@prop:recursion-unique). Chương đó bỏ ngỏ câu hỏi về sự tồn tại. Câu trả lời “tính $f(0)$, rồi $f(1)$, và cứ tiếp tục” là đúng, nhưng nó chưa phải là một chứng minh. Một hàm trên $\mathbb{N}$ là một tập các cặp (@def:function), và mỗi bước tính toán chỉ cho hữu hạn cặp. Ta cần một tập chứa tất cả các cặp cùng một lúc, và ta phải chứng minh rằng nó là đồ thị của một hàm. **Định lý đệ quy** nói rằng tập này tồn tại và duy nhất.

::: theorem thm:recursion-theorem (Định lý đệ quy)
Cho $(\mathbb{N}, 0, s)$ là một hệ Peano. Cho $X$ là một tập, cho $a \in X$, và cho $g \colon X \to X$ là một hàm. Khi đó có đúng một hàm $f \colon \mathbb{N} \to X$ sao cho
$$ f(0) = a \quad \text{và} \quad f(s(n)) = g(f(n)) \text{ với mỗi } n \in \mathbb{N} . $$ {#eq:nq-recursion}
:::

::: lean thm:recursion-theorem
:::

Ý tưởng của chứng minh là mô tả đồ thị của $f$ bằng hai quy tắc mà nó phải tuân theo, và lấy tập nhỏ nhất tuân theo chúng. Ta gọi một tập $R \subseteq \mathbb{N} \times X$ là đóng nếu

1. $(0, a) \in R$, và
2. nếu $(n, x) \in R$ thì $(s(n), g(x)) \in R$.

Đồ thị của một nghiệm $f$ là đóng, theo @eq:nq-recursion. Toàn bộ tích $\mathbb{N} \times X$ cũng đóng, nên các tập đóng tồn tại. Tập đóng nhỏ nhất chứa đúng những cặp mà hai quy tắc bắt buộc phải có.

::: proof
Gọi $F$ là giao của mọi tập đóng. Cặp $(0, a)$ thuộc mỗi tập đóng, nên nó thuộc $F$. Nếu $(n, x) \in F$ thì $(n, x)$ thuộc mỗi tập đóng $R$, nên $(s(n), g(x))$ thuộc mỗi tập đóng $R$, và do đó nó thuộc $F$. Vậy $F$ là đóng, và $F \subseteq R$ với mỗi tập đóng $R$.

Ta chứng minh rằng với mỗi $n \in \mathbb{N}$ có đúng một $x \in X$ với $(n, x) \in F$. Gọi $S$ là tập các số $n$ mà điều này đúng. Ta dùng tiên đề quy nạp.

Trước hết, $0 \in S$. Ta biết $(0, a) \in F$. Giả sử $(0, b) \in F$ với $b \neq a$. Đặt $R = F \setminus \{(0, b)\}$. Khi đó $(0, a) \in R$. Nếu $(n, x) \in R$ thì $(s(n), g(x)) \in F$, và cặp này không phải là $(0, b)$, vì $s(n) \neq 0$. Vậy $(s(n), g(x)) \in R$. Khi đó $R$ là đóng, nên $F \subseteq R$, điều này sai, vì $(0, b) \in F$ và $(0, b) \notin R$. Vậy $b = a$.

Tiếp theo, cho $n \in S$, và gọi $x$ là phần tử duy nhất với $(n, x) \in F$. Khi đó $(s(n), g(x)) \in F$. Giả sử $(s(n), y) \in F$ với $y \neq g(x)$. Đặt $R = F \setminus \{(s(n), y)\}$. Khi đó $(0, a) \in R$, vì $s(n) \neq 0$. Cho $(m, w) \in R$. Khi đó $(s(m), g(w)) \in F$. Nếu cặp này là $(s(n), y)$ thì $s(m) = s(n)$, nên $m = n$ vì $s$ là đơn ánh. Khi đó $w = x$, vì $x$ là phần tử duy nhất với $(n, x) \in F$, và do đó $g(w) = g(x) \neq y$, mâu thuẫn. Vậy $(s(m), g(w)) \in R$. Khi đó $R$ là đóng, và như trước, $F \subseteq R$ là sai. Vậy $y = g(x)$, và $s(n) \in S$.

Theo tiên đề quy nạp, $S = \mathbb{N}$. Vậy $F$ là đồ thị của một hàm $f \colon \mathbb{N} \to X$. Vì $(0, a) \in F$ nên $f(0) = a$. Vì $(n, f(n)) \in F$ và $F$ là đóng nên $(s(n), g(f(n))) \in F$, tức là $f(s(n)) = g(f(n))$. Vậy $f$ thỏa mãn @eq:nq-recursion.

Nếu $f'$ là một nghiệm thứ hai thì $f'(0) = f(0)$, và từ $f'(k) = f(k)$ ta được $f'(s(k)) = g(f'(k)) = g(f(k)) = f(s(k))$. Theo quy nạp, $f' = f$.
:::

Chứng minh dùng mỗi tiên đề một lần. Tiên đề quy nạp đưa khẳng định tới mỗi $n$. Sự kiện $s(n) \neq 0$ giữ cho giá trị tại 0 là duy nhất, và tính đơn ánh của $s$ giữ cho giá trị tại $s(n)$ là duy nhất. Thiếu chúng, định lý không còn đúng. Trong hệ (2) của @ex:nq-not-peano, lấy $X = \mathbb{N}$ với các số thông thường, $a = 0$ và $g(x) = x + 1$. Một nghiệm sẽ có $f(0) = 0$, $f(1) = 1$, $f(2) = 2$, và khi đó $f(0) = f(s(2)) = g(f(2)) = 3$. Vậy không có nghiệm nào.

::: example ex:nq-recursion-powers (Các lũy thừa của 2)
Lấy $X = \mathbb{N}$, $a = 1$ và $g(x) = 2x$, tạm thời dùng các số thông thường. Định lý đệ quy cho một hàm $f$ với $f(0) = 1$ và $f(s(n)) = 2 f(n)$. Các giá trị của nó là $1, 2, 4, 8, \dots$, nên $f(n) = 2^n$. Mục sau định nghĩa phép cộng theo cùng cách, với $X = \mathbb{N}$ và $g = s$, và từ đó trở đi số học được suy ra từ các tiên đề.
:::

Định lý bao quát các quy tắc dạng “giá trị tiếp theo tính từ giá trị trước đó”. Một số phép đệ quy còn dùng cả vị trí $n$, như $(n + 1)! = (n + 1) \cdot n!$, và một số dùng hai giá trị trước đó, như các số Fibonacci. Các phép đệ quy này suy ra từ định lý với một tập $X$ lớn hơn: với giai thừa, lấy $X = \mathbb{N} \times \mathbb{N}$ và tính các cặp $(n, n!)$ cùng nhau. @exr:nq-recursion-parameter yêu cầu bạn làm chi tiết. Vậy mỗi định nghĩa đệ quy của Chương 7 định nghĩa đúng một dãy.

::: check chk:nq-peano
1. $\mathbb{N}$ với phần tử đầu 1 và bước $n \mapsto n + 1$ có phải là một hệ Peano không? Nếu không, những tiên đề nào không đúng?
2. Trong chứng minh của @thm:recursion-theorem, tính đơn ánh của $s$ được dùng ở đâu?
3. Lấy $X = \mathbb{N}$, $a = 5$ và $g(x) = x + 3$. Định lý đệ quy cho hàm $f$ nào?
:::
