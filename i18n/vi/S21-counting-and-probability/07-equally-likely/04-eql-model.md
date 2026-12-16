---
title: "Chọn một mô hình tốt"
source: content/S21-counting-and-probability/07-equally-likely/04-eql-model.md
source_hash: "8b857d4b"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc, và ta xem tổng. Tổng là một trong 11 số từ 2 đến 12. Có phải $P(\text{tổng bằng } 7) = \frac{1}{11}$ không? Không: danh sách 11 tổng là một không gian mẫu, nhưng các kết quả của nó không đồng khả năng. Tổng bằng 2 cần $(1, 1)$, còn tổng bằng 7 có sáu cặp. Công thức $\frac{|A|}{|\Omega|}$ chỉ đúng khi khẳng định rằng các kết quả là đồng khả năng là đúng. Mục này chỉ ra cách kiểm tra khẳng định đó, và phải làm gì khi nó sai.

## Các kết quả đồng khả năng đến từ tính đối xứng

Trong mỗi phép thử của chương này, các kết quả là đồng khả năng vì một tính đối xứng. Sáu mặt của một con xúc xắc có cùng hình dạng, nên không mặt nào được ưu tiên. Các lá bài của một cỗ bài được xáo kỹ nằm theo một thứ tự ngẫu nhiên, nên không bộ bài nào được ưu tiên. 36 cặp của hai con xúc xắc là đồng khả năng, vì mỗi mặt của con xúc xắc đỏ là đồng khả năng và con xúc xắc xanh không phụ thuộc vào con xúc xắc đỏ. Chương 9 làm cho lý do cuối cùng này trở nên chính xác.

Các tổng không đồng khả năng. @fig:eql-sums đếm các cặp cho mỗi tổng. Tổng $s$ có $6 - |s - 7|$ cặp, nên các xác suất tăng từ $\frac{1}{36}$ cho tổng 2 đến $\frac{6}{36}$ cho tổng 7 rồi giảm trở lại $\frac{1}{36}$ cho tổng 12.

::: figure fig:eql-sums {fig=s21-eql-sums width=0.85}
Số cặp của hai con xúc xắc cho mỗi tổng từ 2 đến 12, dưới dạng một biểu đồ cột. Các cột tăng từ 1 đến 6 rồi giảm trở lại 1. 11 tổng không đồng khả năng.
:::

::: example ex:eql-three-dice (Chín hoặc mười với ba con xúc xắc)
Gieo ba con xúc xắc. Tổng 9 có thể viết theo sáu cách thành tổng của ba số từ 1 đến 6, với các số hạng theo thứ tự giảm dần: $6 + 2 + 1$, $5 + 3 + 1$, $5 + 2 + 2$, $4 + 4 + 1$, $4 + 3 + 2$ và $3 + 3 + 3$. Tổng 10 cũng có thể viết theo sáu cách: $6 + 3 + 1$, $6 + 2 + 2$, $5 + 4 + 1$, $5 + 3 + 2$, $4 + 4 + 2$ và $4 + 3 + 3$. Tổng 9 và tổng 10 có đồng khả năng không?

Không. Các kết quả đồng khả năng là $6^3 = 216$ bộ ba có thứ tự. Cách $6 + 2 + 1$ đến từ $3! = 6$ bộ ba, cách $5 + 2 + 2$ từ 3 bộ ba, và $3 + 3 + 3$ từ 1 bộ ba. Với tổng 9, các số đếm là $6 + 6 + 3 + 3 + 6 + 1 = 25$. Với tổng 10, chúng là $6 + 3 + 6 + 6 + 3 + 3 = 27$. Vậy $P(9) = \frac{25}{216}$ và $P(10) = \frac{27}{216}$. Những người chơi gieo ba con xúc xắc nhiều lần có thể thấy tổng 10 xuất hiện thường hơn tổng 9 một chút.
:::

::: pitfall pit:eql-unordered (Các kết quả không có thứ tự hiếm khi đồng khả năng)
Tung hai đồng xu. Mai nói: “Có ba kết quả: hai mặt ngửa, hai mặt sấp, hoặc mỗi loại một mặt. Vậy xác suất của mỗi loại một mặt là $\frac{1}{3}$.” Ba kết quả này không đồng khả năng. Khi gọi tên các đồng xu là thứ nhất và thứ hai, các kết quả HH, HT, TH và TT là đồng khả năng, và “mỗi loại một mặt” là $\{\mathrm{HT}, \mathrm{TH}\}$, với xác suất $\frac{1}{2}$. Khi các đồ vật trông giống nhau, bạn vẫn hãy đặt tên hoặc tô màu cho chúng. Các đồng xu không biết rằng ta không phân biệt được chúng.
:::

## Các mô hình xác suất

Một số phép thử hoàn toàn không có tính đối xứng. Một chiếc đinh ghim có thể rơi xuống với mũi hướng lên hoặc mũi hướng xuống, và không có gì làm cho hai kết quả này đồng khả năng. Một con xúc xắc lệch ưu tiên một mặt. Trong những trường hợp như vậy, ta gán cho mỗi kết quả một xác suất riêng, từ dữ liệu của nhiều [[trial|phép thử]] như ở S13, Chương 8, hoặc từ một lý do vật lý.

