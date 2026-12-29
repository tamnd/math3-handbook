---
title: "Nơi phương pháp dừng lại"
source: content/C17-convex-analysis/12-path-following/08-pfol-limits.md
source_hash: "54d8318c"
translator: agent
reviewed_by: ""
---

Số bước của @thm:pfol-rounding phụ thuộc vào độ dài bit $L$. Một phương pháp đa thức mạnh cần một số phép toán số học bị chặn bởi một đa thức theo $m$ và $n$, bất kể cỡ của các số (@sec:lpcx-strongly-polynomial). Một phương pháp bám đường có làm được điều này không, có lẽ với một hàm chắn khéo léo? Mục này phát biểu hai định lý nói rằng không. Chứng minh của chúng dùng hình học nhiệt đới, và ta không trình bày chúng.

## Đường trung tâm nhiệt đới

Allamigeon, Benchimol, Gaubert và Joswig nghiên cứu các quy hoạch tuyến tính $\mathrm{LW}_r(\rho)$, với $r \ge 1$ và một tham số $\rho > 1$ [@allamigeonbenchimolgaubertjoswig2018]:
$$ \begin{aligned} & \text{cực tiểu hóa } x_1 \text{ với ràng buộc } x_1 \le \rho^2 , \quad x_2 \le \rho , \quad x_{2r-1} \ge 0 , \quad x_{2r} \ge 0 , \\ & x_{2j+1} \le \rho \, x_{2j-1} , \quad x_{2j+1} \le \rho \, x_{2j} , \quad x_{2j+2} \le \rho^{1 - 2^{-j}} (x_{2j-1} + x_{2j}) \quad (1 \le j < r) . \end{aligned} $$
Có $2r$ biến và $3r + 1$ ràng buộc. Viết $\mu = 1/t$ cho tham số của đường trung tâm, để khe đối ngẫu tỉ lệ với $\mu$. Hãy nhìn đường qua kính lôgarit: áp dụng $x \mapsto \log_\rho x$ cho từng tọa độ của điểm có $\mu = \rho^\lambda$. Khi $\rho \to \infty$, các đường cong này tiến tới một đường cong tuyến tính từng khúc $\lambda \mapsto x^\lambda$, **đường trung tâm nhiệt đới**. Theo [@allamigeonbenchimolgaubertjoswig2018, Proposition 20], nó được cho bởi phép truy hồi
$$ x^\lambda_1 = \min(\lambda, 2) , \quad x^\lambda_2 = 1 , \quad x^\lambda_{2j+1} = 1 + \min(x^\lambda_{2j-1}, x^\lambda_{2j}) , \quad x^\lambda_{2j+2} = (1 - 2^{-j}) + \max(x^\lambda_{2j-1}, x^\lambda_{2j}) . $$
Với $r = 1$, đường là $(\min(\lambda, 2), 1)$, một đoạn thẳng duy nhất. Với $r = 2$, các tọa độ mới là $x_3 = 1 + \min(\lambda, 1)$ và $x_4 = \frac12 + \max(\min(\lambda, 2), 1)$. Trong mặt phẳng $(x_3, x_4)$, đường nằm ngang với $\lambda \le 1$, ở độ cao $3/2$, và thẳng đứng với $1 \le \lambda \le 2$, tại $x_3 = 2$. Mỗi cặp tọa độ mới nhân đôi số đoạn thẳng, như @fig:pfol-tropical cho thấy với $r = 3$.

::: figure fig:pfol-tropical {fig=c17-pfol-tropical width=0.75}
Đường trung tâm nhiệt đới của $\mathrm{LW}_3$, chiếu lên mặt phẳng $(x_5, x_6)$. Nó có $2^{r - 1} = 4$ đoạn thẳng, với các góc tại $\lambda = 1/2$, $1$ và $3/2$. Với $\lambda \ge 2$, nó đứng yên tại điểm cuối $(3, 13/4)$, và khi $\lambda \to -\infty$, nó chạy ra xa về bên trái.
:::

Ý tưởng như sau. Qua kính lôgarit, việc giảm độ đo đối ngẫu từ $\rho^2$ xuống $1$ là việc $\lambda$ đi từ $2$ xuống $0$. Một phương pháp ở gần đường thì, qua kính lôgarit, ở gần đường nhiệt đới, và một bước thẳng không thể đi theo một góc. Vậy nó cần ít nhất một bước cho mỗi đoạn thẳng. Các tác giả đã chứng minh chặt chẽ điều này.

