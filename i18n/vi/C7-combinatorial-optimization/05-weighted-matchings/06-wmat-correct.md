---
title: "Vì sao thuật toán đúng"
source: content/C7-combinatorial-optimization/05-weighted-matchings/06-wmat-correct.md
source_hash: "688a2090"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh rằng khi có một cặp ghép hoàn hảo, thuật toán luôn tìm được một cặp ghép và một nghiệm đối ngẫu có cùng giá trị. Có ba câu hỏi. Thuật toán có thể chạy mãi không? Cặp ghép cuối cùng có chặt không, kể cả bên trong các bông hoa? Khi không có gì giới hạn $\varepsilon$ thì điều đó có nghĩa gì?

Câu hỏi đầu cần cẩn thận. Các chi phí là số thực, và $\varepsilon$ có thể bằng 0 hoặc rất nhỏ. Vì vậy ta không thể nói rằng giá trị đối ngẫu tăng thêm một lượng cố định trong mỗi vòng. Ta cần một thứ khác không bao giờ đi lùi.

## Bên trong một bông hoa

Hãy nhớ lại bông hoa $\{a, b, c\}$ trong ví dụ. Khi $e$ được ghép với $b$, phần còn lại $a, c$ được ghép ở bên trong. Nếu cạnh từ bên ngoài đi vào tại $a$ thì ta sẽ ghép $b, c$. Điều này cũng đúng cho các bông hoa nằm trong các bông hoa.

