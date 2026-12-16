---
title: "Cặp ghép trong thực tế"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/05-ogr-matchings.md
source_hash: "4841300c"
translator: agent
reviewed_by: ""
---

Một [[matching|cặp ghép]] trong một [[bipartite-graph|đồ thị hai phía]] với hai phía $X$ và $Y$ ghép một số đỉnh của $X$ với các đỉnh khác nhau của $Y$ dọc theo các cạnh. Định lý Hall cho biết khi nào một cặp ghép phủ toàn bộ $X$: khi và chỉ khi mỗi tập $S \subseteq X$ có ít nhất $\lvert S \rvert$ láng giềng (@thm:hall). Trong một bài toán, phần khó là nhìn ra hai phía. Mục này tìm chúng trong một trò ảo thuật với lá bài và trong thời khóa biểu của một trường học.

## Một điều kiện về bậc

Điều kiện Hall nói về mọi tập con của $X$, và có rất nhiều tập con. Một phép đếm cạnh thường chứng minh nó cho tất cả các tập con cùng lúc. Trong mục này các đồ thị có thể là [[multigraph|đa đồ thị]], nên hai đỉnh có thể được nối bởi nhiều cạnh; định lý Hall chỉ xét các láng giềng, nên nó vẫn đúng.

::: lemma lem:ogr-degree-hall (Bậc quyết định)
Cho $G$ là một đa đồ thị hai phía với hai phía $X$ và $Y$, và cho $d \ge 1$. Nếu mỗi đỉnh của $X$ có bậc ít nhất $d$ và mỗi đỉnh của $Y$ có bậc nhiều nhất $d$, thì $G$ có một cặp ghép phủ $X$.
:::

::: proof
Cho $S \subseteq X$, và gọi $N(S)$ là tập các đỉnh của $Y$ được nối với một đỉnh nào đó của $S$. Có ít nhất $d \lvert S \rvert$ cạnh đi ra từ $S$, và mỗi cạnh kết thúc trong $N(S)$. Có nhiều nhất $d \lvert N(S) \rvert$ cạnh kết thúc trong $N(S)$. Vậy $d \lvert S \rvert \le d \lvert N(S) \rvert$, và $\lvert N(S) \rvert \ge \lvert S \rvert$. Theo định lý Hall, có một cặp ghép phủ $X$.
:::

Với $d = k$ và mọi bậc bằng $k$, bổ đề cho một cặp ghép hoàn hảo trong một đồ thị hai phía $k$-chính quy. Đây là @cor:match-regular của D1, và chứng minh của nó ở đó là cùng phép đếm này.

## Trò ảo thuật năm lá bài

Một nhà ảo thuật và một trợ lý biểu diễn trò này. Một khán giả chọn năm lá bài từ một bộ 52 lá và đưa chúng cho trợ lý. Trợ lý giấu một trong năm lá và cho nhà ảo thuật xem bốn lá còn lại, lần lượt từng lá. Nhà ảo thuật sau đó nói ra lá bài bị giấu. Không có tín hiệu bí mật nào: thông điệp duy nhất là việc chọn bốn lá bài và thứ tự của chúng.

Một chiến lược là một quy tắc cho trợ lý biết lá nào cần giấu và thứ tự cho xem các lá còn lại, với mỗi tay bài năm lá. Nhà ảo thuật phải đảo ngược được quy tắc, nên hai tay bài khác nhau không bao giờ được dẫn đến cùng một danh sách bốn lá. Đây là một cặp ghép.

::: proposition prop:ogr-card-trick (Bộ bài lớn đến đâu)
Với trò ảo thuật năm lá bài dùng một bộ $N$ lá, một chiến lược tồn tại khi và chỉ khi $N \le 124$.
:::

::: proof
Gọi $X$ là tập các tay bài năm lá, và $Y$ là tập các danh sách có thứ tự gồm bốn lá bài khác nhau. Nối một tay bài $H$ với một danh sách $L$ khi các lá của $L$ nằm trong $H$. Một chiến lược chính là một cặp ghép phủ $X$: trợ lý cho xem danh sách được ghép với tay bài, và nhà ảo thuật khôi phục tay bài từ danh sách và nói ra lá thứ năm của nó.

Một tay bài có 5 cách chọn lá bị giấu và $4! = 24$ thứ tự của các lá còn lại, nên bậc của nó là $5! = 120$. Một danh sách bốn lá có thể đến từ bất kỳ tay bài nào thêm một trong $N - 4$ lá còn lại, nên bậc của nó là $N - 4$. Nếu $N \le 124$, thì $N - 4 \le 120$, và @lem:ogr-degree-hall với $d = 120$ cho cặp ghép.

