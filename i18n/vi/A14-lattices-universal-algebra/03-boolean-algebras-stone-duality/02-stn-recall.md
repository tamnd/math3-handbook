---
title: "Nhắc lại đại số Boole"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/02-stn-recall.md
source_hash: "b9ff16c9"
translator: agent
reviewed_by: ""
---

F2 định nghĩa một đại số Boole bằng các phép toán $\vee$, $\wedge$, $a \mapsto a'$ và các hằng $0 \ne 1$ (@def:bool-algebra), và từ đó suy ra các luật quen thuộc (@prop:bool-laws). Theo @prop:bool-ring, cùng cấu trúc đó là một vành giao hoán trong đó $aa = a$ với mỗi $a$. Mục này đặt định nghĩa vào ngôn ngữ của dàn và cố định một quy ước.

## Dàn phân phối có phần bù

Cho $B$ là một đại số Boole. Theo @prop:bool-laws, các phép toán $\vee$ và $\wedge$ có tính kết hợp, giao hoán, lũy đẳng và thỏa mãn các luật hấp thụ, nên $B$ là một dàn với $a \le b$ khi $a \wedge b = a$. Dàn này phân phối theo @def:bool-algebra, và $0$ và $1$ là phần tử nhỏ nhất và phần tử lớn nhất của nó. Mỗi $a$ có phần bù $a'$: $a \vee a' = 1$ và $a \wedge a' = 0$. Ngược lại, @exr:mdi-boolean chỉ ra rằng một dàn phân phối bị chặn với $0 \ne 1$, trong đó mỗi phần tử có một phần bù, là một đại số Boole. Trong một dàn phân phối bị chặn, một phần tử có nhiều nhất một phần bù (@prop:mdi-cancellation). Vậy một đại số Boole chính là một dàn phân phối có phần bù, và dàn xác định phần bù.

Vì cùng lý do đó, cho một ánh xạ $h$ giữa hai đại số Boole bảo toàn $\vee$, $\wedge$, $0$ và $1$. Khi đó $h(a')$ là một phần bù của $h(a)$, nên $h(a') = h(a)'$. Vậy một đồng cấu dàn bị chặn giữa hai đại số Boole là một đồng cấu theo nghĩa của @def:bool-homomorphism, và ngược lại.

Từ đây trở đi, đại số một phần tử, với $0 = 1$, cũng được tính là một đại số Boole. Nó thỏa mãn mọi luật của @def:bool-algebra trừ $0 \ne 1$. Các kết quả của F2 mà chương này dùng là cho các đại số với $0 \ne 1$, và mỗi chứng minh dưới đây xét riêng đại số một phần tử.

## Siêu lọc là lọc nguyên tố

Một lọc của $B$ theo nghĩa của @def:bool-filter là một lọc của dàn $B$ theo nghĩa của @def:ltc-ideal. Thật vậy, một tập trên khác rỗng chứa $1$, và ngược lại. Một siêu lọc là một lọc thực sự không nằm trong lọc thực sự nào khác. Chương 2 gọi một lọc thực sự $F$ là nguyên tố khi $a \vee b \in F$ kéo theo $a \in F$ hoặc $b \in F$ (@def:mdi-prime). F2 đã chứng minh các điều kiện tương đương sau đây ở @prop:bool-ultrafilter-char. Phần mới là ngôn ngữ: (2) là lọc nguyên tố của Chương 2, và (3) đòi hỏi chỉ có đúng một trong hai phần tử $a$ và $a'$.

::: proposition prop:stn-prime-ultrafilter (Lọc nguyên tố là siêu lọc) {lean="none: Mathlib has Order.PFilter and Order.PFilter.IsPrime at commit fc4f59e577f, and its Ultrafilter is an ultrafilter of sets on a type; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $B$ là một đại số Boole và cho $F$ là một lọc thực sự của $B$. Các điều sau là tương đương:

1. $F$ là một siêu lọc;
2. $F$ là một lọc nguyên tố;
3. với mỗi $a \in B$, chỉ có đúng một trong hai phần tử $a$ và $a'$ thuộc $F$.
:::

::: proof
Giả sử có (1), và cho $a \vee b \in F$ với $a \notin F$. Tập $G$ gồm các $x$ sao cho $x \ge u \wedge a$ với ít nhất một $u \in F$ là một lọc. Nó chứa $F$ và $a$, nên $G \ne F$, và $G$ không là lọc thực sự. Vậy $u \wedge a = 0$ với ít nhất một $u \in F$. Khi đó $u \wedge (a \vee b) = (u \wedge a) \vee (u \wedge b) = u \wedge b$, và phần tử này thuộc $F$. Vì $u \wedge b \le b$, ta cũng có $b \in F$. Điều này chứng minh (2).

Giả sử có (2). Vì $a \vee a' = 1 \in F$, phần tử $a$ hoặc $a'$ thuộc $F$. Hai phần tử không thể cùng thuộc $F$, vì khi đó $0 = a \wedge a' \in F$. Điều này chứng minh (3).

Giả sử có (3), và cho $G$ là một lọc thực sự với $F \subseteq G$. Nếu $a \in G \setminus F$ thì $a' \in F \subseteq G$, nên $0 = a \wedge a' \in G$, điều này sai. Vậy $G = F$, và (1) đúng.
:::

Đại số một phần tử không có lọc thực sự nào, nên nó không có siêu lọc nào. Mỗi lọc chính $\mathord{\uparrow} p = \{x : x \ge p\}$ của một nguyên tử $p$ là một siêu lọc. Thật vậy, với mỗi $a$, phần tử $p \wedge a$ là $0$ hoặc $p$, nên $p \le a$ hoặc $p \le a'$. Ta gọi các siêu lọc như vậy là *siêu lọc chính*. Theo @prop:mdi-two-element, các siêu lọc của $B$ cũng là các tập $f^{-1}(1)$, với $f$ chạy qua các đồng cấu từ $B$ lên $\{0, 1\}$.

Định lý biểu diễn Stone của F2 (@thm:bool-stone) biến $a$ thành tập các siêu lọc chứa $a$. Theo bổ đề siêu lọc (@thm:bool-ultrafilter-lemma), giả thiết của định lý đúng với mỗi đại số Boole có $0 \ne 1$. Vậy mỗi đại số như vậy đẳng cấu với một đại số các tập. Các mục tiếp theo trang bị cho tập các siêu lọc một tôpô, rồi xác định ảnh.

::: check chk:stn-recall

1. Tìm các siêu lọc của tập lũy thừa của $\{1, 2, 3\}$.
2. Trong vành của @prop:bool-ring, cho $f \colon B \to \mathbb{Z}/2$ là một đồng cấu vành với $f(1) = 1$. Siêu lọc nào ứng với $f$?
:::
