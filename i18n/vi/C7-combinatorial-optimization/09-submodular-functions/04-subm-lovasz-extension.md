---
title: "Một hàm lồi trên hình lập phương"
source: content/C7-combinatorial-optimization/09-submodular-functions/04-subm-lovasz-extension.md
source_hash: "5678d765"
translator: agent
reviewed_by: ""
---

Một tập con của $E$ là một góc của hình lập phương $[0, 1]^E$: vectơ $\chi^S$ có tọa độ 1 với $e \in S$ và 0 với các phần tử khác. Vậy một hàm $f$ trên các tập hợp cho các giá trị tại các góc của hình lập phương. Ta có thể gán giá trị cho các điểm nằm giữa các góc, để giải tích và tính lồi giúp được ta không?

Lấy đường đi có các đỉnh 1, 2, 3 và hai cạnh có khả năng thông qua 1, và gọi $f(U)$ là khả năng thông qua của lát cắt của $U$. Các giá trị cho $\emptyset$, 1, 2, 3 là 0, 1, 2, 1, và cho 12, 13, 23, 123 là 1, 2, 1, 0. Giá trị tại $w = (0.5, 0.2, 0.9)$ nên là bao nhiêu? Cho một số $t$ tăng từ 0 đến 1, và xét tập các phần tử có $w_e \ge t$. @fig:subm-level-sets cho thấy tập này nhỏ dần như thế nào.

::: figure fig:subm-level-sets {fig=c7-subm-level-sets width=0.75}
Các tọa độ của $w = (0.5, 0.2, 0.9)$ vẽ thành các cột. Các đường nét đứt là các mức 0.2, 0.5 và 0.9. Giữa hai đường, các phần tử đạt đến mức ấy tạo thành một tập, và các tập $\{1, 2, 3\}$, $\{1, 3\}$, $\{3\}$ tạo thành một xích. Ở bên phải là các giá trị của $f$ cho đường đi.
:::

