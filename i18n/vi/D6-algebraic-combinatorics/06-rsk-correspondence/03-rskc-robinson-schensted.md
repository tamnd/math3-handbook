---
title: "Từ và cặp bảng Young"
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/03-rskc-robinson-schensted.md
source_hash: "25cc2403"
translator: agent
reviewed_by: ""
---

Một từ là một dãy hữu hạn $w = w_1 w_2 \cdots w_n$ gồm các số nguyên dương, gọi là các chữ của $w$. Một hoán vị $w \in S_n$ là một từ trong đó mỗi số $1, \dots, n$ xuất hiện đúng một lần. Mục này chèn lần lượt từng chữ của một từ, và ghi lại sự lớn lên của bảng Young trong một bảng Young thứ hai.

## Hai bảng Young của một từ

::: definition def:rskc-pq (Bảng chèn và bảng ghi) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $w = w_1 \cdots w_n$ là một từ. *Bảng chèn* của nó là

$$ P(w) = \bigl( \cdots \bigl( (\varnothing \leftarrow w_1) \leftarrow w_2 \bigr) \cdots \bigr) \leftarrow w_n . $$

**Bảng ghi** $Q(w)$ của nó có cùng hình dạng với $P(w)$. Số của nó trong một ô là $k$ nếu phép chèn $w_k$ đã tạo ra ô này.
:::

Theo @prop:rskc-insertion, $P(w)$ là một bảng Young nửa chuẩn, và các số của nó là các chữ của $w$. Các hình dạng của các bảng Young $P(w_1 \cdots w_k)$ với $k = 0, 1, \dots, n$ lớn thêm một ô ở mỗi bước, và mỗi ô mới là một góc của hình dạng mới. Vậy chúng tạo thành một xích $\varnothing = \lambda^0 \subset \lambda^1 \subset \dots \subset \lambda^n$ trong dàn Young (@def:ptab-young-lattice). $Q(w)$ là bảng Young chuẩn của xích này trong @prop:ptab-chains: số $k$ nằm ở ô của $\lambda^k$ không thuộc $\lambda^{k-1}$. Nói riêng, $Q(w)$ là một bảng Young chuẩn có $n$ ô.

@fig:rskc-pairs cho các cặp của sáu hoán vị trong $S_3$. Trong trò chơi của @sec:rskc-opening, $w = 3\,1\,4\,1\,5\,9\,2\,6$, với $P(w) = 1\,1\,2\,6 \mid 3\,4\,5\,9$ và $Q(w) = 1\,3\,5\,6 \mid 2\,4\,7\,8$.

## Song ánh

::: theorem thm:rskc-robinson-schensted (Tương ứng Robinson-Schensted) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $n \ge 0$.

1. Ánh xạ $w \mapsto (P(w), Q(w))$ là một song ánh từ tập các từ có độ dài $n$ lên tập các cặp $(P, Q)$ cùng hình dạng có $n$ ô. Ở đây $P$ là một bảng Young nửa chuẩn và $Q$ là một bảng Young chuẩn.
2. Nó biến $S_n$ lên tập các cặp $(P, Q)$ gồm hai bảng Young chuẩn cùng hình dạng có $n$ ô.

Song ánh ở phần 2 là **tương ứng Robinson-Schensted**.
:::

::: proof
Phần 1, bằng quy nạp theo $n$. Với $n = 0$, cả hai tập đều có một phần tử: từ rỗng và cặp hai bảng Young rỗng. Cho $n \ge 1$. Ta cho các cặp $(P, Q)$ có $n$ ô ứng với các bộ ba $(P', Q', x)$. Trong một bộ ba, $(P', Q')$ là một cặp có $n - 1$ ô và $x$ là một số nguyên dương.

