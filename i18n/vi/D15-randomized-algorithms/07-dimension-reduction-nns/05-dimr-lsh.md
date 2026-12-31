---
title: "Băm nhạy địa phương"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/05-dimr-lsh.md
source_hash: "3c2e741d"
translator: agent
reviewed_by: ""
---

Bây giờ các điểm đã được lưu, và các truy vấn đến lần lượt từng điểm. Cho $(M, \operatorname{dist})$ là một không gian mêtric và cho $P \subseteq M$ là một tập gồm $n$ điểm. Một phép tìm kiếm toàn bộ trả lời một truy vấn $q$ bằng $n$ phép tính khoảng cách. Để làm tốt hơn, ta cho phép câu trả lời là xấp xỉ và cho phép một xác suất thất bại nhỏ.

::: definition def:dimr-ann (Láng giềng gần xấp xỉ) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $r > 0$ và $c > 1$. **Bài toán láng giềng gần xấp xỉ** với các tham số $r$ và $c$ như sau. Lưu $P$ sao cho, với một truy vấn $q \in M$:

1. nếu có một $p \in P$ với $\operatorname{dist}(p, q) \le r$, thì câu trả lời là một điểm $p' \in P$ với $\operatorname{dist}(p', q) \le cr$;
2. nếu không có điểm nào của $P$ nằm trong khoảng cách $r$ tính từ $q$, thì câu trả lời là một điểm $p'$ với $\operatorname{dist}(p', q) \le cr$ hoặc là “không có”.

Một cấu trúc ngẫu nhiên giải bài toán này với xác suất $\gamma$ nếu, với mỗi truy vấn, câu trả lời của nó đúng với xác suất ít nhất là $\gamma$.
:::

Cấu trúc của chúng tôi không bao giờ trả về một điểm xa hơn $cr$; nó chỉ có thể thất bại bằng cách nói “không có” khi có một điểm nằm trong khoảng cách $r$. Công cụ là một họ hàm băm mà các điểm gần nhau chung giá trị thường xuyên hơn các điểm xa nhau. Định nghĩa này là của Indyk và Motwani [@indyk1998]; chúng tôi theo bản đăng tạp chí của Har-Peled, Indyk và Motwani [@harpeledindykmotwani2012, Definition 3.3].

::: definition def:dimr-lsh (Họ nhạy địa phương) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $r > 0$, $c > 1$ và $1 \ge p_1 > p_2 > 0$. Một họ $\mathcal{H}$ gồm các hàm từ $M$ vào một tập $U$, với một xác suất trên $\mathcal{H}$, là nhạy $(r, cr, p_1, p_2)$ nếu với mọi $p, q \in M$:

1. $\operatorname{dist}(p, q) \le r$ kéo theo $\mathbb{P}_h(h(p) = h(q)) \ge p_1$;
2. $\operatorname{dist}(p, q) > cr$ kéo theo $\mathbb{P}_h(h(p) = h(q)) \le p_2$.

Ở đây $h$ được rút từ $\mathcal{H}$. Phép băm bằng một họ như vậy là **băm nhạy địa phương**. Số mũ của họ là $\rho = \ln(1/p_1)/\ln(1/p_2)$, và $0 \le \rho < 1$.
:::

Một hàm chỉ tách các điểm gần khỏi các điểm xa một chút: độ chênh lệch giữa $p_1$ và $p_2$ là cố định. Hai bước làm độ chênh lệch này lớn ra. Thứ nhất, ghép $k$ hàm với nhau: $g(p) = (h_1(p), \dots, h_k(p))$ với các $h_i$ độc lập. Khi đó các điểm gần xung đột với xác suất ít nhất là $p_1^k$ và các điểm xa xung đột với xác suất nhiều nhất là $p_2^k$, và $p_2^k$ giảm nhanh hơn nhiều. Thứ hai, vì $p_1^k$ cũng nhỏ, hãy dùng $L$ hàm như vậy $g_1, \dots, g_L$, được rút độc lập, và một bảng băm cho mỗi hàm. Bảng $j$ lưu mỗi $p \in P$ trong thùng có khóa $g_j(p)$, một bộ $k$ phần tử. Tập $P$ không thay đổi, nên mỗi bảng có thể là một bảng băm hoàn hảo của Chương 3 (@thm:hash-fks) trên các khóa phân biệt. Để làm vậy, hãy viết mỗi bộ $k$ phần tử thành một số bằng một đơn ánh (@pit:hash-key-map). Khi đó một lần tra cứu tốn $O(1)$ bước trong trường hợp xấu nhất. Việc dựng các bảng tốn $nkL$ lần tính giá trị băm, và các bảng chứa $nL$ mục.

::: algorithm alg:dimr-lsh-query (Một truy vấn với $L$ bảng)
1. cho một truy vấn $q$
2. lần lượt với $j = 1, \dots, L$ và với mỗi điểm $p$ trong thùng $g_j(q)$ của bảng $j$:
3. nếu $\operatorname{dist}(p, q) \le cr$, trả về $p$
4. nếu đã có $4L$ điểm không qua phép thử của dòng 3, trả về “không có”
5. trả về “không có”
:::

