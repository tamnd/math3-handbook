---
title: "Sắp xếp bằng câu hỏi"
source: content/D13-posets-lattices-matroids/02-linear-extensions/06-lnx-balance.md
source_hash: "181e8d0b"
translator: agent
reviewed_by: ""
---

Ta trở lại với trọng tài của @sec:lnx-opening. Các điều đã biết lập thành một tập sắp thứ tự $P$, và thứ tự thật là một trong các mở rộng tuyến tính của nó. Một câu hỏi hỏi xem $x$ có đứng trước $y$ không. Mục này đo xem một câu hỏi chia các mở rộng tuyến tính tốt đến đâu, và chứng minh một cận dưới cho số câu hỏi.

Chọn một mở rộng tuyến tính $L$ của $P$ một cách ngẫu nhiên đều, sao cho mỗi mở rộng trong $e(P)$ mở rộng có xác suất $1/e(P)$. Mọi xác suất trong mục này đều thuộc loại này.

::: definition def:lnx-balance (Tỉ phần, cặp cân bằng và hằng số cân bằng) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $x \ne y$ là hai phần tử của $P$. *Tỉ phần* $p(x, y)$ là số mở rộng tuyến tính của $P$ đặt $x$ trước $y$, chia cho $e(P)$. Một cặp phần tử không so sánh được $x, y$ là một **cặp cân bằng** (balanced pair) khi $1/3 \le p(x, y) \le 2/3$. **Hằng số cân bằng** của $P$ là
$$ \delta(P) = \max_{x \ne y} \min \bigl( p(x, y), p(y, x) \bigr) , $$
với $\delta(P) = 0$ khi $P$ có ít hơn hai phần tử.
:::

Vì mỗi mở rộng tuyến tính đặt $x$ trước $y$ hoặc $y$ trước $x$, ta có $p(x, y) + p(y, x) = 1$. Vậy giá trị nhỏ nhất trong định nghĩa nhiều nhất là $1/2$, và $0 \le \delta(P) \le 1/2$. Nếu $x < y$, thì $p(x, y) = 1$ và $p(y, x) = 0$, nên các cặp so sánh được không góp gì vào giá trị lớn nhất. Nếu $x$ và $y$ không so sánh được, thì $0 < p(x, y) < 1$ theo @prop:lnx-szpilrajn, áp dụng cho cả hai thứ tự của cặp. Vậy $\delta(P) = 0$ khi và chỉ khi $P$ là một xích. Một cặp là cân bằng khi và chỉ khi $\min(p(x, y), p(y, x)) \ge 1/3$, nên $P$ có một cặp cân bằng khi và chỉ khi $\delta(P) \ge 1/3$.

::: example ex:lnx-shares (Tỉ phần của các tập sắp thứ tự nhỏ)
Với $2 + 1$, trong đó $a < b$, các mở rộng là $c a b$, $a c b$ và $a b c$. Vậy $p(a, c) = 2/3$ và $p(c, b) = 2/3$. Cả hai cặp không so sánh được đều cân bằng, và $\delta(2 + 1) = 1/3$.

Với $2 + 2$, trong đó $a < b$ và $c < d$, ánh xạ đổi $a$ với $c$ và $b$ với $d$ là một tự đẳng cấu của tập sắp thứ tự. Nó biến mỗi mở rộng đặt $a$ trước $c$ thành một mở rộng đặt $c$ trước $a$. Vậy $p(a, c) = 1/2$, và $\delta(2 + 2) = 1/2$. Một phản xích có ít nhất hai phần tử có $\delta = 1/2$ vì cùng lý do đó.
:::

