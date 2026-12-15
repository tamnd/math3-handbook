---
title: Vì sao các số hữu tỉ chưa đủ
source: content/N1-calculus/01-real-numbers/01-rationals-not-enough.md
source_hash: "1f9d7b7b"
translator: agent
reviewed_by: ""
---

Các số hữu tỉ là các phân số $p/q$ với $p$ và $q \neq 0$ là số nguyên. Chúng lập thành tập $\mathbb{Q}$. Bạn có thể cộng, trừ, nhân và chia chúng (trừ phép chia cho 0), và có thể so sánh hai số bất kỳ trong chúng. Giữa hai số hữu tỉ $a < b$ có một số thứ ba, trung bình cộng $(a + b)/2$ của chúng, nên giữa hai số hữu tỉ bất kỳ có vô số số hữu tỉ. Để vẽ và đo, các số hữu tỉ có vẻ là đủ: mọi độ dài mà một cây thước chỉ ra đều là một số hữu tỉ milimét.

Nhưng các số hữu tỉ có một lỗ hổng ở chỗ mà căn bậc hai của 2 lẽ ra phải nằm. F1, Chương 3 chứng minh rằng không số hữu tỉ nào có bình phương bằng 2, và F1, Chương 11 xét tập
$$ A = \{ q \in \mathbb{Q} : q > 0 \text{ và } q^2 < 2 \} . $$ {#eq:reals-set-a}
Tập $A$ chứa 1, $1.4$ và $1.41$, vì $1.41^2 = 1.9881$. Mỗi phần tử của nó đều nhỏ hơn 2, vì $q \ge 2$ cho $q^2 \ge 4$. Vậy $A$ bị chặn trên trong $\mathbb{Q}$. Câu hỏi là $A$ có cận trên nhỏ nhất trong $\mathbb{Q}$ hay không: một số hữu tỉ là cận trên của $A$ và nhỏ hơn mọi cận trên khác. Ta chứng minh rằng nó không có.

## Một ánh xạ cải thiện phép xấp xỉ

Lấy một số hữu tỉ $q > 0$ và lập
$$ p = \frac{2q + 2}{q + 2} . $$ {#eq:reals-improve}
Hai dòng biến đổi đại số cho
$$ p - q = \frac{2 - q^2}{q + 2}, \qquad p^2 - 2 = \frac{2(q^2 - 2)}{(q + 2)^2} . $$ {#eq:reals-improve-facts}
Đẳng thức thứ nhất nói rằng $p$ nằm bên phải $q$ khi $q^2 < 2$, và bên trái $q$ khi $q^2 > 2$. Đẳng thức thứ hai nói rằng $p^2 - 2$ cùng dấu với $q^2 - 2$. Vậy ánh xạ $q \mapsto p$ đưa một số hữu tỉ lại gần lỗ hổng, và không bao giờ vượt qua nó.

::: example ex:reals-improve-numbers (Ánh xạ hoạt động)
Bắt đầu từ $q = 1$, một phần tử của $A$. Ánh xạ cho $4/3$, rồi $7/5$, rồi $24/17$, rồi $41/29$:
$$ 1 < \tfrac{4}{3} < \tfrac{7}{5} < \tfrac{24}{17} < \tfrac{41}{29} \approx 1.41379, \qquad \Bigl(\tfrac{41}{29}\Bigr)^2 - 2 = -\tfrac{1}{841} . $$
Bắt đầu từ $q = 2$, ở đó $q^2 > 2$. Ánh xạ cho $3/2$, rồi $10/7$, rồi $17/12$, rồi $58/41$:
$$ 2 > \tfrac{3}{2} > \tfrac{10}{7} > \tfrac{17}{12} > \tfrac{58}{41} \approx 1.41463, \qquad \Bigl(\tfrac{58}{41}\Bigr)^2 - 2 = \tfrac{2}{1681} . $$
Hai dãy số tiến dần tới cùng một lỗ hổng từ hai phía. Sau bốn bước, chúng cách nhau $58/41 - 41/29 = 1/1189$.
:::

::: proposition prop:reals-rationals-gap (Lỗ hổng trong các số hữu tỉ)
Tập $A$ trong @eq:reals-set-a không có phần tử lớn nhất, và tập các cận trên của nó trong $\mathbb{Q}$ không có phần tử nhỏ nhất. Vậy $A$ không có cận trên nhỏ nhất trong $\mathbb{Q}$.
:::

::: proof
Cho $q \in A$. Khi đó $q^2 < 2$, và @eq:reals-improve-facts cho một số hữu tỉ $p$ với $p > q$ và $p^2 < 2$. Vậy $p \in A$ và $q$ không phải phần tử lớn nhất của $A$.

Bây giờ cho $b$ là một cận trên hữu tỉ của $A$. Khi đó $b > 0$, vì $1 \in A$. Ta khẳng định rằng $b^2 > 2$. Trường hợp $b^2 = 2$ không thể xảy ra, vì không số hữu tỉ nào có bình phương bằng 2. Nếu $b^2 < 2$ thì $b \in A$, và phần thứ nhất cho một phần tử của $A$ lớn hơn $b$, mâu thuẫn với cách chọn $b$. Vậy $b^2 > 2$. Gọi $p$ là ảnh của $b$ qua @eq:reals-improve. Theo @eq:reals-improve-facts, $p < b$ và $p^2 > 2$. Mỗi $q \in A$ thỏa $q^2 < 2 < p^2$, do đó $q < p$, vì $0 < p \le q$ sẽ cho $p^2 \le q^2$. Vậy $p$ là một cận trên của $A$ nhỏ hơn $b$, và $b$ không phải cận trên nhỏ nhất.
:::

::: lean prop:reals-rationals-gap
:::

Nói cách khác: các phần tử của $A$ leo dần lên phía $\sqrt{2}$ mà không bao giờ tới, và các cận trên đi dần xuống phía $\sqrt{2}$ mà không bao giờ tới. Điểm mà hai bên lẽ ra gặp nhau không có trong $\mathbb{Q}$.

## Các số thực phải làm được gì

Cùng lỗ hổng đó xuất hiện ở mọi nơi mà một quá trình lẽ ra phải kết thúc tại một số vô tỉ. Các độ dài $1$, $1.4$, $1.41$, $1.414$, v.v. trong khai triển thập phân của $\sqrt{2}$ đều là số hữu tỉ, và diện tích các đa giác mà Archimedes vẽ bên trong một đường tròn cũng vậy. Giải tích được xây trên những quá trình như thế, nên nó cần một hệ thống số trong đó mỗi quá trình như vậy có một chỗ để kết thúc. Các số thực là hệ thống đó. Chúng giữ mọi quy tắc của phép tính và thứ tự của $\mathbb{Q}$ và thêm một quy tắc: mọi tập khác rỗng bị chặn trên đều có cận trên nhỏ nhất. Hai mục tiếp theo phát biểu các quy tắc này dưới dạng tiên đề.

::: pitfall pit:reals-decimal-is-not-a-proof
“Số $1.41421356\ldots$ có bình phương bằng 2” chưa phải là một chứng minh rằng $\sqrt{2}$ tồn tại. Dấu ba chấm thay cho vô số chữ số, và một số thập phân vô hạn là giới hạn của các số hữu tỉ. Không có tiên đề đầy đủ, ta không biết giới hạn đó có tồn tại hay không, cũng không biết bình phương của nó bằng bao nhiêu. @sec:real-roots đưa ra chứng minh.
:::

::: check chk:rationals-not-enough
1. Áp dụng ánh xạ @eq:reals-improve cho $q = 41/29$. Kết quả có thuộc $A$ không?
2. $1.415$ có phải là một cận trên của $A$ không? Tìm một cận trên hữu tỉ nhỏ hơn.
3. Tập $\{q \in \mathbb{Q} : q^2 < 4\}$ có cận trên nhỏ nhất trong $\mathbb{Q}$ không?
:::
