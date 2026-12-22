---
title: Hàm như những tập hợp
source: content/F3-set-theory/02-relations-naturals/03-zrel-functions.md
source_hash: "a31b2637"
translator: agent
reviewed_by: ""
---

F1 mô tả một hàm $f \colon A \to B$ như một quy tắc gán cho mỗi phần tử của $A$ đúng một phần tử của $B$ (@def:function), và vẽ đồ thị của quy tắc đó như một tập các cặp. Trong ZFC không có quy tắc nào ngoài các tập hợp, nên hàm chính là đồ thị của nó. Làm vậy không mất gì: hai hàm có cùng đồ thị cho cùng giá trị tại mỗi điểm, nên trong F1 chúng cũng là cùng một hàm.

::: definition def:zrel-function (Hàm)
Một *hàm* là một quan hệ $f$ sao cho với mỗi $x \in \operatorname{dom} f$ có đúng một $y$ với $(x, y) \in f$. Ta viết $f(x)$ cho $y$ này. Một hàm từ $A$ vào $B$, viết là $f \colon A \to B$, là một hàm $f$ với $\operatorname{dom} f = A$ và $\operatorname{ran} f \subseteq B$.
:::

::: lean def:zrel-function
:::

Điều kiện này nói rằng không có hai cặp nào của $f$ có cùng tọa độ thứ nhất mà tọa độ thứ hai khác nhau. @fig:zrel-function-graph minh họa nó cho một hàm nhỏ: trong lưới $A \times B$, mỗi cột có đúng một điểm của $f$.

::: figure fig:zrel-function-graph {fig=f3-zrel-function-graph width=0.9}
Một hàm như một tập các cặp. Trái: hàm $f \colon \{1, 2, 3\} \to \{x, y\}$ với $f(1) = x$, $f(2) = y$ và $f(3) = x$, vẽ bằng các mũi tên. Phải: cũng hàm đó dưới dạng tập $f = \{(1, x), (2, y), (3, x)\}$, ba trong sáu điểm của $A \times B$. Mỗi cột chứa đúng một điểm tô đậm, đó là điều kiện của @def:zrel-function.
:::

Tập $f$ xác định tập xác định $A$ nhưng không xác định tập đích $B$: hàm ở trên cũng là một hàm từ $\{1, 2, 3\}$ vào $\{x, y, z\}$. Khi tập đích quan trọng, chẳng hạn để nói rằng $f$ là toàn ánh, ta nêu nó cùng với hàm, như trong câu “$f \colon A \to B$ là toàn ánh”.

Hai hàm $f$ và $g$ bằng nhau khi chúng bằng nhau như những tập hợp. Theo tiên đề ngoại diên, điều này xảy ra khi chúng có cùng tập xác định và $f(x) = g(x)$ với mỗi $x$ trong đó. Hàm hợp $g \circ f$, nghịch đảo của một song ánh và thu hẹp $f \restriction C$ của Mục 2.2 là các hàm khi $f$ và $g$ là hàm, với các giá trị như trong F1.

## Tập mọi hàm

::: proposition prop:zrel-functions-set (Các hàm từ A vào B lập thành một tập)
Với mọi tập $A$ và $B$ có đúng một tập $B^A$ mà các phần tử của nó là các hàm từ $A$ vào $B$.
:::

::: proof
Mỗi hàm $f \colon A \to B$ là một tập các cặp $(x, y)$ với $x \in A$ và $y \in B$, nên $f \subseteq A \times B$ và $f \in \mathcal{P}(A \times B)$. “$f$ là một hàm từ $A$ vào $B$” là một công thức với các tham số $A$ và $B$. Tiên đề tách cho
$$ B^A = \{f \in \mathcal{P}(A \times B) : f \text{ là một hàm từ } A \text{ vào } B\} . $$
Tiên đề ngoại diên cho tính duy nhất.
:::

::: lean prop:zrel-functions-set
:::

::: example ex:zrel-small-exponents (Các tập hàm nhỏ)
1. Cho $A = B = \{0, 1\}$. Có bốn hàm từ $A$ vào $B$: $\{(0, 0), (1, 0)\}$, $\{(0, 0), (1, 1)\}$, $\{(0, 1), (1, 0)\}$ và $\{(0, 1), (1, 1)\}$. Vậy $B^A$ có $2^2 = 4$ phần tử.
2. Với mỗi $B$, tập rỗng là một hàm từ $\emptyset$ vào $B$: nó là một tập các cặp, tập xác định của nó là $\emptyset$, và điều kiện trên các phần tử của nó đúng vì nó không có phần tử nào. Đó là hàm duy nhất, nên $B^{\emptyset} = \{\emptyset\}$.
3. Với $A \ne \emptyset$ không có hàm nào từ $A$ vào $\emptyset$, vì một phần tử của $A$ không có giá trị. Vậy $\emptyset^A = \emptyset$.
:::

