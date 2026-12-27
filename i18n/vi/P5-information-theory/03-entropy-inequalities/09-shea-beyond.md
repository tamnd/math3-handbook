---
title: "Ra ngoài các bất đẳng thức Shannon"
source: content/P5-information-theory/03-entropy-inequalities/09-shea-beyond.md
source_hash: "a2385908"
translator: agent
reviewed_by: ""
---

Mọi kết quả của chương này đều xuất phát từ @thm:shea-submodular. Về entropy còn điều gì khác để biết không? Ta đặt câu hỏi này một cách chính xác. Cho $f$ là một hàm cho mỗi tập con của $[n]$ một số, với $f(\emptyset) = 0$. Giả sử $f$ không giảm và dưới môđun, như trong @thm:shea-submodular. Có các biến $X_1, \ldots, X_n$ sao cho $H(X_S) = f(S)$ với mọi $S$ không?

*Một biến.* Ở đây $f$ là một số $a \ge 0$. Entropy của một phân phối trên $k$ chữ cái nhận mọi giá trị từ 0 đến $\log k$, theo @thm:intermediate-value áp dụng trên đoạn nối một phân phối tập trung tại một chữ cái với phân phối đều. Vậy mỗi $a \ge 0$ là một entropy.

*Hai biến.* Ở đây $f$ có ba số $a = f(\{1\})$, $b = f(\{2\})$ và $c = f(\{1, 2\})$, với $a \le c$, $b \le c$ và $c \le a + b$. Lấy các biến độc lập $U$, $V$, $W$ có các entropy $c - b$, $c - a$ và $a + b - c$. Ba số này ít nhất là 0. Khi đó $X_1 = (U, W)$ và $X_2 = (V, W)$ có các entropy $a$ và $b$, và cả cặp có entropy $c$. Vậy với $n \le 2$, mọi hàm như trên đều xuất hiện.

*Ba biến.* Bây giờ có một hiện tượng mới. Hiện tượng này nói về các giá trị chính xác.

::: example ex:shea-three-equal (Hai biến trong ba biến xác định biến thứ ba)
Cho $a > 0$, và cho $f$ bằng $a$ trên ba tập có một phần tử, bằng $2a$ trên các cặp và trên $\{1, 2, 3\}$. Hàm $f$ này thỏa mãn mọi điều kiện. Với $a = 1$, đây là hàm entropy của hai bit cân đối độc lập và tổng của chúng modulo 2. Giả sử $X_1, X_2, X_3$ có $f$ là hàm entropy. Khi đó hai biến bất kỳ trong ba biến là độc lập, và hai biến bất kỳ xác định biến thứ ba.

Cho $y$ và $z$ là các giá trị của $X_2$ và $X_3$ có xác suất dương. Cặp $(y, z)$ có xác suất dương, vì $X_2$ và $X_3$ độc lập, và cặp này xác định giá trị $x$ của $X_1$. Vậy các biến cố $(X_1, X_2) = (x, y)$, $(X_1, X_3) = (x, z)$ và bộ ba $(x, y, z)$ có cùng xác suất:
$$ \mathbb{P}(X_1 = x) \, \mathbb{P}(X_2 = y) = \mathbb{P}(X_1 = x) \, \mathbb{P}(X_3 = z) . $$
Do đó $\mathbb{P}(X_2 = y) = \mathbb{P}(X_3 = z)$ với mọi giá trị $y$ và $z$. Vậy $X_3$ có phân phối đều, và $a = \log k$ với một số nguyên $k$. Với $a = 0.5$, không có các biến nào có $f$ là hàm entropy.
:::

Tuy vậy, với $a = 0.5$, hàm $f$ vẫn là một giới hạn của các hàm $S \mapsto H(X_S)$. Sau đây ta nói rõ, không kèm chứng minh, điều này đúng đến mức nào. Với mỗi $n$, các giới hạn của các hàm như vậy tạo thành một nón lồi đóng, và các bất đẳng thức tuyến tính của một nón như vậy mô tả nón đó hoàn toàn. Với ba biến, không có bất đẳng thức tuyến tính nào khác ngoài các bất đẳng thức suy ra từ các điều kiện ở trên [@dougherty2011]. Vậy với $n = 3$, mọi hàm thỏa mãn các điều kiện này đều là một giới hạn như vậy. Zhang và Yeung chỉ ra rằng điều này sai với $n \ge 4$ [@zhangyeung1998]. Lý do là một bất đẳng thức mới.

## Bốn biến

Một bất đẳng thức cho các entropy đúng với mọi biến, và không suy ra được từ các bất đẳng thức của @thm:shea-submodular, là một **bất đẳng thức không thuộc kiểu Shannon**. Bất đẳng thức đầu tiên như vậy, đúng cho mọi phân phối của bốn biến, được tìm ra năm 1998.

