---
title: "Bài tập"
source: content/D15-randomized-algorithms/03-randomized-hashing/exercises.md
source_hash: "7320dff7"
translator: agent
reviewed_by: ""
---

::: exercise exr:hash-zero-slope {level=1}
Cho $p$ là một số nguyên tố, cho $2 \le m < p$, và cho $n_c$ như trong @sec:hash-families. Cho $h(x) = ((ax + b) \bmod p) \bmod m$ với $(a, b)$ phân phối đều trên $\mathbb{F}_p^2$, nên hệ số góc $a = 0$ được phép. Chứng minh rằng $\mathbb{P}(h(x) = h(y)) = \sum_c n_c^2/p^2$ với $x \ne y$, và số này nhiều nhất là $\lceil p/m \rceil/p$. Tìm giá trị với $p = 5$ và $m = 2$.
:::

::: exercise exr:hash-months-affine {level=1}
Lấy mười hai tổng chữ cái của @ex:hash-months.

1. Chứng minh rằng ánh xạ $t \mapsto (at + b) \bmod 13$ với $a \not\equiv 0 \pmod{13}$ giữ nguyên số $7$ cặp xung đột. Vì sao một ánh xạ afin ngẫu nhiên theo môđun $13$ không giúp gì ở đây?
2. Bây giờ dùng số nguyên tố $p = 107$, lớn hơn mọi tổng, và $h(x) = ((ax + b) \bmod 107) \bmod 13$. Đếm các cặp xung đột với $(a, b) = (2, 5)$, $(17, 3)$ và $(50, 91)$.
3. @thm:dst-universal cho cận nào cho số cặp xung đột kỳ vọng?
:::

::: exercise exr:hash-pairs {level=1}
Cho $\mathcal{H}$ là một họ phổ quát mạnh gồm các hàm $U \to \{0, \dots, m - 1\}$, và cho $S \subseteq U$ có $n$ khóa. Chứng minh rằng số cặp khóa của $S$ nằm trong cùng một ô có kỳ vọng đúng bằng $\binom{n}{2}/m$. Với họ của @thm:dst-universal, chứng minh rằng kỳ vọng này nhiều nhất là $\binom{n}{2}/m$.
:::

::: exercise exr:hash-bloom-small {level=1}
Một bộ lọc Bloom có $m = 16$ bit và $k = 3$ hàm, và chứa $n = 4$ khóa. Tính tỷ lệ cổ điển $(1 - p_0)^k$ và xấp xỉ $(1 - e^{-kn/m})^k$ của nó. Tỷ lệ chính xác của @eq:hash-bloom-exact là $0.1650$. Hai công thức sai về phía nào, và điều này có phù hợp với @prop:hash-bloom-rate không?
:::

::: exercise exr:hash-bloom-delete {level=1}
Một người dùng xóa khóa $x$ khỏi một bộ lọc Bloom bằng cách đặt $k$ bit của nó thành $0$. Hãy cho một ví dụ trong đó một truy vấn sau đó với một khóa của $S$ nhận câu trả lời “không”. Một bộ lọc đếm giữ một bộ đếm trong mỗi ô. Nó cộng $1$ tại các giá trị của một khóa được chèn, trừ $1$ tại các giá trị của một khóa bị xóa, và trả lời “có” khi cả $k$ bộ đếm đều dương. Chứng minh rằng nó không bao giờ trả lời “không” cho một khóa của tập hiện tại, nếu chỉ xóa các khóa đã được chèn và không bộ đếm nào bị tràn.
:::

::: exercise exr:hash-strong-weak {level=2}

1. Chứng minh rằng mỗi họ phổ quát mạnh là phổ quát.
2. Cho $p$ là một số nguyên tố. Chứng minh rằng họ $x \mapsto (ax + b) \bmod p$ với $1 \le a \le p - 1$ và $0 \le b \le p - 1$, từ $\mathbb{F}_p$ tới $\mathbb{F}_p$, là phổ quát nhưng không phổ quát mạnh.
3. Họ của @prop:hash-affine có còn phổ quát mạnh không nếu cố định $b = 0$?
:::