Bắt đầu với $(P', Q', x)$. Đặt $P = P' \leftarrow x$ và gọi $c$ là ô mới. Gọi $Q$ là $Q'$ thêm số $n$ ở ô $c$. Ô $c$ là một góc của hình dạng của $P$ theo @prop:rskc-insertion. Ngoài ra $n$ lớn hơn mọi số của $Q'$. Vậy $Q$ là một bảng Young chuẩn. Ngược lại, bắt đầu với $(P, Q)$. Số $n$ của $Q$ là số lớn nhất của nó, nên không có số nào của $Q$ nằm bên phải nó hoặc bên dưới nó. Do đó ô $c$ của nó là một góc. Phép đẩy ngược từ $c$ cho $P'$ và $x$, và $Q'$ là $Q$ bỏ đi ô $c$. Theo phần 3 của @prop:rskc-insertion, hai ánh xạ này là ánh xạ ngược của nhau.

Theo định nghĩa, $P(w) = P(w_1 \cdots w_{n-1}) \leftarrow w_n$, và $Q(w)$ là $Q(w_1 \cdots w_{n-1})$ thêm số $n$ ở ô mới. Vậy ánh xạ $w \mapsto (P(w), Q(w))$ là hợp của ba song ánh. Song ánh thứ nhất biến $w$ thành cặp $(w_1 \cdots w_{n-1}, w_n)$. Song ánh thứ hai áp dụng giả thiết quy nạp cho thành phần thứ nhất, và song ánh thứ ba là phép cho ứng ở trên.

Phần 2. Các số của $P(w)$ là các chữ của $w$. Vậy $w$ là một hoán vị của $1, \dots, n$ khi và chỉ khi mỗi số $1, \dots, n$ xuất hiện đúng một lần trong $P(w)$. Với một bảng Young nửa chuẩn có $n$ ô, điều này đúng khi và chỉ khi bảng đó là bảng Young chuẩn.
:::

Để tìm ánh xạ ngược, ta lặp lại phép đẩy ngược từ ô chứa số lớn nhất của $Q$. Lấy $P = 1\,3 \mid 2$ và $Q = 1\,2 \mid 3$. Số $3$ của $Q$ nằm ở ô $(2, 1)$. Phép đẩy ngược lấy $2$ ra khỏi ô này, và $2$ chiếm chỗ của $1$ ở hàng $1$. Vậy $w_3 = 1$, và ta tiếp tục với $P = 2\,3$ và $Q = 1\,2$. Bây giờ số $2$ của $Q$ nằm ở ô $(1, 2)$, nên $w_2 = 3$, và phần còn lại là $w_1 = 2$. Vậy $w = 2\,3\,1$, như trong @fig:rskc-pairs.

Đếm hai vế của phần 2. Số các bảng Young chuẩn có hình dạng $\lambda$ là $f^\lambda$, nên

