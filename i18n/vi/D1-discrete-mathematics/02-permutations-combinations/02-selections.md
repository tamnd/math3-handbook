---
title: Chọn không kể thứ tự
source: content/D1-discrete-mathematics/02-permutations-combinations/02-selections.md
source_hash: "83428e7d"
translator: agent
reviewed_by: ""
---

Một ủy ban 3 người chọn từ 8 người không có ai giành vàng hay đồng: chỉ tập các thành viên là quan trọng. Phần mở đầu đã đếm các tập như thế bằng cách đếm các bục trao giải trước, rồi chia cho 6 thứ tự của mỗi tập. Mục này biến phép chia đó thành một chứng minh bằng cách đếm bằng hai cách.

## Tổ hợp

::: definition def:combination (Tổ hợp)
Cho $A$ là một tập hữu hạn và $k \ge 0$ là một số nguyên. Một **tổ hợp** chập $k$ của $A$, còn gọi là một tập con $k$ phần tử của $A$, là một tập con của $A$ có đúng $k$ phần tử. Ta viết $\binom{A}{k}$ cho tập tất cả các tập con $k$ phần tử của $A$.
:::

::: lean def:combination
:::

Các tập con 2 phần tử của $[4]$ là $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{2,3\}$, $\{2,4\}$ và $\{3,4\}$, tất cả là sáu tập. Một chỉnh hợp chập 2 như 31 cho tập con $\{1, 3\}$, và 13 cũng vậy. Mỗi tập con 2 phần tử đến từ 2 chỉnh hợp, và có $4^{\underline{2}} = 12$ chỉnh hợp, nên có $12 / 2 = 6$ tập con.

::: theorem thm:count-combinations (Đếm các tổ hợp)
Cho $A$ là một tập hữu hạn có $n$ phần tử và cho $0 \le k \le n$. Khi đó
$$ \left\lvert \binom{A}{k} \right\rvert = \frac{n^{\underline{k}}}{k!} = \frac{n!}{k! \, (n - k)!} . $$ {#eq:sel-combinations}
:::

::: proof
Gọi $W$ là tập các chỉnh hợp chập $k$ của $A$, và gọi $R \subseteq W \times \binom{A}{k}$ là tập các cặp $(w, S)$ mà $S$ là tập các chữ cái của $w$. Ta đếm $R$ bằng hai cách (@thm:double-counting).

Mỗi chỉnh hợp $w$ có đúng một tập chữ cái, và tập đó có $k$ phần tử vì các chữ cái của $w$ đôi một khác nhau. Vậy mỗi tổng hàng bằng 1, và $\lvert R \rvert = \lvert W \rvert = n^{\underline{k}}$ theo @thm:count-injections.

Cố định một tập con $k$ phần tử $S$. Các chỉnh hợp có tập chữ cái là $S$ chính là các từ độ dài $k$ trên $S$ có các chữ cái đôi một khác nhau, tức là các hoán vị của $S$ viết dưới dạng từ. Theo @thm:count-permutations, có $k!$ từ như thế. Vậy mỗi tổng cột bằng $k!$, và $\lvert R \rvert = k! \cdot \bigl\lvert \binom{A}{k} \bigr\rvert$.

Hai số đếm bằng nhau, nên $\bigl\lvert \binom{A}{k} \bigr\rvert = n^{\underline{k}} / k!$. Cuối cùng, $n^{\underline{k}} \cdot (n - k)! = n!$, vì tích $n (n-1) \cdots (n - k + 1)$ tiếp tục với $(n - k)(n - k - 1) \cdots 1$.
:::

::: lean thm:count-combinations
:::

Số trong @eq:sel-combinations chỉ phụ thuộc vào $n$ và $k$, và ta viết nó là $\binom{n}{k}$, đọc là “tổ hợp chập $k$ của $n$”. F1 Chương 7 đã định nghĩa cùng ký hiệu này bằng quy tắc Pascal và các giá trị biên. Chương 3 chỉ ra rằng hai nghĩa đó trùng nhau, nên ngay bây giờ ta có thể yên tâm dùng ký hiệu này. Với $k > n$ không có tập con $k$ phần tử nào, và ta đặt $\binom{n}{k} = 0$, điều này khớp với $n^{\underline{k}} / k!$ vì $n^{\underline{k}} = 0$.

Chứng minh trên là một khuôn mẫu sẽ còn trở lại nhiều lần. Khi mỗi đối tượng của một tập $Y$ được tạo từ đúng $m$ đối tượng của một tập $X$, và mỗi đối tượng của $X$ tạo ra đúng một đối tượng của $Y$, thì $\lvert Y \rvert = \lvert X \rvert / m$. Ở đây $X$ là tập các chỉnh hợp, $Y$ là tập các tập con và $m = k!$. Mục 5 phát biểu quy tắc này ở dạng tổng quát.

::: example ex:sel-committees (Ủy ban và ván bài)
Một ủy ban 4 người từ một lớp 10 người có thể được chọn theo $\binom{10}{4} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2 \cdot 1} = 210$ cách. Một ván bài poker là một tập con 5 phần tử của 52 lá bài, nên có
$$ \binom{52}{5} = \frac{52 \cdot 51 \cdot 50 \cdot 49 \cdot 48}{120} = 2\,598\,960 $$
ván bài. Một ủy ban 4 người có một chủ tịch: chọn ủy ban theo 210 cách, rồi chọn chủ tịch trong 4 thành viên của nó, được $210 \cdot 4 = 840$ cách. Hoặc chọn chủ tịch trong 10 người và 3 thành viên kia trong 9 người còn lại, được $10 \cdot \binom{9}{3} = 10 \cdot 84 = 840$ cách.
:::

