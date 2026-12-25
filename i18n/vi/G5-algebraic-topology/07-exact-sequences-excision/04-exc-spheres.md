---
title: "Các mặt cầu"
source: content/G5-algebraic-topology/07-exact-sequences-excision/04-exc-spheres.md
source_hash: "a0c44f30"
translator: agent
reviewed_by: ""
---

Định lý cắt bỏ cho đồng điều của mọi mặt cầu cùng một lúc, nhờ phép treo. Với nó, các kết quả của Chương 2 về đĩa và mặt phẳng mở rộng được cho mọi số chiều. Không có phép co rút nào của $D^n$ lên biên của nó, mỗi ánh xạ từ $D^n$ vào chính nó có một điểm bất động, và $\mathbb{R}^m$ không phải là $\mathbb{R}^n$ khi $m \ne n$.

## Phép treo

Hãy nhớ lại nón $C X = (X \times I) / (X \times \{ 1 \})$ và phép treo $S X$ của Chương 1 (@prop:htpy-cone-contractible, @prop:htpy-suspension-sphere). Ta xem $X$ là đáy $X \times \{ 0 \}$ của nón.

::: proposition prop:exc-suspension (Phép treo dịch chuyển đồng điều) {lean="none: Mathlib không có phép treo của một không gian"}
Với mỗi không gian khác rỗng $X$ và mỗi $k$, $\tilde{H}_{k+1}(S X) \cong \tilde{H}_k(X)$.
:::

::: proof
Cặp $(C X, X)$ là một cặp tốt. Gọi $V$ là ảnh của $X \times [0, \frac{1}{2}]$, và co rút biến dạng nó lên $X$ bởi $((x, s), t) \mapsto (x, (1 - t) s)$. Co $X \times \{ 1 \}$ về một điểm rồi co $X \times \{ 0 \}$ về một điểm trong $X \times I$ cũng giống như co cả hai cùng lúc, vì hợp của các ánh xạ thương là một ánh xạ thương. Vậy $C X / X$ đồng phôi với $S X$, với $[0, 1]$ thay cho $[-1, 1]$. Theo @prop:exc-good-pair-quotient, $H_{k+1}(C X, X) \cong \tilde{H}_{k+1}(S X)$. Nón co rút được, nên $\tilde{H}_n(C X) = 0$ với mọi $n$ (@cor:shom-contractible). Khi đó dãy rút gọn của cặp (@prop:exc-pair-sequence) có dạng
$$ 0 \to H_{k+1}(C X, X) \xrightarrow{\partial} \tilde{H}_k(X) \to 0 , $$
nên $\partial$ là một đẳng cấu.
:::

::: theorem thm:exc-spheres (Đồng điều của các mặt cầu) {lean="none: chứng minh cần định lý cắt bỏ, mà Mathlib không có"}
Với $n \ge 0$, $\tilde{H}_k(S^n) \cong \mathbb{Z}$ khi $k = n$, và $\tilde{H}_k(S^n) = 0$ khi $k \ne n$.
:::

::: proof
Quy nạp theo $n$. Mặt cầu $S^0$ là hai điểm, nên $H_0(S^0) \cong \mathbb{Z}^2$ và các nhóm khác bằng $0$ (@thm:shom-h0, @thm:shom-point). Nhóm rút gọn $\tilde{H}_0(S^0)$ là hạt nhân của ánh xạ tăng cường $\mathbb{Z}^2 \to \mathbb{Z}$, tức là $\mathbb{Z}$. Với $n \ge 1$, $S^n \cong S(S^{n-1})$ theo @prop:htpy-suspension-sphere, nên $\tilde{H}_k(S^n) \cong \tilde{H}_{k-1}(S^{n-1})$ theo @prop:exc-suspension.
:::

Theo ngôn ngữ không rút gọn, $H_0(S^n) \cong H_n(S^n) \cong \mathbb{Z}$ với $n \ge 1$, và các nhóm khác bằng $0$. Vậy $S^m$ và $S^n$ không cùng kiểu đồng luân khi $m \ne n$ (@thm:shom-homotopy-invariance). Mặt cầu $S^n$ là thương $\Delta^n / \partial \Delta^n$. Cho $\Delta^n \to S^n$ co $\partial \Delta^n$ về một điểm $s_0$ và là đơn ánh trên phần còn lại. Nó là một chu trình tương đối của $(S^n, s_0)$, và theo @lem:exc-simplex-pair và @prop:exc-good-pair-quotient, lớp của nó sinh ra $H_n(S^n, s_0)$. Với $n \ge 1$, nhóm này là $H_n(S^n)$. Chương 8 dùng phần tử sinh này để định nghĩa bậc của một ánh xạ $S^n \to S^n$.

## Định lý điểm bất động