Nếu $N \ge 125$, đếm các đỉnh. Một cặp ghép phủ $X$ cần $\lvert X \rvert \le \lvert Y \rvert$, nhưng
$$ \frac{\lvert X \rvert}{\lvert Y \rvert} = \frac{\binom{N}{5}}{N (N - 1)(N - 2)(N - 3)} = \frac{N - 4}{120} > 1 . $$
Vậy không có chiến lược nào.
:::

@fig:ogr-cards cho thấy cùng đồ thị đó trong trường hợp nhỏ nhất, với tay bài hai lá và một lá được cho xem.

::: figure fig:ogr-cards {fig=d11-ogr-cards}
Trò ảo thuật với tay bài hai lá, trong đó trợ lý cho xem một lá. Trái: một bộ 3 lá. Mỗi tay bài và mỗi lá bài có bậc 2, và cặp ghép hoàn hảo tô màu là một chiến lược: lá bị giấu là lá kế tiếp sau lá được cho xem trong chu trình $1 \to 2 \to 3 \to 1$. Phải: một bộ 4 lá. Có 6 tay bài và chỉ 4 lá để cho xem, nên không có cặp ghép nào phủ các tay bài.
:::

Chứng minh cho thấy một chiến lược tồn tại, nhưng nó không cho một quy tắc mà một người có thể nhớ. Với bộ 52 lá, W. Fitch Cheney đã tìm ra một quy tắc như vậy.

::: example ex:ogr-cheney (Quy tắc của Fitch Cheney)
Xem 13 hạng A, 2, ..., 10, J, Q, K như các số từ 1 đến 13 trên một mặt đồng hồ. Trong năm lá bài, có hai lá cùng chất, theo nguyên lý chuồng bồ câu với bốn chất. Với hai hạng khác nhau trên đồng hồ, một hạng đứng trước hạng kia nhiều nhất 6 bước theo chiều kim đồng hồ. Trợ lý giấu lá đứng trước, và cho xem lá còn lại của chất đó đầu tiên. Ba lá còn lại có một thứ tự cố định, theo hạng rồi theo chất (nhép, rô, cơ, bích). Gọi chúng là thấp, giữa và cao. Sáu thứ tự của chúng cho các số từ 1 đến 6: thấp-giữa-cao là 1, thấp-cao-giữa là 2, giữa-thấp-cao là 3, giữa-cao-thấp là 4, cao-thấp-giữa là 5 và cao-giữa-thấp là 6.

Lấy tay bài 4♣, J♣, 7♦, Q♠, 2♥. Hai lá nhép là J và 4, và 4 đứng trước J 6 bước: Q, K, A, 2, 3, 4. Vậy trợ lý giấu 4♣, cho xem J♣ đầu tiên, rồi cho xem Q♠, 7♦, 2♥, tức là cao-giữa-thấp, số 6. Nhà ảo thuật đếm 6 bước nhép từ J và nói ra lá bốn nhép.
:::

Quy tắc của Fitch Cheney chỉ dùng 6 trong 24 thứ tự của các lá được cho xem, và nó cần đến chất. @prop:ogr-card-trick cho thấy với cả 24 thứ tự, một bộ 124 lá là có thể. Kleber [@kleber2002] kể lại lịch sử của trò ảo thuật và đưa ra phép đếm của @prop:ogr-card-trick. Với tay bài $k$ lá, cùng chứng minh cho bộ bài lớn nhất là $k! + k - 1$ (@exr:ogr-cards-general).

## Thời khóa biểu

Một trường học có các giáo viên và các lớp, và mỗi giáo viên phải dạy một danh sách tiết học, mỗi tiết cho một lớp. Trong một tiết, một giáo viên dạy nhiều nhất một tiết học và một lớp có nhiều nhất một tiết học. Lấy các giáo viên và các lớp làm hai phía của một đa đồ thị hai phía, với một cạnh cho mỗi tiết học. Hai tiết học của một giáo viên với một lớp là hai cạnh giữa cùng một cặp. Khi đó một tiết là một cặp ghép, và một thời khóa biểu với $k$ tiết chia các cạnh thành $k$ cặp ghép.

Một giáo viên có $k$ tiết học cần ít nhất $k$ tiết. Viết $\Delta(G)$ cho bậc lớn nhất của đa đồ thị $G$. Câu trả lời là $\Delta(G)$ tiết luôn đủ.

