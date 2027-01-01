---
title: Cách dựng của Sellke
source: content/C23-mathematical-biology/05-stochastic-epidemics/02-epst-sellke.md
source_hash: "c60c2410"
translator: agent
reviewed_by: ""
---

Trong các lần chạy của @sec:epst-opening, quy mô cuối cùng phụ thuộc vào việc ai gặp ai và khi nào. Ta có thể tính quy mô cuối cùng mà không cần thứ tự của các lần gặp, từ một vài số độc lập hay không?

## Mô hình dịch bệnh chuẩn

Các luật của @sec:epst-opening, với một phân phối tổng quát của thời gian lây nhiễm, tạo thành mô hình sau. Một lần tiếp xúc từ người $j$ đến người $i$ xảy ra tại các điểm của một quá trình Poisson, và đồng hồ của quá trình này bắt đầu khi $j$ bị nhiễm.

::: definition def:epst-standard (Mô hình dịch bệnh ngẫu nhiên chuẩn) {lean="none: Mathlib không có mô hình dịch bệnh ngẫu nhiên nào, và các quá trình Poisson của nó không ở một dạng mà định nghĩa này có thể dùng"}
Cho $n, m \ge 1$ là các số nguyên, cho $\lambda > 0$, và cho $L$ là một phân phối xác suất trên $[0, \infty)$. Những người $1, \dots, n$ dễ nhiễm tại thời điểm 0, và những người $n + 1, \dots, n + m$ đang nhiễm tại thời điểm 0. Lấy các phần tử ngẫu nhiên sau, tất cả đều độc lập:

1. với mỗi người $j$, một thời gian lây nhiễm $I^{(j)}$ có phân phối $L$;
2. với mỗi cặp có thứ tự $(j, i)$ với $j \ne i$ và $i \le n$, một quá trình Poisson $\Pi_{j,i}$ trên $[0, \infty)$ với tốc độ $\lambda/n$ (@def:ppp-poisson).

Gọi $w(j, i)$ là điểm đầu tiên của $\Pi_{j,i}$ nếu điểm này nhỏ hơn $I^{(j)}$, và $w(j, i) = \infty$ trong trường hợp ngược lại. Đặt $\tau_j = 0$ với $j > n$. Với $i \le n$, gọi $\tau_i$ là tổng nhỏ nhất của các số $w$ dọc theo một đường đi $j_0, j_1, \dots, j_r = i$ với $j_0 > n$, và $\tau_i = \infty$ nếu mọi tổng như vậy đều vô hạn. Người $j$ đang lây nhiễm trên $[\tau_j, \tau_j + I^{(j)})$ và đã loại khỏi quá trình lây sau đó. Đặt
$$ S(t) = \#\{ i \le n : \tau_i > t \} , \qquad I(t) = \#\{ j \le n + m : \tau_j \le t < \tau_j + I^{(j)} \} , $$
và gọi $T = \#\{ i \le n : \tau_i < \infty \}$ là quy mô cuối cùng. Quá trình $(S(t), I(t))_{t \ge 0}$ là **mô hình dịch bệnh ngẫu nhiên chuẩn**. Nếu $E I^{(1)} < \infty$, thì $R_0 = \lambda E I^{(1)}$.
:::

Ở đây $I$ chỉ hai thứ: biến ngẫu nhiên $I^{(j)}$ có phân phối $L$, và số đếm $I(t)$. Ta viết $I$ không có chỉ số cho một biến có phân phối $L$, và $\varphi(\theta) = E e^{-\theta I}$ với $\theta \ge 0$. Phân phối $L$ có thể đặt khối lượng tại $0$. Một người có $I^{(j)} = 0$ bị loại khỏi quá trình lây ngay tại thời điểm bị nhiễm và không lây cho ai.

