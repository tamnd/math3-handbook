---
title: Tiên đề đầy đủ
source: content/N1-calculus/01-real-numbers/03-completeness-axiom.md
source_hash: "58bcf1fc"
translator: agent
reviewed_by: ""
---

Các số hữu tỉ tuân theo mọi quy tắc của @def:reals-ordered-field, vậy mà chúng vẫn có lỗ hổng của @prop:reals-rationals-gap. Vậy lỗ hổng không phải là chuyện của phép tính hay thứ tự. Nó là chuyện của tập hợp: một tập số hữu tỉ bị chặn trên có thể không có cận trên nhỏ nhất. Tiên đề đầy đủ nói rằng điều này không bao giờ xảy ra trong $\mathbb{R}$.

## Cận trên và cận trên đúng

F1, Chương 6 định nghĩa cận trên và cận trên nhỏ nhất trong một tập sắp thứ tự bất kỳ. Ta nhắc lại các định nghĩa cho một trường sắp thứ tự $F$ và thêm các tên gọi cho phía bên kia.

::: definition def:reals-bounded (Tập bị chặn)
Cho $A$ là một tập con của một trường sắp thứ tự $F$. Một số $b$ là một cận trên của $A$ nếu $a \le b$ với mỗi $a \in A$, và là một cận dưới của $A$ nếu $a \ge b$ với mỗi $a \in A$. Tập $A$ **bị chặn trên** nếu nó có một cận trên, **bị chặn dưới** nếu nó có một cận dưới, và là một **tập bị chặn** nếu nó có cả hai.
:::

::: lean def:reals-bounded
:::

::: definition def:reals-supremum (Cận trên đúng)
Cho $A$ là một tập con của một trường sắp thứ tự. Một số $s$ là **cận trên đúng** của $A$ nếu $s$ là một cận trên của $A$, và $s \le b$ với mỗi cận trên $b$ của $A$. Ta viết $s = \sup A$.
:::

::: lean def:reals-supremum
:::

Vậy cận trên đúng là cận trên nhỏ nhất. Một tập có nhiều nhất một cận trên đúng: nếu $s$ và $s'$ đều là cận trên đúng thì $s \le s'$ vì $s'$ là một cận trên, và $s' \le s$ với cùng lý do, nên $s = s'$. Khi cận trên đúng thuộc $A$, nó là phần tử lớn nhất của $A$, ký hiệu $\max A$.

::: definition def:reals-infimum (Cận dưới đúng)
Một số $t$ là **cận dưới đúng** của $A$ nếu $t$ là một cận dưới của $A$, và $t \ge b$ với mỗi cận dưới $b$ của $A$. Ta viết $t = \inf A$. Khi $\inf A$ thuộc $A$, nó là phần tử nhỏ nhất $\min A$.
:::

::: lean def:reals-infimum
:::

::: example ex:reals-sup-examples (Cận trên đúng và cận dưới đúng)
1. Một tập hữu hạn khác rỗng có phần tử lớn nhất và phần tử nhỏ nhất, và đó là cận trên đúng và cận dưới đúng của nó. Với $A = \{3, -1, 7, 2\}$, $\sup A = 7$ và $\inf A = -1$.
2. Cho $A = \{ 1 - 1/n : n = 1, 2, 3, \dots \} = \{ 0, \tfrac{1}{2}, \tfrac{2}{3}, \tfrac{3}{4}, \dots \}$. Mỗi phần tử đều nhỏ hơn 1, nên 1 là một cận trên. Không số $b < 1$ nào là cận trên: khi $1/n < 1 - b$, phần tử $1 - 1/n$ lớn hơn $b$. Vậy $\sup A = 1$, và 1 không thuộc $A$, nên $A$ không có phần tử lớn nhất. Cận dưới đúng của nó là $0 = \min A$. @fig:reals-sup-inf vẽ một tập thuộc loại này.
3. Tập $\{x \in \mathbb{Q} : x < 5\}$ có cận trên đúng bằng 5 và không bị chặn dưới, nên nó không có cận dưới đúng.
4. Mọi số đều là cận trên của tập rỗng, nên tập rỗng không có cận trên đúng.
:::

::: figure fig:reals-sup-inf {fig=n1-sup-inf width=1}
Một tập bị chặn $A$ trên trục số, vẽ bằng các chấm. Các cận trên của nó lấp đầy một tia về bên phải, và các cận dưới lấp đầy một tia về bên trái. Cận trên đúng là đầu mút trái của tia các cận trên, và cận dưới đúng là đầu mút phải của tia các cận dưới. Ở đây $\sup A$ không thuộc $A$, còn $\inf A$ thuộc $A$.
:::

Lập luận trong mục 2 dùng một tính chất mà ta chỉ chứng minh ở @sec:archimedean: với mỗi $\varepsilon$ dương có một $n$ với $1/n < \varepsilon$. Ở đây ta dùng ví dụ này để có hình ảnh, và @cor:reals-one-over-n biến nó thành một chứng minh.

## Tiên đề

::: definition def:reals-complete-field (Trường sắp thứ tự đầy đủ)
Một trường sắp thứ tự $F$ là một **trường sắp thứ tự đầy đủ** nếu mỗi tập con khác rỗng của $F$ bị chặn trên đều có cận trên đúng trong $F$.
:::

::: lean def:reals-complete-field
:::

Theo @prop:reals-rationals-gap, $\mathbb{Q}$ không phải là một trường sắp thứ tự đầy đủ. Ta lấy sự tồn tại của một trường sắp thứ tự đầy đủ làm điểm xuất phát của tập sách.

::: definition def:reals-real-numbers (Các số thực)
Hệ thống **số thực** $\mathbb{R}$ là một trường sắp thứ tự đầy đủ. Các phần tử của nó là các số thực.
:::

