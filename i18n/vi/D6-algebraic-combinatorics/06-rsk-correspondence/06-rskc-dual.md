---
title: Phép chèn đối ngẫu
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/06-rskc-dual.md
source_hash: 078bba6a
translator: agent
reviewed_by: ""
---

Hãy đổi một từ trong luật chơi. Bây giờ một chữ thay thế số ngoài cùng bên trái của hàng mà *lớn hơn hoặc bằng* chữ đó, thay vì số ngoài cùng bên trái lớn hơn chữ đó. Khi đó các chữ bằng nhau không còn đứng cạnh nhau trong một hàng được nữa, và thay vào đó chúng xếp chồng lên nhau trong một cột. Phép chèn đối ngẫu này làm việc với các ma trận có các phần tử $0$ và $1$, và phép đếm của nó cho đẳng thức Cauchy đối ngẫu của Chương 4.

## Quy tắc đối ngẫu

Một *bảng ngặt theo hàng* có hình dạng $\lambda$ là một cách điền các số nguyên dương vào sơ đồ của $\lambda$, sao cho các số tăng ngặt dọc theo mỗi hàng và không giảm khi đi xuống mỗi cột. Vậy $P$ là bảng ngặt theo hàng khi và chỉ khi bảng chuyển vị $P^{\mathsf{T}}$ của nó, có hình dạng $\lambda'$, là một bảng Young nửa chuẩn. *Phép chèn đối ngẫu theo hàng* $T \Leftarrow x$ của một chữ $x$ vào một bảng ngặt theo hàng $T$ làm theo @def:rskc-row-insertion, với một thay đổi. Ở bước $r$, chữ $x_r$ tìm số ngoài cùng bên trái của hàng $r$ mà *lớn hơn hoặc bằng* $x_r$. Nếu không có số như vậy, $x_r$ vào một ô mới ở cuối hàng $r$. Nếu có, nó chiếm chỗ của số $T(r, c_r)$ này, và $x_{r+1} = T(r, c_r)$ đi tiếp xuống hàng $r + 1$. Chương trình của chúng tôi thực hiện cả hai phép chèn bằng cùng một vòng lặp (@sec:rskc-insertion). *Phép đẩy ngược đối ngẫu* từ một góc $(s, d)$ bỏ ô đó đi và bắt đầu với số $y_s$ của nó. Với $r = s - 1, \dots, 1$, chữ $y_{r+1}$ chiếm chỗ của số $y_r$ ngoài cùng bên phải của hàng $r$ mà *không quá* $y_{r+1}$. Kết quả là bảng mới và chữ $y_1$.

Lấy bảng ngặt theo hàng có các hàng $1\,2 \mid 1\,3$ và chèn $2$. Ở hàng $1$, số ngoài cùng bên trái lớn hơn hoặc bằng $2$ chính là số $2$. Chữ $2$ mới chiếm chỗ của nó, và số $2$ cũ đi xuống hàng $2$. Ở đó nó thay thế $3$, và $3$ bắt đầu hàng $3$. Vậy $(1\,2 \mid 1\,3) \Leftarrow 2$ có các hàng $1\,2 \mid 1\,2 \mid 3$. Hai chữ $2$ bây giờ đứng trong một cột.

::: lemma lem:rskc-dual-insertion (Phép chèn đối ngẫu) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $T$ là một bảng ngặt theo hàng có hình dạng $\lambda$, và cho $x$ là một số nguyên dương.

1. Đường đẩy của $x$ đi sang trái hoặc giữ nguyên cột khi đi xuống. $T \Leftarrow x$ là một bảng ngặt theo hàng, hình dạng của nó là $\lambda$ thêm một ô, và ô mới là một góc.
2. Gọi $c$ là ô mới của $T \Leftarrow x$. Ánh xạ $(T, x) \mapsto (T \Leftarrow x, c)$ là một song ánh lên tập các cặp gồm một bảng ngặt theo hàng có ít nhất một ô và một góc của nó. Ánh xạ ngược là phép đẩy ngược đối ngẫu.
3. Gọi $c = (r, j)$ là ô mới của $T \Leftarrow x$, và gọi $c' = (r', j')$ là ô mới của $(T \Leftarrow x) \Leftarrow y$. Nếu $x < y$, thì $j' > j$ và $r' \le r$. Nếu $x \ge y$, thì $r' > r$ và $j' \le j$.
:::

::: proof
Các chứng minh của @prop:rskc-insertion và @lem:rskc-row-bumping vẫn đúng với các thay đổi sau trong các bất đẳng thức. Gọi $x_1 = x, x_2, \dots$ là các chữ di chuyển và $(r, c_r)$ là đường đẩy, với ô mới $(s, c_s)$. Bây giờ $x_{r+1} = T(r, c_r) \ge x_r$.

