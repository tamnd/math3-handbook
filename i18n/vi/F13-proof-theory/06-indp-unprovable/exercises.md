---
title: "Bài tập"
source: content/F13-proof-theory/06-indp-unprovable/exercises.md
source_hash: "e73c74cf"
translator: agent
reviewed_by: ""
---

::: exercise exr:indp-from-five {level=1}
Tính dãy Goodstein bắt đầu từ 5 trong bốn bước. Viết mỗi số hạng dưới dạng biểu diễn di truyền và cho biết số thứ tự của nó.
:::

::: exercise exr:indp-small-ordinals {level=1}
Tìm $o_2(m)$ với $m = 5, 6, 7, 8, 9, 10$. Những số nào trong đó là số thứ tự giới hạn?
:::

::: exercise exr:indp-two-heads {level=1}
Gốc của một con hydra có một con, và con này có hai đầu. Hercules luôn chặt đầu bên phải và bắt đầu ở giai đoạn 1. Viết ra giai đoạn và số thứ tự trước mỗi nhát chặt trúng một đầu không nằm trên gốc. Trận đấu có bao nhiêu bước?
:::

::: exercise exr:indp-large-subsets {level=1}
Có bao nhiêu tập con của $\{1, 2, 3, 4, 5\}$ lớn tương đối? Hãy xếp chúng theo phần tử nhỏ nhất.
:::

::: exercise exr:indp-last-phase {level=2}
Cho $m \ge 2$, và gọi $L$ là cơ số cuối của dãy Goodstein bắt đầu từ $m$.

1. Chỉ ra rằng: nếu số hạng trong cơ số $b$ ít nhất bằng $b$ thì số hạng tiếp theo ít nhất cũng lớn bằng nó. Nếu số hạng này nhỏ hơn $b$ và khác 0 thì số hạng tiếp theo nhỏ hơn nó 1 đơn vị.
2. Gọi $b$ là cơ số lớn nhất mà trong đó số hạng ít nhất bằng $b$. Chỉ ra rằng số hạng này bằng $b$.
3. Suy ra rằng $L = 2b + 1$ và $b$ là số hạng lớn nhất của dãy. Vậy cơ số cuối là số lẻ với mỗi $m \ge 2$. Số hạng lớn nhất của dãy bắt đầu từ 4 là số nào?
:::

::: exercise exr:indp-other-bases {level=2}
Cho $2 = b_0 \le b_1 \le b_2 \le \dots$ là một dãy cơ số tùy ý không đi xuống. Bắt đầu với một số $m$ trong cơ số $b_0$. Trong bước $i$, viết số này trong cơ số di truyền $b_i$, đặt $b_{i + 1}$ vào chỗ của mỗi $b_i$, rồi trừ 1.

1. Chỉ ra rằng dãy này cũng đi đến 0.
2. Từ 3, dãy cần bao nhiêu bước nếu $b_i = 2$ với mọi $i$? Và nếu $b_i = 2^{i + 1}$ thì sao?
3. Một đối thủ chọn các cơ số. Có một cận cho số bước từ 3 đúng với mọi cách chọn của đối thủ này không?
:::

::: exercise exr:indp-hardy-omega-one {level=2}

1. Viết ra mọi trạng thái (mã và số) của đường đi tính $H_{\omega + 1}(2)$. Đánh dấu các trạng thái thuộc về các số hạng của dãy Goodstein bắt đầu từ 3. Trạng thái nào còn thừa, và vì sao?
2. Cho $a, c < b$ và $m = a b + c$. Chỉ ra rằng cơ số cuối của dãy bắt đầu từ $m$ trong cơ số $b$ là $2^a (b + c + 1) - 1$.
3. Tìm số bước của dãy bắt đầu từ 99 trong cơ số 10.
:::

::: exercise exr:indp-star-hydra {level=2}
Một con hydra hình sao có $c \ge 1$ cổ tại gốc, và mỗi cổ có một đầu. Vậy số thứ tự của nó là $\omega \cdot c$. Trận đấu bắt đầu ở giai đoạn 1.

1. Hercules chặt các đầu trên các cổ ở các giai đoạn $n_1 < n_2 < \dots < n_c$. Chỉ ra rằng trận đấu có $2c + n_1 + n_2 + \dots + n_c$ bước, dù anh ta làm gì ở các giai đoạn khác.
2. Tìm trận đấu ngắn nhất và trận đấu dài nhất. Chỉ ra rằng trận đấu dài nhất có $3 \cdot 2^c - 3$ bước.
:::

