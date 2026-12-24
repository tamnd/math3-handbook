---
title: "Bổ đề chính quy"
source: content/D7-extremal-combinatorics/04-regularity-lemma/04-szrl-regularity.md
source_hash: "66205efb"
translator: agent
reviewed_by: ""
---

## Chứng minh bằng cách tăng năng lượng

::: theorem thm:szrl-regularity (Bổ đề chính quy Szemerédi)
Cho $0 < \varepsilon \le 1$, và cho $m_0 \ge 1$ là một số nguyên. Có một số nguyên $M = M(\varepsilon, m_0)$ với tính chất sau. Cho $G$ là một đồ thị có $n \ge 1$ đỉnh, và cho $\mathcal{P}_0$ là một phân hoạch của tập đỉnh của nó có không quá $m_0$ phần. Khi đó có một phân hoạch $\varepsilon$-chính quy mịn hơn $\mathcal{P}_0$ và có không quá $M$ phần.

Nói riêng, với $m_0 = 1$: mọi đồ thị đều có một phân hoạch $\varepsilon$-chính quy với không quá $M(\varepsilon, 1)$ phần.
:::

::: proof
Kế hoạch: ta áp dụng @lem:szrl-energy-boost chừng nào phân hoạch còn chưa chính quy. Cận của năng lượng cho một cận của số bước, và từ đó ta có một cận của số phần.

Nếu $\mathcal{P}_s$ đã được định nghĩa và không $\varepsilon$-chính quy, gọi $\mathcal{P}_{s+1}$ là phân hoạch mịn hơn $\mathcal{P}_s$ mà @lem:szrl-energy-boost cho. Khi đó $q(\mathcal{P}_{s+1}) > q(\mathcal{P}_s) + \varepsilon^5$. Theo @eq:szrl-energy-range, $s \, \varepsilon^5 \le q(\mathcal{P}_s) - q(\mathcal{P}_0) \le 1$ với mỗi $s$ mà $\mathcal{P}_s$ được định nghĩa. Vậy $s \le \varepsilon^{-5}$, và quá trình dừng ở một phân hoạch $\varepsilon$-chính quy sau không quá $S = \lfloor \varepsilon^{-5} \rfloor$ bước.

Đặt $k_0 = m_0$ và $k_{s+1} = k_s \, 2^{k_s + 1}$. Hàm $k \, 2^{k+1}$ tăng theo $k$, nên theo quy nạp $\mathcal{P}_s$ có không quá $k_s$ phần. Các số $k_s$ tăng theo $s$, nên $M = k_S$ là một cận chỉ phụ thuộc vào $\varepsilon$ và $m_0$.
:::

Định lý này là **bổ đề chính quy Szemerédi**. Ta thường cần dạng có một phân hoạch $\mathcal{P}_0$ cho trước. Chẳng hạn, nếu $G$ là đồ thị hai phía với các phía $A$ và $B$ thì ta lấy $\mathcal{P}_0 = \{A, B\}$, và mỗi phần của kết quả nằm trong một phía.

@fig:szrl-iteration cho thấy năng lượng trong một lần chạy của một chương trình, mỗi bước cắt một cặp. Nó luôn cách xa mức trần 1.

::: figure fig:szrl-iteration {fig=d7-szrl-iteration width=0.8}
Năng lượng sau mỗi bước của chương trình trong @sec:szrl-computing. Đồ thị là ngẫu nhiên, có 240 đỉnh và ba nhóm ẩn, mỗi nhóm 80 đỉnh, như trong @fig:szrl-opening. Các phân hoạch có 1, 4, 6, 8, 10, 12 và 14 phần. Đường nét đứt ở mức 0.311 là năng lượng của các nhóm ẩn. Đường ở mức 0.470 là mật độ $d(V, V)$, một cận trên của năng lượng của mọi phân hoạch. Đường ở mức 1 là mức trần trong chứng minh.
:::

Các phần mà bổ đề tìm được có thể có kích thước khác nhau. Điều này không thuận tiện cho nhiều ứng dụng, nên bây giờ ta làm cho các phần bằng nhau.

## Các phần bằng nhau

::: definition def:szrl-equitable (Phân hoạch cân bằng)
Một **phân hoạch cân bằng** của một tập hữu hạn là một phân hoạch trong đó kích thước của hai phần bất kỳ hơn kém nhau không quá 1.
:::