$$ \sum_{\lambda \vdash n} (f^\lambda)^2 = n! . $$ {#eq:rskc-sum-squares}

Đây lại là @cor:ptab-sum-squares, bây giờ với một chứng minh bằng song ánh. Phần 1 với các chữ $1, \dots, m$ đếm các từ theo cách tương tự. Theo @def:schf-schur, số các bảng Young nửa chuẩn có hình dạng $\lambda$ với các số không quá $m$ là $s_\lambda(1, \dots, 1)$, với $m$ số $1$. Vậy $m^n = \sum_{\lambda \vdash n} f^\lambda s_\lambda(1, \dots, 1)$.

## Hàng thứ nhất

Hàng thứ nhất của $P(w)$ ngắn khi các chữ của $w$ thường đi xuống. Định lý tiếp theo làm cho điều này chính xác. Một *dãy con không giảm* của $w$ là một dãy $w_{i_1} \le w_{i_2} \le \dots \le w_{i_k}$ với $i_1 < i_2 < \dots < i_k$, và $k$ là độ dài của nó.

::: theorem thm:rskc-schensted (Định lý Schensted) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $w$ là một từ. Độ dài của hàng thứ nhất của $P(w)$ bằng độ dài lớn nhất của một dãy con không giảm của $w$. Nói riêng, với $w \in S_n$, nó bằng độ dài lớn nhất của một dãy con tăng của $w$.
:::

::: proof
Cho $1 \le s \le n$. Gọi $h(s)$ là độ dài lớn nhất của một dãy con không giảm của $w$ kết thúc bằng chữ $w_s$ tại chỗ $s$. Đặt $P_t = P(w_1 \cdots w_t)$. Ta chứng minh khẳng định sau bằng quy nạp theo $t$. Hàng thứ nhất của $P_t$ có độ dài $L_t = \max \{ h(s) : s \le t \}$. Với mỗi $j \le L_t$, số $P_t(1, j)$ của nó bằng $w_s$, trong đó $s$ là chỗ cuối cùng $s \le t$ sao cho $h(s) = j$.

Với $t = 0$, hàng thứ nhất rỗng và không có gì để chứng minh. Cho $t \ge 1$, đặt $x = w_t$, và đặt $m = \max \{ h(s) : s < t, \ w_s \le x \}$, với $m = 0$ nếu không có $s$ nào như vậy. Khi đó $h(t) = m + 1$. Hàng thứ nhất của $P_{t-1}$ không giảm, nên các số không quá $x$ của nó tạo thành một đoạn đầu, ở các cột $1, \dots, m'$. Chữ $x$ được đặt vào cột $m' + 1$ của hàng $1$. Ta chỉ ra rằng $m' = m$.

Thứ nhất, $m' \ge m$. Cho $m \ge 1$ và lấy $s < t$ sao cho $w_s \le x$ và $h(s) = m$. Gọi $s'$ là chỗ cuối cùng trước $t$ sao cho $h(s') = m$, khi đó $P_{t-1}(1, m) = w_{s'}$ theo khẳng định với $t - 1$. Nếu $s' > s$, thì $w_{s'} < w_s$, vì nếu không thì $w_s \le w_{s'}$ sẽ cho $h(s') \ge m + 1$. Vậy $P_{t-1}(1, m) = w_{s'} \le w_s \le x$, và cột $m$ nằm trong đoạn đầu. Thứ hai, $m' \le m$. Nếu $m' \ge 1$, thì $P_{t-1}(1, m') = w_s$ với một chỗ $s < t$ sao cho $h(s) = m'$ và $w_s \le x$. Theo định nghĩa của $m$, $m' \le m$.

Vậy $x$ được đặt vào cột $m + 1 = h(t)$ của hàng $1$. Nó thay số ở đó, hoặc được đặt vào cuối hàng nếu $m = L_{t-1}$. Các số khác của hàng $1$ không thay đổi. Sau bước này, $P_t(1, h(t)) = w_t$, và $t$ là chỗ cuối cùng đến $t$ có giá trị này của $h$. Với mọi $j$ khác, chỗ cuối cùng có $h = j$ vẫn như trước. Điều này chứng minh khẳng định với $t$. Với $t = n$, khẳng định cho định lý.
:::

Với các lá bài của @sec:rskc-opening, các số $h(1), \dots, h(8)$ là $1, 1, 2, 2, 3, 4, 3, 4$. Các chỗ cuối cùng có $h = 1, 2, 3, 4$ là $2, 4, 7, 8$. Các chữ ở đó, $1, 1, 2, 6$, là hàng thứ nhất của $P(w)$, như khẳng định trong chứng minh đã nói. Với một hoán vị, phép chèn vào hàng $1$ chính là thuật toán sắp xếp patience của D1 (@alg:patience-sorting). Một lá bài được đặt lên chồng ngoài cùng bên trái có lá trên cùng lớn hơn nó. Các lá trên cùng của các chồng là các số của hàng $1$. Số hàng của $P(w)$ bằng độ dài lớn nhất của một dãy con giảm ngặt. @thm:rskc-greene chứng minh điều này như trường hợp $k = 1$ của phần thứ hai của nó.

## Điểm giảm

