---
title: "Định lý PCP"
source: content/D14-computational-complexity/11-pcp-theorem/09-pcpg-proof.md
source_hash: "cdd1ebfa"
translator: agent
reviewed_by: ""
---

Mọi phần đã sẵn sàng. Một vòng làm cho đồ thị trở thành chính quy và giãn nở, khuếch đại khoảng cách bằng các hành trình, và đưa bảng chữ cái trở về như cũ.

## Một vòng

::: theorem thm:pcpg-round (Một vòng nhân đôi khoảng cách) {lean="none: dựa trên đồ thị ràng buộc và đồ thị giãn nở, chưa có trong Mathlib"}
Đặt $\Sigma_0 = \{0, 1\}^{10}$. Có các hằng số $0 < \gamma < 1$ và $K \geq 1$ và một thuật toán chạy trong thời gian đa thức với các tính chất sau. Thuật toán biến mỗi đồ thị ràng buộc $G$ trên $\Sigma_0$ có ít nhất một cạnh và không có khuyên thành một đồ thị ràng buộc $G'$ cùng loại.

1. Ta có $|E'| \leq K |E|$.
2. Nếu $\mathrm{UNSAT}(G) = 0$, thì $\mathrm{UNSAT}(G') = 0$.
3. Ta có $\mathrm{UNSAT}(G') \geq \min \bigl( 2 \, \mathrm{UNSAT}(G), \, \gamma \bigr)$.
:::

::: proof
Áp dụng @lem:pcpg-degree và @lem:pcpg-expanderize cho $G$. Kết quả $G_1$ là $d$-chính quy với $d = 130$, có $\ell = 65$ khuyên tại mỗi đỉnh, mọi khuyên đều được mỗi chữ cái thỏa mãn, và $\lambda(G_1) \leq \lambda = 122 + 5\sqrt 2$. Bảng chữ cái của đồ thị này là $\Sigma_0$ với $1024$ chữ cái, và
$$ |E_1| \leq 455 \, |E| , \qquad \mathrm{UNSAT}(G_1) \geq \frac{1}{4200} \mathrm{UNSAT}(G) . $$
Với bốn số $d, \ell, 1024, \lambda$ này, @thm:pcpg-powering cho ta một hằng số $\beta > 0$. Bây giờ chọn $t$ là số nguyên nhỏ nhất sao cho
$$ \beta \sqrt t \geq 2 \cdot 1600 \cdot 4200 = 13\,440\,000 . $$ {#eq:pcpg-t}
Đồ thị $G_1^t$ có nhiều nhất $2 \cdot 130^{t-1} |E_1|$ cạnh, và
$$ \mathrm{UNSAT}(G_1^t) \geq \beta \sqrt t \, \min \Bigl( \frac{\mathrm{UNSAT}(G)}{4200} , \frac1t \Bigr) \geq 2 \cdot 1600 \, \min \Bigl( \mathrm{UNSAT}(G), \frac1t \Bigr) . $$
Bảng chữ cái của đồ thị này là $\Sigma_0^b$ với $b = 1 + 130 + \dots + 130^t$, nên bảng này có $2^h$ chữ cái với $h = 10 b$. Vì $t$ là một hằng số, $G_1^t$ tính được trong thời gian đa thức. Phép hợp thành của @thm:pcpg-composition với $h$ này cho ta $G'$ trên $\Sigma_0$ không có khuyên, và
$$ \mathrm{UNSAT}(G') \geq \frac{1}{1600} \mathrm{UNSAT}(G_1^t) \geq \min \Bigl( 2 \, \mathrm{UNSAT}(G), \frac2t \Bigr) . $$
Đây là Phần 3 với $\gamma = \frac2t$, và $\gamma < 1$ vì $\beta < 1$ và do đó $t$ lớn. Phần 1 đúng với $K = 455 \cdot 2 \cdot 130^{t-1} \cdot K_h$. Mỗi bước trong bốn bước giữ nguyên giá trị không thỏa mãn $0$.
:::

Thứ tự của các lựa chọn là quan trọng, vì mỗi hằng số chỉ được phụ thuộc vào các hằng số đứng trước nó.

| bước | hằng số | giá trị | phụ thuộc vào |
| --- | --- | --- | --- |
| 1 | bảng chữ cái $\Sigma_0$, bộ kiểm tra với $10$ bit, thừa số mất mát $1600$ | $1024$ chữ cái | không gì cả |
| 2 | $d$, $\ell$, $\lambda$, thừa số mất mát $4200$ | $130$, $65$, $122 + 5 \sqrt 2$ | đồ thị giãn nở |
| 3 | $\kappa$ và $\beta$ của @eq:pcpg-beta | khoảng $10^{-46.1}$ và $10^{-187.1}$ | các bước 1, 2 |
| 4 | $t$ của @eq:pcpg-t | một số có $389$ chữ số | các bước từ 1 đến 3 |
| 5 | $\gamma = \frac2t$ và $h = 10 (1 + d + \dots + d^t)$ | | các bước 1, 2, 4 |
| 6 | $K_h$ và $K$ | | các bước 1, 2, 4, 5 |

Thừa số mất mát trong bước 1 không phụ thuộc vào $t$. Nếu có sự phụ thuộc đó, việc chọn $t$ trong bước 4 sẽ thành một vòng luẩn quẩn. Một dòng về độ lớn của các hằng số: $h$ là một số có hơn $10^{388}$ chữ số, và $K > 2^{2^h}$. Vậy chứng minh này chỉ ra rằng các hằng số tồn tại, và không thể dùng chứng minh này cho bất kỳ đầu vào thực tế nào.

## Định lý chính

::: theorem thm:pcpg-main (Định lý PCP) {lean="none: dựa trên đồ thị ràng buộc và bộ kiểm chứng xác suất, chưa có trong Mathlib"}
Các mệnh đề sau đây đúng.

1. Ta có $\mathrm{NP} = \mathrm{PCP}(O(\log n), O(1))$.
2. Gọi $\gamma$ là hằng số của @thm:pcpg-round. Với mỗi $A \in \mathrm{NP}$ có một hàm $x \mapsto G_x$, tính được trong thời gian đa thức, có các giá trị là những đồ thị ràng buộc trên $\Sigma_0$ không có khuyên, với $\mathrm{UNSAT}(G_x) = 0$ khi $x \in A$ và $\mathrm{UNSAT}(G_x) \geq \gamma$ khi $x \notin A$.
:::

Chứng minh có bốn bước.

1. Quy dẫn $A$ về bài toán tô màu đồ thị. Khi đó một khẳng định sai cho ít nhất một cạnh bị vi phạm.
2. Áp dụng vòng của @thm:pcpg-round nhiều lần liên tiếp, với số lần cỡ lôgarit. Khoảng cách tăng ít nhất gấp đôi cho tới khi đạt $\gamma$.
3. Mỗi vòng nhân kích thước với nhiều nhất $K$, nên kích thước vẫn là đa thức.
4. Chuyển khoảng cách thành một bộ kiểm chứng bằng @thm:pcpg-equivalence.

::: proof
*Bước 1.* Theo @thm:ckl-colouring, có một phép quy dẫn trong thời gian đa thức từ $A$ về 3-COLOURING. Giả sử $x$ được đưa tới đồ thị $H$. Nếu $H$ không có cạnh, lấy $G_x$ gồm một cạnh với ràng buộc $\Sigma_0 \times \Sigma_0$. Trong trường hợp còn lại, lấy ba chữ cái của $\Sigma_0$ làm màu, và gọi $G_0$ là đồ thị ràng buộc trên $H$ mà các cạnh đòi hỏi hai chữ cái khác nhau trong ba chữ cái này. Như trong @ex:pcpg-colouring, $\mathrm{UNSAT}(G_0) = 0$ nếu $x \in A$, và $\mathrm{UNSAT}(G_0) \geq \frac{1}{|E_0|}$ nếu $x \notin A$.

*Bước 2.* Gọi $G_{i+1}$ là kết quả của một vòng áp dụng cho $G_i$, và đặt $r = \lceil \log_2 |E_0| \rceil$. Đặt $G_x = G_r$. Nếu $x \in A$, thì mọi giá trị không thỏa mãn đều là $0$. Nếu $x \notin A$, thì bằng quy nạp ta được
$$ \mathrm{UNSAT}(G_i) \geq \min \Bigl( \frac{2^i}{|E_0|}, \, \gamma \Bigr) , $$
vì $\min(2 \min(a, \gamma), \gamma) = \min(2a, \gamma)$. Với $i = r$, vế phải ít nhất là $\gamma$.

*Bước 3.* Với mỗi $i \leq r$
$$ |E_i| \leq K^r |E_0| \leq K \cdot K^{\log_2 |E_0|} \, |E_0| = K |E_0|^{1 + \log_2 K} . $$ {#eq:pcpg-size}
Đây là một đa thức theo $|E_0|$, vì $K$ là một hằng số. Trong mỗi đồ thị sau một phép hợp thành, mọi đỉnh đều có cạnh, nên có nhiều nhất $2|E_i|$ đỉnh. Mỗi vòng trong $r$ vòng cần một thời gian đa thức theo kích thước của đồ thị tương ứng, và mọi đồ thị đều có kích thước đa thức. Vậy toàn bộ hàm này tính được trong thời gian đa thức. Từ đó suy ra Mệnh đề 2.

*Bước 4.* Viết mỗi chữ cái của $\Sigma_0$ thành mười bit. Khi đó $G_x$ là một thể hiện $I_x$ với $20$ bit trong mỗi ràng buộc, và $\mathrm{val}(I_x) = 1 - \mathrm{UNSAT}(G_x)$. Vậy bài toán khoảng cách với $20$ bit và khoảng cách $\gamma$ là $\mathrm{NP}$-khó, và @thm:pcpg-equivalence cho ta $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$. Bao hàm còn lại là @prop:pcpg-in-np.
:::

@fig:pcpg-rounds theo dõi ba đại lượng. Bảng chữ cái và kích thước tăng lên bên trong một vòng. Ở cuối vòng, bảng chữ cái có lại kích thước cũ, và kích thước của đồ thị đã tăng nhiều nhất một hằng số lần. Khoảng cách đã tăng ít nhất gấp đôi, hoặc đã đạt $\gamma$.

::: figure fig:pcpg-rounds {fig=d14-pcpg-rounds width=0.95}
Khoảng cách, kích thước và bảng chữ cái qua các vòng. Khoảng cách bắt đầu từ một phần triệu và tăng ít nhất gấp đôi trong mỗi vòng cho tới khi đạt $\gamma$. Kích thước tăng nhiều nhất $K$ lần trong mỗi vòng. Bảng chữ cái chỉ lớn ở bên trong một vòng.
:::

Với một đồ thị có một triệu cạnh và một cạnh bị vi phạm, mười lần nhân đôi đưa tỉ lệ này vượt quá một phần nghìn, như ta đã tính trong @sec:pcpg-opening. Chứng minh dùng $\lceil \log_2 10^6 \rceil = 20$ vòng, và khi đó $\gamma$ luôn đạt được.

## Thỏa được, hoặc còn xa mới thỏa được

Dạng cuối của định lý nói về các công thức. Đó là điểm khởi đầu của chương tiếp theo.

::: corollary cor:pcpg-max-three-sat (Một khoảng cách cho các công thức $3$-CNF) {lean="none: dựa trên định lý PCP, chưa có trong Mathlib"}
Có một số $\varepsilon$ với $0 < \varepsilon < 1$ sao cho với mỗi $A \in \mathrm{NP}$ có một hàm $x \mapsto \varphi_x$, tính được trong thời gian đa thức, có các tính chất sau. Mỗi $\varphi_x$ là một công thức $3$-CNF có ít nhất một mệnh đề tuyển, và mỗi mệnh đề tuyển có đúng ba literal trên ba biến khác nhau.

1. Nếu $x \in A$, thì $\varphi_x$ thỏa được.
2. Nếu $x \notin A$, thì mỗi phép gán vi phạm ít nhất tỉ lệ $\varepsilon$ các mệnh đề tuyển của $\varphi_x$.

Ta có thể lấy $\varepsilon = \dfrac{\gamma}{18 \cdot 2^{20}}$ với $\gamma$ của @thm:pcpg-round.
:::

::: proof
Lấy $G_x$ từ @thm:pcpg-main. Với mỗi đỉnh, dùng mười biến Boole, là các bit của chữ cái tại đỉnh đó. Không cạnh $e$ nào của $G_x$ là khuyên, nên ràng buộc của $e$ nói về $20$ biến khác nhau. Ràng buộc này bác bỏ một số từ trong $2^{20}$ từ. Với mỗi từ bị bác bỏ, có đúng một mệnh đề tuyển gồm $20$ literal trên các biến này mà từ đó vi phạm và mọi từ khác thỏa mãn.

Thay mỗi mệnh đề tuyển $\lambda_1 \vee \dots \vee \lambda_{20}$ như vậy bằng $18$ mệnh đề tuyển
$$ \lambda_1 \vee \lambda_2 \vee y_1 , \quad \neg y_1 \vee \lambda_3 \vee y_2 , \quad \dots , \quad \neg y_{16} \vee \lambda_{18} \vee y_{17} , \quad \neg y_{17} \vee \lambda_{19} \vee \lambda_{20} $$
với $17$ biến mới. Nếu có một $\lambda_j$ đúng, thì có thể thỏa mãn cả $18$ mệnh đề tuyển: cho $y_i$ đúng khi và chỉ khi $\lambda_1, \dots, \lambda_{i+1}$ đều sai. Nếu mọi $\lambda_j$ đều sai, thì một trong $18$ mệnh đề tuyển bị vi phạm. Thật vậy, $17$ mệnh đề tuyển đầu tiên lần lượt buộc $y_1, y_2, \dots, y_{17}$ phải đúng, và khi đó mệnh đề tuyển cuối cùng bị vi phạm. Công thức $\varphi_x$ gồm tất cả các mệnh đề tuyển này. Nếu không có mệnh đề tuyển nào, do không có ràng buộc nào bác bỏ từ nào, thì đặt $\varphi_x = x_1 \vee x_2 \vee x_3$.

*Phần 1.* Một phép gán của $G_x$ không vi phạm cạnh nào thỏa mãn mọi mệnh đề tuyển có $20$ literal, và ta chọn được các biến mới.

*Phần 2.* Bây giờ $\mathrm{UNSAT}(G_x) \geq \gamma > 0$, nên $\varphi_x$ có các mệnh đề tuyển từ $G_x$. Một phép gán cho tất cả các biến xác định một chữ cái tại mỗi đỉnh. Có ít nhất $\gamma |E|$ cạnh bị vi phạm. Mỗi cạnh trong số đó có một mệnh đề tuyển gồm $20$ literal bị vi phạm, và do đó có một mệnh đề tuyển của $\varphi_x$ bị vi phạm. Tổng cộng có nhiều nhất $18 \cdot 2^{20} |E|$ mệnh đề tuyển.
:::

Vậy bài toán có hứa hẹn “thỏa được, hay chỉ thỏa mãn được nhiều nhất tỉ lệ $1 - \varepsilon$ các mệnh đề tuyển” là $\mathrm{NP}$-khó với các công thức có dạng này. Đây là một mệnh đề về xấp xỉ. Giả sử một thuật toán chạy trong thời gian đa thức tìm được, cho mỗi công thức thỏa được có ba biến khác nhau trong mỗi mệnh đề tuyển, một phép gán thỏa mãn nhiều hơn tỉ lệ $1 - \varepsilon$ các mệnh đề tuyển. Hãy chạy thuật toán này trên $\varphi_x$ và đếm. Khi đó ta quyết định được $A$, và $\mathrm{P} = \mathrm{NP}$. Mặt khác, @thm:drnd-max-sat cho ta một phép gán thỏa mãn ít nhất tỉ lệ $\frac78$ các mệnh đề tuyển, dù công thức có thỏa được hay không. Số $\varepsilon$ của ta nhỏ hơn $\frac18$ rất nhiều.

::: check chk:pcpg-proof
1. Chứng minh dùng bao nhiêu vòng cho một đồ thị có $|E_0| = 1000$ cạnh?
2. Vì sao $K$ không được phụ thuộc vào đồ thị?
3. Có bao nhiêu mệnh đề tuyển với ba literal sinh ra từ một cạnh có ràng buộc “hai chữ cái bằng nhau”?
:::