Định nghĩa nói bằng lời chính xác điều mà các luật của @sec:epst-opening nói. Người $j$ tiếp xúc với người $i$ tại các thời điểm $\tau_j + u$ với $u \in \Pi_{j,i}$ và $u < I^{(j)}$. Thời điểm đầu tiên trong các thời điểm này là $\tau_j + w(j, i)$. Các tổng đường đi ngắn nhất thỏa mãn $\tau_i = \min_j (\tau_j + w(j, i))$ với $i \le n$, nên một người dễ nhiễm bị nhiễm tại lần tiếp xúc đầu tiên mà người đó nhận được từ một người đang lây nhiễm. Các số $w$ dương với xác suất 1, và quần thể hữu hạn, nên các tổng ngắn nhất tồn tại và phương pháp Dijkstra tìm ra chúng theo thứ tự thời gian. Các điểm sau của $\Pi_{j,i}$ đến sau khi $i$ bị nhiễm và không làm thay đổi gì. Vậy mô hình chỉ dùng các điểm đầu tiên $E_{j,i}$ của các quá trình. Các điểm này độc lập, có phân phối mũ với tốc độ $\lambda/n$, và độc lập với các thời gian lây nhiễm.

Trong một quần thể có $n$ người dễ nhiễm, một người đang lây nhiễm tiếp xúc với tổng tốc độ $n \cdot \lambda/n = \lambda$ trong một thời gian trung bình $E I$. Vậy $R_0 = \lambda E I$ là số trung bình những người mà người đó lây cho lúc đầu. Tốc độ trên mỗi cặp là $\lambda/n$ với số $n$ những người dễ nhiễm, không phải $n + m$. Với một $m$ cố định, sự khác nhau này biến mất khi $n \to \infty$. Trong @sec:epst-final-size-clt, nơi $m/n$ có một giới hạn dương, nó làm thay đổi các hằng số, nên ta giữ $\lambda/n$ trong toàn bộ chương.

## Ngưỡng và áp lực

Ý tưởng của Sellke là cho mỗi người dễ nhiễm một sức đề kháng cố định và để sự lây nhiễm tích lũy một áp lực chung. Cho $Q_1, \dots, Q_n$ có phân phối mũ với trung bình 1, và cho $I_1, I_2, \dots$ có phân phối $L$, tất cả đều độc lập. Gọi $Q_{(1)} < Q_{(2)} < \dots < Q_{(n)}$ là các ngưỡng theo thứ tự tăng, các ngưỡng này khác nhau với xác suất 1, và đặt $Q_{(n+1)} = \infty$. Đặt $W_k = I_1 + \dots + I_k$. **Cách dựng Sellke** dựng một dịch bệnh theo các bước sau.

1. $m$ người đã nhiễm đầu tiên bị nhiễm tại thời điểm 0, với các thời gian lây nhiễm $I_1, \dots, I_m$.
2. Giả sử rằng $k$ người trong $n$ người đã bị nhiễm, tại các thời điểm $0 < t_1 < \dots < t_k$, và rằng người đã nhiễm thứ $j$, đếm cả $m$ người đầu tiên, có thời gian lây nhiễm $I_j$. Gọi $I_k(t)$ là số người trong $k + m$ người này đang lây nhiễm tại thời điểm $t$, và đặt
$$ A_k(t) = \frac{\lambda}{n} \int_0^t I_k(u) \, du , \qquad A_k(\infty) = \frac{\lambda}{n} W_{k + m} . $$
3. Nếu $Q_{(k+1)} \le A_k(\infty)$, thì người có ngưỡng $Q_{(k+1)}$ bị nhiễm tại thời điểm $t_{k+1} = \inf \{ t : A_k(t) \ge Q_{(k+1)} \}$ và nhận thời gian lây nhiễm $I_{m+k+1}$. Trong trường hợp ngược lại, cách dựng dừng lại, với $T = k$.

Số $A(t) = A_T(t)$ là áp lực tại thời điểm $t$. Nó bằng $\lambda/n$ nhân với tổng thời gian mà những người đã nhiễm ở trạng thái đang lây nhiễm cho tới thời điểm $t$. Một người dễ nhiễm bị nhiễm tại thời điểm áp lực đạt tới ngưỡng của người đó, nếu điều này xảy ra.

