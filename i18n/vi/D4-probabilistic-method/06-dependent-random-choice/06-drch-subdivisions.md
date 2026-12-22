---
title: Phép chia nhỏ trong đồ thị dày
source: content/D4-probabilistic-method/06-dependent-random-choice/06-drch-subdivisions.md
source_hash: "c4e2b433"
translator: agent
reviewed_by: ""
---

Một [[graph-subdivision|phép chia nhỏ]] của một đồ thị $F$ thay mỗi cạnh của $F$ bằng một đường đi, và các đường đi không có đỉnh trong chung (@def:kur-subdivision). Các đỉnh của $F$ là các đỉnh nhánh. Khi mỗi đường đi có đúng hai cạnh, kết quả là [phép chia nhỏ bậc 1]{.idx} của $F$. Nó có một đỉnh mới trên mỗi cạnh của $F$, và mỗi đỉnh mới có bậc 2.

Phép chia nhỏ bậc 1 của $F$ là đồ thị hai phía. Một phần là $V(F)$, và phần kia chứa các đỉnh mới, mỗi đỉnh có 2 đỉnh kề trong phần thứ nhất. Vậy @lem:drch-embedding áp dụng được với $r = 2$. Với $F = K_k$, phần thứ nhất có $a = k$ đỉnh, và phần thứ hai có $b = \binom{k}{2}$ đỉnh. @fig:drch-subdivision vẽ $K_5$ và phép chia nhỏ bậc 1 của nó.

::: figure fig:drch-subdivision {fig=d4-drch-subdivision width=1}
(a) Đồ thị đầy đủ $K_5$, với 5 đỉnh tô màu nhấn. (b) Phép chia nhỏ bậc 1 của nó: mỗi cạnh trong 10 cạnh có một đỉnh mới ở giữa, vẽ nhỏ và màu xám. Phép chia nhỏ bậc 1 có 15 đỉnh và 20 cạnh.
:::

Bollobás và Thomason, và độc lập là Komlós và Szemerédi, đã chứng minh rằng $c p^2 n$ cạnh buộc một đồ thị có $n$ đỉnh phải chứa một phép chia nhỏ của $K_p$. Vậy một đồ thị có $\varepsilon n^2$ cạnh chứa một phép chia nhỏ của một đồ thị đầy đủ cấp $\sqrt{n}$, nhưng các đường đi có thể dài. Erdős hỏi liệu $\varepsilon n^2$ cạnh có buộc phải có một phép chia nhỏ bậc 1 của một đồ thị đầy đủ cấp $c \sqrt{n}$ không, với $c$ chỉ phụ thuộc vào $\varepsilon$ [@foxsudakov2011, Section 3.2]. Lựa chọn ngẫu nhiên phụ thuộc cho một chứng minh ngắn.

::: theorem thm:drch-subdivision (Phép chia nhỏ bậc 1 của đồ thị đầy đủ) {lean="none: rests on dependent random choice and an embedding; the proof is long"}
Cho $G$ là một đồ thị có $n$ đỉnh và ít nhất $\varepsilon n^2$ cạnh, trong đó $\varepsilon > 0$. Khi đó $G$ chứa phép chia nhỏ bậc 1 của $K_k$ với mọi số nguyên $k$ thỏa $1 \le k \le \varepsilon^{3/2} \sqrt{n}$.
:::

::: proof
Trường hợp $k = 1$ đúng, vì $G$ có một đỉnh. Cho $k \ge 2$. Vì $G$ có ít hơn $n^2/2$ cạnh, $\varepsilon < 1/2$. Bậc trung bình là $d \ge 2 \varepsilon n$. Đặt $r = 2$, $a = k$, và đặt $m = k + \binom{k}{2}$, số đỉnh của phép chia nhỏ bậc 1. Khi đó $m \le k^2 \le \varepsilon^3 n$.

Gọi $t$ là số nguyên dương nhỏ nhất với $\varepsilon^t \le \sqrt{2/n}$. Số này tồn tại, vì $\varepsilon < 1$. Đặt $y = \varepsilon^t$, để $n y^2 \le 2$. Vế trái của @eq:drch-condition ít nhất là
$$ \frac{(2 \varepsilon n)^t}{n^{t-1}} - \frac{n^2}{2} \left( \frac{\varepsilon^3 n}{n} \right)^t = 2^t n y - \frac{n y}{2} \cdot n y^2 \ge 2^t n y - n y \ge n y . $$
Nếu $t = 1$ thì $n y = \varepsilon n \ge \varepsilon^{3/2} \sqrt{n} \ge k$. Nếu $t \ge 2$ thì $\varepsilon^{t-1} > \sqrt{2/n}$ theo cách chọn $t$. Vậy $n y > \varepsilon \sqrt{2n} > \varepsilon^{3/2} \sqrt{n} \ge k$. Trong cả hai trường hợp, điều kiện @eq:drch-condition được thỏa với $a = k$.

