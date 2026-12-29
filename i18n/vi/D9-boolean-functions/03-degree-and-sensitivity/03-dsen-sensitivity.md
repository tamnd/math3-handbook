---
title: "Độ nhạy và độ nhạy theo khối"
source: content/D9-boolean-functions/03-degree-and-sensitivity/03-dsen-sensitivity.md
source_hash: "79e6983d"
translator: agent
reviewed_by: ""
---

Hãy xem $\mathrm{Maj}_3$ tại điểm $(1, 1, -1)$. Đổi $x_1$ cho điểm $(-1, 1, -1)$ và giá trị $-1$, nên kết quả đổi. Điều tương tự đúng với $x_2$. Đổi $x_3$ cho điểm $(1, 1, 1)$, và giá trị vẫn là $1$. Vậy ở đây hai trong ba bit là bit nhạy. Tại $(1, 1, 1)$, không phép đổi một bit nào có tác dụng, nhưng đổi $x_1$ và $x_2$ cùng lúc thì có. Hai số đo của mục này đếm những phép đổi như vậy, của một bit và của các khối bit.

## Định nghĩa

Với một tập $B \subseteq [n]$ và một điểm $x$, gọi $x^{\oplus B}$ là điểm $x$ với dấu của mọi tọa độ trong $B$ đã đổi. Vậy $x^{\oplus \{i\}} = x^{\oplus i}$.

::: definition def:dsen-sensitivity (Độ nhạy và độ nhạy theo khối) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $f$ là một hàm Boole trên $n$ bit và $x$ là một điểm. Một tọa độ $i$ là *nhạy* tại $x$ nếu $f(x^{\oplus i}) \ne f(x)$, và $s(f, x)$ là số tọa độ nhạy tại $x$. **Độ nhạy của hàm Boole** $f$ là $s(f) = \max_x s(f, x)$.

Một tập khác rỗng $B \subseteq [n]$ là một *khối nhạy* tại $x$ nếu $f(x^{\oplus B}) \ne f(x)$. Số $\mathrm{bs}(f, x)$ là số lớn nhất các khối nhạy đôi một rời nhau tại $x$, và **độ nhạy theo khối** (block sensitivity) của $f$ là $\mathrm{bs}(f) = \max_x \mathrm{bs}(f, x)$.
:::

Cả hai số đều là số nguyên từ $0$ đến $n$, vì có không quá $n$ khối khác rỗng rời nhau. Với một hàm hằng, cả hai đều bằng $0$. Nếu $f$ không phải hàm hằng, hãy lấy hai điểm có giá trị khác nhau. Một đường đi trong $Q_n$ nối chúng, và một cạnh nào đó của đường đi có hai giá trị khác nhau ở hai đầu. Vậy có một điểm có một tọa độ nhạy, và $1 \le s(f) \le \mathrm{bs}(f)$. Chương 2 gọi một tọa độ nhạy là một tọa độ then chốt (@def:infl-influence); trong lĩnh vực này, từ thường dùng là “nhạy”.

Với $\mathrm{OR}_n$ tại $(1, \dots, 1)$, mọi tọa độ đều nhạy, nên $s(\mathrm{OR}_n) = \mathrm{bs}(\mathrm{OR}_n) = n$. Với hàm chẵn lẻ $\chi_{[n]}$, mọi tọa độ đều nhạy tại mọi điểm.

Tại một điểm, độ nhạy theo khối có thể lớn trong khi độ nhạy bằng $0$, như @fig:dsen-blocks cho thấy. Xét trên toàn bộ hàm, độ chênh nhỏ hơn: hàm $f$ trong hình vẽ có $s(f) = 3$, tại điểm $(-1, 1, -1, 1, -1, 1)$, tại đó chỉ cần thêm một giá trị $-1$ vào một cặp bất kỳ là $f$ thành “đúng”.

::: figure fig:dsen-blocks {fig=d9-dsen-blocks width=0.7}
Hàm trên sáu bit là “đúng” khi $x_1 = x_2 = -1$, hoặc $x_3 = x_4 = -1$, hoặc $x_5 = x_6 = -1$. Tại điểm $(1, \dots, 1)$, không có bit đơn lẻ nào nhạy. Ba cặp được đánh dấu là các khối nhạy rời nhau, nên tại điểm này $s(f, x) = 0$ và $\mathrm{bs}(f, x) = 3$.
:::