::: exercise exr:indp-stupid {level=2}
Hercules đấu với con hydra $\omega^2$ từ giai đoạn 1 và muốn thắng muộn nhất có thể.

1. Tìm mọi độ dài mà một trận đấu có thể có, và một chiến lược cho trận dài nhất.
2. Bây giờ trận đấu bắt đầu ở giai đoạn $s \ge 1$. Tìm các công thức cho trận đấu ngắn nhất và trận đấu dài nhất. Trận nào trong hai trận này có độ dài tăng như một đa thức theo $s$?
:::

::: exercise exr:indp-embedding {level=2}
Ta dùng các phép nhúng của @sec:indp-outlook và các số thứ tự @eq:indp-hydra-ordinal cho các cây có gốc hữu hạn.

1. Cho $S$ nhúng được vào $T$. Chỉ ra rằng số thứ tự của $S$ nhiều nhất bằng số thứ tự của $T$.
2. Đưa ra hai cây $S$ và $T$ sao cho $S$ có số thứ tự nhỏ hơn $T$ mà không nhúng được vào $T$.
3. Suy ra rằng không con hydra nào của một trận đấu nhúng được vào một con hydra đứng sau nó trong cùng trận đấu ấy.
:::

::: exercise exr:indp-finite-ramsey {level=2}

1. Chứng minh định lý Ramsey hữu hạn từ @thm:indp-ramsey. Định lý ấy nói rằng: với mọi $k, c \ge 1$ và mọi $m$ có một $N$ sao cho mỗi phép tô màu các tập con $k$ phần tử của $\{1, \dots, N\}$ với $c$ màu có một tập thuần nhất với $m$ phần tử.
2. Chứng minh định lý ấy từ nguyên lý Paris-Harrington trong một dòng.
:::

::: exercise exr:indp-pigeonhole-formulas {level=2}
Cho $A(x)$ và $F(x, i)$ là các công thức của số học. Ta viết $\mathrm{Unb}_x \, B(x)$ cho $\forall y \, \exists x > y \; B(x)$. Chỉ ra rằng $\mathsf{PA}$ chứng minh
$$ \forall c \, \Bigl( \mathrm{Unb}_x \, A(x) \wedge \forall x \, \bigl( A(x) \rightarrow \exists i < c \; F(x, i) \bigr) \rightarrow \exists i < c \; \mathrm{Unb}_x \, \bigl( A(x) \wedge F(x, i) \bigr) \Bigr) . $$
Đây là @thm:indp-ramsey với $k = 1$, với các công thức ở chỗ của các tập. Bạn dùng quy nạp cho công thức nào?
:::

::: exercise exr:indp-smallest-member {level=2}
Trong nguyên lý Paris-Harrington, cỡ của $H$ được so sánh với phần tử nhỏ nhất của $H$. Ta thử các điều kiện khác ở chỗ của $|H| \ge \min H$.

1. Chỉ ra rằng nguyên lý trở thành sai với điều kiện $|H| \ge \max H$.
2. Cho $f \colon \mathbb{N} \to \mathbb{N}$ là một hàm tùy ý. Chỉ ra rằng nguyên lý vẫn đúng với điều kiện $|H| \ge f(\min H)$.
3. Nguyên lý có đúng không với điều kiện $|H|$ ít nhất bằng phần tử nhỏ thứ hai của $H$?
4. Điều kiện nào cho ta định lý Ramsey hữu hạn?
:::

::: exercise exr:indp-good-colourings {level=2 compute=true}
Ta gọi một phép tô màu các cặp của $\{2, \dots, 7\}$ với hai màu là *xấu* nếu nó không có tập thuần nhất nào lớn tương đối và có ít nhất ba phần tử.

1. Viết một chương trình tìm mọi phép tô màu xấu. Có bao nhiêu phép như vậy?
2. Hãy nhìn danh sách tìm được. Các phép tô màu xấu có gì chung?
3. Chứng minh câu trả lời của bạn cho phần 2 bằng tay.
:::