Chương trình tính $\delta(P)$ cho mọi tập sắp thứ tự có nhiều nhất năm phần tử, bằng bảng của @alg:lnx-count. Với các tập sắp thứ tự có bốn phần tử không phải là xích, các giá trị là $1/3$, $2/5$ và $1/2$. Với năm phần tử, các giá trị là
$$ \tfrac{1}{3}, \quad \tfrac{4}{11}, \quad \tfrac{3}{8}, \quad \tfrac{2}{5}, \quad \tfrac{3}{7}, \quad \tfrac{4}{9}, \quad \tfrac{7}{15}, \quad \tfrac{1}{2} . $$
Không có giá trị nào nhỏ hơn $1/3$. Để tính một tỉ phần, chương trình đếm các mở rộng tuyến tính đặt $x$ trước $y$. Đó là các mở rộng tuyến tính của tập sắp thứ tự $Q$ trong chứng minh của @prop:lnx-szpilrajn:

```go file=examples/D13/linext/linext.go region=share
q, _ := New(p.N, func(u, v int) bool {
    return p.Less(u, v) || (u == x || p.Less(u, x)) && (v == y || p.Less(y, v))
})
return q.Count()
```

Vì sao chúng như nhau? Theo chứng minh đó, mỗi mở rộng tuyến tính của $Q$ là một mở rộng tuyến tính của $P$ đặt $x$ trước $y$. Ngược lại, cho $L$ là một mở rộng tuyến tính của $P$ đặt $x$ trước $y$, và cho $u \le x$ và $y \le v$. Khi đó $L$ đặt $u$ không muộn hơn $x$, đặt $x$ trước $y$, và đặt $y$ không muộn hơn $v$. Vậy $L$ tôn trọng mỗi quan hệ của $Q$.

Điều này cũng mô tả trò chơi với trọng tài. Sau câu trả lời “$x$ trước $y$”, các thứ tự có thể xảy ra là các mở rộng tuyến tính của $Q$, và $Q$ lại là một tập sắp thứ tự. Vậy sau mỗi câu trả lời, các điều đã biết lập thành một tập sắp thứ tự, và trò chơi tiếp tục với tập sắp thứ tự đó.

::: proposition prop:lnx-information (Cận thông tin) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Mỗi chiến lược đặt câu hỏi để tìm một mở rộng tuyến tính chưa biết của $P$ đều hỏi ít nhất $\log_2 e(P)$ câu hỏi với một mở rộng tuyến tính nào đó.
:::

::: proof
Một chiến lược là một [[decision-tree|cây quyết định]]. Gốc của nó là câu hỏi đầu tiên, và mỗi câu trả lời dẫn tới câu hỏi tiếp theo hoặc tới một lá, nơi chiến lược nêu tên mở rộng tuyến tính. Gọi $d$ là số câu hỏi lớn nhất trên một đường đi từ gốc tới một lá. Một cây nhị phân trong đó mỗi đường đi có nhiều nhất $d$ câu hỏi có nhiều nhất $2^d$ lá. Hai mở rộng tuyến tính khác nhau không thể kết thúc tại cùng một lá, vì chiến lược chỉ nêu tên một mở rộng ở đó. Vậy $e(P) \le 2^d$, và $d \ge \log_2 e(P)$.
:::

Với một phản xích có $n$ phần tử, đây là cận cổ điển $\log_2 n!$ cho việc sắp xếp bằng phép so sánh. Với $2 + 1$, cận cho ít nhất $\log_2 3 \approx 1.58$ câu hỏi, tức là ít nhất hai câu hỏi, như trong @sec:lnx-opening.

Một cặp cân bằng cho một câu hỏi tốt: mỗi câu trả lời để lại nhiều nhất hai phần ba số mở rộng tuyến tính. Một cặp có tỉ phần gần $0$ hoặc gần $1$ là một câu hỏi tồi, vì một câu trả lời để lại gần như toàn bộ các mở rộng. Câu hỏi đặt ra là liệu một cặp tốt có luôn tồn tại hay không.

Để tìm các ứng viên, ta xét các vị trí trung bình. Với $x \in P$, gọi
$$ \overline{r}(x) = \frac{1}{e(P)} \sum_{L} r_L(x) $$
là vị trí trung bình của $x$, trong đó tổng lấy theo mọi mở rộng tuyến tính $L$ của $P$. Với $2 + 1$, các vị trí của $a$ trong $c a b$, $a c b$ và $a b c$ là $2, 1, 1$, nên $\overline{r}(a) = 4/3$. Tương tự, $\overline{r}(b) = 8/3$ và $\overline{r}(c) = 2$.

