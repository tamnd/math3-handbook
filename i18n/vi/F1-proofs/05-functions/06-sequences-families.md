---
title: Dãy và họ
source: content/F1-proofs/05-functions/06-sequences-families.md
source_hash: "b99d5bd4"
translator: agent
reviewed_by: ""
---

Danh sách $1, \tfrac12, \tfrac13, \tfrac14, \dots$ kéo dài mãi không dứt. Nó có số hạng thứ nhất, số hạng thứ hai, số hạng thứ ba, và cứ thế. Biết danh sách này nghĩa là biết số hạng thứ $n$ của nó với mỗi $n$, và đó là một hàm. Mục này xem các dãy, các danh sách hữu hạn và các họ được đánh chỉ số của Chương 4 như những hàm, và đếm số hàm giữa hai tập hữu hạn.

## Dãy

::: definition def:sequence (Dãy)
Một **dãy** trong một tập $A$ là một hàm $a \colon \mathbb{N} \to A$. Ta viết $a_n$ cho giá trị $a(n)$, tức số hạng có chỉ số $n$, và viết dãy là $(a_n)$ hoặc $(a_n)_{n \in \mathbb{N}}$.
:::

::: lean def:sequence
:::

Trong sách này, $\mathbb{N} = \{0, 1, 2, \dots\}$ bắt đầu từ 0. Có những dãy bắt đầu từ chỉ số 1, như $(\tfrac1n)_{n \geq 1}$. Một dãy như vậy là một hàm trên $\{1, 2, 3, \dots\}$, và mọi điều khác giữ nguyên.

::: example ex:fun-sequences (Dãy như những hàm)
1. Dãy $a_n = \tfrac{1}{n + 1}$ là hàm $n \mapsto \tfrac{1}{n + 1}$ từ $\mathbb{N}$ tới $\mathbb{R}$. Các số hạng của nó là $1$, $\tfrac12$, $\tfrac13$, và cứ thế.
2. Dãy $b_n = (-1)^n$ là một hàm từ $\mathbb{N}$ tới $\{-1, 1\}$. Các số hạng của nó là $1, -1, 1, -1, \dots$, và tập giá trị của nó chỉ có hai phần tử.
3. Dãy Fibonacci có $F_0 = 0$, $F_1 = 1$ và $F_{n+2} = F_{n+1} + F_n$. Các số hạng của nó là $0, 1, 1, 2, 3, 5, 8$, và cứ thế. Quy tắc cho mỗi số hạng từ hai số hạng đứng trước nó. Chương 7 chỉ ra rằng một quy tắc như vậy xác định đúng một hàm trên $\mathbb{N}$.
:::

Đồ thị của một dãy là một tập các điểm tách biệt $(n, a_n)$, mỗi điểm nằm phía trên một số tự nhiên. @fig:sequence-function vẽ đồ thị đó cho ví dụ đầu tiên. Giữa các điểm không có đường cong nào: hàm không có giá trị tại $n = \tfrac12$.

::: figure fig:sequence-function {fig=f1-sequence-function width=0.65}
Dãy $a_n = \tfrac{1}{n + 1}$ như một hàm trên $\mathbb{N}$. Đồ thị của nó là tập các điểm $(n, a_n)$, và các giá trị giảm dần về 0 khi $n$ tăng.
:::

Một dãy có thể lặp lại giá trị, như $(-1)^n$. Vì vậy một dãy khác với tập các giá trị của nó. Các dãy $1, 2, 1, 2, \dots$ và $2, 1, 2, 1, \dots$ có cùng tập giá trị $\{1, 2\}$, nhưng chúng là hai hàm khác nhau, vì các số hạng có chỉ số 0 của chúng khác nhau.

## Danh sách hữu hạn và họ

Một danh sách $(x_1, x_2, \dots, x_n)$ có độ dài $n$ trong một tập $A$ là một hàm từ $\{1, 2, \dots, n\}$ tới $A$, với $x_i$ là giá trị tại $i$. Hai danh sách bằng nhau khi chúng có cùng độ dài và cùng phần tử ở mỗi vị trí, và đây là quy tắc của @prop:fun-equal-functions cho các hàm có tập xác định $\{1, \dots, n\}$. Đặc biệt, một cặp có thứ tự $(a, b)$ là một hàm trên $\{1, 2\}$, và tích Descartes $A^n$ là tập các hàm từ $\{1, \dots, n\}$ tới $A$.

