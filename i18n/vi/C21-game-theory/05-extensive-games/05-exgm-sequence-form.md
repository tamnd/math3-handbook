---
title: "Dạng dãy"
source: content/C21-game-theory/05-extensive-games/05-exgm-sequence-form.md
source_hash: "01b68362"
translator: agent
reviewed_by: ""
---

Một trò chơi tổng bằng không trên một cây có thể được giải qua dạng chiến lược của nó và định lý minimax. Nhưng theo @prop:exgm-strategic-form, dạng chiến lược có thể rất lớn, và poker của Kuhn dưới đây đã cho mỗi người chơi $64$ chiến lược thuần. Mục này giải trò chơi ngay trên cây, bằng một quy hoạch tuyến tính có cỡ bằng cỡ của cây. Ta theo von Stengel [@vonstengel1996, Sections 3 to 5].

Cho $\Gamma$ là một trò chơi tổng bằng không hữu hạn của hai người chơi có nhớ hoàn hảo. Ta viết $u = u_1 = -u_2$.

## Các dãy và các kế hoạch hiện thực hóa

Theo nhớ hoàn hảo, mọi lịch sử của một tập thông tin $I \in \mathcal{I}_i$ có cùng kinh nghiệm $X_i(I)$, và $I$ xuất hiện nhiều nhất một lần trong mọi kinh nghiệm (@sec:exgm-information). Do đó danh sách $X_i(I)$ nối tiếp bởi $(I, a)$ được xác định bởi cặp cuối cùng $(I, a)$ của nó, và ta gọi tên danh sách bằng cặp này. Các *dãy* của người chơi $i$ là dãy rỗng $\varnothing$ và các cặp $(I, a)$ với $I \in \mathcal{I}_i$ và $a \in A(I)$. Chúng tạo thành tập
$$ Q_i = \{ \varnothing \} \cup \{ (I, a) : I \in \mathcal{I}_i , \ a \in A(I) \} , \qquad |Q_i| = 1 + \sum_{I \in \mathcal{I}_i} |A(I)| . $$
Ta coi $X_i(I)$ là một phần tử của $Q_i$: nó là $\varnothing$ hoặc cặp cuối cùng của nó. Tương tự, $X_i(z) \in Q_i$ với $z \in Z$.