Phần 1. Nếu $T$ có ô $(r + 1, c_r)$, số của ô đó lớn hơn hoặc bằng $T(r, c_r) = x_{r+1}$, vì các cột không giảm. Nếu $T$ không có ô này, hàng $r + 1$ có ít hơn $c_r$ ô. Trong cả hai trường hợp, $c_{r+1} \le c_r$. Các hàng vẫn tăng ngặt. Số ở bên trái $(r, c_r)$ nhỏ hơn $x_r$ do cách chọn $c_r$. Các số ở bên phải nó lớn hơn $T(r, c_r) \ge x_r$. Các cột vẫn không giảm. Phía trên ô $(r, c_r)$, số bây giờ là $x_{r-1} \le x_r$ nếu $c_{r-1} = c_r$. Nếu $c_{r-1} > c_r$, số đó là $T(r - 1, c_r) < x_{r-1} \le x_r$. Phía dưới $(r, c_r)$, số là số cũ, lớn hơn hoặc bằng $x_{r+1} \ge x_r$, hoặc là số mới $x_{r+1} \ge x_r$. Ô mới là một góc theo lập luận của @prop:rskc-insertion, lập luận này chỉ dùng phần 1.

Phần 2. Phép đẩy ngược đối ngẫu được xác định: nếu $y_{r+1}$ đến từ ô $(r + 1, d_{r+1})$, thì $U(r, d_{r+1}) \le y_{r+1}$. Vậy số ngoài cùng bên phải của hàng $r$ mà không quá $y_{r+1}$ nằm ở một cột $d_r \ge d_{r+1}$. Nó làm ngược lại phép chèn. Đặt $U = T \Leftarrow x$ và lấy $r < s$. Ở hàng $r$ của $U$, các số ở bên trái $c_r$ nhỏ hơn $x_r$, và $U(r, c_r) = x_r \le x_{r+1}$. Các số ở bên phải $c_r$ lớn hơn $x_{r+1}$. Vậy số ngoài cùng bên phải không quá $x_{r+1}$ là $x_r$ ở ô $(r, c_r)$. Phép chèn làm ngược lại nó: giả sử $T'$ và $y_1$ nhận được từ $(U, c)$ với đường đẩy $(r, d_r)$. Trong $T'$, chữ $y_{r+1}$ nằm ở $(r, d_r)$. Số ở bên trái nó nhỏ hơn $y_r \le y_{r+1}$, và số ở bên phải nó lớn hơn $y_{r+1}$. Nếu $d_{r+1} = d_r$, số ở phía dưới là $y_{r+2} \ge y_{r+1}$, hoặc ô đó đã bị bỏ đi khi $r + 1 = s$. Nếu $d_{r+1} < d_r$ và $r + 1 < s$, số đó là $U(r + 1, d_r) > U(r + 1, d_{r+1}) = y_{r+1}$, nếu ô này có. Nếu $r + 1 = s$ và $d_s < d_r$, không có ô nào ở phía dưới, vì $c$ là ô cuối của hàng của nó. Số ở phía trên là $y_r \le y_{r+1}$ nếu $d_{r-1} = d_r$. Nếu $d_{r-1} > d_r$, số đó là $U(r - 1, d_r) \le U(r, d_r) = y_r$. Vậy $T'$ là bảng ngặt theo hàng. Chèn $y_1$ vào $T'$. Ở hàng $r < s$, các số ở bên trái $d_r$ nhỏ hơn $y_r$, và số ở cột $d_r$ là $y_{r+1} \ge y_r$. Vậy $y_r$ đẩy $y_{r+1}$ ra. Ở hàng $s$, mọi số đều nhỏ hơn $y_s$, nên $y_s$ vào ô $c$.

Phần 3. Đặt $U = T \Leftarrow x$, và gọi $y_1 = y, y_2, \dots$ và $(k, e_k)$ là các chữ và đường đẩy của phép chèn $y$ vào $U$. Ở hàng $k \le r$ của $U$, các số ở các cột $1, \dots, c_k$ không quá $x_k$. Giả sử $x < y$. Ta chỉ ra $y_k > x_k$ và $e_k > c_k$ với mỗi hàng $k \le r$ mà đường đẩy của $y$ đến được. Nếu $y_k > x_k$, thì $e_k > c_k$. Với $k = r$, chữ $y_r$ vào cuối hàng $r$. Với $k < r$, một chữ bị đẩy ra là $y_{k+1} = T(k, e_k) > T(k, c_k) = x_{k+1}$, vì hàng $k$ của $T$ tăng ngặt. Vậy $r' \le r$ và $j' = e_{r'} > c_{r'} \ge c_r = j$. Giả sử $x \ge y$. Ta chỉ ra $y_k \le x_k$, $e_k \le c_k$, và $y_k$ đẩy một chữ ra, với mỗi $k \le r$. Nếu $y_k \le x_k$, thì $U(k, c_k) = x_k \ge y_k$, nên $e_k \le c_k$. Nếu $k < r$, chữ bị đẩy ra là $y_{k+1} = U(k, e_k) \le U(k, c_k) = x_k \le x_{k+1}$. Vậy đường đẩy của $y$ đi qua hàng $r$ và kết thúc ở một hàng $r' > r$, và $j' \le e_r \le c_r = j$ theo phần 1.
:::