::: exercise exr:hash-not-three {level=2}

1. Cho $p \ge 3$ là một số nguyên tố, và cho $x, y, z \in \mathbb{F}_p$ đôi một khác nhau. Chứng minh rằng $g(z)$ là một hàm của $g(x)$ và $g(y)$ với mỗi $g$ của @prop:hash-affine. Hãy cho các giá trị $c, d, e$ với $\mathbb{P}(g(x) = c, g(y) = d, g(z) = e) = 0$.
2. Chứng minh rằng mỗi họ độc lập $k$-bộ gồm các hàm $U \to R$, với $|U| \ge k$ và $|R| = m$, có ít nhất $m^k$ hàm. Vậy họ của @prop:hash-polynomial nhỏ nhất có thể.
:::

::: exercise exr:hash-fks-double {level=2}
Sửa @alg:hash-fks để ô $i$ nhận một bảng thứ hai gồm $2b_i^2$ ngăn, và giả sử $p > 2n^2$. Chứng minh rằng mỗi lần thử của các bước 4 và 5 thành công với xác suất lớn hơn $\frac{3}{4}$, nên số lần thử kỳ vọng cho mỗi ô nhỏ hơn $\frac{4}{3}$. Chứng minh thêm rằng tầng thứ hai có ít hơn $8n$ ngăn. Khi nào thì sự đánh đổi này đáng giá?
:::

::: exercise exr:hash-cuckoo-compute {level=2}
Dùng `CuckooRun` trong mã của chương. Chèn các khóa $0, \dots, 9999$ với $r = 11\,000$ và với $r = 9000$. Với mỗi $r$, thực hiện $100$ lần chạy với $L = 591$, giá trị của `MaxLoop(11000, 0.1)`, tất cả rút từ cùng một bộ sinh `rand.NewPCG(2026, r)`. Cho biết số lần chạy cần băm lại, số lần chạy mà các khóa hoàn toàn không đặt được, và số lần đặt trung bình. Giải thích các kết quả bằng @thm:hash-cuckoo và @prop:hash-cuckoo-placeable.
:::

::: exercise exr:hash-cuckoo-tight {level=2}
Cho $h_1$ và $h_2$ là ngẫu nhiên hoàn toàn, cho $n \ge 3$ và cho $n \le r \le 2n$. Gọi $A$ là biến cố có ba khóa nào đó của $S$ chung cả hai ô của chúng, khi đó không đặt được các khóa. Dùng bất đẳng thức $\mathbb{P}(\bigcup_T A_T) \ge \sum_T \mathbb{P}(A_T) - \sum_{T \ne T'} \mathbb{P}(A_T \cap A_{T'})$ trên các bộ ba $T$ để chứng minh rằng $\mathbb{P}(A) \ge c/n$ với một hằng số $c > 0$ và mọi $n$ đủ lớn. Vậy phần 2 của @thm:hash-cuckoo có bậc đúng.
:::

::: exercise exr:hash-bloom-exact {level=2}
Tính tỷ lệ chính xác $\rho$ của một bộ lọc Bloom với một khóa và $k = 2$, với $m = 2$ và với $m = 3$, từ phân phối của số bit một. So sánh với tỷ lệ cổ điển $(1 - p_0)^k$, và kiểm tra rằng kết quả phù hợp với phần 2 của @prop:hash-bloom-rate.
:::

::: exercise exr:hash-stash {level=3}
Một kho phụ gồm $s$ ô giữ nhiều nhất $s$ khóa trong một danh sách mà mỗi phép tra cứu đều đọc. Độ dư của một đồ thị chim cu $G$ là $\operatorname{ex}(G) = \sum_K \max(0, e_K - v_K)$, tổng trên các thành phần $K$ của $G$, với $e_K$ cạnh và $v_K$ đỉnh.