Chọn $t$ ngẫu nhiên trong $[0, 1]$, sao cho các đoạn có độ dài bằng nhau có xác suất bằng nhau. Số này nằm trong dải thấp nhất với xác suất 0.2, trong dải tiếp theo với xác suất 0.3, và trong dải thứ ba với xác suất 0.4. Trên mức 0.9, tập này rỗng. Vậy trung bình của $f$ trên mọi mức là
$$ 0.2 \cdot f(\{1, 2, 3\}) + 0.3 \cdot f(\{1, 3\}) + 0.4 \cdot f(\{3\}) = 0 + 0.6 + 0.4 = 1.0 . $$ {#eq:subm-path-value}
Trung bình này là giá trị mà ta muốn. Cũng số ấy xuất hiện trong thuật toán tham lam, và ta dùng dạng đó cho định nghĩa, vì nó dùng được với mọi vectơ.

::: definition def:subm-lovasz-extension (Mở rộng Lovász)
Cho $f$ là một hàm từ các tập con của một tập hữu hạn $E$ đến $\mathbb{R}$ với $f(\emptyset) = 0$, và cho $n = \lvert E \rvert \ge 1$. Với $w \in \mathbb{R}^E$, sắp thứ tự các phần tử sao cho $w_{e_1} \ge \dots \ge w_{e_n}$, và đặt $E_i = \{e_1, \dots, e_i\}$. **Mở rộng Lovász** của $f$ là hàm $\hat f \colon \mathbb{R}^E \to \mathbb{R}$ với
$$ \hat f(w) = \sum_{i=1}^{n-1} (w_{e_i} - w_{e_{i+1}}) f(E_i) + w_{e_n} f(E) = \sum_{i=1}^{n} w_{e_i} \bigl( f(E_i) - f(E_{i-1}) \bigr) . $$ {#eq:subm-extension}
:::

Hai tổng này bằng nhau theo @eq:subm-abel, đọc với vectơ tham lam. Hàm $f$ không cần phải dưới môđun. Nếu $w$ có các tọa độ bằng nhau, thì có thể có nhiều thứ tự. Nhưng khi đó hệ số $w_{e_i} - w_{e_{i+1}}$ của mỗi tập chia cắt các tọa độ bằng nhau là 0. Các tập $E_i$ khác gồm mọi phần tử có $w_e \ge t$ với một số $t$ nào đó, và chúng không phụ thuộc vào thứ tự. Vậy $\hat f$ được xác định đúng đắn. Với $f(\emptyset) \neq 0$, hãy mở rộng $f - f(\emptyset)$.

::: example ex:subm-path-extension (Hàm lát cắt của một đường đi)
Với $w = (0.5, 0.2, 0.9)$, thứ tự là 3, 1, 2. Các giá trị tăng thêm là $f(\{3\}) = 1$, rồi $f(\{1, 3\}) - f(\{3\}) = 1$, rồi $0 - 2 = -2$. Vậy $\hat f(w) = 0.9 \cdot 1 + 0.5 \cdot 1 - 0.2 \cdot 2 = 1.0$, như trong @eq:subm-path-value.

Với các lát cắt có một dạng ngắn hơn. Một cạnh giữa $u$ và $v$ nằm trong lát cắt của mức $t$ khi và chỉ khi $t$ nằm giữa $w_u$ và $w_v$. Vậy nó đóng góp khả năng thông qua của nó nhân với $\lvert w_u - w_v \rvert$, và ở đây ta được $\lvert 0.5 - 0.2 \rvert + \lvert 0.2 - 0.9 \rvert = 0.3 + 0.7 = 1.0$.
:::

## Bốn tính chất

Chúng đúng với mỗi hàm $f$ có $f(\emptyset) = 0$.

1. $\hat f(\chi^S) = f(S)$ với mỗi $S$. Trong một thứ tự giảm dần, các phần tử của $S$ đứng trước. Với $\emptyset \neq S \neq E$, hệ số duy nhất khác 0 thuộc về $S$, và nó bằng 1. Với $S = E$ chỉ còn lại $w_{e_n} = 1$, và với $S = \emptyset$ mọi số hạng đều bằng 0.
2. $\hat f(\lambda w) = \lambda \hat f(w)$ với mỗi số $\lambda \ge 0$, vì thứ tự giữ nguyên và mọi hệ số được nhân với $\lambda$.
3. Với $w \in [0, 1]^E$,
$$ \hat f(w) = \int_0^1 f(\{e : w_e \ge t\}) \, dt . $$ {#eq:subm-level-sets}
Tập dưới dấu tích phân là $E$ với $t \le w_{e_n}$, là $E_i$ với $w_{e_{i+1}} < t \le w_{e_i}$, và là $\emptyset$ với $t$ lớn hơn. Độ dài của các khoảng này là các hệ số trong @eq:subm-extension.
4. *Giá trị nhỏ nhất của $\hat f$ trên hình lập phương là giá trị nhỏ nhất của $f$.* Theo phần 3, $\hat f(w)$ là một trung bình của các giá trị của $f$, nên nó ít nhất bằng giá trị nhỏ nhất trong chúng. Theo phần 1, giá trị nhỏ nhất đạt được tại một góc.

Phần 4 còn cho cả tập cần tìm. Với một điểm $w$ của hình lập phương, một trong các tập $\emptyset, E_1, \dots, E_n$ có giá trị không vượt quá $\hat f(w)$. Vậy một điểm tốt của hình lập phương được làm tròn thành một tập mà không mất gì.

Nhưng với những $f$ nào thì ta tìm được giá trị nhỏ nhất trên hình lập phương? Đây là chỗ tính dưới môđun có vai trò. @fig:subm-extension cho thấy hai hàm trên hai phần tử.

::: figure fig:subm-extension {fig=c7-subm-extension width=0.95}
Hai mở rộng Lovász trên hình vuông đơn vị. Mỗi đồ thị có hai mảnh phẳng, gặp nhau ở phía trên đường chéo vẽ bằng nét chấm. (a) Với một hàm dưới môđun, hai mảnh tạo thành một thung lũng, và hàm mở rộng là lồi. (b) Ở đây $f(\{1\}) + f(\{2\}) < f(\{1, 2\})$. Hai mảnh tạo thành một sống núi, và hàm mở rộng không lồi.
:::

::: theorem thm:subm-convex (Lovász: dưới môđun nghĩa là lồi) {lean="none: Mathlib không có mở rộng Lovász; được các phép thử Go kiểm tra"}
Cho $f$ là một hàm từ các tập con của một tập hữu hạn $E \neq \emptyset$ đến $\mathbb{R}$ với $f(\emptyset) = 0$. Mở rộng Lovász $\hat f$ của nó là lồi khi và chỉ khi $f$ dưới môđun. Trong trường hợp này
$$ \hat f(w) = \max \{wx : x \in B(f)\} \qquad \text{với mọi } w \in \mathbb{R}^E . $$ {#eq:subm-support}
:::

::: proof
Giả sử $f$ dưới môđun. Số @eq:subm-greedy-value trong @thm:subm-greedy là $\hat f(w)$. Đó là @eq:subm-support. Với mỗi $x$ cố định, hàm $w \mapsto wx$ là tuyến tính, và giá trị lớn nhất của các hàm tuyến tính là một hàm lồi (@prop:cvxf-supremum).

Ngược lại, giả sử $\hat f$ lồi, và cho $A, B \subseteq E$. Vectơ $w = \chi^A + \chi^B$ có tọa độ 2 trên $A \cap B$, tọa độ 1 trên các phần tử thuộc đúng một trong hai tập, và 0 ở những chỗ khác. Vậy một thứ tự giảm dần lấy $A \cap B$ trước, rồi đến phần còn lại của $A \cup B$. Mỗi tập $A \cap B$ và $A \cup B$ có hệ số 1, nếu chúng khác nhau và không rỗng. Nếu chúng bằng nhau, thì tập này có hệ số 2, còn $\emptyset$ không đóng góp gì vì $f(\emptyset) = 0$. Trong mọi trường hợp, $\hat f(w) = f(A \cap B) + f(A \cup B)$. Theo phần 2 và theo tính lồi,
$$ f(A \cap B) + f(A \cup B) = \hat f(\chi^A + \chi^B) = 2 \hat f \bigl( \tfrac12 \chi^A + \tfrac12 \chi^B \bigr) \le \hat f(\chi^A) + \hat f(\chi^B) = f(A) + f(B) . $$
:::

Vậy cực tiểu hóa một hàm dưới môđun trên $2^n$ tập chính là cực tiểu hóa một hàm lồi trên một hình lập phương, với cùng giá trị và với một phép làm tròn không mất gì. Mục tiếp theo biến điều này thành một định lý có chứng chỉ. Và công thức @eq:subm-support còn nói nhiều hơn: đa diện cơ sở và hàm mở rộng xác định lẫn nhau. Thuật toán tham lam cực đại hóa một hàm tuyến tính trên $B(f)$, và các giá trị tốt nhất là các giá trị của $\hat f$.

::: pitfall pit:subm-extension-convex (Hàm mở rộng tồn tại với mỗi hàm)
Nói rằng mỗi hàm trên các tập hợp cho một hàm mở rộng lồi là không đúng. Lấy $f(\{1\}) = f(\{2\}) = 1$ và $f(\{1, 2\}) = 3$. Tại $(\tfrac12, \tfrac12)$, hàm mở rộng bằng $\tfrac32$. Nhưng điểm này là trung bình của $(1, 0)$ và $(0, 1)$, nơi các giá trị bằng 1. Công thức @eq:subm-support cũng sai: không có $x$ nào thỏa mãn $x_1 \le 1$, $x_2 \le 1$ và $x_1 + x_2 = 3$, nên $B(f)$ rỗng.
:::

::: check chk:subm-lovasz-extension
1. Tính $\hat f(0.2, 0.9, 0.5)$ và $\hat f(-1, 2, 0)$ cho đường đi.
2. Mở rộng Lovász của một hàm môđun $f(S) = x(S)$ là gì?
3. Cho $f$ dưới môđun với $f(\emptyset) = 0$. Chứng minh rằng $\hat f(w + w') \le \hat f(w) + \hat f(w')$.
4. Điểm $w = (0.5, 0.2, 0.9)$ có giá trị 1.0 cho đường đi. Những tập mức nào có giá trị không vượt quá 1.0?
:::