Nếu một phân hoạch cân bằng của $n$ phần tử có $k$ phần thì mỗi phần có $\lfloor n/k \rfloor$ hoặc $\lceil n/k \rceil$ phần tử. Với các phân hoạch cân bằng, ta có thể đếm các cặp thay cho việc cộng các trọng số.

::: theorem thm:szrl-equitable (Bổ đề chính quy với các phần bằng nhau)
Cho $0 < \varepsilon \le 1$, và cho $m_0 \ge 1$ là một số nguyên. Có một số nguyên $M = M(\varepsilon, m_0)$ với tính chất sau. Mọi đồ thị có $n \ge m_0$ đỉnh đều có một phân hoạch cân bằng $\{V_1, \dots, V_k\}$ của tập đỉnh với $m_0 \le k \le M$, sao cho trong $k^2$ cặp có thứ tự $(V_i, V_j)$, kể cả khi $i = j$, có không quá $\varepsilon k^2$ cặp không $\varepsilon$-chính quy.
:::

::: lemma lem:szrl-equalize (Làm cho các phần bằng nhau)
Cho $\mathcal{Q}$ là một phân hoạch của tập đỉnh của một đồ thị có $n$ đỉnh, và cho $\mathcal{Q}$ có không quá $\ell$ phần. Cho $1 \le K \le n$ là một số nguyên. Khi đó có một phân hoạch cân bằng $\mathcal{R}$ với đúng $K$ phần và $q(\mathcal{R}) \ge q(\mathcal{Q}) - \frac{4 \ell}{K}$.
:::

::: proof
Kế hoạch: ta xếp các đỉnh thành một dãy, hết phần này đến phần khác, rồi cắt dãy thành $K$ đoạn có độ dài gần bằng nhau. Chỉ có ít đoạn giao với hai phần của $\mathcal{Q}$.

Viết $n = K s + r$ với $0 \le r < K$ và $s \ge 1$. Viết các đỉnh thành một dãy, hết phần này đến phần khác. Cắt dãy thành $r$ đoạn có $s + 1$ đỉnh và $K - r$ đoạn có $s$ đỉnh. Đó là $\mathcal{R}$. Một đoạn không nằm trọn trong một phần của $\mathcal{Q}$ phải chứa một chỗ mà một phần kết thúc và phần tiếp theo bắt đầu. Vậy có không quá $\ell - 1$ đoạn như thế. Gọi $U$ là hợp của các đoạn này. Khi đó $\lvert U \rvert \le \ell (s + 1) \le 2 \ell s \le \frac{2 \ell n}{K}$.

Gọi $\mathcal{S}$ là phân hoạch mịn chung của $\mathcal{Q}$ và $\mathcal{R}$. Theo @lem:szrl-energy-pair, $q(\mathcal{S}) \ge q(\mathcal{Q})$. Bây giờ ta so sánh $\mathcal{S}$ với $\mathcal{R}$. Hai phần $R$ và $R'$ của $\mathcal{R}$ nằm ngoài $U$ cũng là các phần của $\mathcal{S}$, và chúng đóng góp như nhau vào cả hai năng lượng. Với mọi cặp $(R, R')$ khác, phần đóng góp vào $q(\mathcal{S})$ không quá $\lvert R \rvert \, \lvert R' \rvert / n^2$, và phần đóng góp vào $q(\mathcal{R})$ ít nhất là 0. Các cặp có $R \subseteq U$ hoặc $R' \subseteq U$ có tổng trọng số không quá $2 \lvert U \rvert n / n^2$. Vậy $q(\mathcal{S}) - q(\mathcal{R}) \le \frac{2 \lvert U \rvert}{n} \le \frac{4 \ell}{K}$.
:::

::: proof (Chứng minh của @thm:szrl-equitable)
Kế hoạch: trong mỗi bước, ta làm mịn bằng @lem:szrl-energy-boost và tăng được hơn $\frac{\varepsilon^5}{4}$. Sau đó ta làm cho các phần bằng nhau bằng @lem:szrl-equalize và mất không quá một nửa phần tăng này. Nếu đồ thị quá nhỏ để thực hiện một bước, ta lấy các đỉnh đơn lẻ.