::: exercise exr:indp-lean-values {level=2 lean=true}
Định nghĩa phép nâng cơ số $B_b(m)$ và dãy Goodstein trong Lean. Để Lean kiểm tra tám số hạng đầu của dãy bắt đầu từ 4 và toàn bộ dãy bắt đầu từ 3. Sau đó chứng minh rằng $B_b(m) = m$ với $m < b$.
:::

::: exercise exr:indp-square-by-hand {level=3}
Ta theo dõi dãy bắt đầu từ 4 mà không dùng máy tính và không dùng hệ thống phân cấp Hardy. Cho $\gamma$ là một số thứ tự sao cho các tổng dưới đây là tổng chuẩn.

1. Một số hạng trong cơ số $x$ có số thứ tự $\gamma + \omega$. Chỉ ra rằng số thứ tự $\gamma$ xuất hiện ở cơ số $2x + 1$.
2. Một số hạng trong cơ số $x$ có số thứ tự $\gamma + \omega \cdot e$ với $e < x$. Số thứ tự $\gamma$ xuất hiện ở cơ số nào?
3. Một số hạng trong cơ số $x$ có số thứ tự $\gamma + \omega^2$. Chỉ ra rằng $\gamma$ xuất hiện ở cơ số $2^{x + 1} (x + 1) - 1$.
4. Đi từ $26$ trong cơ số 3 đến các số thứ tự $\omega^2 \cdot 2 + \omega$, $\omega^2 \cdot 2$, $\omega^2$ và $0$, và tìm bốn cơ số ấy.
:::

::: exercise exr:indp-ph-pairs {level=3}
Chỉ ra rằng $\mathsf{PA}$ chứng minh nguyên lý Paris-Harrington cho các cặp, với một chứng minh chung cho mọi $c$, $m$ và $n$. Hãy làm việc trong $\mathsf{PA}$ và giả sử với một số $c$, $m$ và $n$ nào đó không có $N$ nào với $[n, N] \to_* (m)^2_c$.

1. Dùng một công thức để định nghĩa một phép tô màu $F$ của mọi cặp số từ $n$ trở đi, sao cho mỗi thu hẹp trên $\{n, \dots, N\}$ đều xấu.
2. Chứng minh của @thm:indp-ramsey với $k = 2$ chọn các tập vô hạn $X_i$. Chỉ ra rằng một danh sách hữu hạn các số là đủ để mô tả $X_i$. Dùng một công thức để định nghĩa dãy các $x_i$ và $c_i$.
3. Hoàn thành chứng minh. Bạn sẽ có được câu nào không chứng minh được trong $\mathsf{PA}$ nếu cùng phương pháp này dùng được cho mọi $k$ với một chứng minh chung?
:::

::: exercise exr:indp-ph-goodstein {level=4 source=ketonen1981}
Ta chỉ ra trong $\mathsf{PA}$ rằng nguyên lý Paris-Harrington kéo theo việc mỗi dãy Goodstein đều kết thúc. Ý tưởng tô màu các dãy số thứ tự giảm theo cách này đến từ công trình của Ketonen và Solovay. Hãy làm việc trong $\mathsf{PA}$ và dùng các ký hiệu hàm $B$, $G$ và $\hat{o}$ của @sec:indp-goodstein.

1. Cho $b \ge 2$. Chỉ ra rằng: nếu $m \le m'$ thì $G(b, m, j) \le G(b, m', j)$ với mọi $j$.
2. Gọi $E(n, d)$ là số có biểu diễn di truyền $e_d$ trong cơ số $n$. Giả sử với $n \ge 2$ và $d \ge 1$ nào đó, dãy bắt đầu từ $E(n, d)$ trong cơ số $n$ không bao giờ đi đến 0. Đọc chứng minh của @lem:indp-colouring cho một phần hữu hạn của dãy này, với các cơ số $n + 1, \dots, M$. Chứng minh ấy dùng những phép quy nạp nào? Nó dùng việc các mã được sắp thứ tự tốt ở chỗ nào?
3. Áp dụng nguyên lý và tìm ra một mâu thuẫn. Vậy $\mathsf{PA}$ cùng với nguyên lý làm tiên đề chứng minh rằng mọi dãy bắt đầu từ $E(n, d)$ trong cơ số $n$ đều kết thúc.
4. Suy ra câu @eq:indp-goodstein. Như vậy ta có một chứng minh thứ hai cho việc $\mathsf{PA}$ không chứng minh nguyên lý.
:::