1. Chứng minh rằng ta đặt được các khóa vào hai bảng và một kho phụ gồm $s$ ô đúng khi $\operatorname{ex}(G) \le s$. Đây là một bổ đề của Kirsch, Mitzenmacher và Wieder [@kirschmitzenmacherwieder2010]; xem [@aumullerdietzfelbingerwoelfel2012, Lemma 1 and Appendix A].
2. Tìm độ dư của đồ thị trong @fig:hash-cuckoo-graph khi có $F$, và của một đồ thị gồm bốn cạnh song song.
3. Một kho phụ gồm $s$ ô thất bại với xác suất $O(n^{-s-1})$ trong mô hình của @sec:hash-known. Với $s$ nào thì bậc này dưới $10^{-20}$ khi $n = 10^6$?
:::

::: exercise exr:hash-space-random {level=3}
Cho cấu trúc của @prop:hash-space-lower viết một xâu ngẫu nhiên $\sigma(S, R)$ gồm $B$ bit, trong đó $R$ là một hạt giống ngẫu nhiên có hữu hạn giá trị. Giả sử luôn có $S \subseteq Q(\sigma(S, R))$, và $\mathbb{P}(y \in Q(\sigma(S, R))) \le \varepsilon$ với mọi $S$ và mọi $y \notin S$. Cho $\eta > 0$.

1. Chứng minh rằng với mỗi $S$, tập $Q(\sigma(S, R)) \setminus S$ có nhiều nhất $(1 + \eta)\varepsilon(u - n)$ khóa với xác suất ít nhất $\eta/(1 + \eta)$.
2. Suy ra rằng có một giá trị $r_0$ của $R$ làm cho điều này đúng với ít nhất một tỷ phần $\eta/(1 + \eta)$ của tất cả các tập $S$.
3. Chứng minh rằng $B \ge n\log_2 \frac{u}{n + (1 + \eta)\varepsilon(u - n)} - \log_2\frac{1 + \eta}{\eta}$.
4. Với $\eta = 1/n$, chứng minh rằng $B \ge n\log_2\frac{u}{n + \varepsilon(u - n)} - \log_2(n + 1) - 1.45$.
:::

::: exercise exr:hash-fingerprints {level=3}
Giả sử với mọi tập $S$ gồm $n$ khóa có một hàm $g \colon U \to \{0, \dots, n - 1\}$ là đơn ánh trên $S$ và lưu được trong $an$ bit, với một hằng số $a$. Cho $\varphi \colon U \to \{0, \dots, 2^f - 1\}$ là ngẫu nhiên hoàn toàn. Lưu $\varphi(x)$ trong ô $g(x)$ của một mảng gồm $n$ ô, với $x \in S$, và trả lời “có” cho $y$ khi ô $g(y)$ chứa $\varphi(y)$.

1. Chứng minh rằng cấu trúc này trả lời “có” cho mọi khóa của $S$, và cho một $y \notin S$ cố định với xác suất $2^{-f}$.
2. Tìm $f$ nhỏ nhất cho tỷ lệ $\varepsilon = 0.01$, và so sánh số bit cho mỗi khóa với bộ lọc Bloom và với @prop:hash-space-lower khi $u = 2^{32}$ và $n = 10^6$.
:::

::: exercise exr:hash-linear-probing {level=4}
Bài tập này chứng minh rằng dò tuyến tính với tính độc lập $5$-bộ làm $O(1)$ lần dò theo kỳ vọng ở mức tải $\alpha \le \frac{1}{3}$, theo phương pháp của Pagh, Pagh và Ružić [@paghpaghruzic2009] với các hằng số thô hơn. Một bảng có $r$ ô, được đánh số theo môđun $r$, và chứa $n = \alpha r$ khóa của một tập $S$, được chèn bằng dò tuyến tính theo một thứ tự bất kỳ. Hàm $h$ lấy từ một họ độc lập $5$-bộ với các giá trị phân phối đều trên các ô. Cố định một khóa $x \notin S$, và gọi $T$ là số lần dò của một phép tìm kiếm $x$.