Theo @thm:drch-lemma, $G$ có một tập $U$ gồm ít nhất $k \ge 2$ đỉnh trong đó mỗi 2 đỉnh có ít nhất $m = k + \binom{k}{2}$ đỉnh kề chung. Vậy $\lvert U \rvert \ge \max(k, 2)$, và @lem:drch-embedding cho phép chia nhỏ bậc 1 của $K_k$.
:::

Bài tổng quan của Fox và Sudakov lấy $t = \log n / (2 \log (1/\varepsilon))$, một số không nhất thiết nguyên, và trường hợp $t \ge 2$ ở trên xử lý việc làm tròn.

@fig:drch-subdivision-embed minh họa bước nhúng với $k = 4$. Phép chia nhỏ bậc 1 của $K_4$ có $4 + 6 = 10$ đỉnh, nên mỗi cặp của $U$ cần 10 đỉnh kề chung.

::: figure fig:drch-subdivision-embed {fig=d4-drch-subdivision-embed width=1}
Một đồ thị có một tập $U = \{u_1, \dots, u_4\}$ và thêm 12 đỉnh $w_1, \dots, w_{12}$ ở hàng dưới, từ trái sang phải, trong đó $u_i$ kề với mọi $w_j$ có $j \ne i$. Mỗi cặp của $U$ có 10 đỉnh kề chung. Sáu cặp của $U$, theo thứ tự từ điển, lấy các đỉnh giữa $w_3, w_2, w_5, w_1, w_6, w_7$, và các cạnh đậm tạo thành phép chia nhỏ bậc 1 của $K_4$.
:::

## Cận này tốt đến đâu?

Định lý cho cấp $\varepsilon^{3/2} \sqrt{n}$. Alon, Krivelevich và Sudakov [@alonkrivelevichsudakov2003] chứng minh được nhiều hơn bằng một dạng dài hơn của lựa chọn ngẫu nhiên phụ thuộc. Một đồ thị có $n$ đỉnh và $\varepsilon n^2$ cạnh chứa phép chia nhỏ bậc 1 của một đồ thị đầy đủ cấp $\varepsilon \sqrt{n}$, sai khác một thừa số hằng [@foxsudakov2011, Theorem 8.1]. Điều này trả lời câu hỏi của Erdős.

Lũy thừa bậc 1 của $\varepsilon$ không thể hạ thấp hơn [@foxsudakov2011, Section 8]. Giả sử rằng, với một $t \ge 1$ cố định, mọi đồ thị như vậy đều chứa phép chia nhỏ bậc 1 của một đồ thị đầy đủ cấp $\varepsilon^{1 - 1/t} \sqrt{n}$. Lấy đồ thị ngẫu nhiên $G(n, p)$ với $p = n^{-1/2 - 1/(2t)}$. Nó có khoảng $p n^2 / 2$ cạnh, nên $\varepsilon$ vào khoảng $p/2$, và cấp $\varepsilon^{1 - 1/t} \sqrt{n}$ tăng như $n^{1/(2t^2)}$. Nhưng số trung bình các phép chia nhỏ bậc 1 của $K_{2t+2}$ trong $G(n, p)$ dần tới 0, nên với xác suất cao không có phép chia nhỏ nào như vậy. @exr:drch-subdivision-random cho phép đếm này.

Phương pháp cũng xử lý được những đồ thị khác $K_k$. Cho $F$ là một đồ thị có $f \ge 2$ đỉnh và $q$ cạnh. Phép chia nhỏ bậc 1 của nó là đồ thị hai phía với $r = 2$, và có $f + q$ đỉnh. Chứng minh trên tìm được nó trong mọi đồ thị có $n$ đỉnh và $\varepsilon n^2$ cạnh khi $f + q \le \varepsilon^3 n$ và $f \le \varepsilon \sqrt{n}$ (@exr:drch-subdivision-general).

::: check chk:drch-subdivisions
1. Vì sao phép chia nhỏ bậc 1 của một đồ thị là đồ thị hai phía, và phần nào có bậc 2?
2. Trong chứng minh, vì sao $\varepsilon < 1/2$, và vì sao điều này làm cho $t$ nhỏ nhất tồn tại?
3. Với $n = 10^6$ và $\varepsilon = 1/4$, @thm:drch-subdivision cho phép những $k$ nào?
:::
