---
title: Hàm như quy tắc và như đồ thị
source: content/F1-proofs/05-functions/01-rules-and-graphs.md
source_hash: "c3e87f66"
translator: agent
reviewed_by: ""
---

Một máy bán hàng tự động nhận một mã, chẳng hạn B4, và trả ra một sản phẩm. Mỗi mã cho đúng một sản phẩm, và cùng một mã luôn cho cùng một sản phẩm. Hai mã có thể cho cùng một sản phẩm, và có những sản phẩm hoàn toàn không có trong máy. Đó là ý tưởng của một hàm. Trong mục này ta làm cho ý tưởng đó chính xác theo hai cách: như một quy tắc, và như một tập các cặp.

## Định nghĩa

::: definition def:function (Hàm)
Cho $A$ và $B$ là hai tập hợp. Một **hàm** $f$ từ $A$ tới $B$ là một quy tắc gán cho mỗi phần tử $a$ của $A$ đúng một phần tử $f(a)$ của $B$. Ta viết $f \colon A \to B$. Tập $A$ là **tập xác định** của $f$, và tập $B$ là **tập đích** của $f$. Phần tử $f(a)$ là giá trị của $f$ tại $a$, hay ảnh của $a$.
:::

::: lean def:function
:::

Cụm từ “gán cho mỗi phần tử đúng một” ẩn chứa hai điều kiện. Mỗi phần tử của $A$ phải có một giá trị: không đầu vào nào bị bỏ sót. Và mỗi phần tử của $A$ chỉ có một giá trị: quy tắc không bao giờ cho ta một lựa chọn. Ta cũng nói $f$ biến $a$ thành $f(a)$, và viết $a \mapsto f(a)$. Như vậy, quy tắc bình phương của @fig:arrow-diagram là hàm
$$ f \colon \{-2, -1, 0, 1, 2\} \to \{0, 1, 2, 3, 4\}, \qquad x \mapsto x^2 . $$
Trong sách này, từ “ánh xạ” có cùng nghĩa với “hàm”.

::: example ex:fun-first-functions (Nhiều loại hàm)
1. $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 2x + 1$. Mỗi số thực $x$ cho một số thực $2x + 1$.
2. $g \colon \mathbb{Z} \to \{0, 1\}$, trong đó $g(n) = 0$ khi $n$ chẵn và $g(n) = 1$ khi $n$ lẻ. Quy tắc được cho theo hai trường hợp, và hai trường hợp không chồng lên nhau.
3. $L \colon W \to \mathbb{N}$, trong đó $W$ là tập các từ tiếng Anh và $L(w)$ là số chữ cái của $w$. Chẳng hạn $L(\text{set}) = 3$.
4. $s \colon \mathcal{P}(\{1, 2, 3\}) \to \{0, 1, 2, 3\}$, $s(S) = \lvert S \rvert$. Đầu vào là các tập hợp, còn đầu ra là các số.
5. $p \colon \mathbb{R}^2 \to \mathbb{R}$, $p(x, y) = x$. Đầu vào là các điểm của mặt phẳng. Ta viết $p(x, y)$ thay cho $p((x, y))$.
:::

## Khi nào một quy tắc không phải là hàm

Một công thức chưa tạo thành một hàm khi ta chưa cố định tập xác định và tập đích của nó. Cùng một công thức có thể hỏng theo một trong hai cách.

::: example ex:fun-not-functions (Những quy tắc không phải là hàm)
1. Quy tắc $x \mapsto 1/x$ từ $\mathbb{R}$ tới $\mathbb{R}$ không cho giá trị nào tại $x = 0$. Nó là một hàm từ $\mathbb{R} \setminus \{0\}$ tới $\mathbb{R}$.
2. Quy tắc $x \mapsto \sqrt{x}$ từ $\mathbb{R}$ tới $\mathbb{R}$ không cho giá trị nào tại $x = -1$. Nó là một hàm từ $[0, \infty)$ tới $\mathbb{R}$.
3. Quy tắc $x \mapsto x - 5$ từ $\mathbb{N}$ tới $\mathbb{N}$ cho $-3 \notin \mathbb{N}$ tại $x = 2$. Giá trị phải nằm trong tập đích, nên đây không phải là một hàm từ $\mathbb{N}$ tới $\mathbb{N}$. Nó là một hàm từ $\mathbb{N}$ tới $\mathbb{Z}$.
4. Quy tắc “đưa $y$ tới một số $x$ với $x^2 = y$” từ $[0, \infty)$ tới $\mathbb{R}$ cho hai lựa chọn tại $y = 4$, cụ thể là $2$ và $-2$. Quy tắc này không nói phải lấy số nào. Nếu ta nói “số $x \geq 0$ với $x^2 = y$”, ta được hàm $y \mapsto \sqrt{y}$.
:::