::: lemma lem:wmat-open (Mở một bông hoa) {lean="none: Mathlib không có bông hoa gồm các nút"}
Cho $B$ là một bông hoa và $v \in V(B)$. Khi đó các đỉnh của $V(B)$ trừ $v$ có một cặp ghép hoàn hảo $N$ chỉ dùng các cạnh trên chu trình của $B$ và của các bông hoa bên trong $B$. Với một bông hoa $B'$ bên trong $B$, hoặc $B' = B$, tập $N \cap \delta(V(B'))$ không có cạnh nào nếu $v \in V(B')$, và có đúng một cạnh nếu $v \notin V(B')$.
:::

::: proof
Ta quy nạp theo số bông hoa bên trong $B$. Cho $B_1, \dots, B_k$ là các nút trên chu trình, theo thứ tự này, với $v$ nằm trong $B_1$. Lấy các cạnh của chu trình giữa $B_2$ và $B_3$, giữa $B_4$ và $B_5$, và cứ thế tới cạnh giữa $B_{k-1}$ và $B_k$. Ta làm được như vậy vì $k$ lẻ. Bây giờ mỗi nút $B_i$ với $i \ge 2$ có đúng một trong các cạnh này, với một đầu mút $v_i \in V(B_i)$. Nếu $B_i$ là một bông hoa, hãy áp dụng khẳng định cho $B_i$ và $v_i$, và cho $B_1$ và $v$. Hợp của tất cả các cạnh này là $N$.

Một cạnh của $N$ chỉ ra khỏi $V(B')$ trong các trường hợp sau. Nếu $B'$ là một nút $B_i$ với $i \ge 2$ thì đó là cạnh duy nhất đã chọn ở $v_i$. Với $B' = B_1$ và với $B' = B$ thì không có cạnh nào. Nếu $B'$ nằm bên trong $B_i$ và chứa $v_i$ thì không có cạnh nào bên trong $V(B_i)$ ra khỏi nó, nhưng cạnh đã chọn ở $v_i$ thì có. Nếu $B'$ không chứa $v_i$ thì có đúng một cạnh bên trong $V(B_i)$ ra khỏi nó. Với $B_1$, đỉnh $v$ không có cạnh nào. Trong mỗi trường hợp, số cạnh đúng như khẳng định.
:::

## Định lý

::: theorem thm:wmat-edmonds-weighted (Định lý Edmonds về cặp ghép hoàn hảo rẻ nhất) {lean="none: mệnh đề nói về một thuật toán; Mathlib không có cặp ghép với chi phí"}
Cho $G$ là một đồ thị có $n$ đỉnh, $m$ cạnh, không có khuyên và có các chi phí thực $c$. @alg:wmat-weighted-blossom dừng sau nhiều nhất $n/2 + 1$ pha, và mỗi pha có nhiều nhất $3n/2$ vòng. Nó trả về một trong hai câu trả lời.

1. Một cặp ghép hoàn hảo $M$ và một nghiệm đối ngẫu $y$ (@def:wmat-dual) với
$$ c(M) = \sum_{v \in V} y_v + \sum_{S \in \mathcal{O}} y_S . $$ {#eq:wmat-equal}
Vậy $M$ là một cặp ghép hoàn hảo rẻ nhất và $y$ là một nghiệm đối ngẫu tối ưu. Với hai tập bất kỳ có $y_S > 0$, hoặc tập này chứa tập kia, hoặc chúng không có đỉnh chung. Có ít hơn $n/2$ tập như thế, nếu $n > 0$.
2. Một tập đỉnh $A$ sao cho $G - A$ có nhiều hơn $\lvert A \rvert$ thành phần có số đỉnh lẻ. Khi đó $G$ không có cặp ghép hoàn hảo, và các giá trị đối ngẫu không có cận trên.

Thuật toán thay đổi nghiệm đối ngẫu $O(n^2)$ lần và cần $O(n^2 (n + m))$ bước. Con số này là $O(n^2 m)$ nếu không có đỉnh cô lập. Một bước là một phép cộng hoặc một phép so sánh hai số, hoặc một lần truy cập một bảng.
:::

::: proof
Cho $n > 0$.

*Các bất biến.* Việc thay đổi $y$ giữ (I1), (I2) và (I3), như Mục 5.5 cho thấy. Sự kiện *phát triển* chỉ thay đổi các nhãn. Với sự kiện *co lại*, giả sử hai đường đi về phía gốc gặp nhau tại nút $X$. Nút $X$ là nút ngoài, vì một nút trong chỉ có một con nên hai đường đi không thể gặp nhau lần đầu ở đó. Cả hai đường đều đi từ một nút ngoài tới $X$, nên cả hai có số cạnh chẵn. Cùng với cạnh mới, chu trình có số cạnh lẻ, và mọi cạnh của nó đều chặt. Các cạnh của $M$ trên chu trình bây giờ nằm bên trong. Nếu $X$ có một cạnh của $M$ tới nút cha của nó thì cạnh này bây giờ là cạnh của $M$ ở bông hoa mới. Không có nút nào khác của chu trình có một cạnh của $M$ tới một nút bên ngoài. Vậy $M$ vẫn là một cặp ghép. Với sự kiện *tăng*, các cạnh mới của $M$ là các cạnh của hai cây và cạnh nối hai cây, và tất cả đều chặt. Với sự kiện *mở ra*, ta bỏ đi một tập có $y_B = 0$, nên $y$ vẫn là một nghiệm đối ngẫu. Các cạnh mới của $M$ và của cây nằm trên chu trình của $B$, nên chúng chặt.

*Số bông hoa.* Mỗi bông hoa gộp ít nhất ba nút thành một. Vậy nó làm số nút ngoài cùng giảm ít nhất 2. Khi không có bông hoa, số này là $n$, và nó luôn ít nhất bằng 1. Vậy lúc nào cũng có nhiều nhất $(n-1)/2$ bông hoa.

*Các vòng của một pha.* Ta gọi một đỉnh là đỉnh ngoài nếu nút ngoài cùng chứa nó là nút ngoài. Trong một pha, một đỉnh ngoài vẫn là đỉnh ngoài: chỉ các nút trong mới được mở ra, và một phép co làm cho mọi đỉnh trên chu trình thành đỉnh ngoài. Ta đếm các sự kiện.

- Mỗi sự kiện *phát triển* làm cho ít nhất một đỉnh nữa trở thành đỉnh ngoài.
- Mỗi sự kiện *co lại* cũng vậy. Chu trình được khép lại bởi một cạnh giữa hai nút ngoài, và mọi cạnh khác của nó nối một nút ngoài với một nút trong. Vậy trên chu trình có một nút trong.
- Mỗi sự kiện *mở ra* mở một bông hoa đã có từ lúc pha bắt đầu. Thật vậy, một bông hoa sinh ra trong pha là nút ngoài, và các đỉnh của nó vẫn là đỉnh ngoài. Vậy có nhiều nhất $(n-1)/2$ sự kiện loại này.

Lúc bắt đầu một pha có ít nhất một đỉnh ngoài. Vậy có nhiều nhất $n - 1$ sự kiện thuộc hai loại đầu. Cùng với vòng cuối, ta có nhiều nhất $(n - 1) + (n-1)/2 + 1 \le 3n/2$ vòng.

*Các pha.* Một sự kiện *tăng* làm số nút ngoài cùng tự do giảm 2, và không có sự kiện nào khác thay đổi số này. Vậy nhiều nhất $n/2$ pha kết thúc như thế, và nhiều nhất một pha kết thúc vì không có giới hạn.

*Câu trả lời thứ nhất.* Giả sử thuật toán dừng vì không còn nút ngoài cùng nào tự do. Các cạnh của $M$ nối các nút ngoài cùng thành từng cặp, nên mỗi bông hoa ngoài cùng $B$ có đúng một cạnh của $M$, với một đầu mút $v \in V(B)$. Theo @lem:wmat-open, ta có thể bổ sung $M$ ở bên trong mỗi bông hoa. Như vậy ta được một cặp ghép hoàn hảo của $G$. Bước 9 tìm ra nó. Mọi cạnh của nó đều chặt, theo (I2) và (I3). Nó có đúng một cạnh trong $\delta(V(B'))$ với mỗi bông hoa $B'$. Nếu $B'$ chứa đầu mút $v$ của cạnh từ bên ngoài thì đó chính là cạnh này, nếu không thì đó là cạnh trong bổ đề. Theo (I1), mỗi tập có $y_S > 0$ là một tập $V(B')$ như thế. Bây giờ @prop:wmat-weak-duality cho @eq:wmat-equal và tính tối ưu. Với hai bông hoa bất kỳ, một bông nằm trong bông kia hoặc chúng không có đỉnh chung, và có nhiều nhất $(n-1)/2$ bông hoa.

*Câu trả lời thứ hai.* Giả sử không có gì giới hạn $\varepsilon$. Không có giới hạn 3, nên mỗi nút trong là một đỉnh đơn lẻ. Các đỉnh này tạo thành $A$. Cho $X$ là một nút ngoài. Một cạnh ra khỏi $X$ không kết thúc tại một nút vắng, vì không có giới hạn 1, và không kết thúc tại một nút ngoài khác, vì không có giới hạn 2. Vậy nó kết thúc trong $A$. Các đỉnh của $X$ được nối với nhau nhờ các chu trình bên trong. Vậy chúng tạo thành một thành phần của $G - A$, và số đỉnh của thành phần này là lẻ. Mỗi nút trong có đúng một con, và mỗi nút ngoài là một gốc hoặc là con của một nút trong. Vậy số nút ngoài bằng $\lvert A \rvert$ cộng với số cây. Số này lớn hơn $\lvert A \rvert$. Trong một cặp ghép hoàn hảo, mỗi thành phần lẻ sẽ cần một bạn cặp riêng trong $A$. Vậy không có cặp ghép hoàn hảo nào. Đó là nửa dễ của @thm:tutte.

Ở đây ta được phép thay đổi $y$ với mọi $\varepsilon > 0$. Mỗi nút ngoài làm giá trị thay đổi $\varepsilon$, và mỗi nút trong làm giá trị thay đổi $-\varepsilon$. Vậy giá trị tăng thêm $\varepsilon$ nhân với số cây, và nó không có cận trên.

*Thời gian.* Một chương trình có thể giữ một danh sách các nút ngoài cùng hiện có, một bảng cho biết nút ngoài cùng của mỗi đỉnh và một bảng cho biết độ hở của mỗi cạnh. Một vòng xét mỗi cạnh một lần để tìm $\varepsilon$, một lần nữa để thay đổi các độ hở, và xét mỗi nút một lần. Một sự kiện thay đổi các nhãn, danh sách và bảng các nút ngoài cùng, việc này cần $O(n)$ bước. Vậy một vòng cần $O(n + m)$ bước, và có $O(n^2)$ vòng. Khi không có đỉnh cô lập, ta có $n \le 2m$.
:::

Nếu mọi chi phí đều bằng 0 thì câu trả lời thứ nhất là một cặp ghép hoàn hảo và câu trả lời thứ hai là một tập $A$ như trong định lý Tutte. Vậy ta có thêm một chứng minh của định lý Tutte. Nếu đồ thị là hai phía thì không có bông hoa nào, vì một cạnh giữa hai nút ngoài của một cây sẽ khép lại một chu trình lẻ. Khi đó định lý trở thành @thm:wmat-egervary, nhưng phương pháp Hungary phát triển mỗi lần một cây.

Định lý cũng nói rằng bài toán quy hoạch cặp ghép @eq:wmat-primal có một nghiệm tối ưu gồm toàn số 0 và 1, với mỗi vectơ chi phí $c$, nếu $G$ có một cặp ghép hoàn hảo. Chương 6 dùng điều này để mô tả mọi cặp ghép hoàn hảo bằng các bất đẳng thức tuyến tính.

## Các số một nửa

Trong lần chạy bằng tay, mọi số đều là bội của $1/2$, và điều này có lý do.

::: proposition prop:wmat-half-integral (Nghiệm đối ngẫu nửa nguyên) {lean="none: chứng minh đi theo các bước của thuật toán"}
Cho mọi chi phí đều nguyên. Khi đó mọi biến $y_v$ và $y_S$ là bội của $\frac12$ ở mỗi bước của @alg:wmat-weighted-blossom. Vậy nếu $G$ có một cặp ghép hoàn hảo thì có một nghiệm đối ngẫu tối ưu trong đó mỗi $y_v$ và mỗi $y_S$ là một bội của $\frac12$.
:::

::: proof
Với một đỉnh $v$, gọi $p(v)$ là tổng của $y_v$ và mọi $y_S$ với $v \in S$. Đó là khoảng cách từ $v$ tới bờ ngoài của con hào cuối cùng bao quanh nó. Nếu $u$ và $v$ nằm trong hai nút ngoài cùng khác nhau thì ràng buộc của một cạnh $uv$ là $p(u) + p(v) \le c_{uv}$.

Mỗi nút ngoài cùng tự do chứa một đỉnh mà từ đầu đến giờ lúc nào cũng nằm trong một nút tự do. Với một đỉnh đơn lẻ, điều này rõ ràng, còn một phép co tạo ra một bông hoa tự do mới thì đưa gốc cũ vào trong bông hoa đó. Ta gọi một đỉnh như thế là *luôn tự do*. Nó là đỉnh ngoài trong mỗi vòng của mỗi pha, nên số $p(v)$ của nó lần nào cũng tăng thêm $\varepsilon$. Lúc bắt đầu, mọi $y_v$ bằng nhau và là bội của $\frac12$. Vậy mọi đỉnh luôn tự do có cùng một số $q$.

Giả sử mọi biến đều là bội của $\frac12$ trước một vòng. Cho $uv$ là một cạnh chặt. Ràng buộc của nó là một phương trình $p(u) + p(v) - 2 \sum y_S = c_{uv}$, với tổng lấy trên mọi $S$ chứa cả hai đầu mút. Vậy $p(u) + p(v)$ là một số nguyên, và do đó $p(u) - p(v)$ cũng là một số nguyên, vì $2 p(v)$ là số nguyên. Mỗi đỉnh trong một cây được nối với một đỉnh luôn tự do trong gốc bằng một đường đi gồm các cạnh chặt, qua các cây và các chu trình. Vậy mỗi số $p(v)$ của một đỉnh trong một cây hơn kém $q$ một số nguyên.

Bây giờ hãy xét các giới hạn. Độ hở của một cạnh là một số nguyên trừ một tổng các bội của $\frac12$, nên nó là một bội của $\frac12$. Với một cạnh $uv$ giữa hai nút ngoài, hai số $p(u)$ và $p(v)$ đều hơn kém $q$ một số nguyên. Vậy $p(u) + p(v)$ hơn kém số nguyên $2q$ một số nguyên. Độ hở $c_{uv} - p(u) - p(v)$ là một số nguyên, và một nửa của nó là một bội của $\frac12$. Bề rộng $y_B$ của một bông hoa trong là một bội của $\frac12$. Vậy $\varepsilon$ cũng là một bội của $\frac12$, và sau vòng đó mọi biến lại là bội của $\frac12$.
:::

::: example ex:wmat-half (Các số nguyên thì không đủ)
Trong đồ thị có hai tam giác, các chi phí là số nguyên và chi phí tốt nhất là 12. Có nghiệm đối ngẫu tối ưu nào gồm toàn số nguyên không? Mỗi cạnh giữa hai tam giác nằm trong một cặp ghép hoàn hảo có chi phí 12, cùng với một cạnh của mỗi tam giác. Vậy mỗi cạnh trong 15 cạnh đều nằm trong một cặp ghép hoàn hảo rẻ nhất nào đó, và theo @prop:wmat-weak-duality nó là chặt. Cho $a$, $b$, $c$ là một tam giác. *Mỗi* cặp ghép rẻ nhất vượt qua một tập $S$ có $y_S > 0$ đúng một lần. Nếu $S$ có ba đỉnh và không phải là một trong hai tam giác thì nó chia cắt cả hai tam giác, và có một cặp ghép rẻ nhất vượt qua nó ba lần. Một tập có năm đỉnh có cùng lát cắt với đỉnh $v$ mà nó không chứa. Vậy ta cộng biến của nó vào $y_v$ và được một số $z_v$. Các hào quanh hai tam giác không chạm tới cạnh $ab$. Vậy $z_a + z_b = z_b + z_c = z_a + z_c = 1$, và $z_a = 1/2$. Số này không nguyên, nên không phải mọi biến đều nguyên.
:::

::: check chk:wmat-correct
1. Vì sao chứng minh không thể nói rằng giá trị của nghiệm đối ngẫu tăng trong mỗi vòng?
2. Một đồ thị có 9 đỉnh. Thuật toán cho câu trả lời nào, và $A$ có thể là gì nếu đồ thị là đầy đủ?
3. Chứng minh dùng ở đâu điều kiện rằng các bông hoa mới là nút ngoài?
4. Một bông hoa chứa 7 đỉnh. Có thể có nhiều nhất bao nhiêu bông hoa bên trong nó, không kể chính nó?
:::