Ký hiệu $B^A$ khớp với phép đếm của F1: nếu $A$ có $m$ phần tử và $B$ có $n$ phần tử thì $B^A$ có $n^m$ phần tử. Với các số tự nhiên của Mục 2.4, $2 = \{0, 1\}$, nên $2^A$ là tập các hàm từ $A$ vào $\{0, 1\}$. Một hàm như vậy là hàm chỉ thị của tập con $\{x \in A : f(x) = 1\}$, và điều này cho song ánh giữa $2^A$ và $\mathcal{P}(A)$ mà F1 đã dùng để đếm các tập con.

## Họ, hợp và tích

Một họ được đánh chỉ số $(A_i)_{i \in I}$ của F1 bây giờ là một hàm $i \mapsto A_i$ có tập xác định $I$. Hợp của họ là hợp của tập giá trị của hàm:
$$ \bigcup_{i \in I} A_i = \textstyle\bigcup \{A_i : i \in I\} , $$
là một tập theo tiên đề hợp. Tích của họ là tập các hàm chọn một phần tử từ mỗi $A_i$:
$$ \prod_{i \in I} A_i = \{f \in (\textstyle\bigcup_{i \in I} A_i)^I : f(i) \in A_i \text{ với mỗi } i \in I\} . $$
Nó là một tập theo @prop:zrel-functions-set và tiên đề tách. Với $I = \{0, 1\}$, tích là một tập các hàm $f$ với $f(0) \in A_0$ và $f(1) \in A_1$, và ánh xạ $f \mapsto (f(0), f(1))$ là một song ánh lên $A_0 \times A_1$. Vậy hai cách lấy tích khớp nhau, sai khác song ánh này. Một dãy $(a_0, a_1, \dots)$ là một hàm có tập xác định $\omega$, và một danh sách độ dài $n$ là một hàm có tập xác định $n = \{0, \dots, n - 1\}$.

Tích của các tập khác rỗng có khác rỗng không? Với hữu hạn tập thì có: chọn một phần tử của mỗi tập, lần lượt từng tập, và các tiên đề cho ta hàm. Với một họ vô hạn, một phần tử của tích là một hàm chọn một phần tử từ mỗi $A_i$ mà không theo quy tắc nào, và ZF không phải lúc nào cũng chứng minh được rằng một hàm như vậy tồn tại. Tiên đề chọn (@def:zfc-choice) nói rằng nó tồn tại.

Với tiên đề chọn, câu trả lời là có. Đặt $\mathcal{F} = \{A_i : i \in I\}$, một tập các tập khác rỗng. Tiên đề chọn cho một hàm $c$ có tập xác định $\mathcal{F}$ với $c(X) \in X$ cho mỗi $X \in \mathcal{F}$. Khi đó
$$ f = \{(i, y) \in I \times \textstyle\bigcup_{i \in I} A_i : y = c(A_i)\} $$
là một hàm với $f(i) = c(A_i) \in A_i$, nên $f$ là một phần tử của tích.

Chương 7 chứng minh chiều ngược lại: nếu mọi tích của các tập khác rỗng đều khác rỗng thì tiên đề chọn đúng. Vậy “mọi tích của các tập khác rỗng đều khác rỗng” là thêm một dạng của tiên đề chọn.

## Hàm cho bởi công thức

Trong thực hành, một hàm thường được cho bởi một công thức: $f(x)$ là $y$ duy nhất thỏa $\psi(x, y)$. Nếu ta biết một tập $B$ chứa mọi giá trị, tiên đề tách cho $f = \{(x, y) \in A \times B : \psi(x, y)\}$. Nếu ta không biết tập $B$ nào như vậy, tiên đề thay thế (@def:zfc-replacement) cho tập các giá trị, và khi đó bước trên vẫn dùng được. Đó là lý do các phép đệ quy của Mục 2.5 và của Chương 4 cần tiên đề thay thế khi các giá trị của chúng không nằm trong một tập cho trước.

::: check chk:zrel-functions
1. $\{(0, 1), (1, 1), (0, 0)\}$ có phải là một hàm không? Còn $\{(0, 1), (1, 1)\}$ thì sao?
2. $\{0, 1, 2\}^{\{0, 1\}}$ có bao nhiêu phần tử? Hãy liệt kê hai phần tử của nó dưới dạng tập các cặp.
3. Hãy viết tích $\prod_{i \in \{0, 1\}} A_i$ với $A_0 = \{0\}$ và $A_1 = \{0, 1\}$.
:::
