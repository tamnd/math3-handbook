---
title: Tập hợp và phần tử
source: content/F1-proofs/04-sets/01-sets-and-elements.md
source_hash: "c80459e5"
translator: agent
reviewed_by: ""
---

Ta không định nghĩa từ “tập hợp” bằng những từ đơn giản hơn. Không có từ nào đơn giản hơn để dùng: tập hợp là một trong những ý tưởng đầu tiên của toán học, cũng như điểm là một trong những ý tưởng đầu tiên của hình học. Thay vào đó, ta nói tập hợp dùng để làm gì và nó vận hành ra sao. Các quy tắc của chương này là tất cả những gì phần còn lại của cuốn sách cần.

::: definition def:set (Tập hợp và phần tử)
Một **tập hợp** là một bộ sưu tập các đối tượng, được gộp lại thành một đối tượng duy nhất. Các đối tượng trong bộ sưu tập là các **phần tử** của tập hợp. Ta viết $x \in A$ khi $x$ là một phần tử của tập hợp $A$, và $x \notin A$ khi không phải vậy.
:::

::: lean def:set
:::

Bạn có thể đọc $x \in A$ là “$x$ thuộc $A$”, “$x$ nằm trong $A$” hoặc “$A$ chứa $x$”. Với mỗi đối tượng $x$ và mỗi tập hợp $A$, mệnh đề $x \in A$ hoặc đúng hoặc sai, và $x \notin A$ là phủ định của nó. Một tập hợp không có nội dung nào khác: nó được xác định bởi các câu trả lời cho câu hỏi “$x$ có thuộc nó không?”.

## Tập hợp cho bằng cách liệt kê

Cách đơn giản nhất để cho một tập hợp là liệt kê các phần tử của nó giữa hai dấu ngoặc nhọn. Tập hợp các ước của 12 là
$$ A = \{1, 2, 3, 4, 6, 12\} . $$
Vậy $4 \in A$ và $5 \notin A$. Tập hợp các nguyên âm của bảng chữ cái tiếng Anh là $\{a, e, i, o, u\}$. Các phần tử của một tập hợp có thể là những đối tượng bất kỳ: số, chữ cái, điểm, con người, và cả những tập hợp khác.

Một danh sách xếp các phần tử của nó theo một thứ tự, và nó có thể ghi một phần tử hai lần. Một tập hợp không có đặc điểm nào trong hai đặc điểm đó. Các tập hợp $\{1, 2, 3\}$, $\{3, 1, 2\}$ và $\{1, 1, 2, 3\}$ là cùng một tập hợp, vì mỗi số là phần tử của một trong chúng khi và chỉ khi nó là phần tử của các tập còn lại. @sec:subsets-and-equality làm cho quy tắc này trở nên chính xác.

Một tập hợp có hữu hạn phần tử là một tập hữu hạn, và $\lvert A \rvert$ là số phần tử của nó. Vậy $\lvert \{a, e, i, o, u\} \rvert = 5$ và $\lvert \{1, 1, 2, 3\} \rvert = 3$. Cũng hai vạch đó còn dùng để chỉ giá trị tuyệt đối của một số. Ngữ cảnh luôn cho bạn biết nghĩa nào đang được dùng: giữa hai vạch là một tập hợp hoặc là một số.

## Các tập hợp số

Bốn tập hợp số vô hạn có ký hiệu riêng:
$$ \mathbb{N} = \{0, 1, 2, 3, \dots\}, \qquad \mathbb{Z} = \{\dots, -2, -1, 0, 1, 2, \dots\}, $$
tức là tập các số tự nhiên và tập các số nguyên; $\mathbb{Q}$, tập các số hữu tỉ $p/q$ với $p, q \in \mathbb{Z}$ và $q \neq 0$; và $\mathbb{R}$, tập các số thực, tức là các điểm của trục số. Trong cuốn sách này, 0 là một số tự nhiên. Nhiều sách bắt đầu $\mathbb{N}$ từ 1, còn Lean và thư viện Mathlib của nó bắt đầu từ 0, giống như ta. Chương 7 dựng $\mathbb{N}$ từ các quy tắc của nó, và Chương 11 đi từ $\mathbb{N}$ đến $\mathbb{Q}$. Dấu chấm lửng trong $\{0, 1, 2, 3, \dots\}$ là một lời hứa không chính thức rằng quy luật cứ tiếp tục như vậy. Cách cho tập hợp tiếp theo tránh được lời hứa này.

## Tập hợp cho bằng một tính chất

Phần lớn các tập hợp của toán học quá lớn để liệt kê. Ta cho chúng bằng một tính chất của các phần tử. Nếu $P(x)$ là một mệnh đề về $x$, như ở Chương 2, thì
$$ \{x \in A \mid P(x)\} $$
là tập hợp các phần tử $x$ của $A$ mà $P(x)$ đúng. Hãy đọc nó là “tập hợp các $x$ thuộc $A$ sao cho $P(x)$”. Vậy với mỗi đối tượng $y$,
$$ y \in \{x \in A \mid P(x)\} \quad\text{khi và chỉ khi}\quad y \in A \text{ và } P(y) . $$
Quy tắc này là tất cả những gì bạn cần để làm việc với một tập hợp như vậy. Một số sách viết dấu hai chấm thay cho vạch đứng, như $\{x \in A : P(x)\}$.