Các họ được đánh chỉ số của @def:indexed-union cũng là hàm. Một họ tập hợp $(A_i)_{i \in I}$ gán một tập $A_i$ cho mỗi chỉ số $i$ của tập chỉ số $I$. Vậy nó là một hàm có tập xác định $I$, với các giá trị là những tập hợp. Tập chỉ số không nhất thiết là $\mathbb{N}$ hay một tập số. Chẳng hạn, ta có thể đánh chỉ số các thủ đô theo các quốc gia.

## Đếm số hàm

Có bao nhiêu hàm từ một tập hữu hạn $A$ tới một tập hữu hạn $B$? Lấy $A = \{1, 2, 3\}$ và $B = \{a, b\}$. Một hàm chọn một giá trị cho 1, một giá trị cho 2 và một giá trị cho 3, và mỗi lần chọn là $a$ hoặc $b$. Vậy có $2 \cdot 2 \cdot 2 = 8$ hàm. Cách đếm này cho ta quy tắc tổng quát.

::: proposition prop:fun-count-functions (Số các hàm)
Nếu $\lvert A \rvert = m$ và $\lvert B \rvert = n$, thì có $n^m$ hàm từ $A$ tới $B$.
:::

::: proof
Viết $A = \{a_1, \dots, a_m\}$ với các $a_i$ đôi một khác nhau. Theo @prop:fun-equal-functions, một hàm $f \colon A \to B$ cũng chính là danh sách $(f(a_1), \dots, f(a_m))$ các giá trị của nó. Mỗi phần tử trong $m$ phần tử của danh sách là một trong $n$ phần tử của $B$. Vậy có $n \cdot n \cdots n = n^m$ danh sách, và có $n^m$ hàm.
:::

::: lean prop:fun-count-functions
:::

Vì lý do này, tập mọi hàm từ $A$ tới $B$ thường được viết là $B^A$. Trường hợp $m = 0$ cho $n^0 = 1$: có đúng một hàm từ tập rỗng tới $B$, đó là hàm rỗng, có đồ thị là tập rỗng. Không có $a \in A$ nào để phải kiểm tra.

Quy tắc này cũng giải thích số tập con trong @prop:sets-power-set-size. Một tập con $S$ của $A$ cho ta hàm $\chi_S \colon A \to \{0, 1\}$ với $\chi_S(a) = 1$ khi $a \in S$ và $\chi_S(a) = 0$ khi $a \notin S$. Đây là hàm đặc trưng của $S$. Các tập con khác nhau cho các hàm khác nhau, và mỗi hàm $\chi \colon A \to \{0, 1\}$ đến từ tập con $\chi^{-1}(\{1\})$. Vậy quy tắc $S \mapsto \chi_S$ là một song ánh từ $\mathcal{P}(A)$ tới tập các hàm từ $A$ tới $\{0, 1\}$. Tập đó có $2^m$ phần tử, nên $\mathcal{P}(A)$ có $2^m$ phần tử. Các đỉnh của hình lập phương trong @fig:power-set-cube chính là các hàm này, viết thành danh sách các giá trị của chúng.

Ta cũng có thể đếm các đơn ánh. Một đơn ánh từ $\{a_1, \dots, a_m\}$ tới $B$ có $n$ lựa chọn cho $f(a_1)$, sau đó $n - 1$ lựa chọn cho $f(a_2)$, vì nó phải tránh $f(a_1)$, và cứ thế. Vậy có $n (n - 1) \cdots (n - m + 1)$ đơn ánh, và không có đơn ánh nào khi $m > n$, theo nguyên lý chuồng bồ câu.

::: check chk:fun-sequences
1. Viết năm số hạng đầu của dãy $c_n = n^2 - n$, và xét xem hàm $n \mapsto n^2 - n$ từ $\mathbb{N}$ tới $\mathbb{N}$ có phải là đơn ánh không.
2. Có bao nhiêu hàm từ $\{1, 2\}$ tới $\{a, b, c\}$? Có bao nhiêu hàm trong số đó là đơn ánh? Có bao nhiêu hàm là toàn ánh?
3. Tập con nào của $\{1, 2, 3, 4\}$ có hàm đặc trưng với danh sách giá trị $(0, 1, 1, 0)$?
:::