Các thời điểm tăng dần. Hàm $A_k$ liên tục và không giảm, nên $A_k(t_{k+1}) = Q_{(k+1)}$. Người bị nhiễm tại $t_k$ chỉ thêm vào áp lực sau $t_k$, nên $A_k(t) = A_{k-1}(t)$ với $t \le t_k$. Do đó $A_k(t_k) = Q_{(k)} < Q_{(k+1)}$, và $t_{k+1} > t_k$.

## Hai mô hình có cùng phân phối

Một sự kiện của một dịch bệnh là một thời điểm mà tại đó $S$ hoặc $I$ thay đổi. Ta đánh số những người đã nhiễm theo thứ tự bị nhiễm, với $m$ người đầu tiên đứng trước, và ta gán cho mỗi sự kiện một kiểu. Kiểu cho biết có một người bị nhiễm hay không, và những người nào bị loại khỏi quá trình lây. Vậy sự lây nhiễm của một người có thời gian lây nhiễm 0 là một sự kiện, và kiểu của sự kiện này có chứa một lần loại khỏi quá trình lây, còn những người có cùng thời điểm kết thúc thời gian lây nhiễm bị loại khỏi quá trình lây trong cùng một sự kiện. Sự kiện số 0 nằm tại thời điểm 0, và kiểu của nó là tập những người trong $m$ người đầu tiên có thời gian lây nhiễm 0.

::: theorem thm:epst-sellke (Cách dựng của Sellke) {lean="none: chứng minh lấy điều kiện theo lịch sử của một quá trình trong thời gian liên tục, điều này chưa có dạng Lean trong bộ sách này"}
Cho mô hình dịch bệnh ngẫu nhiên chuẩn của @def:epst-standard và cách dựng Sellke có cùng $n$, $m$, $\lambda$ và $L$. Khi đó hai dãy thời điểm sự kiện và kiểu sự kiện có cùng phân phối. Do đó các quá trình $(S(t), I(t))_{t \ge 0}$ của hai mô hình có cùng các phân phối hữu hạn chiều, và các quy mô cuối cùng $T$ của chúng có cùng phân phối.
:::

Kế hoạch của chứng minh có bốn phần. Ta mô tả một bước ngẫu nhiên cho sự kiện kế tiếp từ lịch sử. Một tính chất sơ cấp của các phân phối có điều kiện làm cho các biến mà lịch sử chưa dùng vẫn như mới. Cả hai mô hình đều theo bước này, mô hình dịch bệnh chuẩn nhờ các thời điểm tiếp xúc có phân phối mũ của nó và cách dựng Sellke nhờ các ngưỡng có phân phối mũ của nó. Một phép quy nạp theo các sự kiện kết thúc chứng minh.

Với $a \ge 0$ sao cho $P(I > a) > 0$, gọi $\kappa_a$ là phân phối của $I - a$ với điều kiện $I > a$, tức là phân phối của phần còn lại của một thời gian lây nhiễm có tuổi $a$.

::: proof
1\. Bước. Sau $r$ sự kiện, gọi $h_r$ là danh sách các thời điểm và các kiểu sự kiện cho tới sự kiện số $r$. Từ $h_r$ ta đọc ra thời điểm $t$ của sự kiện cuối cùng, số $s$ những người dễ nhiễm, số $k$ những người đang lây nhiễm, và các tuổi $a_1, \dots, a_k$ của họ, tức là các thời gian kể từ lúc họ bị nhiễm. Nếu $k = 0$, không có gì xảy ra sau $t$. Nếu $k \ge 1$, lấy các biến độc lập: $Z$ có phân phối mũ với tốc độ $\lambda k s/n$ ($Z = \infty$ nếu $s = 0$), $R_j$ có phân phối $\kappa_{a_j}$ với $j \le k$, và $J$ có phân phối $L$. Đặt $\Delta = \min(Z, R_1, \dots, R_k)$. Nếu $Z < \min_j R_j$, sự kiện kế tiếp nằm tại $t + \Delta$, nó là một sự lây nhiễm, và người mới bị loại khỏi quá trình lây ngay lập tức nếu $J = 0$. Trong trường hợp ngược lại, sự kiện kế tiếp nằm tại $t + \Delta$, và nó loại khỏi quá trình lây những người có $R_j = \Delta$. Vì $Z$ có một hàm mật độ và độc lập với các $R_j$, trường hợp $Z = \min_j R_j$ có xác suất 0. Gọi $K(h_r, \cdot)$ là phân phối của sự kiện kế tiếp mà bước này cho.