::: proposition prop:ogr-timetable (Kőnig)
Các cạnh của mọi đa đồ thị hai phía $G$ chia được thành $\Delta(G)$ cặp ghép.
:::

::: proof
Gọi hai phía là $X$ và $Y$, và đặt $k = \Delta(G)$. Trước hết thêm các đỉnh không có cạnh vào phía nhỏ hơn, sao cho $\lvert X \rvert = \lvert Y \rvert = n$. Tổng các bậc ở mỗi phía bằng số cạnh $e$. Nếu một đỉnh nào đó có bậc nhỏ hơn $k$, thì $e < kn$, nên mỗi phía có một đỉnh bậc nhỏ hơn $k$. Nối hai đỉnh như vậy, mỗi phía một đỉnh, bằng một cạnh mới. Lặp lại cho đến khi mọi bậc đều bằng $k$.

Bây giờ đa đồ thị là $k$-chính quy, và @lem:ogr-degree-hall với $d = k$ cho một cặp ghép hoàn hảo. Bỏ nó đi. Phần còn lại là $(k - 1)$-chính quy, và nếu $k - 1 \ge 1$ thì nó cũng có một cặp ghép hoàn hảo. Sau $k$ bước, mọi cạnh nằm trong một trong $k$ cặp ghép. Xóa các cạnh và các đỉnh đã thêm. Các cặp ghép vẫn là cặp ghép, và chúng chứa mỗi tiết học đúng một lần.
:::

@fig:ogr-timetable cho thấy một trường học nhỏ với 8 tiết học và thời khóa biểu từ chứng minh.

::: figure fig:ogr-timetable {fig=d11-ogr-timetable}
Trái: ba giáo viên $t_1, t_2, t_3$ và ba lớp $c_1, c_2, c_3$, với một cạnh cho mỗi tiết học trong 8 tiết học. Bậc lớn nhất là 3, và ba màu chia các cạnh thành ba cặp ghép. Phải: thời khóa biểu. Mỗi màu là một tiết, và mỗi mục là lớp của giáo viên trong tiết đó. Giáo viên $t_2$ chỉ có hai tiết học và được nghỉ một tiết.
:::

D. Kőnig chứng minh trường hợp chính quy năm 1916 [@konig1916]. Trong D1, cùng các cặp ghép đó hoàn thiện một hình chữ nhật Latin thành một hình vuông Latin (@exr:match-latin-square), và các cách tô màu cạnh của D1 Chương 13 xét các đồ thị không nhất thiết hai phía. Sau đây là một ứng dụng nữa.

::: example ex:ogr-rooks (Quân xe trên các ô được đánh dấu)
Trên một bảng $n \times n$, một số ô được đánh dấu, với đúng $k \ge 1$ ô được đánh dấu trên mỗi hàng và trên mỗi cột. Khi đó các ô được đánh dấu chia được thành $k$ tập, mỗi tập gồm $n$ ô với một ô trên mỗi hàng và mỗi cột. Vậy có thể đặt $n$ quân xe trên các ô được đánh dấu sao cho không có hai quân nào cùng hàng hoặc cùng cột. Lấy các hàng và các cột làm hai phía, và nối một hàng với một cột khi ô chung của chúng được đánh dấu. Đồ thị là $k$-chính quy, và @prop:ogr-timetable chia nó thành $k$ cặp ghép hoàn hảo. Một cặp ghép hoàn hảo chọn một ô được đánh dấu trên mỗi hàng, tất cả ở các cột khác nhau.
:::

::: check chk:ogr-matchings
1. Trong @lem:ogr-degree-hall, cho $X$ có 3 đỉnh bậc 2 và $Y$ có 6 đỉnh bậc 1. Có cặp ghép nào phủ $X$ không? Có cặp ghép nào phủ $Y$ không?
2. Với tay bài bốn lá và ba lá được cho xem theo thứ tự, các bậc trong đồ thị của @prop:ogr-card-trick là bao nhiêu, và bộ bài lớn nhất là bao nhiêu?
3. Trong quy tắc của Fitch Cheney, hai lá cơ là 3♥ và 9♥. Trợ lý giấu lá nào, và ba lá còn lại phải biểu thị số nào?
4. Giáo viên $t_1$ dạy 4 tiết học, và mọi giáo viên khác và mọi lớp có nhiều nhất 4 tiết. Thời khóa biểu cần bao nhiêu tiết?
:::