Vậy một dãy chữ tăng ngặt tạo ra các ô mới, ô sau nằm hẳn về bên phải ô trước, và các ô này tạo thành một dải ngang. Một dãy chữ không tăng tạo ra các ô mới, ô sau nằm thấp hơn hẳn ô trước, và các ô này tạo thành một dải dọc. Hai trường hợp của phần 3 là hai trường hợp của @lem:rskc-row-bumping, trong đó trường hợp các chữ bằng nhau được chuyển sang phía bên kia. Chương trình kiểm thử của chúng tôi đã kiểm tra phần 3 với mọi bảng ngặt theo hàng có không quá $5$ ô và các số không quá $4$, và với mọi chữ $x, y \le 5$.

## Các ma trận có các phần tử 0 và 1

Cho $A$ là một ma trận có các phần tử $0$ và $1$, với hữu hạn phần tử $1$. Bảng hai dòng của nó được định nghĩa như trong @sec:rskc-rsk. Bây giờ không có cột nào xuất hiện hai lần, nên các số ở dưới nằm dưới các số ở trên bằng nhau thì tăng ngặt. Chèn dòng dưới bằng phép chèn đối ngẫu theo hàng và ghi lại dòng trên, như trong @sec:rskc-rsk. Ta được một cặp $(P, Q)$.

::: theorem thm:rskc-dual (Tương ứng RSK đối ngẫu) {lean="none: Mathlib không có phép chèn theo hàng"}
Xét các ma trận có các phần tử $0$ và $1$ với hữu hạn phần tử $1$. Ánh xạ $A \mapsto (P, Q)$ là một song ánh từ tập các ma trận này lên tập các cặp $(P, Q)$ cùng hình dạng, trong đó $P$ là bảng ngặt theo hàng và $Q$ là bảng Young nửa chuẩn. Số các số $j$ trong $P$ là tổng theo cột $c_j$ của $A$. Số các số $i$ trong $Q$ là tổng theo hàng $r_i$.

Song ánh này là **tương ứng RSK đối ngẫu**.
:::

::: proof
Ta làm theo bốn bước của chứng minh @thm:rskc-rsk. @lem:rskc-dual-insertion thay cho @prop:rskc-insertion và @lem:rskc-row-bumping.

Bước 1. $P$ là bảng ngặt theo hàng theo phần 1 của @lem:rskc-dual-insertion, và số lần xuất hiện của các số là như đã phát biểu. Các cột có số ở trên bằng $i$ có các số ở dưới tăng ngặt. Theo phần 3 của bổ đề, các ô mới của chúng nằm hẳn về bên phải nhau, ô sau bên phải ô trước. Vậy chúng tạo thành một dải ngang, và $Q$ là bảng Young nửa chuẩn theo @lem:ptab-strips.

Bước 2. Ánh xạ $\Phi$ lấy ô $c$ ngoài cùng bên phải chứa số lớn nhất $i$ của $Q$. Ô này là một góc, như trước. Phép đẩy ngược đối ngẫu từ $c$ trong $P$ cho $P'$ và một chữ $j$, và $\Phi$ tách ra cột $(i, j)$.

Bước 3. $\Phi$ làm ngược lại phép chèn cuối cùng, theo phần 2 của bổ đề và lập luận của @thm:rskc-rsk.

Bước 4. Giả sử $\Phi(P, Q)$ tách ra $(i, j)$ với ô $c$, và bước tiếp theo tách ra $(i', j')$ với ô $c'$. Khi đó $i' \le i$. Nếu $i' = i$, thì $c'$ nằm hẳn về bên trái $c$ và thấp hơn $c$ hoặc cùng hàng với $c$, như trong chứng minh của @thm:rskc-rsk. Nếu $j' \ge j$, phần 3 của bổ đề đặt $c$ thấp hơn hẳn $c'$, điều này sai. Vậy $j' < j$. Do đó các cột được tách ra theo thứ tự từ điển, và không có cột nào xuất hiện hai lần. Chúng tạo thành bảng hai dòng của một ma trận có các phần tử $0$ và $1$, và cặp của ma trận này là $(P, Q)$, bằng quy nạp theo số ô.
:::