2\. Các biến vẫn như mới. Cho $Y$ là một phần tử ngẫu nhiên, và cho $U_1, \dots, U_p$ là các biến độc lập, độc lập với $Y$, với các hàm đuôi $G_v(x) = P(U_v > x)$. Cho $a_v(Y) \ge 0$ là các hàm đo được của $Y$, và đặt $D = \{ Y \in B, \ U_v > a_v(Y) \text{ với mọi } v \}$ với $P(D) > 0$. Với $B' \subset B$ và $x_v \ge 0$, tính độc lập cho
$$ P\big( Y \in B', \ U_v - a_v(Y) > x_v \ \forall v \big) = E\Big[ 1_{B'}(Y) \prod_v G_v(a_v(Y)) \prod_v \frac{G_v(a_v(Y) + x_v)}{G_v(a_v(Y))} \Big] . $$
Vậy với điều kiện $D$ và $Y$, các biến $U_v - a_v(Y)$ độc lập, và $U_v - a_v(Y)$ có phân phối của $U_v - a$ với điều kiện $U_v > a$, tại $a = a_v(Y)$. Với một biến $U_v$ có phân phối mũ với tốc độ $c$, đây lại là phân phối mũ với tốc độ $c$ (@thm:exponential-memoryless).

3\. Mô hình dịch bệnh chuẩn theo bước này. Nó chỉ dùng các điểm đầu tiên $E_{j,i}$. Cố định $r$, và cố định những người nào dễ nhiễm, đang lây nhiễm và đã loại khỏi quá trình lây sau sự kiện số $r$. Gọi $U$ là họ gồm các $E_{j,i}$ với $j$ đang lây nhiễm và $i$ dễ nhiễm, và các $I^{(j)}$ với $j$ đang lây nhiễm. Gọi $Y$ là họ gồm mọi biến khác. Nếu $i$ vẫn dễ nhiễm tại $t$ và $j$ đang lây nhiễm, thì $E_{j,i} > a_j$, vì nếu không thì $j$ gặp $i$ tại $\tau_j + E_{j,i} \le t$, trong lúc $j$ đang lây nhiễm. Ngoài ra $I^{(j)} > a_j$. Một thay đổi của một biến thuộc $U$ ở phía trên mức của nó không làm thay đổi sự kiện nào cho tới thời điểm $t$. Vậy trên mẫu hình cố định, $h_r$ là một hàm của $Y$, và biến cố có dạng $D$ của phần 2, với các mức $a_j$. Theo phần 2, với điều kiện $h_r$, các số $E_{j,i} - a_j$ là các biến độc lập có phân phối mũ với tốc độ $\lambda/n$, và các số $R_j = I^{(j)} - a_j$ có các phân phối $\kappa_{a_j}$, tất cả đều độc lập. Gọi $Z$ là số nhỏ nhất trong $k s$ số $E_{j,i} - a_j$. Nó có phân phối mũ với tốc độ $\lambda k s/n$. Nếu $Z < \min_j R_j$, cặp $(j, i)$ nơi đạt giá trị nhỏ nhất có $E_{j,i} - a_j < R_j$, nên $j$ gặp $i$ tại $t + Z$ trong lúc $j$ đang lây nhiễm, và khi đó $i$ bị nhiễm. Nếu $\min_j R_j < Z$, không người dễ nhiễm nào được gặp trước $t + \min_j R_j$, và những người có $R_j = \min_j R_j$ bị loại khỏi quá trình lây khi đó. Các thời gian lây nhiễm $I^{(i)}$ của những người dễ nhiễm thuộc về $Y$, nhưng $h_r$, biến cố $D$ và họ $U$ không phụ thuộc vào chúng. Vậy với điều kiện $h_r$, chúng độc lập với các số $E_{j,i} - a_j$ và $R_j$, là các số chọn ra người mới, và chúng có phân phối $L$. Do đó thời gian lây nhiễm của người mới có phân phối $L$. Vậy sự kiện kế tiếp có phân phối $K(h_r, \cdot)$.