Đặt $c = \lceil 32 \, \varepsilon^{-5} \rceil$. Đặt $k_0 = m_0$ và $k_{s+1} = c \, k_s \, 2^{k_s + 1}$, rồi đặt $S = \lfloor 8 \varepsilon^{-5} \rfloor$ và $M = k_S$. Các số này chỉ phụ thuộc vào $\varepsilon$ và $m_0$, và $k_0 < k_1 < \dots$

Nếu $n \le M$, lấy phân hoạch thành các đỉnh đơn lẻ. Nó có $k = n \ge m_0$ phần, và mọi cặp đều $\varepsilon$-chính quy.

Cho $n > M$. Bắt đầu với một phân hoạch cân bằng $\mathcal{P}_0$ có $k_0 = m_0$ phần. Giả sử $\mathcal{P}_s$ là một phân hoạch cân bằng có đúng $k = k_s$ phần, trong đó $s \le S$. Nếu có không quá $\varepsilon k^2$ cặp có thứ tự của nó không $\varepsilon$-chính quy, ta dừng. Nếu không, mỗi phần có ít nhất $\lfloor n/k \rfloor \ge \frac{n}{2k}$ đỉnh, vì $n \ge k$. Vậy các cặp không chính quy có tổng trọng số lớn hơn $\varepsilon k^2 \cdot \frac{1}{4k^2} = \frac{\varepsilon}{4}$. Theo @eq:szrl-boost, có một phân hoạch $\mathcal{Q}$ mịn hơn $\mathcal{P}_s$ với không quá $\ell = k \, 2^{k+1}$ phần và $q(\mathcal{Q}) > q(\mathcal{P}_s) + \frac{\varepsilon^5}{4}$. Nếu $s < S$, ta áp dụng @lem:szrl-equalize với $K = k_{s+1} = c \ell \le M < n$ và được một phân hoạch cân bằng $\mathcal{P}_{s+1}$ có $k_{s+1}$ phần, với
$$ q(\mathcal{P}_{s+1}) \ge q(\mathcal{Q}) - \frac{4}{c} > q(\mathcal{P}_s) + \frac{\varepsilon^5}{4} - \frac{\varepsilon^5}{8} = q(\mathcal{P}_s) + \frac{\varepsilon^5}{8} . $$

Giả sử quá trình không dừng ở bất kỳ $s \le S$ nào. Khi đó có một phân hoạch mịn hơn $\mathcal{P}_S$ với năng lượng lớn hơn $S \frac{\varepsilon^5}{8} + \frac{\varepsilon^5}{4} > (S + 1) \frac{\varepsilon^5}{8} > 1$. Điều này mâu thuẫn với @eq:szrl-energy-range. Vậy quá trình dừng ở một $s \le S$ nào đó, và phân hoạch có $k_s$ phần với $m_0 \le k_s \le M$.
:::

Cận dưới $m_0$ có ích: $k$ cặp $(V_i, V_i)$ chiếm tỉ lệ không quá $\frac{1}{m_0}$ trong tất cả các cặp, nên với $m_0$ lớn, các cạnh nằm bên trong các phần không đáng kể. Dạng tiếp theo là dạng mà ta dùng cùng với @prop:szrl-cleaning.

::: corollary cor:szrl-equitable-weights (Các phần bằng nhau và trọng số)
Cho $0 < \varepsilon \le 1$, và cho $m_0 \ge 1$ là một số nguyên. Có một số nguyên $M$ sao cho mọi đồ thị có $n \ge m_0$ đỉnh đều có một phân hoạch cân bằng thành $k$ phần với $m_0 \le k \le M$ và là phân hoạch $\varepsilon$-chính quy theo nghĩa của @def:szrl-regular-partition. Mỗi phần có ít nhất $\frac{n}{2M}$ và không quá $\frac{2n}{m_0}$ đỉnh.
:::

::: proof
Lấy phân hoạch của @thm:szrl-equitable cho $\frac{\varepsilon}{4}$ và $m_0$. Một cặp không $\varepsilon$-chính quy thì cũng không $\frac{\varepsilon}{4}$-chính quy, nên có không quá $\frac{\varepsilon}{4} k^2$ cặp như vậy. Vì $k \le n$, mỗi phần có ít nhất $\lfloor n/k \rfloor \ge \frac{n}{2k}$ và không quá $\lceil n/k \rceil \le \frac{2n}{k}$ đỉnh. Vậy mỗi cặp có trọng số không quá $\frac{4}{k^2}$, và các cặp không chính quy có tổng trọng số không quá $\varepsilon$.
:::

