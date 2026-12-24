---
title: "Từ các họ trải đến một cận tốt hơn"
source: content/D7-extremal-combinatorics/07-sunflowers/03-sunf-spread.md
source_hash: "ed371fd7"
translator: agent
reviewed_by: ""
---

Chứng minh cận của Erdős và Rado bỏ đi một điểm nằm trong nhiều thành viên, rồi lặp lại việc này. Các bước đó làm mất các nhân tử $w$, $w - 1$, ..., tức là tổng cộng $w!$. Ta làm tốt hơn nếu mỗi lần bỏ cả một tập điểm. Sau đó một phép chọn ngẫu nhiên tìm ra các cánh hoa.

## Họ liên kết

::: definition def:sunf-link (Họ liên kết)
Cho $\mathcal{F}$ là một họ và $S$ là một tập hữu hạn. *Họ liên kết* của $S$ trong $\mathcal{F}$ là họ
$$ \mathcal{F}_S = \{ A \setminus S : S \subseteq A \in \mathcal{F} \} . $$
:::

Ánh xạ $A \mapsto A \setminus S$ là đơn ánh trên các thành viên chứa $S$. Vậy $\lvert \mathcal{F}_S \rvert$ là số thành viên của $\mathcal{F}$ chứa $S$. Với một họ $w$-đều $\mathcal{F}$, họ liên kết $\mathcal{F}_S$ là $(w - \lvert S \rvert)$-đều. Nếu họ liên kết chứa một hoa hướng dương có $r$ cánh hoa và lõi $K$, thì $\mathcal{F}$ chứa một hoa hướng dương như vậy với lõi $K \cup S$. Để thấy điều này, hãy thêm $S$ vào mỗi tập của nó.

Nhắc lại từ @def:kkc-spread rằng một họ hữu hạn khác rỗng $\mathcal{H}$ là $\tau$-trải nếu với mọi tập hữu hạn $T$, tỉ phần các thành viên chứa $T$ không quá $\tau^{\lvert T \rvert}$. Trong D4, đây là một [[spread-measure|độ đo trải]] cho mọi thành viên cùng một xác suất. Với $\tau < 1$, điều này có nghĩa là các tập $T$ lớn nằm trong ít thành viên. Ví dụ, lấy $w$ khối rời nhau, mỗi khối có $m$ điểm, và lấy tất cả $m^w$ tập có một điểm trong mỗi khối. Một tập $T$ có không quá một điểm trong mỗi khối nằm trong một tỉ phần $m^{-\lvert T \rvert}$ các thành viên, và mọi tập khác không nằm trong thành viên nào. Vậy họ này là $\frac 1m$-trải.

::: lemma lem:sunf-spread-link (Một họ liên kết trải)
Cho $\kappa > 0$ và $w \ge 1$, và cho $\mathcal{F}$ là một họ $w$-đều hữu hạn có nhiều hơn $\kappa^w$ thành viên. Khi đó có một tập $S$ với $\lvert S \rvert < w$ sao cho họ liên kết $\mathcal{F}_S$ khác rỗng và $\frac{1}{\kappa}$-trải.
:::