4\. Cách dựng Sellke theo bước này. Đặt $\alpha = A(t)$. Sau sự kiện số $r$, những người đã nhiễm là những người có ngưỡng nhiều nhất bằng $\alpha$, và $s$ người dễ nhiễm có các ngưỡng lớn hơn $\alpha$. Gọi $U$ là họ gồm các ngưỡng của những người dễ nhiễm, với mức $\alpha$, và các $I_j$ của những người đang lây nhiễm, với các mức $a_j$, và gọi $Y$ là mọi biến khác. Như trong phần 3, $h_r$ là một hàm của $Y$ trên mẫu hình cố định. Theo phần 2, với điều kiện $h_r$, các số $Q_i - \alpha$ của những người dễ nhiễm độc lập và có phân phối mũ với tốc độ 1, và các phần còn lại $R_j$ có các phân phối $\kappa_{a_j}$. Cho tới sự kiện kế tiếp, áp lực tăng với tốc độ $\lambda k/n$. Vậy nó đạt tới ngưỡng kế tiếp sau thời gian $(n/(\lambda k)) \min_i (Q_i - \alpha)$. Số nhỏ nhất trong $s$ biến độc lập có phân phối mũ với tốc độ 1 có phân phối mũ với tốc độ $s$, nên thời gian này có phân phối mũ với tốc độ $\lambda k s/n$. Nếu nó đến trước $\min_j R_j$, sự kiện là một sự lây nhiễm, và người mới nhận biến chưa dùng kế tiếp của dãy $I_1, I_2, \dots$. Biến này có phân phối $L$ theo lập luận của phần 3, vì $h_r$, $D$ và $U$ không phụ thuộc vào nó. Trong trường hợp ngược lại, sự kiện là một sự loại khỏi quá trình lây. Vậy sự kiện kế tiếp có phân phối $K(h_r, \cdot)$.

5\. Quy nạp. Sự kiện số 0 có cùng phân phối trong cả hai mô hình, vì kiểu của nó là tập các $j \le m$ có thời gian lây nhiễm 0. Theo các phần 3 và 4, với mỗi $r$, phân phối của sự kiện số $r + 1$ với điều kiện $h_r$ là $K(h_r, \cdot)$ trong cả hai mô hình. Vậy bằng quy nạp theo $r$, các danh sách $h_r$ có cùng phân phối trong cả hai mô hình. Có nhiều nhất $n$ sự lây nhiễm và nhiều nhất $n + m$ sự loại khỏi quá trình lây, nên sau nhiều nhất $2n + m$ sự kiện thì $k = 0$, và không có gì xảy ra nữa. Vậy toàn bộ các dãy sự kiện có cùng phân phối. Cuối cùng, $S(t)$ bằng $n$ trừ số sự lây nhiễm cho tới thời điểm $t$, và $T$ là số sự lây nhiễm. Ngoài ra $I(t)$ bằng $m$ cộng số sự lây nhiễm trừ số sự loại khỏi quá trình lây cho tới thời điểm $t$. Đây là các hàm của dãy sự kiện, và điều này chứng minh phần còn lại.
:::

Phần 1 của chứng minh cho thấy nhiều hơn với một phân phối mũ $L$ có tốc độ $\gamma$. Khi đó mọi $\kappa_a$ đều có phân phối mũ với tốc độ $\gamma$, và $\min_j R_j$ có phân phối mũ với tốc độ $\gamma k$, nên bước này chỉ phụ thuộc vào $s$ và $k$. Vậy $(S, I)$ là xích Markov nhảy từ $(s, k)$ đến $(s - 1, k + 1)$ với tốc độ $\lambda s k/n$ và đến $(s, k - 1)$ với tốc độ $\gamma k$. Nó là xích tối tiểu của @def:ctq-minimal-chain với các tốc độ này, và @alg:ctq-gillespie mô phỏng nó. @sec:epst-kurtz so sánh xích này với các phương trình của Chương 4.