Bảng ghi nhìn thấy các điểm giảm của từ. Một điểm giảm của $w$ là một chỗ $i$ sao cho $w_i > w_{i+1}$ (@def:pst-descent). Một điểm giảm của một bảng Young chuẩn $Q$ là một số $j$ sao cho $j + 1$ nằm ở một hàng thấp hơn hàng của $j$ (@def:qsym-tableau-descent).

::: proposition prop:rskc-descents (Điểm giảm chuyển sang bảng ghi) {lean="none: Mathlib không có phép chèn theo hàng"}
Với mọi từ $w$ có độ dài $n$, $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$. Do đó $\operatorname{maj}(w) = \operatorname{maj}(Q(w))$, và

$$ \sum_{w \in S_n} q^{\operatorname{maj}(w)} = \sum_{\lambda \vdash n} f^\lambda \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{maj}(T)} , \qquad h_1^n = \sum_{\lambda \vdash n} f^\lambda s_\lambda . $$ {#eq:rskc-h1n}
:::

::: proof
Cho $1 \le i < n$ và $T = P(w_1 \cdots w_{i-1})$. Các số $i$ và $i + 1$ của $Q(w)$ nằm ở các ô mới của $T \leftarrow w_i$ và của $(T \leftarrow w_i) \leftarrow w_{i+1}$. Nếu $w_i \le w_{i+1}$, phần 1 của @lem:rskc-row-bumping đặt $i + 1$ cao hơn $i$ hoặc cùng hàng với $i$, nên $i$ không là điểm giảm của $Q(w)$. Nếu $w_i > w_{i+1}$, phần 2 đặt $i + 1$ thấp hơn hẳn $i$, nên $i$ là một điểm giảm của $Q(w)$. Điều này chứng minh $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$, và trong cả hai trường hợp, chỉ số chính là tổng các điểm giảm (@def:pst-major-index).

Theo @thm:rskc-robinson-schensted, với mỗi $T \in \operatorname{SYT}(\lambda)$, có đúng $f^\lambda$ hoán vị sao cho $Q(w) = T$, mỗi hoán vị ứng với một cách chọn $P(w)$. Điều này cho công thức thứ nhất. Với công thức thứ hai, @eq:qsym-h1n cho $h_1^n = \sum_{w \in S_n} F_{n, \operatorname{Des}(w)}$. Thay $\operatorname{Des}(w)$ bằng $\operatorname{Des}(Q(w))$ và nhóm các $w$ theo cặp của chúng. Khi đó

$$ h_1^n = \sum_{\lambda \vdash n} f^\lambda \sum_{T \in \operatorname{SYT}(\lambda)} F_{n, \operatorname{Des}(T)} = \sum_{\lambda \vdash n} f^\lambda s_\lambda $$

theo @eq:qsym-schur.
:::

Với các lá bài của @sec:rskc-opening, $\operatorname{Des}(3\,1\,4\,1\,5\,9\,2\,6) = \{1, 3, 6\}$. Trong $Q(w) = 1\,3\,5\,6 \mid 2\,4\,7\,8$, các số $2$, $4$ và $7$ nằm ở hàng $2$, thấp hơn $1$, $3$ và $6$, nên cũng có $\operatorname{Des}(Q(w)) = \{1, 3, 6\}$. Chương trình kiểm thử của chúng tôi đã kiểm tra $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$ với mọi hoán vị có $n \le 7$. Nó cũng kiểm tra rằng trên $S_n$ với $n \le 7$, $\operatorname{maj}(w)$ có phân phối $[n]!$ của @sec:qsym-major-index.

::: check chk:rskc-robinson-schensted
1. Tính $P(w)$ và $Q(w)$ với $w = 4\,1\,3\,2$.
2. Kiểm tra $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$ với từ ở câu 1.
3. Tìm hoán vị $w \in S_3$ sao cho $P(w) = 1\,2 \mid 3$ và $Q(w) = 1\,3 \mid 2$ bằng phép đẩy ngược.
:::