::: definition def:eql-model (Mô hình xác suất) {lean="none: the school name for a probability mass function on a finite sample space, a nonnegative weight on each outcome with sum 1"}
Một mô hình xác suất là một không gian mẫu hữu hạn $\Omega$ cùng với một số $p(\omega) \ge 0$ cho mỗi kết quả $\omega$, sao cho tổng các số $p(\omega)$ bằng 1. Xác suất của một biến cố $A$ là tổng của $p(\omega)$ theo các kết quả $\omega$ thuộc $A$:
$$ P(A) = \sum_{\omega \in A} p(\omega). $$
:::

Khi mỗi kết quả trong $N$ kết quả có $p(\omega) = \frac{1}{N}$, tổng có $|A|$ số hạng bằng $\frac{1}{N}$, nên $P(A) = \frac{|A|}{N}$. Định nghĩa của @sec:eql-space là trường hợp đặc biệt khi các kết quả đồng khả năng.

::: theorem thm:eql-model-rules (Các quy tắc trong mọi mô hình)
Trong mọi mô hình xác suất, $0 \le P(A) \le 1$, $P(\varnothing) = 0$ và $P(\Omega) = 1$. Công thức cộng, quy tắc của phần bù và quy tắc $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ đúng với mọi biến cố $A$ và $B$.
:::

::: proof
Tổng theo $\varnothing$ không có số hạng nào, nên nó bằng 0, và tổng theo $\Omega$ bằng 1 theo định nghĩa. Mỗi $p(\omega)$ đều không nhỏ hơn 0, nên $P(A) \ge 0$, và $P(A) \le P(\Omega) = 1$, vì tổng theo $\Omega$ có tất cả các số hạng của tổng theo $A$ và thêm các số hạng không nhỏ hơn 0. Nếu $A$ và $B$ là xung khắc, mỗi kết quả của $A \cup B$ thuộc đúng một trong hai biến cố. Vậy tổng theo $A \cup B$ tách thành tổng theo $A$ và tổng theo $B$, đó là công thức cộng. Quy tắc của phần bù suy ra từ công thức cộng như trong @thm:eql-complement. Với $A$ và $B$ bất kỳ, hợp $A \cup B$ là hợp của các biến cố xung khắc $A$ và $B \cap A^c$, và $B$ là hợp của các biến cố xung khắc $A \cap B$ và $B \cap A^c$. Vậy $P(A \cup B) = P(A) + P(B \cap A^c) = P(A) + P(B) - P(A \cap B)$.
:::

Vậy các quy tắc của @sec:eql-rules không phụ thuộc vào việc các kết quả đồng khả năng. Từ bây giờ, ta dùng chúng trong mọi mô hình.

::: example ex:eql-loaded (Một con xúc xắc lệch)
Một con xúc xắc bị làm lệch sao cho mặt 6 xuất hiện với xác suất 0.25, và năm mặt còn lại là đồng khả năng. Khi đó mỗi mặt còn lại có xác suất $\frac{1 - 0.25}{5} = 0.15$. Xác suất ra một số chẵn là $p(2) + p(4) + p(6) = 0.15 + 0.15 + 0.25 = 0.55$, và xác suất ra một số không lớn hơn 4 là $4 \cdot 0.15 = 0.6$.
:::

## Tính đối xứng giúp bớt một phép đếm

::: example ex:eql-second-card (Lá bài thứ hai)
Chia hai lá bài từ một cỗ bài đã xáo. Xác suất để lá bài thứ hai là một lá át là bao nhiêu?

Cách dài: các kết quả là $52 \cdot 51$ cặp có thứ tự của hai lá bài khác nhau. Nếu lá thứ hai là một lá át, nó có thể là bất kỳ lá nào trong 4 lá át, rồi lá thứ nhất là bất kỳ lá nào trong 51 lá còn lại. Vậy xác suất là $\frac{4 \cdot 51}{52 \cdot 51} = \frac{4}{52} = \frac{1}{13}$.

Cách ngắn: một cỗ bài đã xáo đặt mỗi lá bài vào vị trí thứ hai với cùng xác suất như vào vị trí thứ nhất. Vậy lá thứ hai là một lá át với xác suất $\frac{4}{52}$, giống như lá thứ nhất.
:::

Cách ngắn thường làm mọi người ngạc nhiên. Lá bài thứ nhất không được nhìn thấy, nên nó không thay đổi gì. Chương 8 hỏi điều gì xảy ra khi ta nhìn thấy lá bài thứ nhất.

::: check chk:eql-model
1. Tung hai đồng xu. Tìm xác suất được đúng một mặt ngửa với một không gian mẫu gồm 4 kết quả.
2. Tìm xác suất để tổng của hai con xúc xắc bằng 4, và xác suất để tổng đó không nhỏ hơn 10.
3. Một vòng quay cho số 1 với xác suất 0.5, số 2 với xác suất 0.3 và số 3 với xác suất 0.2. Tìm xác suất được một số lẻ.
4. Chia mười lá bài từ một cỗ bài đã xáo. Tìm xác suất để lá thứ mười là một lá cơ.
:::