## Quy mô cuối cùng từ các ngưỡng

::: corollary cor:epst-final-index (Quy mô cuối cùng từ các ngưỡng) {lean="none: phát biểu là một hệ quả của định lý về các quá trình trong thời gian liên tục, định lý này chưa có dạng Lean trong bộ sách này"}
Cho $Q_{(1)} < \dots < Q_{(n)}$ là các giá trị đã sắp thứ tự của $n$ biến độc lập có phân phối mũ với trung bình 1, đặt $Q_{(n+1)} = \infty$, và cho $I_1, I_2, \dots$ độc lập với chúng, có phân phối $L$. Đặt $W_k = I_1 + \dots + I_k$. Quy mô cuối cùng $T$ của mô hình dịch bệnh chuẩn có phân phối của
$$ T' = \min \Big\{ k \ge 0 : Q_{(k+1)} > \frac{\lambda}{n} W_{k+m} \Big\} . $$
Trong cách dựng Sellke, $T = T'$, những người đã nhiễm là những người có $T$ ngưỡng nhỏ nhất, và áp lực cuối cùng là $A(\infty) = (\lambda/n) W_{T + m}$.
:::

::: proof
Trong cách dựng Sellke, sự lây nhiễm số $k + 1$ xảy ra khi và chỉ khi $Q_{(k+1)} \le A_k(\infty) = (\lambda/n) W_{k+m}$, và cách dựng dừng lại tại $k$ đầu tiên mà điều này không đúng. Vì $Q_{(n+1)} = \infty$, nó dừng lại chậm nhất tại $k = n$. Vậy $T = T'$, và những người đã nhiễm có các ngưỡng $Q_{(1)}, \dots, Q_{(T)}$. Áp lực cuối cùng là $A_T(\infty) = (\lambda/n) W_{T+m}$. Theo @thm:epst-sellke, $T$ có cùng phân phối trong mô hình dịch bệnh chuẩn.
:::

Hệ quả này kéo theo ba điều. Thứ nhất, quy mô cuối cùng phụ thuộc vào các thời gian lây nhiễm chỉ qua các tổng $W_k$. Thứ tự bị nhiễm của từng người và diễn biến của dịch bệnh theo thời gian không quan trọng. Thứ hai, nếu mỗi người đã nhiễm có một thời gian tiềm ẩn trước khi trở nên lây nhiễm, thì các tổng $W_k$ và do đó phân phối của $T$ không thay đổi, như @exr:epst-latent cho thấy. Thứ ba, một thay đổi của $\lambda$ thành $\lambda/c$ và của mọi thời gian lây nhiễm thành $c$ lần giá trị của nó, với một số $c > 0$, không làm thay đổi $T$. Quy mô cuối cùng phụ thuộc vào $\lambda$ và $L$ chỉ qua phân phối của $\lambda I$.

::: example ex:epst-sellke-six (Sáu người dễ nhiễm)
Cho $n = 6$, $m = 1$ và $\lambda = 1.5$, nên $\lambda/n = 0.25$. Giả sử rằng các ngưỡng đã sắp thứ tự là $0.12$, $0.25$, $0.61$, $1.05$, $1.60$ và $2.30$. Các thời gian lây nhiễm là $1.2$ với người đầu tiên và $0.8$, $2.0$, $0.5$, $0.9$ với những người tiếp theo, theo thứ tự bị nhiễm. Các áp lực $A_k(\infty) = 0.25 \, W_{k+1}$ và phép thử của quy tắc là:

| $k$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $W_{k+1}$ | 1.2 | 2.0 | 4.0 | 4.5 | 5.4 |
| $A_k(\infty)$ | 0.30 | 0.50 | 1.00 | 1.125 | 1.35 |
| $Q_{(k+1)}$ | 0.12 | 0.25 | 0.61 | 1.05 | 1.60 |
| lây nhiễm | có | có | có | có | không |