@fig:dimr-tables cho thấy một truy vấn với ba bảng.

::: figure fig:dimr-tables {fig=d15-dimr-tables width=0.85}
Ba bảng băm cho cùng các điểm. Trong mỗi bảng, truy vấn $q$ rơi vào một thùng, được tô bóng, và truy vấn chỉ xem các điểm trong ba thùng này. Một điểm gần $q$ chung thùng với $q$ trong một bảng nào đó; các điểm xa hiếm khi như vậy. Ở đây các từ có $8$ bit, mỗi bảng đọc hai bit, $p$ gần $q$ và các điểm từ $a$ tới $f$ ở xa.
:::

::: theorem thm:dimr-lsh (Indyk và Motwani) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $\mathcal{H}$ là nhạy $(r, cr, p_1, p_2)$ với số mũ $\rho$, và cho $P$ có $n \ge 2$ điểm. Đặt $k = \lceil \log_{1/p_2} n \rceil$ và $L = \lceil n^\rho/p_1 \rceil$. Khi đó các bảng và @alg:dimr-lsh-query giải bài toán láng giềng gần xấp xỉ với xác suất lớn hơn $0.38$. Một truy vấn tốn $kL$ lần tính giá trị băm, $L$ lần tra cứu thùng và nhiều nhất $4L$ phép tính khoảng cách, và các bảng chứa $nL$ mục.
:::

::: proof
Thuật toán chỉ trả về một điểm ở dòng 3, nên một điểm được trả về nằm trong khoảng cách $cr$ tính từ $q$. Do đó câu trả lời chỉ có thể sai nếu có một $p^* \in P$ với $\operatorname{dist}(p^*, q) \le r$ và câu trả lời là “không có”. Cố định một $p^*$ như vậy, và gọi $p$ là xa nếu $\operatorname{dist}(p, q) > cr$.

Thứ nhất, với xác suất khá cao, $p^*$ chung thùng với $q$ trong một bảng nào đó. Với một $j$, $k$ hàm của $g_j$ độc lập, nên $\mathbb{P}(g_j(p^*) = g_j(q)) \ge p_1^k$. Vì $k < \log_{1/p_2} n + 1$ và $p_1^{\log_{1/p_2} n} = e^{-\ln n \ln(1/p_1)/\ln(1/p_2)} = n^{-\rho}$, ta được $p_1^k \ge p_1 n^{-\rho}$. $L$ bảng là độc lập, và $1 - y \le e^{-y}$, nên
$$ \mathbb{P}(\text{không bảng nào đặt } p^* \text{ cùng với } q)
    \le (1 - p_1 n^{-\rho})^L \le e^{-L p_1 n^{-\rho}} \le e^{-1} . $$
Thứ hai, ít điểm xa chung thùng với $q$. Với một điểm xa $p$ và một $j$, $\mathbb{P}(g_j(p) = g_j(q)) \le p_2^k \le 1/n$. Gọi $F$ là số các cặp $(j, p)$ với $p$ xa và $g_j(p) = g_j(q)$. Theo tính tuyến tính, $\mathbb{E}[F] \le L n \cdot \frac1n = L$, và theo @thm:markov-inequality, $\mathbb{P}(F \ge 4L) \le \frac14$.

Giả sử có một bảng đặt $p^*$ cùng với $q$ và $F < 4L$. Mỗi điểm không qua dòng 3 đều là điểm xa, nên dòng 4 không bao giờ dừng phép duyệt. Vậy phép duyệt trả về một điểm ở dòng 3 muộn nhất là khi nó tới $p^*$. Theo @thm:union-bound, câu trả lời sai với xác suất nhiều nhất là $e^{-1} + \frac14 < 0.62$.

Các chi phí: dòng 2 tính $g_1(q), \dots, g_L(q)$, tức là $kL$ giá trị băm, và xem $L$ thùng. Dòng 4 cho phép nhiều nhất $4L$ phép tính khoảng cách.
:::

Har-Peled, Indyk và Motwani dừng sau $3L$ điểm, và họ chặn xác suất thất bại bởi $\frac13 + \frac1e$ [@harpeledindykmotwani2012, Theorem 3.4].

Với $p_1$ cố định và $p_1 < 1$, ta có $L = O(n^\rho)$ và $k = O(\log n)$, vì $p_2 < p_1$ cho $k \le \lceil \log_{1/p_1} n \rceil$. Vậy một truy vấn tốn $O(n^\rho \log n)$ lần tính giá trị băm và $O(n^\rho)$ phép tính khoảng cách, so với $n$ phép tính khoảng cách của một phép tìm kiếm toàn bộ. Đây là một thuật toán Monte Carlo: nó thất bại với xác suất nhỏ hơn $0.62$, và một điểm được trả về thì luôn đúng. Theo @prop:mcut-amplify, $t$ bản sao độc lập của cấu trúc, được hỏi lần lượt, thất bại với xác suất nhiều nhất là $0.62^t$; $10$ bản sao cho xác suất nhỏ hơn $0.01$.

::: check chk:dimr-lsh

1. Vì sao chứng minh dùng $p_2^k \le 1/n$?
2. Điều gì hỏng nếu bỏ dòng 4?
:::