1. Cho $Y_1, \dots, Y_n$ là các biến chỉ thị độc lập $4$-bộ với $\mathbb{P}(Y_i = 1) = \pi_i$, và cho $X = \sum_i Y_i$ và $\mu = \mathbb{E}X$. Chứng minh rằng $\mathbb{E}(X - \mu)^4 \le \mu + 3\mu^2$, và do đó $\mathbb{P}(X \ge \mu + t) \le (\mu + 3\mu^2)/t^4$ với $t > 0$.
2. Một đoạn đầy là một khoảng tối đại gồm các ô đầy. Chứng minh rằng mọi khóa lưu trong một đoạn đầy được băm vào chính đoạn đó, nên có ít nhất $L$ khóa được băm vào một đoạn đầy độ dài $L$. Gọi $R$ là độ dài của đoạn đầy chứa $h(x)$, hoặc $0$ nếu không có. Chứng minh rằng $\mathbb{E}T \le 1 + \mathbb{E}R$.
3. Với $j \ge 0$, cắt các ô thành các khối $B_i = h(x) + \{i2^j, \dots, (i + 1)2^j - 1\}$, với các số nguyên $i$. Cho $I$ là một khoảng chứa $h(x)$, có độ dài $L$ với $4 \cdot 2^j \le L < 8 \cdot 2^j$, và có ít nhất $L$ khóa được băm vào nó. Chứng minh rằng một trong $16$ khối với $-8 \le i \le 7$ có ít nhất $\frac{2}{3}2^j$ khóa được băm vào nó.
4. Dùng các bước 1 và 3, và tính độc lập của các giá trị của bốn khóa bất kỳ của $S$ khi biết $h(x)$, để chứng minh $\mathbb{P}(4 \cdot 2^j \le R < 8 \cdot 2^j) \le 16 \cdot 54 \cdot 4^{-j}$. Suy ra $\mathbb{E}T \le 13\,828$.
:::

::: exercise exr:hash-lean {level=2 lean=true}
Trong Lean, hãy chứng minh bước sau của @prop:hash-affine: với một số nguyên tố $p$ và $x \ne y$ trong $\mathbb{Z}/p\mathbb{Z}$, ánh xạ $(a, b) \mapsto (ax + b, ay + b)$ là một song ánh của $(\mathbb{Z}/p\mathbb{Z})^2$. Hãy cho ánh xạ ngược một cách tường minh.

```lean
import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic

theorem affine_pair_bijective (p : ℕ) [Fact p.Prime] (x y : ZMod p) (hxy : x ≠ y) :
    Function.Bijective
      (fun ab : ZMod p × ZMod p => (ab.1 * x + ab.2, ab.1 * y + ab.2)) := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng một hàm băm trông có vẻ ngẫu nhiên là đủ tốt. Dùng @ex:hash-months và @pit:hash-hidden để giải thích điều mà một hàm cố định không thể hứa.
- @thm:hash-cuckoo cần các bảng đầy chưa tới một nửa, nhưng @exr:hash-cuckoo-compute cho thấy một sự thay đổi đột ngột gần $r = n$. Chứng minh và các lần chạy, mỗi thứ cho bạn biết điều gì?
- *Dạy lại cho người khác.* Hãy giải thích @alg:hash-fks trên bảng trong mười phút. Vì sao một tầng cần khoảng $n^2$ ô, và vì sao $\sum_i b_i^2 < 4n$ với xác suất lớn hơn một nửa?
- Dự án: dựng một bộ lọc Bloom và bảng dấu vân tay của @exr:hash-fingerprints cho $n = 10^5$ khóa và $\varepsilon = 0.01$, có ghi hạt giống. Dùng @alg:hash-fks làm $g$, và tính cả nhiều nhất $4n$ ô và khoảng $n + 1$ hàm, mỗi hàm khoảng $62$ bit, của nó. Đo các tỷ lệ và tổng số bit cho mỗi khóa, và so sánh chúng với @prop:hash-space-lower.