Với ma trận $A$ của @fig:rskc-array, có các hàng $1\;0\;1$, $1\;1\;0$ và $0\;1\;1$, mọi phần tử đều là $0$ hoặc $1$. Dòng dưới $1, 3, 1, 2, 2, 3$ cho các bước sau.

1. Chèn $1$: $P = 1$, và $Q = 1$.
2. Chèn $3$: $P = 1\,3$, và $Q = 1\,1$.
3. Chèn $1$: nó thay thế số $1$ ở hàng $1$, và số $1$ cũ bắt đầu hàng $2$. Vậy $P = 1\,3 \mid 1$ và $Q = 1\,1 \mid 2$.
4. Chèn $2$: nó thay thế $3$, và $3$ vào cuối hàng $2$. Vậy $P = 1\,2 \mid 1\,3$ và $Q = 1\,1 \mid 2\,2$.
5. Chèn $2$: nó thay thế số $2$ ở hàng $1$. Số $2$ cũ thay thế $3$ ở hàng $2$, và $3$ bắt đầu hàng $3$. Vậy $P = 1\,2 \mid 1\,2 \mid 3$ và $Q = 1\,1 \mid 2\,2 \mid 3$.
6. Chèn $3$: nó vào cuối hàng $1$. Vậy $P = 1\,2\,3 \mid 1\,2 \mid 3$ và $Q = 1\,1\,3 \mid 2\,2 \mid 3$.

Hình dạng là $(3, 2, 1)$, trong khi tương ứng RSK cho hình dạng $(5, 1)$ với cùng ma trận này. Bảng chuyển vị $P^{\mathsf{T}}$ có các hàng $1\,1\,3 \mid 2\,2 \mid 3$, một bảng Young nửa chuẩn. Chương trình kiểm thử của chúng tôi đã kiểm tra song ánh theo cả hai chiều. Nó lấy mọi cặp cùng một hình dạng có không quá $5$ ô và các số không quá $3$, trong đó $P$ là bảng ngặt theo hàng và $Q$ là bảng Young nửa chuẩn. Nó cũng lấy $1500$ ma trận ngẫu nhiên có các phần tử $0$ và $1$, cỡ không quá $4 \times 4$.

## Đẳng thức Cauchy đối ngẫu

::: corollary cor:rskc-dual-cauchy (Đẳng thức Cauchy đối ngẫu bằng phép đếm) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trong $\mathbb{Z}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_\lambda s_\lambda(x) \, s_{\lambda'}(y) . $$
:::

::: proof
Viết mỗi thừa số dưới dạng $1 + x_i y_j$. Một số hạng của tích chọn $a_{ij} \in \{0, 1\}$ cho mỗi cặp $(i, j)$, với chỉ hữu hạn $a_{ij} = 1$. Số hạng đó là đơn thức $x^{r(A)} y^{c(A)}$ của ma trận $A = (a_{ij})$. Theo @thm:rskc-dual,

$$ \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_A x^{r(A)} y^{c(A)} = \sum_\lambda \Bigl( \sum_Q x^Q \Bigr) \Bigl( \sum_P y^P \Bigr) , $$

trong đó $Q$ chạy qua các bảng Young nửa chuẩn và $P$ chạy qua các bảng ngặt theo hàng có hình dạng $\lambda$. Ánh xạ $P \mapsto P^{\mathsf{T}}$ là một song ánh từ tập các bảng ngặt theo hàng có hình dạng $\lambda$ lên tập các bảng Young nửa chuẩn có hình dạng $\lambda'$, và nó giữ nguyên các số. Vậy $\sum_P y^P = s_{\lambda'}(y)$, và $\sum_Q x^Q = s_\lambda(x)$.
:::

Đây là @eq:schf-dual-cauchy. Chương 4 suy ra nó từ nhân $\prod (1 + x_i y_j)$ của @thm:hinn-cauchy-kernel và khai triển của $e_\mu$ theo các hàm Schur. Ở đây mỗi vế đếm cùng các ma trận. Với ma trận ở trên, số hạng $x_1^2 x_2^2 x_3^2 \, y_1^2 y_2^2 y_3^2$ ở vế trái ứng với số hạng $x^Q y^P$ của $s_{321}(x) \, s_{321}(y)$. Hình dạng $(3, 2, 1)$ là liên hợp của chính nó.

::: check chk:rskc-dual
1. Chèn $1, 1, 1$ vào bảng rỗng bằng phép chèn đối ngẫu theo hàng. Sau đó làm như vậy bằng phép chèn theo hàng, và so sánh các hình dạng.
2. Tính cặp $(P, Q)$ của tương ứng RSK đối ngẫu cho ma trận có các hàng $1\;1$ và $1\;0$.
3. Kiểm tra đẳng thức Cauchy đối ngẫu ở hệ số của $x_1 x_2 y_1 y_2$. Những ma trận nào và những cặp $(P, Q)$ nào cho hệ số này?
:::
