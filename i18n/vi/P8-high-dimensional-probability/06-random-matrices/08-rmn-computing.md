---
title: "Tính toán"
source: content/P8-high-dimensional-probability/06-random-matrices/08-rmn-computing.md
source_hash: "c1012af1"
translator: agent
reviewed_by: ""
---

Nếu chỉ cần giá trị kỳ dị lớn nhất và giá trị kỳ dị nhỏ nhất thì phép nhân lặp lại là đủ. Áp dụng $S = A^{\mathsf T} A$ nhiều lần cho một hướng ngẫu nhiên $x$. Thành phần của $x$ theo hướng của giá trị riêng lớn nhất $s_1(A)^2$ tăng nhanh nhất. Để tìm giá trị kỳ dị nhỏ nhất, hãy áp dụng $S^{-1}$.

::: algorithm alg:rmn-singular (Giá trị kỳ dị lớn nhất và nhỏ nhất)
1. cho một ma trận $A$ cỡ $m \times n$ có hạng $n$ và số bước $k$
2. lấy một vectơ đơn vị ngẫu nhiên $x \in \mathbb{R}^n$ và đặt $y = x$, $S = A^{\mathsf T} A$
3. tính nhân tử Cholesky $L$ của $S = L L^{\mathsf T}$
4. lặp lại $k$ lần
5. | đặt $x = Sx$ và chia $x$ cho độ dài của nó
6. | giải $L L^{\mathsf T} z = y$, và đặt $y = z / \lvert z \rvert$
7. trả về $\lvert Ax \rvert$ và $\lvert Ay \rvert$
:::

Theo @eq:rmn-extreme, kết quả thỏa mãn $\lvert Ax \rvert \le s_1(A)$ và $\lvert Ay \rvert \ge s_n(A)$. Sai số có một cận không cần đến khe giữa các giá trị kỳ dị.

::: proposition prop:rmn-power (Sai số của phương pháp lũy thừa) {lean="none: một phép tính với điểm xuất phát ngẫu nhiên"}
Cho $x$ là kết quả của @alg:rmn-singular sau $k$ bước. Với xác suất ít nhất là $\frac12$ theo điểm xuất phát
$$ (4n)^{-1/(4k+2)} \, s_1(A) \le \lvert Ax \rvert \le s_1(A) . $$ {#eq:rmn-power}
:::

::: proof
Gọi $\theta$ là điểm xuất phát, cho $u_1, \ldots, u_n$ là một cơ sở trực chuẩn với $S u_i = \lambda_i u_i$ và $\lambda_1 = s_1(A)^2$, và đặt $b_i = \langle \theta, u_i \rangle^2$. Các $b_i$ có tổng bằng $1$. Vì $x$ là $S^k \theta$ chia cho độ dài của vectơ này, ta có
$$ \lvert Ax \rvert^2 = \langle Sx, x \rangle = \frac{\sum_i b_i \lambda_i^{2k+1}}{\sum_i b_i \lambda_i^{2k}} \ge \Big( \sum_i b_i \lambda_i^{2k+1} \Big)^{1/(2k+1)} \ge b_1^{1/(2k+1)} \lambda_1 . $$
Bất đẳng thức thứ nhất là bất đẳng thức Jensen (@prop:lsp-jensen) cho các trọng số $b_i$: $\sum b_i \lambda_i^{2k} \le \big( \sum b_i \lambda_i^{2k+1} \big)^{2k/(2k+1)}$. Như trong chứng minh của @thm:rmn-smallest, $b_1 \ge \frac{1}{4n}$ với xác suất ít nhất là $\frac12$. Cuối cùng, ta lấy căn bậc hai.
:::

Với $n = 250$ và $k = 100$, hệ số này là $0.983$. Đối với giá trị kỳ dị nhỏ nhất, đặt $\mu_i = 1/\lambda_i$. Khi đó $\lvert Ay \rvert^2 = \sum_i b_i \mu_i^{2k-1} / \sum_i b_i \mu_i^{2k}$. Cùng chứng minh ấy với hai số mũ này cho $\lvert Ay \rvert \le (4n)^{1/(4k)} s_n(A)$, cũng với xác suất ít nhất là $\frac12$.

Chứng minh của @prop:rmn-packing thêm các điểm cho đến khi không thể thêm được nữa. Một chương trình chỉ có thể thử một số điểm.

::: algorithm alg:rmn-net (Tìm ngẫu nhiên một lưới của mặt cầu)
1. cho $n$, $\varepsilon > 0$ và số lần thất bại $R$
2. bắt đầu với danh sách điểm rỗng
3. lặp lại cho đến khi có $R$ lần thử liên tiếp thất bại
4. | lấy một điểm $\theta$ có phân phối đều trên $S^{n-1}$
5. | nếu $\lvert \theta - x \rvert \ge \varepsilon$ với mọi $x$ trong danh sách thì thêm $\theta$ vào danh sách
6. | nếu không, lần thử này thất bại
7. trả về danh sách
:::

Mọi khoảng cách đều ít nhất là $\varepsilon$, nên theo @prop:rmn-volume chương trình dừng với không quá $(1 + 2/\varepsilon)^n$ điểm. Danh sách là một lưới của tập các điểm đã thử, nhưng không nhất thiết là một lưới của mặt cầu. Xét các điểm của mặt cầu mà khoảng cách đến mọi điểm của danh sách ít nhất là $\varepsilon$. Nếu các điểm này chiếm tỉ lệ $\eta$ của diện tích thì xác suất để cả $R$ lần thử tiếp theo đều thất bại chỉ là $(1 - \eta)^R$.

Với $\varepsilon = \frac14$ và $R = 10000$, một lần chạy cho $18$ điểm trong mặt phẳng, $136$ điểm trong $\mathbb{R}^3$ và $808$ điểm trong $\mathbb{R}^4$. Các cận $9^n$ là $81$, $729$ và $6561$. Với $10000$ điểm ngẫu nhiên khác, hai danh sách đầu phủ tất cả các điểm này, còn danh sách thứ ba bỏ sót $4$ điểm. Với $250$ cột của @ex:rmn-signs, một lưới sẽ quá lớn, và @alg:rmn-singular không cần lưới nào.

::: check chk:rmn-computing
1. @alg:rmn-singular trả về giá trị $\lvert Ax \rvert$ nào nếu $A$ là ma trận đơn vị?
2. Để có hệ số $0.99$ với $n = 250$, @eq:rmn-power đòi hỏi bao nhiêu bước $k$?
3. Mặt cầu $S^0$ có hai điểm. Với $n = 1$ và $\varepsilon = 1$, @alg:rmn-net có thể trả về những danh sách nào, và những danh sách nào là lưới?
:::