::: proof
Xét mọi tập con $S$ của các thành viên của $\mathcal{F}$ thỏa mãn
$$ \lvert \mathcal{F}_S \rvert \ge \kappa^{-\lvert S \rvert} \, \lvert \mathcal{F} \rvert . $$ {#eq:sunf-heavy}
Tập rỗng là một trong số đó. Cho $S$ là một tập như vậy có số điểm lớn nhất. Họ liên kết $\mathcal{F}_S$ khác rỗng, vì $\lvert \mathcal{F} \rvert > 0$. Nếu $\lvert S \rvert = w$ thì $S$ là một thành viên và $\mathcal{F}_S = \{\emptyset\}$. Nhưng vế phải của @eq:sunf-heavy là $\kappa^{-w} \lvert \mathcal{F} \rvert > 1$, mâu thuẫn. Vậy $\lvert S \rvert < w$.

Bây giờ cho $T$ là một tập hữu hạn khác rỗng. Nếu $T$ giao với $S$, hoặc nếu không thành viên nào của $\mathcal{F}$ chứa $S \cup T$, thì không thành viên nào của $\mathcal{F}_S$ chứa $T$. Trong trường hợp còn lại, số thành viên của $\mathcal{F}_S$ chứa $T$ là $\lvert \mathcal{F}_{S \cup T} \rvert$. Tập $S \cup T$ lớn hơn $S$, nên @eq:sunf-heavy không đúng với nó. Do đó
$$ \lvert \mathcal{F}_{S \cup T} \rvert < \kappa^{-\lvert S \rvert - \lvert T \rvert} \, \lvert \mathcal{F} \rvert \le \kappa^{-\lvert T \rvert} \, \lvert \mathcal{F}_S \rvert . $$
Với $T = \emptyset$, tỉ phần là 1, và điều này được phép.
:::

::: example ex:sunf-link (Chín bộ ba)
Cho $\mathcal{F}$ là họ có chín thành viên
$$ 123, \; 124, \; 125, \; 126, \; 127, \; 147, \; 345, \; 367, \; 456 , $$
và cho $\kappa = 2$. Vì $9 > 2^3$, ta áp dụng được bổ đề. Một tập có 2 điểm thỏa mãn @eq:sunf-heavy nếu nó nằm trong ít nhất $\frac 94$ thành viên, tức là trong ít nhất 3 thành viên. Cặp $12$ nằm trong năm thành viên. Mọi cặp khác nằm trong không quá hai thành viên. Vậy chứng minh lấy $S = \{1, 2\}$, và họ liên kết là họ $\{3\}, \{4\}, \{5\}, \{6\}, \{7\}$, như trong @fig:sunf-link. Mỗi điểm nằm trong $\frac 15 \le \frac 12$ số thành viên của họ liên kết, nên họ này là $\frac 12$-trải. Năm thành viên của $\mathcal{F}$ chứa tập $12$ tạo thành một hoa hướng dương.
:::

::: figure fig:sunf-link {fig=d7-sunf-link width=1}
Họ của @ex:sunf-link. Bên trái: chín thành viên là các hàng, và các điểm $1, \dots, 7$ là các cột. Năm hàng được đánh dấu chứa tập $S = \{1, 2\}$. Bên phải: họ liên kết của $S$ có năm thành viên $\{3\}, \dots, \{7\}$.
:::

## Các phần ngẫu nhiên

::: theorem thm:sunf-log-bound (Một cận có lôgarit)
Cho $w \ge 1$ và $r \ge 2$. Mọi họ gồm nhiều hơn
$$ \Big( 32 \, r \, \big( \lfloor \log_2 w \rfloor + 1 \big) \Big)^w $$ {#eq:sunf-log-bound}
tập phân biệt, mỗi tập có $w$ điểm, chứa một hoa hướng dương có $r$ cánh hoa.
:::

Để chứng minh, ta cần cận cho các ngưỡng từ D4. Cho $X$ là một tập hữu hạn và $\mathcal{U}$ là một tập trên không tầm thường gồm các tập con của $X$. Điều này có nghĩa là cùng với một tập, nó chứa mọi tập con lớn hơn của $X$, nó khác rỗng, và nó không chứa $\emptyset$. Cho $X_p$ là một tập con ngẫu nhiên của $X$ chứa mỗi điểm với xác suất $p$, một cách độc lập. Xác suất $\mathbb{P}(X_p \in \mathcal{U})$ tăng theo $p$, và bằng $\frac 12$ tại xác suất tới hạn $p_c(\mathcal{U})$. Giả sử các phần tử tối tiểu của $\mathcal{U}$ có không quá $\ell$ điểm. Nếu họ các phần tử tối tiểu là $\tau$-trải, thì @cor:kkc-fknp cho
$$ p_c(\mathcal{U}) \le 16 \, \tau \, \big( \lfloor \log_2 \ell \rfloor + 1 \big) . $$ {#eq:sunf-fknp}

::: proof
Kế hoạch: ta chuyển sang một họ liên kết trải. Ta xếp mỗi điểm một cách ngẫu nhiên vào một trong $2r$ phần. Mỗi phần chứa một thành viên của họ liên kết với xác suất ít nhất $\frac 12$, nên tính trung bình có ít nhất $r$ phần như vậy. Các phần rời nhau, nên điều này cho $r$ thành viên rời nhau của họ liên kết.

*Bước 1, họ liên kết.* Cho $\mathcal{F}$ là họ đã cho. Nếu nó vô hạn, ta thay nó bằng một họ con hữu hạn vẫn đủ lớn. Đặt $L = \lfloor \log_2 w \rfloor$ và $\kappa = 32 r (L + 1)$. Theo @lem:sunf-spread-link, có một tập $S$ với $\lvert S \rvert < w$ sao cho $\mathcal{H} = \mathcal{F}_S$ khác rỗng và $\frac 1\kappa$-trải. Mọi thành viên của $\mathcal{H}$ có $w' = w - \lvert S \rvert$ điểm, và $1 \le w' \le w$.

*Bước 2, tập trên.* Cho $X$ là hợp của các thành viên của $\mathcal{H}$, một tập hữu hạn. Cho $\mathcal{U}$ là họ gồm mọi tập con của $X$ chứa một thành viên của $\mathcal{H}$. Đây là một tập trên. Nó khác rỗng, và $\emptyset \notin \mathcal{U}$ vì $w' \ge 1$. Mọi thành viên của $\mathcal{H}$ có cùng kích thước, nên không thành viên nào chứa một thành viên khác, và các phần tử tối tiểu của $\mathcal{U}$ đúng là các thành viên của $\mathcal{H}$. Theo @eq:sunf-fknp với $\tau = \frac 1\kappa$ và $\ell = w' \le w$, ta có
$$ p_c(\mathcal{U}) \le \frac{16}{\kappa} \, \big( \lfloor \log_2 w' \rfloor + 1 \big) \le \frac{16 (L + 1)}{32 r (L + 1)} = \frac{1}{2r} . $$

*Bước 3, các phần.* Xếp mỗi điểm của $X$ vào một trong các phần $X_1, \dots, X_{2r}$, mỗi phần với xác suất $\frac{1}{2r}$, độc lập với các điểm khác. Cố định $i$. Tập $X_i$ chứa mỗi điểm với xác suất $\frac{1}{2r}$, một cách độc lập. Vậy nó có cùng luật với $X_p$ khi $p = \frac{1}{2r} \ge p_c(\mathcal{U})$, và nó chứa một thành viên của $\mathcal{H}$ với xác suất ít nhất $\frac 12$. Gọi $N$ là số các $i$ mà điều này xảy ra. Kỳ vọng của một tổng là tổng của các kỳ vọng, nên
$$ \mathbb{E}[N] \ge 2r \cdot \frac 12 = r . $$
Một biến ngẫu nhiên luôn nhận được một giá trị không nhỏ hơn kỳ vọng của nó. Vậy có một phân hoạch của $X$ mà ít nhất $r$ phần chứa một thành viên của $\mathcal{H}$.

*Bước 4, hoa hướng dương.* Chọn $r$ phần như vậy và một thành viên của $\mathcal{H}$ trong mỗi phần. Cả $r$ thành viên này đều khác rỗng và nằm trong các phần rời nhau, nên chúng phân biệt và đôi một rời nhau. Chúng tạo thành một hoa hướng dương trong $\mathcal{H}$ có lõi rỗng. Nếu thêm $S$ vào mỗi thành viên đó, ta được một hoa hướng dương trong $\mathcal{F}$ có $r$ cánh hoa và lõi $S$.
:::

@fig:sunf-random-parts minh họa Bước 3 với $r = 3$. Định lý của D4 làm phần việc khó. Nó nói rằng một phần ngẫu nhiên có mật độ $\frac{1}{2r}$ chứa trọn một thành viên, mặc dù một thành viên cố định chỉ nằm trong phần đó với xác suất rất nhỏ $(2r)^{-w'}$.

::: figure fig:sunf-random-parts {fig=d7-sunf-random-parts width=0.64}
Một phân hoạch ngẫu nhiên của 36 điểm thành $2r = 6$ phần, với $r = 3$. Chữ số tại một điểm là số thứ tự của phần chứa nó. Các thành viên của họ là 60 cặp điểm kề nhau trong lưới. Các cặp nằm trọn trong một phần được nối bằng các đoạn thẳng. Ba đoạn đậm từ ba phần khác nhau tạo thành một hoa hướng dương có lõi rỗng.
:::

::: pitfall pit:sunf-independent-parts (Các phần không độc lập)
Mỗi phần riêng lẻ $X_i$ là một tập ngẫu nhiên có các điểm độc lập. Nhưng các phần khác nhau phụ thuộc lẫn nhau: nếu một điểm nằm trong $X_1$ thì nó không nằm trong $X_2$. Vì vậy ta không được nhân xác suất của các biến cố ứng với các phần khác nhau. Chứng minh không làm điều này. Nó cộng các kỳ vọng, và việc đó không cần tính độc lập.
:::

Định lý đúng với mọi $w \ge 1$ và $r \ge 2$, nhưng với $w$ nhỏ nó nói ít hơn cận của Erdős và Rado. Mục tiếp theo tìm chỗ chính xác mà điều này thay đổi.

::: check chk:sunf-spread
1. Cho $\mathcal{F}$ là họ gồm tất cả 45 cặp trong $[10]$. Với những $\tau$ nào thì họ này là $\tau$-trải?
2. Trong @ex:sunf-link, lấy $\kappa = 1$. Chứng minh của @lem:sunf-spread-link có thể chọn những tập $S$ nào?
3. Chứng minh của @thm:sunf-log-bound dùng ở đâu việc họ liên kết có các thành viên gồm ít nhất một điểm?
:::