## Dãy bất đẳng thức

::: proposition prop:dsen-block (Độ nhạy, khối và chứng chỉ) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Mọi hàm Boole $f$ đều thỏa mãn

$$ s(f) \le \mathrm{bs}(f) \le C(f) \le s(f) \, \mathrm{bs}(f) . $$ {#eq:dsen-chain}
:::

::: proof
Kế hoạch: các tọa độ đơn lẻ là các khối; một chứng chỉ giao với mọi khối nhạy; và nếu lấy nhiều nhất có thể các khối tối tiểu rời nhau thì hợp của chúng là một chứng chỉ.

*Bất đẳng thức thứ nhất.* Các tọa độ nhạy tại $x$ cho $s(f, x)$ khối nhạy rời nhau, mỗi khối có một phần tử. Vậy $s(f, x) \le \mathrm{bs}(f, x)$.

*Bất đẳng thức thứ hai.* Cho $S$ là một chứng chỉ tại $x$ và $B$ là một khối nhạy tại $x$. Nếu $S \cap B = \emptyset$ thì $x^{\oplus B}$ trùng với $x$ trên $S$, nên $f(x^{\oplus B}) = f(x)$, điều này sai. Vậy $S$ giao với mỗi khối nhạy. Giao của $S$ với các khối rời nhau là các tập rời nhau, nên $|S| \ge \mathrm{bs}(f, x)$. Do đó $\mathrm{bs}(f, x) \le C(f, x)$.

*Khối tối tiểu.* Ta gọi một khối nhạy $B$ tại $x$ là *tối tiểu* nếu không có tập con thực sự khác rỗng nào của $B$ là khối nhạy tại $x$. Ta khẳng định rằng một khối tối tiểu có $|B| \le s(f)$. Cho $i \in B$. Đổi tọa độ $i$ của điểm $x^{\oplus B}$, ta được điểm $x^{\oplus (B \setminus \{i\})}$. Giá trị tại điểm này là $f(x)$: với $B = \{i\}$ đó là điểm $x$, và trong trường hợp còn lại $B \setminus \{i\}$ không phải khối nhạy. Nhưng $f(x^{\oplus B}) \ne f(x)$. Vậy mỗi $i \in B$ đều nhạy tại $x^{\oplus B}$, và $|B| \le s(f, x^{\oplus B}) \le s(f)$.

*Bất đẳng thức thứ ba.* Cố định $x$ và lấy $k = \mathrm{bs}(f, x)$ khối nhạy rời nhau tại $x$. Mỗi khối chứa một khối nhạy tối tiểu, nên ta có thể giả sử rằng $B_1, \dots, B_k$ là tối tiểu. Đặt $S = B_1 \cup \dots \cup B_k$. Giả sử $y$ trùng với $x$ trên $S$ và $f(y) \ne f(x)$. Khi đó tập $B$ các tọa độ mà tại đó $y$ và $x$ khác nhau là một khối nhạy, vì $y = x^{\oplus B}$, và $B$ và $S$ rời nhau. Vậy $B_1, \dots, B_k, B$ là $k + 1$ khối nhạy rời nhau, điều này không thể xảy ra. Do đó $S$ là một chứng chỉ, và $C(f, x) \le |S| \le k \, s(f) \le \mathrm{bs}(f) \, s(f)$.
:::

Cùng với @prop:dsen-certificates, dãy bất đẳng thức dài thêm thành $s(f) \le \mathrm{bs}(f) \le C(f) \le D(f)$. Bất đẳng thức cuối của @eq:dsen-chain cho $C \le \mathrm{bs}^2$, và khi đó @prop:dsen-certificates cho $D \le C^0 C^1 \le C^2 \le \mathrm{bs}^4$. Vậy $\mathrm{bs}$, $C$ và $D$ bị chặn bởi các lũy thừa của nhau. Câu hỏi của chương là $s$ có thuộc nhóm này không.

## Trung bình của độ nhạy

Độ nhạy là một giá trị lớn nhất. Trung bình của nó trên hình lập phương là một đại lượng của Chương 2. Theo @def:infl-influence, $\operatorname{Inf}_i[f]$ là xác suất để tọa độ $i$ nhạy tại một điểm ngẫu nhiên có phân phối đều, và $\mathbf{I}[f]$ là tổng các độ ảnh hưởng. Số tọa độ nhạy tại $x$ là một tổng các hàm chỉ thị, mỗi hàm cho một tọa độ, nên theo tính tuyến tính của kỳ vọng

$$ \mathbb{E}_x\big[ s(f, x) \big] = \sum_{i=1}^n \Pr_x\big[ f(x^{\oplus i}) \ne f(x) \big] = \mathbf{I}[f] . $$ {#eq:dsen-mean-sensitivity}

Một trung bình không vượt quá giá trị lớn nhất, nên $\mathbf{I}[f] \le s(f)$. Cùng với @prop:infl-fourier, điều này được viết thành $\sum_S |S| \hat{f}(S)^2 \le s(f)$. Độ nhạy lớn tại một điểm không kéo theo $\mathbf{I}[f]$ lớn: $\mathrm{OR}_n$ có $s = n$ nhưng $\mathbf{I}[\mathrm{OR}_n] = n 2^{1-n}$, vì tọa độ $i$ chỉ nhạy tại $(1, \dots, 1)$ và tại điểm có tọa độ bằng $-1$ duy nhất là $x_i$.

::: example ex:dsen-two-functions (Mọi số đo của hai hàm trên ba bit)
Hàm chọn $f$ của @fig:dsen-tree và $\mathrm{Maj}_3$ có các giá trị sau, lấy từ @sec:dsen-trees, từ các định nghĩa và từ chương trình của chúng ta.

| hàm | $s$ | $\mathrm{bs}$ | $C^0$ | $C^1$ | $C$ | $D$ | $\deg$ | $\mathbf{I}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hàm chọn | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $3/2$ |
| $\mathrm{Maj}_3$ | $2$ | $2$ | $2$ | $2$ | $2$ | $3$ | $3$ | $3/2$ |

Với hàm chọn tại $x = (1, 1, -1)$, các tọa độ $x_1$ và $x_2$ nhạy và $x_3$ không nhạy. Tại mọi điểm, đúng một trong hai tọa độ $x_2$ và $x_3$ nhạy, đó là tọa độ được đọc. Tọa độ $x_1$ nhạy tại các điểm có $x_2 \ne x_3$, tức là tại một nửa số điểm. Vậy trung bình của $s(f, x)$ là $1 + \frac{1}{2} = \frac{3}{2}$. Vì $s = 2$ và $C = 2$, @eq:dsen-chain cho $\mathrm{bs} = 2$. Với $\mathrm{Maj}_3$, một điểm có tỉ số phiếu $2$ trên $1$ có hai tọa độ nhạy, và một điểm có ba phiếu bằng nhau không có tọa độ nhạy nào. Vậy trung bình là $\frac{6}{8} \cdot 2 = \frac{3}{2}$, và một lần nữa $s = C = 2$ buộc $\mathrm{bs} = 2$.
:::

Hai lỗi hay gặp. Thứ nhất, một khối nhạy không nhất thiết là tối tiểu: với $\mathrm{Maj}_3$ tại $(1, 1, 1)$, khối $[3]$ là khối nhạy và có ba phần tử, nhiều hơn $s = 2$. Cận $|B| \le s(f)$ được chứng minh cho các khối tối tiểu, và nó có thể sai với các khối khác. Thứ hai, $\mathrm{bs}(f, x)$ không phải là số các khối tối tiểu tại $x$, số này có thể lớn hơn: $\mathrm{Maj}_3$ tại $(1, 1, 1)$ có ba khối tối tiểu $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$, nhưng không có hai khối nào trong số đó rời nhau.

Chương trình của chúng ta tìm $\mathrm{bs}(f, x)$ như số lớn nhất các khối tối tiểu rời nhau tại $x$; theo chứng minh ở trên, như vậy là đủ.

::: check chk:dsen-sensitivity

1. Tìm $s(\mathrm{AND}_3, x)$ tại mỗi điểm $x$, và trung bình của các số này.
2. Tìm hai khối nhạy rời nhau của hàm chọn tại $(1, 1, -1)$.
3. Một hàm có $s(f) = 2$ và $\mathrm{bs}(f) = 3$. @eq:dsen-chain nói gì về $C(f)$?
:::