Vậy $T = 4$, và những người có các ngưỡng $1.60$ và $2.30$ thoát khỏi bệnh. Các thời điểm cần nhiều công sức hơn. Áp lực tăng với tốc độ $0.25$ nhân với số người đang lây nhiễm. Nó đạt tới $0.12$ tại $t_1 = 0.48$ và $0.25$ tại $t_2 = 0.74$. Tại thời điểm $1.2$ người đầu tiên hồi phục, với áp lực $0.595$, nên áp lực đạt tới $0.61$ tại $t_3 = 1.23$. Sau đó áp lực đạt tới $1.05$ tại $t_4 = 2.44$. Người đang lây nhiễm cuối cùng hồi phục tại $3.34$, với áp lực cuối cùng $1.35$. Bảng đã cho $T$ mà không cần các thời điểm này.
:::

@fig:epst-sellke vẽ bảng này. Quy mô cuối cùng là vị trí đầu tiên mà một ngưỡng nằm phía trên bậc thang của áp lực.

::: figure fig:epst-sellke {fig=c23-epst-sellke width=0.7}
Áp lực $A_k(\infty)$ như một bậc thang và các ngưỡng $Q_{(k+1)}$ như các chấm, cho @ex:epst-sellke-six. Các chấm với $k = 0, \dots, 3$ nằm dưới bậc thang. Tại $k = 4$ chấm $1.60$ nằm trên bậc $1.35$, nên $T = 4$.
:::

Chương trình của @sec:epst-opening dùng hệ quả này. Nó sắp xếp $n$ ngưỡng, cộng các thời gian lây nhiễm từng cái một, và dừng lại tại ngưỡng đầu tiên nằm trên áp lực.

```go file=examples/C23/stochastic/stochastic.go region=sellke
// FinalSize runs Sellke's construction once. There are n susceptible and m infected persons
// at the start, and the rate per pair is lambda/n. It returns the number of the n susceptible
// persons who are infected in the end.
func FinalSize(n, m int, lambda float64, law Law, r *rand.Rand) int {
    q := make([]float64, n) // the thresholds, in increasing order
    for i := range q {
        q[i] = r.ExpFloat64()
    }
    sort.Float64s(q)
    sum := 0.0 // the sum of the infectious times of the first k+m infected persons
    for j := 0; j < m; j++ {
        sum += law.Draw(r)
    }
    k := 0
    for k < n && q[k] <= lambda/float64(n)*sum {
        sum += law.Draw(r)
        k++
    }
    return k
}
```

Việc sắp xếp tốn cỡ $n \ln n$ bước, và vòng lặp tốn nhiều nhất $n$ bước. Thị trấn có 1 000 người mất vài micro giây cho mỗi lần chạy. Một lần chạy trực tiếp của @def:epst-standard theo dõi từng lần tiếp xúc và cần cỡ $n T$ bước. Gói này có một hàm như vậy, `Direct`, và các phép kiểm thử của nó so sánh hai hàm với $10^5$ lần chạy cho mỗi hàm.

::: pitfall pit:epst-mixing (Các ngưỡng cần sự trộn lẫn đồng đều)
Cách dựng có hiệu lực vì mọi người dễ nhiễm chịu cùng một áp lực, và điều này đúng vì mọi cặp có cùng tốc độ $\lambda/n$. Trong một thị trấn gồm các hộ gia đình, hoặc trên một mạng lưới, những người khác nhau chịu các áp lực khác nhau, và một bậc thang chung cho mọi người là sai. Chương 6 xử lý các dịch bệnh trên mạng lưới bằng các phương pháp khác.
:::

::: check chk:epst-sellke
1. Trong @ex:epst-sellke-six, giá trị nhỏ nhất của thời gian lây nhiễm thứ năm, hiện là $0.9$, để một người thứ năm bị nhiễm là bao nhiêu?
2. Vì sao các thời điểm bị nhiễm $t_1 < t_2 < \dots$ của cách dựng Sellke tăng ngặt?
3. Vì sao phân phối của $T$ không thay đổi nếu $\lambda$ giảm đi một nửa và mọi thời gian lây nhiễm tăng gấp đôi?
:::