::: theorem thm:pfol-abgj (Allamigeon, Benchimol, Gaubert và Joswig, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $r \ge 1$ và $0 < \theta < 1$. Viết $\mathrm{LW}_r(\rho)$ với các biến bù, như một bài toán quy hoạch ở dạng chuẩn. Xét các phương pháp bám đường gốc-đối ngẫu với hàm chắn lôgarit mà các điểm lặp, cùng các đoạn thẳng nối chúng, nằm trong lân cận rộng của đường trung tâm. Đó là tập các cặp chấp nhận được ngặt với $x_i s_i \ge (1 - \theta) \mu$ với mọi $i$, trong đó $\mu$ là độ đo đối ngẫu, trung bình của các tích $x_i s_i$. Với mọi $\rho$ đủ lớn theo $r$ và $\theta$, mỗi phương pháp như vậy cần ít nhất $2^{r - 1}$ lần lặp để giảm độ đo đối ngẫu từ $\rho^2$ xuống $1$.
:::

Đây là [@allamigeonbenchimolgaubertjoswig2018, Corollary 31], và bài báo cũng chứng minh rằng độ cong toàn phần của đường là hàm mũ theo $r$. Định lý không mâu thuẫn với @thm:pfol-rounding. Độ dài bit của $\mathrm{LW}_r(\rho)$ tăng theo $\log \rho$, và $\rho$ phải lớn, nên $\sqrt{m} \, L$ cũng lớn.

Bước ngắn, bước dài và các phương pháp dự báo-hiệu chỉnh đều nằm trong một lân cận như vậy. Một hàm chắn khéo léo hơn có thể vẫn giúp được. Allamigeon, Gaubert và Vandame đã đóng cánh cửa này [@allamigeongaubertvandame2022].

::: theorem thm:pfol-agv (Allamigeon, Gaubert và Vandame, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Không phương pháp điểm trong nào dựa trên hàm chắn tự tương hợp là đa thức mạnh, theo nghĩa được làm chính xác trong bài báo. Có một quy hoạch tuyến tính tường minh trong không gian $n$ chiều, với $2n$ ràng buộc, mà trên đó các phương pháp như vậy cần $\Omega(2^n)$ lần lặp.
:::

Chứng minh cho thấy rằng, trên các họ bài toán có tham số, giới hạn lôgarit của đường trung tâm là cùng một đường cong tuyến tính từng khúc với mọi hàm chắn. Vậy không hàm chắn nào, kể cả hàm chắn phổ dụng hay hàm chắn entropy của @sec:scbr-entropic, thoát khỏi cận này.

## Điều gì còn mở, và điều gì nhanh

Các định lý này nói về các phương pháp bám theo một đường trung tâm. Chúng không nói gì về các thuật toán thuộc loại khác. Ngày 24 tháng 11 năm 2026, OpenAI đăng một bản thảo khẳng định có một thuật toán đa thức mạnh cho quy hoạch tuyến tính [@openai2026stronglp]. Chưa có người phản biện nào kiểm tra nó, và ta không đánh giá chứng minh của nó. Nếu nó đúng thì nó không mâu thuẫn với @thm:pfol-agv, vì định lý chỉ chặn một lớp phương pháp.

Theo hướng ngược lại, phương pháp bám đường dẫn đến các phương pháp nhanh để giải quy hoạch tuyến tính có $n$ biến ở dạng chuẩn. Cohen, Lee và Song dùng một phương pháp đường trung tâm ngẫu nhiên và giải các bài toán như vậy đến độ chính xác tương đối $\delta$ trong thời gian $O^*(n^\omega \log(n/\delta))$, trong đó $\omega \approx 2.37$ là số mũ của phép nhân ma trận, theo hiểu biết vào thời điểm đó [@cohenleesong2021]. Ở đây $O^*$ ẩn các thừa số bậc thấp hơn. Vậy đường trung tâm cho các phương pháp nhanh, nhưng không cho các phương pháp đa thức mạnh.

::: check chk:pfol-limits
(a) Hãy tính đường trung tâm nhiệt đới của $\mathrm{LW}_2$ tại $\lambda = 0$, $1$ và $3$. (b) $\mathrm{LW}_r$ có bao nhiêu biến và bao nhiêu ràng buộc khi $r = 10$, và @thm:pfol-abgj cho ta điều gì? (c) Tại sao, khi $\rho$ lớn, một bước giảm $\mu$ theo một hệ số cố định là ngắn khi nhìn qua kính lôgarit?
:::