Hai cách đếm các ủy ban có chủ tịch cho cùng một kết quả, như phải thế. Một cặp số đếm như vậy chứng minh một đẳng thức, ở đây là $4 \binom{10}{4} = 10 \binom{9}{3}$, và Chương 3 chứng minh nhiều đẳng thức theo cách này.

::: example ex:sel-complement-subsets (Chọn người ở lại)
Chọn 7 trong 10 người đi du lịch cũng là chọn 3 người ở nhà. Ánh xạ $S \mapsto [10] \setminus S$ là một song ánh từ $\binom{[10]}{7}$ tới $\binom{[10]}{3}$, nên $\binom{10}{7} = \binom{10}{3} = 120$. Tổng quát, $\binom{n}{k} = \binom{n}{n-k}$, điều này cũng thấy rõ từ công thức $n! / (k! (n-k)!)$.
:::

## Đường đi trên lưới

Một đường đi trên lưới từ $(0, 0)$ tới $(m, n)$ là một cách đi trên lưới các điểm nguyên gồm $m + n$ bước đơn vị, mỗi bước là một bước sang phải (E) hoặc một bước lên trên (N). Đường đi phải có đúng $m$ bước E và $n$ bước N, theo một thứ tự nào đó.

::: proposition prop:sel-lattice-paths (Đếm các đường đi trên lưới)
Cho $m, n \ge 0$. Số đường đi trên lưới từ $(0, 0)$ tới $(m, n)$ là $\binom{m + n}{m}$.
:::

::: proof
Ghi một đường đi thành từ gồm các bước của nó, một từ độ dài $m + n$ trên $\{\mathrm{E}, \mathrm{N}\}$ có đúng $m$ chữ cái E. Đường đi và từ xác định lẫn nhau, nên đây là một song ánh. Đến lượt mình, một từ như thế được xác định bởi tập các vị trí chứa E, một tập con $m$ phần tử của $[m + n]$, và mỗi tập con $m$ phần tử cho một từ. Vậy số đường đi bằng số tập con $m$ phần tử của $[m + n]$, tức là $\binom{m + n}{m}$ theo @thm:count-combinations.
:::

::: lean prop:sel-lattice-paths
:::

@fig:lattice-paths (a) vẽ một đường đi và từ của nó.

::: figure fig:lattice-paths {fig=d1-lattice-paths width=0.9}
(a) Đường đi EENENE từ $(0, 0)$ tới $(4, 2)$ có E ở các vị trí 1, 2, 4 và 6 của từ, nên nó ứng với tập con 4 phần tử $\{1, 2, 4, 6\}$ của $[6]$. (b) Số đường đi từ $(0,0)$ tới mỗi điểm của lưới, ghi tại điểm đó. Mỗi số là tổng của số bên trái và số bên dưới nó, và điểm ở góc nhận $\binom{6}{4} = 15$.
:::

Phần (b) của @fig:lattice-paths cho thấy một cách đếm khác. Một đường đi tới $(i, j)$ đến từ $(i - 1, j)$ hoặc từ $(i, j - 1)$, và hai loại đường đi này rời nhau. Vậy quy tắc cộng cho số tại $(i, j)$ bằng tổng của số bên trái và số bên dưới nó. Đây là quy tắc Pascal đặt nằm nghiêng, và Chương 3 đi tiếp theo ý tưởng này.

::: example ex:sel-paths-through (Đường đi qua một điểm)
Trong một thành phố có các con phố kẻ ô bàn cờ, một cách đi từ $(0, 0)$ tới $(5, 3)$ theo đường ngắn nhất là một đường đi trên lưới, nên có $\binom{8}{3} = 56$ cách đi. Một cách đi qua quán cà phê ở $(2, 1)$ là một cách đi tới quán, tiếp theo là một cách đi từ quán tới $(5, 3)$. Phần thứ hai là một đường đi có 3 bước E và 2 bước N. Quy tắc nhân cho $\binom{3}{1} \binom{5}{2} = 3 \cdot 10 = 30$ cách đi qua quán, và $56 - 30 = 26$ cách đi không qua quán.
:::

::: pitfall pit:sel-order-or-not (Thứ tự có ý nghĩa không?)
Các từ “chọn”, “lựa” và “lấy” không cho bạn biết thứ tự có ý nghĩa hay không. Hãy hỏi xem hai kết quả có cùng các thành viên nhưng theo thứ tự khác nhau có phải là cùng một kết quả hay không. Một ủy ban 3 người: cùng một kết quả, nên có $\binom{n}{3}$. Một chủ tịch, một thư ký và một thủ quỹ: các kết quả khác nhau, nên có $n^{\underline{3}}$. Khi một số vai trò có tên và các vai trò còn lại không có tên, như trong một ủy ban có chủ tịch, hãy dùng quy tắc nhân cho hai phần.
:::

::: check chk:sel-selections
1. Tính $\binom{8}{3}$ và $\binom{8}{5}$. Vì sao chúng bằng nhau?
2. Một tiệm pizza có 9 loại nhân phủ. Có bao nhiêu loại pizza có đúng 3 loại nhân phủ khác nhau?
3. Có bao nhiêu đường đi trên lưới từ $(0, 0)$ tới $(3, 3)$?
:::