::: theorem thm:shea-zhang-yeung (Bất đẳng thức Zhang và Yeung, được phát biểu mà không chứng minh) {lean="none: chưa có trong Mathlib"}
Cho $A, B, C, D$ là các biến nhận giá trị trong các bảng chữ cái hữu hạn. Khi đó
$$ 2 I(C; D) \le I(A; B) + I(A; C, D) + 3 I(C; D \mid A) + I(C; D \mid B) . $$ {#eq:shea-zhang-yeung}
:::

Chứng minh của Zhang và Yeung thêm các bản sao của hai biến, rồi dùng các bất đẳng thức Shannon cho tất cả các biến [@zhangyeung1998]. Chỉ cần một bản sao là đủ [@dougherty2011]. Ở đây ta chứng minh rằng không chứng minh nào có thể chỉ dùng các bất đẳng thức Shannon cho bốn biến. Mỗi lượng thông tin trong @eq:shea-zhang-yeung là một tổng các entropy có dấu, chẳng hạn $I(C; D \mid A) = H(A, C) + H(A, D) - H(A, C, D) - H(A)$. Vì vậy ta có thể viết bất đẳng thức này cho mỗi hàm $f$ trên các tập con của $\{A, B, C, D\}$, với $f(S)$ thay cho $H(X_S)$.

::: proposition prop:shea-not-entropic (Một hàm không phải là entropy) {lean="none: chưa có trong Mathlib"}
Cho $f(\emptyset) = 0$, và cho $f$ bằng 2 trên các tập có một phần tử, bằng 4 trên $\{A, B\}$, bằng 3 trên năm cặp còn lại, và bằng 4 trên các tập có ba hoặc bốn phần tử. Khi đó $f$ không giảm và dưới môđun, nhưng $f$ vi phạm @eq:shea-zhang-yeung. Vậy $f$ không phải là hàm $S \mapsto H(X_S)$ của bất kỳ bốn biến nào, và @eq:shea-zhang-yeung không suy ra được từ các bất đẳng thức Shannon.
:::

::: proof
*Hàm $f$ không giảm.* Khi một tập có thêm một phần tử, giá trị không nhỏ đi: các giá trị là 0, rồi 2, rồi 3 hoặc 4, rồi 4, rồi 4.

*Một danh sách điều kiện ngắn hơn.* Ta khẳng định rằng chỉ cần kiểm tra
$$ f(K \cup \{i\}) + f(K \cup \{j\}) \ge f(K \cup \{i, j\}) + f(K) $$ {#eq:shea-elemental}
với mọi tập $K$ và mọi $i \ne j$ nằm ngoài $K$. Điều kiện này nói rằng mức tăng $f(K \cup \{i\}) - f(K)$ không lớn lên nếu $K$ nhận thêm một phần tử $j$. Vì vậy mức tăng này cũng không lớn lên nếu $K$ lần lượt nhận thêm nhiều phần tử. Bây giờ cho $S$ và $T$ là các tập bất kỳ, và thêm từng phần tử của $S \setminus T$, trước hết vào $S \cap T$ rồi vào $T$. Ở mỗi bước, mức tăng của tập nhỏ hơn ít nhất bằng mức tăng của tập lớn hơn. Các tổng của các mức tăng là $f(S) - f(S \cap T)$ và $f(S \cup T) - f(T)$. Vậy $f(S) - f(S \cap T) \ge f(S \cup T) - f(T)$, và đó là tính dưới môđun.

*Kiểm tra.* Cho $K$ là tập rỗng. Vế trái của @eq:shea-elemental là $2 + 2 = 4$, và vế phải là 4 hoặc 3. Cho $K$ có một phần tử. Vế trái là tổng các giá trị của hai cặp khác nhau, nên ít nhất là $3 + 3 = 6$. Vế phải là $4 + 2 = 6$. Cho $K$ có hai phần tử. Vế trái là $4 + 4 = 8$, và vế phải là $4 + f(K) \le 8$. Khi đó $i$ và $j$ là hai phần tử cuối cùng, nên không còn trường hợp nào khác.

*Sự vi phạm.* Khi thay entropy bằng $f$, ta có $I(C; D) = 2 + 2 - 3 = 1$, nên vế trái của @eq:shea-zhang-yeung là 2. Ở vế phải,
$$ \begin{aligned} I(A; B) &= 2 + 2 - 4 = 0 , & I(A; C, D) &= 2 + 3 - 4 = 1 , \\ I(C; D \mid A) &= 3 + 3 - 4 - 2 = 0 , & I(C; D \mid B) &= 3 + 3 - 4 - 2 = 0 . \end{aligned} $$
Vế phải là 1, và $2 \le 1$ là sai. Nếu bất đẳng thức suy ra được từ các bất đẳng thức Shannon, thì nó phải đúng với $f$. Nếu $f$ là hàm entropy của bốn biến, thì bất đẳng thức phải đúng theo @thm:shea-zhang-yeung.
:::

::: example ex:shea-program-check (Kiểm tra bằng một chương trình)
Với bốn phần tử, @eq:shea-elemental có 24 trường hợp: 6 cặp $\{i, j\}$, và 4 tập $K$ cho mỗi cặp. Chương trình kiểm tra 24 trường hợp này và cả $16 \cdot 16$ cặp tập $S, T$. Mọi bất đẳng thức trong hai danh sách đều đúng, và hai vế của @eq:shea-zhang-yeung có kết quả là 2 và 1.
:::

Vậy tính dưới môđun đem lại các cận trên trong các bài toán đếm, nhưng đó không phải là toàn bộ sự thật về entropy. Với các kết quả từ @sec:shea-han đến @sec:shea-sums thì tính chất này là đủ.

::: check chk:shea-beyond
1. Tìm các biến có $H(X_1) = 1$, $H(X_2) = 2$ và $H(X_1, X_2) = 2.5$, theo cách làm trong bài. Các biến $U$, $V$ và $W$ có những entropy nào?
2. Với hàm $f$ của @prop:shea-not-entropic mà các giá trị được chia cho 2, @eq:shea-zhang-yeung có còn sai không?
3. Một người chứng minh một bất đẳng thức cho bốn biến bằng cách cộng các trường hợp của tính dưới môđun. Ta suy ra được gì cho $f$?
:::