::: corollary cor:exc-brouwer (Định lý điểm bất động Brouwer) {lean="none: chứng minh cần đồng điều của các mặt cầu, mà thư viện này chưa phát biểu"}
Cho $n \ge 1$.

1. Không có phép co rút $r \colon D^n \to S^{n-1}$ nào.
2. Mỗi ánh xạ $f \colon D^n \to D^n$ có một điểm bất động.
:::

::: proof
1. Gọi $i \colon S^{n-1} \to D^n$ là phép nhúng, và giả sử $r i = \mathrm{id}$. Khi đó ánh xạ đồng nhất của $\tilde{H}_{n-1}(S^{n-1})$ là $r_* i_*$, ánh xạ này phân tích qua $\tilde{H}_{n-1}(D^n) = 0$. Nhưng $\tilde{H}_{n-1}(S^{n-1}) \cong \mathbb{Z}$ theo @thm:exc-spheres, nên điều này không thể xảy ra.
2. Giả sử $f(x) \ne x$ với mọi $x$. Gọi $r(x)$ là điểm mà tia từ $f(x)$ qua $x$ rời khỏi đĩa. Công thức cho $r$ trong chứng minh của @thm:fgrp-brouwer không phụ thuộc vào số chiều. Nó cho thấy $r \colon D^n \to S^{n-1}$ liên tục và $r(x) = x$ với $x \in S^{n-1}$. Điều này mâu thuẫn với ý 1.
:::

Với $n = 1$, ý 2 là định lý giá trị trung gian, và với $n = 2$, nó là @thm:fgrp-brouwer. Định lý đúng với mỗi không gian đồng phôi với $D^n$, chẳng hạn một khối lập phương hoặc một tập lồi compact có điểm trong.

## Tính bất biến của số chiều

N3, Chương 6, chứng minh rằng $\mathbb{R}$ và $\mathbb{R}^2$ không đồng phôi, vì $\mathbb{R}$ bỏ đi một điểm thì không liên thông. Nó để lại $\mathbb{R}^2$ và $\mathbb{R}^3$ cho tôpô đại số. Đồng điều hoàn tất lập luận: nó nhìn thấy mặt cầu $S^{n-1}$ bao quanh một điểm của $\mathbb{R}^n$.

::: corollary cor:exc-invariance-dimension (Tính bất biến của số chiều) {lean="none: chứng minh cần đồng điều của các mặt cầu, mà thư viện này chưa phát biểu"}
Cho $U \subseteq \mathbb{R}^m$ và $V \subseteq \mathbb{R}^n$ là các tập mở khác rỗng. Nếu $U$ và $V$ đồng phôi thì $m = n$. Nói riêng, $\mathbb{R}^m$ và $\mathbb{R}^n$ không đồng phôi khi $m \ne n$.
:::

::: proof
Nếu $m = 0$ thì $U$ là một điểm, và một điểm là mở trong $\mathbb{R}^n$ chỉ khi $n = 0$. Vậy cho $m, n \ge 1$, và cho $x \in U$. Cắt bỏ tập đóng $\mathbb{R}^m \setminus U$, tập này nằm trong tập mở $\mathbb{R}^m \setminus \{ x \}$, cho $H_k(U, U \setminus x) \cong H_k(\mathbb{R}^m, \mathbb{R}^m \setminus x)$. Không gian $\mathbb{R}^m$ co rút được, và $\mathbb{R}^m \setminus x$ có kiểu đồng luân của $S^{m-1}$ (@prop:htpy-punctured-space). Vậy dãy của cặp trong đồng điều rút gọn cho
$$ H_k(U, U \setminus x) \cong \tilde{H}_{k-1}(S^{m-1}) , $$ {#eq:exc-local-euclidean}
nhóm này là $\mathbb{Z}$ khi $k = m$ và là $0$ trong các trường hợp khác, theo @thm:exc-spheres. Một phép đồng phôi $h \colon U \to V$ là một phép đồng phôi giữa các cặp $(U, U \setminus x) \to (V, V \setminus h(x))$, nên nó cảm sinh các đẳng cấu trên mọi $H_k$. Nhóm này là $\mathbb{Z}$ ở bậc $m$ với $U$ và ở bậc $n$ với $V$, nên $m = n$.
:::

Nhóm trong @eq:exc-local-euclidean là một bất biến địa phương: nó chỉ phụ thuộc vào một lân cận của $x$. Mục 7.6 đặt tên cho nó và dùng nó cho các đa tạp.

::: check chk:exc-spheres
1. Hãy tính $H_k(S^1 \times \mathbb{R}^5)$ với mọi $k$.
2. Cho $X$ co rút được. Hãy tính $\tilde{H}_k(S X)$ với mọi $k$.
3. Mỗi ánh xạ từ đĩa mở $\{ x \in \mathbb{R}^2 : |x| < 1 \}$ vào chính nó có một điểm bất động không?
:::