@fig:not-a-function vẽ hai lỗi này. Trong một sơ đồ mũi tên, một hàm có đúng một mũi tên đi ra từ mỗi phần tử của tập xác định. Hai mũi tên đi ra từ một phần tử thì vi phạm quy tắc, và một phần tử không có mũi tên nào cũng vậy.

::: figure fig:not-a-function {fig=f1-not-a-function width=0.95}
Ba hình không phải là hàm. (a) Hai mũi tên đi ra từ phần tử 2. (b) Không có mũi tên nào đi ra từ phần tử 3. (c) Đường tròn $x^2 + y^2 = 1$ không phải là đồ thị của một hàm theo $x$: đường thẳng đứng nét đứt $x = \tfrac12$ cắt nó tại hai điểm.
:::

## Đồ thị của một hàm

Ở trường phổ thông, bạn vẽ một hàm thành một đường cong trong mặt phẳng. Đường cong đó là tập các điểm $(x, f(x))$. Ta lấy tập này làm cách mô tả thứ hai của hàm.

::: definition def:graph-of-function (Đồ thị)
**Đồ thị** của một hàm $f \colon A \to B$ là tập các cặp
$$ \Gamma_f = \{(a, f(a)) \mid a \in A\} , $$
một tập con của tích Descartes $A \times B$.
:::

::: lean def:graph-of-function
:::

Một tập con $G$ của $A \times B$ là đồ thị của một hàm từ $A$ tới $B$ khi và chỉ khi mỗi $a \in A$ là thành phần thứ nhất của đúng một cặp trong $G$. Với $A = B = \mathbb{R}$, đây là phép thử đường thẳng đứng ở trường phổ thông: mỗi đường thẳng đứng $x = a$ cắt đường cong tại đúng một điểm. @fig:function-graph vẽ phép thử này cho $f(x) = x^2 - 1$, và phần (c) của @fig:not-a-function vẽ một đường cong không qua được phép thử.

::: figure fig:function-graph {fig=f1-function-graph width=0.48}
Đồ thị của $f(x) = x^2 - 1$ trên $[-2, 2]$. Đường thẳng đứng nét đứt $x = 1.5$ cắt đồ thị tại đúng một điểm, $(1.5, 1.25)$. Mỗi đường thẳng đứng đi qua tập xác định đều như vậy.
:::

Đồ thị chứa mọi thông tin của hàm. Nếu bạn biết $\Gamma_f$ và một phần tử $a$, thì $f(a)$ là thành phần thứ hai của cặp duy nhất trong $\Gamma_f$ bắt đầu bằng $a$. Vì lý do này, nhiều sách định nghĩa một hàm từ $A$ tới $B$ là một tập con của $A \times B$ có đúng một cặp ứng với mỗi phần tử của $A$. Định nghĩa đó chỉ dùng tập hợp và cặp, và nó trả lời câu hỏi “quy tắc là gì?” mà không cần từ mới. Trong sách này, bạn có thể dùng cách nhìn nào cũng được: một quy tắc khi bạn tính toán, và một tập các cặp khi bạn chứng minh.

## Hai hàm bằng nhau

Khi nào hai hàm là một? Một hàm gồm tập xác định, tập đích và các giá trị của nó. Vì vậy ta thống nhất quy tắc sau.