::: proposition prop:lnx-average-heights (Hai vị trí trung bình gần nhau) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn không phải là xích. Khi đó $P$ có hai phần tử không so sánh được $x$ và $y$ với $\lvert \overline{r}(x) - \overline{r}(y) \rvert < 1$.
:::

::: proof
Nếu $x < y$, thì $r_L(y) \ge r_L(x) + 1$ trong mỗi mở rộng tuyến tính $L$, nên $\overline{r}(y) - \overline{r}(x) \ge 1$. Giả sử thêm rằng mỗi cặp không so sánh được cũng có hai vị trí trung bình cách nhau ít nhất $1$. Ta chỉ ra rằng $P$ là một xích.

Với giả sử này, các vị trí trung bình của hai phần tử khác nhau bất kỳ chênh nhau ít nhất $1$. Sắp các phần tử thành $x_1, \dots, x_n$ với $\overline{r}(x_1) < \dots < \overline{r}(x_n)$. Mỗi vị trí nằm giữa $1$ và $n$, nên mỗi giá trị trung bình cũng vậy. Vậy $\overline{r}(x_i) \ge \overline{r}(x_1) + (i - 1) \ge i$, và $\overline{r}(x_i) \le \overline{r}(x_n) - (n - i) \le i$. Do đó $\overline{r}(x_i) = i$ với mọi $i$.

Bây giờ ta chỉ ra bằng phép quy nạp theo $i$ rằng mỗi mở rộng tuyến tính đặt $x_i$ ở vị trí $i$. Giả sử điều này đúng với $x_1, \dots, x_{i-1}$. Khi đó các vị trí $1, \dots, i - 1$ đã bị chiếm, nên $r_L(x_i) \ge i$ trong mỗi $L$. Trung bình của các vị trí này là $i$, nên mỗi vị trí đều bằng $i$. Do đó mọi mở rộng tuyến tính là cùng một danh sách $x_1, \dots, x_n$, và $e(P) = 1$. Theo @cor:lnx-intersection, $P$ là một xích.
:::

Với $2 + 1$, cả hai cặp không so sánh được $a, c$ và $c, b$ đều có hai vị trí trung bình cách nhau $2/3$. Hai vị trí trung bình gần nhau không chứng minh được rằng cặp đó cân bằng. Nhưng chúng cho một cận của một tỉ phần: nếu $\overline{r}(x) \le \overline{r}(y)$, thì $p(x, y) \ge 1/e$. Cận này không nói gì về $p(y, x)$: với $2 + 1$, ta có $p(b, c) = 1/3 < 1/e$. Khi $\overline{r}(x) = \overline{r}(y)$, cả hai tỉ phần đều ít nhất là $1/e > 1/3$, nên cặp đó cân bằng. J. Kahn và N. Linial chứng minh cận này bằng thể tích năm 1991 và phát biểu nó cho các cặp có vị trí trung bình bằng nhau [@kahnlinial1991]. Bản thảo [@aireschanpakpanova2026, Lemma 2.1] nhận xét rằng chứng minh của họ bao hàm trường hợp tổng quát. @exr:lnx-centroid chứng minh cận này bằng một bất đẳng thức của B. Grünbaum về các vật lồi.

::: check chk:lnx-balance

1. Cho $P$ chỉ có các quan hệ $a < c$, $b < c$ và $b < d$. Các mở rộng tuyến tính của nó là $a b c d$, $a b d c$, $b a c d$, $b a d c$ và $b d a c$. Tính $p(x, y)$ cho mỗi cặp không so sánh được, và tính $\delta(P)$.
2. Với cùng tập sắp thứ tự đó, tính bốn vị trí trung bình. Những cặp không so sánh được nào có hai vị trí trung bình cách nhau ít hơn $1$?
3. Chỉ ra rằng, trong trường hợp xấu nhất, mỗi phương pháp cần ít nhất $5$ phép so sánh để sắp xếp bốn số khác nhau. Dùng @prop:lnx-information.
:::