## Đồ thị rút gọn

::: definition def:szrl-reduced-graph (Đồ thị rút gọn)
Cho $\{V_1, \dots, V_k\}$ là một phân hoạch của tập đỉnh của một đồ thị, và cho $\varepsilon > 0$ và $\delta > 0$. **Đồ thị rút gọn** $R$ với các tham số $\varepsilon$ và $\delta$ có các đỉnh $1, \dots, k$. Hai đỉnh khác nhau $i$ và $j$ kề nhau trong $R$ nếu cặp $(V_i, V_j)$ là $\varepsilon$-chính quy và $d(V_i, V_j) \ge \delta$.
:::

Những cạnh của $G$ mà không ứng với cạnh nào của $R$ được chia thành ba loại, như trong @fig:szrl-reduced. Các cạnh này không nhiều.

::: figure fig:szrl-reduced {fig=d7-szrl-reduced width=1}
Sơ đồ của một phân hoạch có 6 phần và đồ thị rút gọn của nó. (a) Một dải giữa hai phần biểu diễn tất cả các cạnh giữa chúng, và dải càng đậm khi mật độ càng lớn. Ba loại cạnh mà đồ thị rút gọn bỏ qua là các cạnh nằm bên trong một phần (các vòng), một cặp không chính quy (nét đứt) và các cặp có mật độ nhỏ (đường mảnh). (b) Đồ thị rút gọn có một đỉnh cho mỗi phần và một cạnh cho mỗi cặp chính quy dày.
:::

::: proposition prop:szrl-cleaning (Các cạnh nằm ngoài đồ thị rút gọn)
Cho $\{V_1, \dots, V_k\}$ là một phân hoạch $\varepsilon$-chính quy của tập đỉnh của một đồ thị $G$ có $n$ đỉnh, và cho $\lvert V_i \rvert \le \beta n$ với mỗi $i$. Cho $R$ là đồ thị rút gọn với các tham số $\varepsilon$ và $\delta$. Khi đó có không quá $\frac{\beta + \varepsilon + \delta}{2} \, n^2$ cạnh của $G$ không nằm giữa hai phần $V_i$ và $V_j$ mà $ij$ là một cạnh của $R$.
:::

::: proof
Bên trong các phần có không quá $\frac{1}{2} \sum_i \lvert V_i \rvert^2 \le \frac{1}{2} \beta n \sum_i \lvert V_i \rvert = \frac{\beta}{2} n^2$ cạnh. Mỗi cặp không chính quy $\{V_i, V_j\}$ với $i \ne j$ có không quá $\lvert V_i \rvert \, \lvert V_j \rvert$ cạnh, và xuất hiện theo cả hai thứ tự trong tổng của @def:szrl-regular-partition. Vậy các cặp này có không quá $\frac{\varepsilon}{2} n^2$ cạnh. Các cặp có mật độ nhỏ hơn $\delta$ có không quá $\delta \sum_{i < j} \lvert V_i \rvert \, \lvert V_j \rvert \le \frac{\delta}{2} n^2$ cạnh.
:::

Vậy một chứng minh bằng tính chính quy có ba bước. Lấy một phân hoạch chính quy của $G$. Xóa một số ít cạnh nói trong @prop:szrl-cleaning. Sau đó làm việc với $R$: mỗi cạnh của $R$ ứng với một cặp có dáng điệu giống một đồ thị hai phía ngẫu nhiên có mật độ ít nhất $\delta$. Đó là kế hoạch của bổ đề xóa bỏ trong Chương 5.

::: check chk:szrl-regularity
1. Chứng minh của @thm:szrl-regularity có thể cần bao nhiêu bước khi $\varepsilon = 0.1$?
2. Cho $d(V, V) = \frac{1}{2}$ và $m_0 = 1$. Dùng $d^2 \le d$ để chỉ ra rằng chứng minh cần không quá $\frac{1}{4} \varepsilon^{-5}$ bước.
3. Một phân hoạch thỏa mãn @thm:szrl-equitable với $\varepsilon = 0.01$ và $k = 200$ phần, và $n$ chia hết cho 200. Lấy $\delta = 0.05$. Các cạnh nằm ngoài đồ thị rút gọn có thể chiếm tỉ lệ lớn nhất là bao nhiêu của $\frac{n^2}{2}$?
:::