::: lean def:reals-real-numbers
:::

Định nghĩa này đòi hỏi hai sự kiện mà ta không chứng minh trong chương này: một trường sắp thứ tự đầy đủ tồn tại, và hai trường sắp thứ tự đầy đủ bất kỳ là như nhau, sai khác một phép đổi tên các phần tử. @sec:constructions-of-r dựng một trường như vậy từ $\mathbb{Q}$ và phát biểu sự kiện thứ hai thành @prop:reals-unique-field. Từ đây trở đi, tất cả những gì ta dùng về $\mathbb{R}$ là danh sách tiên đề A1 đến O4 và tính đầy đủ. Mọi tính chất của số thực trong tập sách này là một định lý suy ra từ chúng.

Tính đầy đủ được phát biểu cho cận trên, nhưng nó cho luôn cận dưới. Hãy lật đường thẳng quanh 0.

::: proposition prop:reals-inf-exists (Sự tồn tại của cận dưới đúng)
Mỗi tập con khác rỗng $A$ của $\mathbb{R}$ bị chặn dưới đều có cận dưới đúng, và $\inf A = -\sup(-A)$, trong đó $-A = \{ -a : a \in A \}$.
:::

::: proof
Theo phần 2 của @prop:reals-order-rules, $b$ là một cận dưới của $A$ khi và chỉ khi $-b$ là một cận trên của $-A$. Vậy $-A$ khác rỗng và bị chặn trên, nên nó có cận trên đúng $s$. Khi đó $-s$ là một cận dưới của $A$. Nếu $b$ là một cận dưới bất kỳ của $A$ thì $-b$ là một cận trên của $-A$, nên $s \le -b$, và $-s \ge b$. Vậy $-s$ là cận dưới lớn nhất.
:::

::: lean prop:reals-inf-exists
:::

## Gần cận trên đúng

Cận trên đúng là một cận trên không thể đẩy xuống được nữa. Nếu bạn dời nó sang trái một lượng $\varepsilon > 0$ bất kỳ, điểm mới không còn là cận trên, nên có một phần tử của tập vượt qua nó. Đây là dạng mà các chứng minh trong tập sách dùng cận trên đúng. @fig:reals-sup-approx vẽ điều này cho một tập.

::: proposition prop:reals-sup-approx (Tính chất xấp xỉ)
Cho $A$ là một tập con khác rỗng của $\mathbb{R}$ và $s$ là một cận trên của $A$. Khi đó $s = \sup A$ khi và chỉ khi với mỗi $\varepsilon > 0$ có một $a \in A$ với $a > s - \varepsilon$.
:::

::: proof
Cho $s = \sup A$ và $\varepsilon > 0$. Số $s - \varepsilon$ nhỏ hơn $s$, nên nó không phải là một cận trên của $A$. Vậy có $a \in A$ với $a > s - \varepsilon$.

Ngược lại, giả sử điều kiện được thỏa và cho $b$ là một cận trên của $A$. Nếu $b < s$, lấy $\varepsilon = s - b$. Có $a \in A$ với $a > s - \varepsilon = b$, mâu thuẫn với cách chọn $b$. Vậy $b \ge s$, và $s$ là cận trên nhỏ nhất.
:::

::: lean prop:reals-sup-approx
:::

::: figure fig:reals-sup-approx {fig=n1-sup-approx width=1}
Tính chất xấp xỉ cho $A = \{1 - 1/n\}$ với $\sup A = 1$. Với mỗi $\varepsilon$, có một phần tử của $A$ nằm trong dải từ $1 - \varepsilon$ đến 1. (a) $\varepsilon = 0.3$: phần tử $3/4$ nằm trong dải. (b) $\varepsilon = 0.1$: dải hẹp hơn, và phần tử đầu tiên nằm trong nó là $10/11$.
:::

::: example ex:reals-sup-approx-numbers (Tính chất qua các con số)
Với $A = \{1 - 1/n\}$ và $\varepsilon = 0.1$, ta cần $1 - 1/n > 0.9$, tức là $n > 10$. Phần tử $1 - 1/11 = 10/11 \approx 0.909$ là phần tử đầu tiên nằm trong dải. Với $\varepsilon = 0.001$, ta cần $n > 1000$. Dù $\varepsilon$ nhỏ đến đâu, luôn có một phần tử của $A$ cách 1 không quá $\varepsilon$, và không phần tử nào nằm trên 1.
:::

Cận dưới đúng có tính chất đối xứng: với một cận dưới $t$, ta có $t = \inf A$ khi và chỉ khi với mỗi $\varepsilon > 0$ có $a \in A$ với $a < t + \varepsilon$.

::: pitfall pit:reals-sup-not-max
Cận trên đúng không nhất thiết là một phần tử của tập, và một tập bị chặn trên không nhất thiết có phần tử lớn nhất. Câu “Gọi $a$ là phần tử lớn nhất của $A$” là một lỗi, trừ khi $A$ hữu hạn hoặc bạn đã chứng minh $\sup A \in A$. Tính chất xấp xỉ là cách thay thế đúng: nó cho các phần tử gần $\sup A$ bao nhiêu tùy ý.
:::

::: check chk:completeness-axiom
1. Tìm $\sup$ và $\inf$ của $\{ (-1)^n / n : n = 1, 2, 3, \dots \}$. Số nào trong hai số đó thuộc tập?
2. $\mathbb{N}$ có bị chặn dưới không? Có bị chặn trên không?
3. Cho $A = \{ x \in \mathbb{R} : 0 < x < 1 \}$ và $\varepsilon = 0.01$. Tìm một $a \in A$ với $a > \sup A - \varepsilon$.
:::