::: example ex:sets-builder (Tập hợp cho bằng một tính chất)
1. $\{x \in \mathbb{Z} \mid x^2 < 10\} = \{-3, -2, -1, 0, 1, 2, 3\}$, vì $3^2 = 9 < 10$ và $4^2 = 16 \geq 10$.
2. $\{x \in \mathbb{R} \mid x^2 - 5x + 6 = 0\} = \{2, 3\}$, tập nghiệm của phương trình, vì $x^2 - 5x + 6 = (x - 2)(x - 3)$.
3. $\{x \in \mathbb{N} \mid x \text{ là ước của } 12\} = \{1, 2, 3, 4, 6, 12\}$, tập $A$ của @fig:sets-opening.
4. $\{x \in \mathbb{Z} \mid x = 2k \text{ với một } k \in \mathbb{Z} \text{ nào đó}\}$ là tập hợp các số nguyên chẵn. Ta cũng viết nó là $\{2k \mid k \in \mathbb{Z}\}$: tập hợp tất cả các số có dạng $2k$ với $k$ là một số nguyên.
:::

Chữ $x$ trong $\{x \in A \mid P(x)\}$ là một biến ràng buộc, giống như chữ $x$ trong “với mọi $x$” ở Chương 2. Nó không có nghĩa gì bên ngoài dấu ngoặc nhọn, và một chữ khác cho cùng một tập hợp: $\{x \in \mathbb{Z} \mid x^2 < 10\} = \{t \in \mathbb{Z} \mid t^2 < 10\}$.

Các khoảng của trục số là những tập hợp cho bằng một tính chất. Với các số thực $a < b$,
$$ [a, b] = \{x \in \mathbb{R} \mid a \leq x \leq b\}, \qquad (a, b) = \{x \in \mathbb{R} \mid a < x < b\}, $$
và tương tự với $[a, b)$ và $(a, b]$, trong đó một đầu mút thuộc khoảng còn đầu mút kia thì không. Dấu ngoặc vuông giữ lại đầu mút của nó, còn dấu ngoặc tròn bỏ đầu mút đó ra. Khoảng $[a, \infty) = \{x \in \mathbb{R} \mid x \geq a\}$ không có đầu mút bên phải, và $\infty$ không phải là một số mà là một ký hiệu cho điều này.

## Tập rỗng

Có những tính chất không đúng với đối tượng nào cả. Không có số thực nào thỏa mãn $x^2 = -1$, nên tập hợp $\{x \in \mathbb{R} \mid x^2 = -1\}$ không có phần tử nào.

::: definition def:sets-empty (Tập rỗng)
**Tập rỗng** $\varnothing$ là tập hợp không có phần tử nào: $x \notin \varnothing$ với mỗi đối tượng $x$.
:::

Ta nói “tập rỗng” như nói về một tập hợp xác định, vì chỉ có một tập rỗng. Mục tiếp theo chứng minh điều này. Vậy $\{x \in \mathbb{R} \mid x^2 = -1\} = \varnothing$ và $\{n \in \mathbb{N} \mid n < 0\} = \varnothing$, và $\lvert \varnothing \rvert = 0$.

## Tập hợp của các tập hợp

Một tập hợp có thể là phần tử của một tập hợp khác. Tập hợp $\{1, \{1, 2\}\}$ có hai phần tử: số 1 và tập hợp $\{1, 2\}$. Số 2 không phải là một trong hai phần tử đó, dù nó là phần tử của một phần tử. Hình ảnh một chiếc hộp đựng một chiếc hộp nhỏ hơn giúp ích ở đây. Chiếc hộp nhỏ được tính là một thứ trong chiếc hộp lớn, dù bên trong nó đựng gì.

::: pitfall pit:sets-empty-in-set
Các tập hợp $\varnothing$ và $\{\varnothing\}$ là khác nhau. Tập thứ nhất không có phần tử nào. Tập thứ hai có một phần tử, đó là tập rỗng: nó là một chiếc hộp đựng một chiếc hộp rỗng. Vậy $\lvert \varnothing \rvert = 0$ và $\lvert \{\varnothing\} \rvert = 1$. Tương tự, $1$ và $\{1\}$ là hai đối tượng khác nhau: cái thứ nhất là một số, cái thứ hai là một tập hợp có một phần tử.
:::

::: check chk:sets-elements
1. Liệt kê các phần tử của $\{x \in \mathbb{Z} \mid -2 \leq x < 3\}$ và của $\{n^2 \mid n \in \{-2, -1, 0, 1, 2\}\}$.
2. Các tập hợp $\{1, 2, 2, 1\}$, $\{\{1, 2\}\}$ và $\{\varnothing, \{\varnothing\}\}$ có bao nhiêu phần tử?
3. $1$ có phải là phần tử của $\{\{1\}, 2\}$ không? Còn $\{1\}$ thì sao?
:::
