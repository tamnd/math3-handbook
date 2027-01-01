---
title: "Các tập thông tin và định lý Kuhn"
source: content/C21-game-theory/05-extensive-games/04-exgm-information.md
source_hash: "8a0751c3"
translator: agent
reviewed_by: ""
---

Trong poker, một người chơi không thấy các lá bài của những người khác, và trong trò chơi bài dưới đây, người chơi thứ hai không thấy lá bài của người chơi thứ nhất. Khi đó một người chơi đang đi không biết lịch sử, mà chỉ biết một tập các lịch sử chứa nó. Trong mục này mọi trò chơi đều hữu hạn.

::: definition def:exgm-information-set (Trò chơi dạng mở rộng thông tin không hoàn hảo) {lean="none: không dự định nối với Lean"}
Một trò chơi dạng mở rộng thông tin không hoàn hảo là một trò chơi dạng mở rộng hữu hạn (@def:exgm-extensive-game) cùng với, với mỗi người chơi $i$, một phân hoạch $\mathcal{I}_i$ của $H_i$ sao cho $A(h) = A(h')$ mỗi khi $h$ và $h'$ nằm trong cùng một khối. Mỗi khối $I \in \mathcal{I}_i$ là một **tập thông tin của trò chơi**, hay nói gọn là một tập thông tin của người chơi $i$, và $A(I)$ là tập chung các nước đi. Ta giả sử rằng các tập thông tin khác nhau có các tập nước đi rời nhau.
:::

Khi người chơi $i$ đi tại $h \in I$, cô biết $I$ nhưng không biết lịch sử nào trong $I$ đã xảy ra. Vậy chiến lược của cô không thể phụ thuộc vào nhiều hơn $I$. Một *chiến lược thuần* của người chơi $i$ là một hàm $s_i$ trên $\mathcal{I}_i$ với $s_i(I) \in A(I)$. Dạng chiến lược, các lợi ích @eq:exgm-expected-payoff của nó và phép đếm $|S_i| = \prod_{I \in \mathcal{I}_i} |A(I)|$ của @prop:exgm-strategic-form vẫn đúng với cùng các chứng minh. Một lịch sử $z$ phù hợp với $s$ nếu $s_i(I)$ là nước đi tiếp theo sau mỗi tiền tố của $z$ nằm trong một $I \in \mathcal{I}_i$ nào đó. Một trò chơi thông tin hoàn hảo là trường hợp mà mọi tập thông tin đều có một phần tử. Trong các hình vẽ, một đường nét đứt nối các lịch sử của một tập thông tin.

## Nhớ hoàn hảo

Phân hoạch có thể nói rằng một người chơi quên. Để mô tả những gì cô nhớ, ta dùng *kinh nghiệm* $X_i(h)$ của người chơi $i$ tại một lịch sử $h$. Đó là danh sách các cặp $(I, a)$, theo thứ tự của ván, sao cho một tiền tố $g$ nào đó của $h$ nằm trong $I \in \mathcal{I}_i$ và $(g, a)$ cũng là một tiền tố của $h$. Danh sách này liệt kê các tập thông tin mà tại đó $i$ đã đi trước $h$ và các nước đi mà cô đã đi ở đó.

::: definition def:exgm-perfect-recall (Nhớ hoàn hảo) {lean="none: không dự định nối với Lean"}
Người chơi $i$ có **nhớ hoàn hảo** nếu $X_i(h) = X_i(h')$ mỗi khi $h$ và $h'$ nằm trong cùng một tập thông tin của $i$.
:::

Vậy một người chơi nhớ hoàn hảo không bao giờ quên những gì cô đã biết hay những gì cô đã làm. Hai sự kiện suy ra từ đó. Thứ nhất, không tập thông tin $I$ nào của $i$ chứa một lịch sử $g$ và một lịch sử dài hơn $h$ có $g$ là một tiền tố. Nếu không, $X_i(h)$ sẽ chứa $X_i(g)$ nối tiếp bởi cặp $(I, a)$ với nước đi $a$ sau $g$, nên nó sẽ dài hơn $X_i(g)$. Thứ hai, dọc theo một lịch sử, mỗi tập thông tin của $i$ xuất hiện nhiều nhất một lần. Nếu các tiền tố $g$ và $h$ của một lịch sử nằm trong $I$, thì một tiền tố là tiền tố của tiền tố kia, nên $g = h$ theo sự kiện thứ nhất. Khi có nhớ hoàn hảo, ta viết $X_i(I)$ cho kinh nghiệm chung tại các lịch sử của $I$.

## Các chiến lược hành vi

Một chiến lược hỗn hợp $\sigma_i \in \Delta(S_i)$ rút một kế hoạch đầy đủ ngay từ đầu. Một người chơi cũng có thể chỉ rút nước đi của mình khi cô đến một tập thông tin.

::: definition def:exgm-behavior-strategy (Chiến lược hành vi) {lean="none: không dự định nối với Lean"}
Một **chiến lược hành vi** $\beta_i$ của người chơi $i$ cho, với mỗi $I \in \mathcal{I}_i$, một phân phối xác suất $\beta_i(\cdot \mid I)$ trên $A(I)$. Các lần rút tại các tập thông tin khác nhau là độc lập.
:::

Cả hai loại chiến lược đều cho các xác suất cho các lịch sử kết thúc. Với $z \in Z$, một chiến lược thuần $s_i$ *phù hợp với $z$* nếu $s_i(I)$ là nước đi tiếp theo sau mỗi tiền tố của $z$ trong mỗi $I \in \mathcal{I}_i$. Ta đặt
$$ \rho_i(\sigma_i, z) = \sigma_i \bigl( \{ s_i \in S_i : s_i \text{ phù hợp với } z \} \bigr) , \qquad \rho_i(\beta_i, z) = \prod_{g} \beta_i(a_g \mid I_g) , $$ {#eq:exgm-realization}
trong đó tích chạy trên các tiền tố $g$ của $z$ nằm trong $H_i$, $I_g$ là tập thông tin của $g$, và $a_g$ là nước đi sau $g$. Một bộ chiến lược $s$ đi đến $z$ khi và chỉ khi mỗi $s_i$ phù hợp với $z$, nên một bộ các chiến lược hỗn hợp hay các chiến lược hành vi, rút một cách độc lập, đi đến $z$ với xác suất
$$ \mathbb{P}(z) = p_c(z) \prod_{i \in N} \rho_i(\tau_i, z) , $$ {#eq:exgm-outcome-law}
trong đó mỗi $\tau_i$ là một chiến lược hỗn hợp hoặc một chiến lược hành vi. Số $\rho_i(\tau_i, z)$ là *xác suất hiện thực hóa* của $z$ đối với $\tau_i$. Hai chiến lược của người chơi $i$ là *tương đương* nếu chúng có cùng các xác suất hiện thực hóa. Theo @eq:exgm-outcome-law, các chiến lược tương đương cho cùng một luật phân phối trên $Z$, và do đó cùng các lợi ích kỳ vọng, trước mọi bộ chiến lược của những người khác. **Định lý Kuhn** nói rằng, khi có nhớ hoàn hảo, hai loại chiến lược có thể làm cùng những việc như nhau.

::: theorem thm:exgm-kuhn (Định lý Kuhn) {lean="none: không dự định nối với Lean"}
Cho $\Gamma$ là một trò chơi dạng mở rộng hữu hạn, và cho người chơi $i$ có nhớ hoàn hảo. Khi đó mọi chiến lược hỗn hợp của $i$ tương đương với một chiến lược hành vi, và mọi chiến lược hành vi của $i$ tương đương với một chiến lược hỗn hợp.
:::

::: proof
Kế hoạch là định nghĩa các xác suất hành vi như các xác suất có điều kiện và thấy rằng tích của chúng dọc theo một lịch sử triệt tiêu dần.

Với một danh sách $X = ((I_1, a_1), \dots, (I_m, a_m))$, đặt $S_i(X)$ là tập các $s_i$ với $s_i(I_k) = a_k$ với $k = 1, \dots, m$. Một chiến lược thuần phù hợp với $z$ khi và chỉ khi nó nằm trong $S_i(X_i(z))$, nên $\rho_i(\sigma_i, z) = \sigma_i(S_i(X_i(z)))$.

Từ hỗn hợp sang hành vi. Cho $\sigma_i$. Với $I \in \mathcal{I}_i$ và $a \in A(I)$, đặt
$$ \beta_i(a \mid I) = \frac{\sigma_i \bigl( S_i(X_i(I), (I, a)) \bigr)}{\sigma_i \bigl( S_i(X_i(I)) \bigr)} $$
nếu mẫu số dương, và cho $\beta_i(\cdot \mid I)$ là một phân phối bất kỳ trong trường hợp ngược lại. Ở đây $(X_i(I), (I, a))$ là danh sách $X_i(I)$ nối tiếp bởi $(I, a)$. Cặp $(I, a)$ không nằm trong $X_i(I)$, vì $I$ xuất hiện nhiều nhất một lần dọc theo một lịch sử. Vậy $S_i(X_i(I))$ là hợp rời của các tập $S_i(X_i(I), (I, a))$ trên $a \in A(I)$, và các số $\beta_i(a \mid I)$ có tổng bằng $1$.

Cho $z \in Z$ và $X_i(z) = ((I_1, a_1), \dots, (I_m, a_m))$. Tiền tố của $z$ nằm trong $I_k$ có kinh nghiệm $((I_1, a_1), \dots, (I_{k - 1}, a_{k - 1}))$, và theo nhớ hoàn hảo, đây là $X_i(I_k)$. Đặt $T_k$ là tập các chiến lược trong $S_i$ chọn $a_1, \dots, a_k$ tại $I_1, \dots, I_k$, sao cho $S_i = T_0 \supseteq T_1 \supseteq \dots \supseteq T_m = S_i(X_i(z))$, và $\beta_i(a_k \mid I_k) = \sigma_i(T_k) / \sigma_i(T_{k - 1})$ mỗi khi $\sigma_i(T_{k - 1}) > 0$. Nếu $\sigma_i(T_m) > 0$, mọi tập đều có độ đo dương, và
$$ \rho_i(\beta_i, z) = \prod_{k = 1}^{m} \frac{\sigma_i(T_k)}{\sigma_i(T_{k - 1})} = \frac{\sigma_i(T_m)}{\sigma_i(T_0)} = \sigma_i(T_m) = \rho_i(\sigma_i, z) . $$
Nếu $\sigma_i(T_m) = 0$, cho $k$ là chỉ số nhỏ nhất với $\sigma_i(T_k) = 0$. Khi đó $k \ge 1$, vì $\sigma_i(T_0) = 1$, và $\beta_i(a_k \mid I_k) = 0 / \sigma_i(T_{k - 1}) = 0$, nên cả hai xác suất hiện thực hóa đều bằng $0$.

Từ hành vi sang hỗn hợp. Cho $\beta_i$, và đặt $\sigma_i(s_i) = \prod_{I \in \mathcal{I}_i} \beta_i(s_i(I) \mid I)$; đây là một phân phối xác suất trên $S_i = \prod_I A(I)$. Với $z$ như trên, các tập $I_1, \dots, I_m$ khác nhau, nên
$$ \sigma_i(T_m) = \prod_{k = 1}^{m} \beta_i(a_k \mid I_k) \prod_{I \ne I_1, \dots, I_m} \ \sum_{a \in A(I)} \beta_i(a \mid I) = \prod_{k = 1}^{m} \beta_i(a_k \mid I_k) = \rho_i(\beta_i, z) . $$
:::

Vậy khi có nhớ hoàn hảo, một người chơi không mất gì nếu cô rút các nước đi của mình từng nước một. Một chiến lược hành vi cũng nhỏ hơn nhiều: nó có $\sum_I (|A(I)| - 1)$ số tự do, trong khi một chiến lược hỗn hợp có $|S_i| - 1 = \prod_I |A(I)| - 1$.

::: example ex:exgm-card-game (Một trò chơi bài)
May rủi chia cho người chơi 1 một lá bài cao $\mathsf{H}$ hoặc một lá bài thấp $\mathsf{L}$, mỗi lá với xác suất $\frac12$. Người chơi 1 thấy lá bài của mình và xem (check) hoặc cược (bet). Sau một lần xem, cô thắng $1$ của người chơi 2 với $\mathsf{H}$ và thua $1$ với $\mathsf{L}$. Sau một lần cược, người chơi 2, người không thấy lá bài, bỏ (fold) hoặc theo (call). Nếu anh bỏ, người chơi 1 thắng $1$. Nếu anh theo, cô thắng $2$ với $\mathsf{H}$ và thua $2$ với $\mathsf{L}$. Người chơi 1 có các tập thông tin $\{ (\mathsf{H}) \}$ và $\{ (\mathsf{L}) \}$, người chơi 2 có một tập thông tin duy nhất $\{ (\mathsf{H}, \mathrm{bet}), (\mathsf{L}, \mathrm{bet}) \}$, và cả hai đều có nhớ hoàn hảo (@fig:exgm-information-sets). Trò chơi là tổng bằng không, và ta cho các lợi ích của người chơi 1.

Với $\mathsf{H}$, một lần cược cho $1$ hoặc $2$ và một lần xem cho $1$, nên người chơi 1 cược. Đặt $p$ là xác suất cô cược với $\mathsf{L}$, tức là cược bịp, và $q$ là xác suất người chơi 2 theo. Lợi ích kỳ vọng của cô là
$$ \tfrac12 (1 + q) + \tfrac12 \bigl( p (1 - 3 q) - (1 - p) \bigr) = \tfrac12 (q + 2 p - 3 p q) . $$
Với $p = \frac13$, giá trị này bằng $\frac13$ với mọi $q$, và với $q = \frac23$, nó bằng $\frac13$ với mọi $p$; với $q = \frac23$, một lần cược với $\mathsf{H}$ cho $\frac53 > 1$. Vậy cược bịp với xác suất $\frac13$ và theo với xác suất $\frac23$ tạo thành một điểm yên ngựa, và giá trị của trò chơi là $\frac13$ (@def:zsum-zero-sum-game). Chiến lược hành vi của người chơi 1 tương đương với chiến lược hỗn hợp chơi (cược, cược) với xác suất $\frac13$ và (cược, xem) với xác suất $\frac23$, trong đó nước đi thứ nhất là cho $\mathsf{H}$. Ngược lại, công thức trong chứng minh cho $\beta_1(\mathrm{bet} \mid \{ (\mathsf{L}) \}) = \frac13 / 1$.
:::

::: figure fig:exgm-information-sets {fig=c21-exgm-information-sets width=0.7}
Trò chơi bài. May rủi chia $\mathsf{H}$ hoặc $\mathsf{L}$. Người chơi 1 thấy lá bài. Đường nét đứt nối hai lịch sử mà tại đó người chơi 2 phải trả lời một lần cược mà không thấy lá bài. Các lợi ích là của người chơi 1.
:::

## Khi không có nhớ hoàn hảo

::: example ex:exgm-absent-minded (Người lái xe đãng trí)
Một người lái xe trên đường cao tốc vào ban đêm phải rẽ ở lối ra thứ hai để về nhà, với lợi ích $4$. Lối ra thứ nhất dẫn đến một khu vực xấu, với lợi ích $0$, và nếu cô đi qua cả hai lối ra, cô phải ở lại một nhà nghỉ ven đường, với lợi ích $1$. Cô không phân biệt được hai ngã rẽ và không nhớ mình đã đi qua một ngã rẽ hay chưa [@piccionerubinstein1997, Section 2]. Vậy các lịch sử $\varnothing$ và $(C)$, trong đó $C$ nghĩa là "đi tiếp" và $E$ nghĩa là "rẽ ra", tạo thành một tập thông tin, trái với sự kiện thứ nhất ở trên.

Cô có hai chiến lược thuần. Rẽ ra cho $0$ và đi tiếp cho $1$, nên mọi chiến lược hỗn hợp cho nhiều nhất $1$. Chiến lược hành vi "đi tiếp với xác suất $p$ tại mỗi ngã rẽ" cho
$$ (1 - p) \cdot 0 + p (1 - p) \cdot 4 + p^2 \cdot 1 = 4 p - 3 p^2 , $$
giá trị này lớn nhất tại $p = \frac23$, với giá trị $\frac43$ (@fig:exgm-absent-minded). Vậy chiến lược hành vi này không tương đương với chiến lược hỗn hợp nào, vì không chiến lược hỗn hợp nào đi đến $(C, E)$. Định lý Kuhn cũng không đúng theo chiều kia: hỗn hợp của rẽ ra và đi tiếp, mỗi cái với xác suất $\frac12$, đi đến $(E)$ và $(C, C)$, mỗi lịch sử với xác suất $\frac12$, nhưng $1 - p = \frac12$ và $p^2 = \frac12$ không thể cùng đúng.
:::

::: figure fig:exgm-absent-minded {fig=c21-exgm-absent-minded width=0.75}
Bên trái: người lái xe đãng trí; đường nét đứt nối hai ngã rẽ. Bên phải: lợi ích $4 p - 3 p^2$ của chiến lược hành vi theo $p$, với giá trị lớn nhất $\frac43$ tại $p = \frac23$, và các lợi ích $0$ và $1$ của các chiến lược thuần.
:::

@exr:exgm-forgetful cho một trò chơi trong đó một người chơi quên nước đi của chính mình, và @exr:exgm-driver cho thấy câu đố thứ hai của người lái xe: tại một ngã rẽ, kế hoạch của cô không còn có vẻ tối ưu.

::: check chk:exgm-information
1. Trong trò chơi bài, mỗi người chơi có bao nhiêu chiến lược thuần? Viết dạng chiến lược.
2. Tập thông tin của người lái xe phá vỡ sự kiện thứ nhất hay sự kiện thứ hai suy ra từ nhớ hoàn hảo?
:::