::: definition def:exgm-realization-plan (Kế hoạch hiện thực hóa) {lean="none: không dự định nối với Lean"}
Một **kế hoạch hiện thực hóa** của người chơi $i$ là một vectơ $x \in \mathbb{R}^{Q_i}$ với $x \ge 0$, $x(\varnothing) = 1$ và
$$ \sum_{a \in A(I)} x(I, a) = x(X_i(I)) \qquad \text{với mỗi } I \in \mathcal{I}_i . $$ {#eq:exgm-plan}
:::

Các điều kiện là tuyến tính. Với người chơi 1, ta viết chúng dưới dạng $E x = e$, trong đó $E$ có một hàng cho $\varnothing$ và một hàng cho mỗi $I \in \mathcal{I}_1$, và $e = (1, 0, \dots, 0)$. Với người chơi 2, ta viết $F y = f$ theo cùng cách. Các kế hoạch tạo thành các đa diện lồi $X = \{ x \ge 0 : E x = e \}$ và $Y = \{ y \ge 0 : F y = f \}$. Theo @eq:exgm-plan và $x \ge 0$, mỗi phần tử của một kế hoạch không lớn hơn phần tử của dãy đứng trước nó, nên $0 \le x \le 1$, và $X$ và $Y$ compact.

Một chiến lược hành vi $\beta_i$ cho một kế hoạch: đặt $x(I, a)$ là tích của các xác suất $\beta_i(a' \mid I')$ trên các cặp $(I', a')$ của danh sách $X_i(I)$ nối tiếp bởi $(I, a)$. Khi đó @eq:exgm-plan đúng vì $\sum_a \beta_i(a \mid I) = 1$, và theo @eq:exgm-realization, xác suất hiện thực hóa của $z$ là $\rho_i(\beta_i, z) = x(X_i(z))$. Ngược lại, một kế hoạch $x$ đến từ chiến lược hành vi
$$ \beta_i(a \mid I) = \frac{x(I, a)}{x(X_i(I))} \quad \text{nếu } x(X_i(I)) > 0 , $$ {#eq:exgm-plan-behavior}
với một phân phối bất kỳ ở nơi $x(X_i(I)) = 0$. Dọc theo danh sách $X_i(I)$, $(I, a)$, các thương triệt tiêu dần thành $x(I, a)$, như trong chứng minh của @thm:exgm-kuhn. Nếu một phần tử bằng $0$, thì phần tử bằng $0$ đầu tiên trên danh sách có thương bằng $0$, và tích cũng bằng $0$ [@vonstengel1996, Proposition 3.4].

## Ma trận lợi ích

Với $\sigma \in Q_1$ và $\tau \in Q_2$, đặt
$$ A(\sigma, \tau) = \sum \bigl\{ p_c(z) \, u(z) : z \in Z, \ X_1(z) = \sigma, \ X_2(z) = \tau \bigr\} . $$
Mỗi lá góp vào một phần tử, nên $A$ có nhiều nhất $|Z|$ phần tử khác $0$. Nếu $x$ và $y$ là các kế hoạch của các chiến lược hành vi $\beta_1$ và $\beta_2$, thì theo @eq:exgm-outcome-law, lợi ích kỳ vọng là
$$ \sum_{z \in Z} p_c(z) \, \rho_1(\beta_1, z) \, \rho_2(\beta_2, z) \, u(z) = \sum_{z \in Z} p_c(z) \, x(X_1(z)) \, y(X_2(z)) \, u(z) = x^{\mathsf T} A y . $$ {#eq:exgm-sequence-payoff}
Các dữ liệu $(A, E, e, F, f)$ tạo thành **dạng dãy** của $\Gamma$.

::: proposition prop:exgm-sequence-form (Các trò chơi tổng bằng không ở dạng dãy) {lean="none: không dự định nối với Lean"}
Cho $\Gamma$ là một trò chơi tổng bằng không hữu hạn của hai người chơi có nhớ hoàn hảo, với dạng dãy $(A, E, e, F, f)$. Các quy hoạch tuyến tính
$$ \begin{aligned} (\mathrm{P}) \quad & \text{cực đại hóa } f^{\mathsf T} q \ \text{ với ràng buộc } \ E x = e , \ x \ge 0 , \ F^{\mathsf T} q \le A^{\mathsf T} x , \\ (\mathrm{D}) \quad & \text{cực tiểu hóa } e^{\mathsf T} p \ \text{ với ràng buộc } \ F y = f , \ y \ge 0 , \ E^{\mathsf T} p \ge A y , \end{aligned} $$ {#eq:exgm-sequence-lp}
với các vectơ tự do $q$ và $p$, có các nghiệm tối ưu và cùng giá trị tối ưu $v$. Nếu $(x, q)$ và $(y, p)$ tối ưu, thì các chiến lược hành vi của $x$ và $y$ theo @eq:exgm-plan-behavior là các chiến lược tối ưu của hai người chơi. Hơn nữa, $v$ là giá trị của mở rộng hỗn hợp của dạng chiến lược của $\Gamma$.
:::

::: proof
Kế hoạch là loại bỏ người chơi bên trong bằng đối ngẫu, để bài toán của mỗi người chơi trở thành một quy hoạch, rồi thấy rằng hai quy hoạch là đối ngẫu của nhau.

Cố định $x \in X$. Người chơi 2 muốn cực tiểu hóa $x^{\mathsf T} A y = (A^{\mathsf T} x)^{\mathsf T} y$ trên $Y$. Đây là một quy hoạch ở dạng chuẩn @eq:lpsx-standard với vectơ chi phí $A^{\mathsf T} x$ và các ràng buộc $F y = f$, $y \ge 0$, và đối ngẫu @eq:lpsx-dual của nó là "cực đại hóa $f^{\mathsf T} q$ với ràng buộc $F^{\mathsf T} q \le A^{\mathsf T} x$". Đa diện lồi $Y$ compact và khác rỗng, nên cực tiểu hữu hạn, và @thm:lpsx-duality cho
$$ \min_{y \in Y} x^{\mathsf T} A y = \max \{ f^{\mathsf T} q : F^{\mathsf T} q \le A^{\mathsf T} x \} . $$
Vậy giá trị tối ưu của $(\mathrm{P})$ là $\max_{x \in X} \min_{y \in Y} x^{\mathsf T} A y$. Tương tự, với $y$ cố định, quy hoạch "cực đại hóa $(A y)^{\mathsf T} x$ với ràng buộc $E x = e$, $x \ge 0$" là quy hoạch @eq:lpsx-standard với chi phí $-A y$. Đối ngẫu của nó, sau phép đổi $p \mapsto -p$, là "cực tiểu hóa $e^{\mathsf T} p$ với ràng buộc $E^{\mathsf T} p \ge A y$". Vậy $(\mathrm{D})$ chấp nhận được, và giá trị tối ưu của nó là $\min_{y \in Y} \max_{x \in X} x^{\mathsf T} A y$. Đây là cực tiểu của một hàm liên tục trên một tập compact, nên nó hữu hạn và đạt được.

Tiếp theo, $(\mathrm{P})$ là đối ngẫu của $(\mathrm{D})$. Quy hoạch $(\mathrm{D})$ cực tiểu hóa trên $y \ge 0$ và một $p$ tự do, với các ràng buộc $F y = f$ và $E^{\mathsf T} p - A y \ge 0$. Theo các quy tắc đi sau @def:lpsx-dual, đối ngẫu của nó có một biến tự do $q$ cho $F y = f$ và một biến $x \ge 0$ cho các ràng buộc kia. Nó có ràng buộc $F^{\mathsf T} q - A^{\mathsf T} x \le 0$ cho $y \ge 0$, ràng buộc $E x = e$ cho $p$ tự do, và hàm mục tiêu $f^{\mathsf T} q$. Đây là $(\mathrm{P})$. Vì $(\mathrm{D})$ có một giá trị tối ưu hữu hạn, @thm:lpsx-duality, áp dụng cho $(\mathrm{D})$ ở dạng chuẩn, nói rằng $(\mathrm{P})$ có một nghiệm tối ưu với cùng giá trị $v$.

Cho $(x^*, q^*)$ và $(y^*, p^*)$ tối ưu. Theo bước thứ nhất,
$$ \min_{y \in Y} x^{*\mathsf T} A y \ge f^{\mathsf T} q^* = v = e^{\mathsf T} p^* \ge \max_{x \in X} x^{\mathsf T} A y^* . $$
Vậy $x^*$ bảo đảm cho người chơi 1 ít nhất $v$ trước mọi kế hoạch của người chơi 2, và $y^*$ giữ cô ở mức nhiều nhất $v$. Cho $\beta_1^*$ và $\beta_2^*$ là các chiến lược hành vi của $x^*$ và $y^*$. Theo @thm:exgm-kuhn, một chiến lược hỗn hợp của người chơi 2 tương đương với một chiến lược hành vi, và kế hoạch $y$ của chiến lược hành vi này cho lợi ích $x^{*\mathsf T} A y \ge v$ theo @eq:exgm-sequence-payoff. Vậy $\beta_1^*$, và chiến lược hỗn hợp tương đương với nó, cho người chơi 1 ít nhất $v$ trước mọi chiến lược hỗn hợp của người chơi 2, và tương tự $\beta_2^*$ cho cô nhiều nhất $v$. Do đó $v$ là giá trị của mở rộng hỗn hợp (@thm:zsum-minimax), và các chiến lược là tối ưu.
:::

Quy hoạch $(\mathrm{P})$ có $|Q_1| + |\mathcal{I}_2| + 1$ biến và $|\mathcal{I}_1| + 1 + |Q_2|$ ràng buộc, nên cỡ của nó tuyến tính theo cỡ của cây. Dạng chiến lược có thể lớn hơn theo hàm mũ. Nếu người chơi 1 đi tại $k$ tập thông tin, mỗi tập có hai nước đi, thì cô có $2 k + 1$ dãy nhưng có $2^k$ chiến lược thuần. Khi không có nhớ hoàn hảo, bài toán khó hơn nhiều. Von Stengel thuật lại một kết quả của Koller và Megiddo: khi đó việc tìm một chiến lược hỗn hợp tối ưu là NP-khó, và một chiến lược hành vi max-min có thể chứa các số vô tỉ [@vonstengel1996, Section 7]. Với các trò chơi không tổng bằng không, dạng dãy cho một bài toán bù tuyến tính có cùng cỡ, mà thuật toán của Lemke giải được [@kollermegiddovonstengel1996].

::: example ex:exgm-kuhn-poker (Poker của Kuhn)
Ba lá bài J, Q và K, xếp hạng theo thứ tự này, được xáo, và mỗi người chơi nhận một lá; mỗi người chơi bỏ $1$ vào hũ tiền. Người chơi 1 xem hoặc cược $1$. Sau một lần cược, người chơi 2 bỏ, và người chơi 1 thắng hũ tiền, hoặc theo với $1$, và lá bài cao hơn thắng. Sau một lần xem, người chơi 2 xem, và lá bài cao hơn thắng, hoặc cược $1$; khi đó người chơi 1 bỏ hoặc theo, và lá bài cao hơn thắng. Tiền thắng ròng là $\pm 1$ sau hai lần xem hoặc một lần bỏ, và $\pm 2$ sau một lần theo.

Mỗi người chơi có sáu tập thông tin. Người chơi 1 có các tập đó tại nước đi đầu tiên của cô và sau một lần xem rồi một lần cược, với mỗi lá bài trong ba lá. Người chơi 2 có các tập đó sau một lần xem và sau một lần cược, với mỗi lá bài. Mỗi tập có hai nước đi, nên mỗi người chơi có $2^6 = 64$ chiến lược thuần nhưng chỉ có $13$ dãy. Chương trình của @exr:exgm-kuhn-compute giải $(\mathrm{P})$ và $(\mathrm{D})$ một cách chính xác. Giá trị của trò chơi là $v = -\frac{1}{18}$: người chơi 2, người đi sau, có lợi thế. Dạng chiến lược, một trò chơi ma trận $64 \times 64$, cho cùng giá trị, và các phản ứng tốt nhất với các chiến lược hành vi tính được xác nhận rằng mỗi chiến lược bảo đảm $-\frac{1}{18}$.

Chương trình trả về cặp chiến lược hành vi tối ưu sau. Người chơi 1 xem với mọi lá bài. Sau một lần xem rồi một lần cược, cô bỏ với J, theo với xác suất $\frac{1}{3}$ với Q, và theo với K. Sau một lần xem, người chơi 2 cược với xác suất $\frac{1}{3}$ với J, xem với Q và cược với K. Sau một lần cược, anh bỏ với J, theo với xác suất $\frac{1}{3}$ với Q, và theo với K. Vậy người chơi 2 cược bịp: với lá bài tệ nhất, đôi khi anh cược. Các chiến lược tối ưu không nhất thiết duy nhất; chương trình trả về một cặp tối ưu.
:::

::: check chk:exgm-sequence-form
1. Viết ma trận $E$ và vectơ $e$ cho người chơi 1 trong trò chơi bài của @ex:exgm-card-game.
2. Trong trò chơi bài, kế hoạch nào của người chơi 1 thuộc về chiến lược hành vi của @ex:exgm-card-game?
:::
