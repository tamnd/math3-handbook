---
title: Một hàng đợi đi xa đến đâu
source: content/P4-stochastic-processes/03-harmonic-drift/01-drift-opening.md
source_hash: "8c48852a"
translator: agent
reviewed_by: ""
---

Một người phục vụ làm việc tại một quầy. Trong mỗi đơn vị thời gian, người đó phục vụ một khách hàng, nếu có người đang chờ. Trong cùng khoảng thời gian đó có các khách hàng mới đến, và số khách đến có phân phối Poisson. Sau một thời gian dài thì hàng chờ dài bao nhiêu, và hàng chờ có bao giờ trống trở lại không?

Gọi $X_n$ là số khách hàng tại thời điểm $n$, và gọi $A_1, A_2, \ldots$ là các số khách đến, độc lập và có phân phối Poisson với trung bình $\rho > 0$. Hàng đợi của chương này là xích trên $\mathbb{N} = \{0, 1, 2, \ldots\}$ với
$$ X_{n+1} = \max(X_n - 1, 0) + A_{n+1} . $$ {#eq:drift-queue}
Trung bình $\rho$ của số khách đến trong một đơn vị thời gian là cường độ tải của người phục vụ. Các hàng đợi loại này đã dẫn đến tiêu chuẩn của Mục 3.6, tiêu chuẩn mang tên Foster [@foster1953].

@fig:drift-opening cho thấy một quỹ đạo ứng với mỗi giá trị trong ba giá trị của cường độ tải.

::: figure fig:drift-opening {fig=p4-drift-opening width=1.0 panels=3}
Một quỹ đạo của hàng đợi @eq:drift-queue từ $0$ qua $10^4$ bước, với ba giá trị của cường độ tải. Các thang dọc khác nhau. (a) Với $\rho = 0.8$, hàng chờ không bao giờ dài quá $18$. (b) Với $\rho = 1$, hàng chờ đạt tới $172$. (c) Với $\rho = 1.2$, hàng chờ kết thúc ở $1899$.
:::

Quỹ đạo với $\rho = 0.8$ ở tại $0$ khoảng $20\%$ thời gian. Quỹ đạo với $\rho = 1.2$ tăng khoảng $0.2$ sau mỗi bước. Quỹ đạo với $\rho = 1$ thì khó phán đoán. Trong lần chạy này, nó ở tại $0$ lần cuối tại bước $611$, và sau $10^4$ bước nó ở tại $145$. Nó có bao giờ quay lại không? Không mô phỏng nào trả lời được câu hỏi này.

Xích này tối giản. Với xác suất $e^{-\rho} > 0$ không có ai đến, và khi đó hàng chờ ngắn đi $1$. Từ $0$, mọi độ dài đều có xác suất dương sau một bước. Vậy xích là tạm thời, hồi quy không hoặc hồi quy dương (@sec:cmc-positive).

Một trường hợp suy ra được từ luật mạnh. Khi $X_n \ge 1$, hàng chờ thay đổi một lượng $A_{n+1} - 1$, còn tại $0$ nó thay đổi một lượng $A_{n+1}$. Vậy
$$ X_n \ge X_0 + \sum_{i=1}^{n} (A_i - 1) , $$ {#eq:drift-queue-below}
với dấu bằng chừng nào hàng chờ chưa trống trước thời điểm $n$. Theo P3, @prop:slaw-iid-truncation, tổng này chia cho $n$ tiến đến $\rho - 1$. Nếu $\rho > 1$ thì $X_n \to \infty$ hầu chắc chắn, và xích là tạm thời.

Với $\rho \le 1$, lập luận này không cho biết gì. Phương pháp của Chương 2 đòi hỏi một độ đo bất biến $\lambda$, tức là một nghiệm của
$$ \lambda(y) = \lambda(0) \, e^{-\rho} \frac{\rho^y}{y!} + \sum_{x=1}^{y+1} \lambda(x) \, e^{-\rho} \frac{\rho^{y - x + 1}}{(y - x + 1)!} , \qquad y \ge 0 , $$
rồi đến tổng khối lượng của nó. Ta có thể lần lượt tính $\lambda(1), \lambda(2), \ldots$, nhưng các tổng không rút gọn được thành một công thức đơn giản.

Ta đi theo một đường khác. Từ một trạng thái $x \ge 1$, trung bình của trạng thái kế tiếp là $x - 1 + \rho$. Vậy hàm $V(x) = x$ thay đổi trung bình một lượng $\rho - 1$ trong một bước. Với $\rho < 1$, hàng chờ chịu một lực kéo xuống không đổi, và ta chờ đợi thời gian $x/(1 - \rho)$ để hàng chờ trống. Với $\rho = 1$, lực kéo bằng $0$. Các mục tiếp theo biến điều này thành chứng minh, cho những hàm $V$ mà ta được tự chọn. Các Mục 3.2 và 3.3 nối các hàm của trạng thái với các martingale, các Mục 3.4 và 3.5 quyết định tính tạm thời và tính hồi quy, và Mục 3.6 quay lại hàng đợi.

::: check chk:drift-opening
1. Hãy tìm trung bình của $X_1$ khi $X_0 = 0$ và khi $X_0 = 7$, với $\rho = 0.8$.
2. Giả sử mỗi khách hàng cần hai đơn vị thời gian, và $A_{n+1}$ vẫn là số khách đến trong một đơn vị thời gian. Tải của người phục vụ là bao nhiêu?
3. Vì sao @eq:drift-queue-below không chứng tỏ được rằng hàng đợi với $\rho < 1$ là hồi quy?
:::