::: proposition prop:fun-equal-functions (Hai hàm bằng nhau)
Hai hàm $f \colon A \to B$ và $g \colon A \to B$ có cùng tập xác định và cùng tập đích là bằng nhau khi và chỉ khi $f(a) = g(a)$ với mỗi $a \in A$.
:::

::: proof
Nếu $f = g$, thì $f$ và $g$ cho cùng một giá trị tại mỗi $a$. Ngược lại, giả sử $f(a) = g(a)$ với mỗi $a \in A$. Khi đó các cặp $(a, f(a))$ và $(a, g(a))$ bằng nhau với mỗi $a$, nên $\Gamma_f = \Gamma_g$, và hai hàm có cùng đồ thị. Chúng cũng có cùng tập xác định và cùng tập đích, nên chúng là cùng một hàm.
:::

::: lean prop:fun-equal-functions
:::

Như vậy, cách ta viết một quy tắc không quan trọng. Các hàm $f(x) = (x + 1)^2$ và $g(x) = x^2 + 2x + 1$ từ $\mathbb{R}$ tới $\mathbb{R}$ bằng nhau, vì hai công thức cho cùng giá trị tại mỗi $x$. Để chứng minh hai hàm không bằng nhau, chỉ cần tìm một $a$ với $f(a) \neq g(a)$. Đó là một phản ví dụ, như ở Chương 3.

## Tập giá trị

Không phải phần tử nào của tập đích cũng cần là một giá trị. Hàm bình phương của @fig:arrow-diagram không bao giờ nhận các giá trị 2 và 3.

::: definition def:fun-range (Tập giá trị)
**Tập giá trị** của một hàm $f \colon A \to B$ là tập các giá trị của nó,
$$ f(A) = \{f(a) \mid a \in A\} = \{b \in B \mid b = f(a) \text{ với một } a \in A\} . $$
Nó là một tập con của tập đích $B$.
:::

::: lean def:fun-range
:::

Để chứng tỏ một phần tử $b$ nằm trong tập giá trị, bạn tìm một $a$ với $f(a) = b$. Để chứng tỏ $b$ không nằm trong tập giá trị, bạn chứng minh rằng không có $a$ nào thỏa mãn.

::: example ex:fun-range-examples (Một số tập giá trị)
1. Với $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^2 - 1$, tập giá trị là $[-1, \infty)$. Mỗi giá trị thỏa mãn $x^2 - 1 \geq -1$, vì $x^2 \geq 0$. Ngược lại, với $y \geq -1$, số $x = \sqrt{y + 1}$ cho $f(x) = y$.
2. Với $g \colon \mathbb{Z} \to \mathbb{Z}$, $g(n) = 2n$, tập giá trị là tập các số nguyên chẵn. Số 3 không nằm trong tập giá trị: $2n = 3$ sẽ cho $n = \tfrac32 \notin \mathbb{Z}$.
3. Với $s(S) = \lvert S \rvert$ trên $\mathcal{P}(\{1, 2, 3\})$, tập giá trị là toàn bộ $\{0, 1, 2, 3\}$.
:::

Tập đích là một phần của hàm, còn tập giá trị được tính ra từ hàm. Theo thỏa thuận của ta, hai hàm có cùng quy tắc và cùng tập xác định nhưng khác tập đích là hai hàm khác nhau. Sự khác biệt này quan trọng ở @sec:injective-surjective, nơi ta hỏi tập giá trị có lấp đầy tập đích hay không.

::: check chk:fun-rules
1. $x \mapsto x^2$ có phải là một hàm từ $\{-1, 0, 1\}$ tới $\{0, 1\}$ không? $x \mapsto x + 1$ có phải là một hàm từ $\{0, 1, 2\}$ tới $\{0, 1, 2\}$ không?
2. Tập con nào trong các tập con sau của $\{1, 2\} \times \{a, b\}$ là đồ thị của một hàm từ $\{1, 2\}$ tới $\{a, b\}$: $\{(1, a), (2, a)\}$, $\{(1, a), (1, b)\}$, $\{(1, b)\}$?
3. Tìm tập giá trị của $h \colon \mathbb{R} \to \mathbb{R}$, $h(x) = 3 - x^2$.
:::
