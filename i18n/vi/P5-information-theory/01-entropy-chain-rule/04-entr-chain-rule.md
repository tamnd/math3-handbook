---
title: "Quy tắc dây chuyền"
source: content/P5-information-theory/01-entropy-chain-rule/04-entr-chain-rule.md
source_hash: "a3df1789"
translator: agent
reviewed_by: ""
---

Bạn được cho biết một cặp chữ cái $(X, Y)$. Bạn có thể biết cả cặp trong một bước, hoặc biết $X$ trước rồi đến $Y$. Độ bất ngờ là như nhau theo cả hai cách, vì $p(x, y) = p(x) \, p(y \mid x)$ và lôgarit biến tích thành tổng. Trung bình của đẳng thức này là công thức được dùng nhiều nhất trong cuốn sách.

::: definition def:entr-conditional (Entropy đồng thời và entropy có điều kiện) {lean="none: đã dự kiến, với một phân phối đồng thời trên một tích hữu hạn"}
Cho $X$ và $Y$ là các biến nhận giá trị trong các bảng chữ cái hữu hạn. **Entropy đồng thời** $H(X, Y)$ là entropy của cặp $(X, Y)$. Với $x$ có $p(x) > 0$, đặt
$$ H(Y \mid X = x) = \sum_{y : p(y \mid x) > 0} p(y \mid x) \log \frac1{p(y \mid x)} , $$
tức là entropy của phân phối có điều kiện của $Y$ khi biết $X = x$. **Entropy có điều kiện của biến ngẫu nhiên** $Y$ khi biết $X$ là trung bình
$$ H(Y \mid X) = \sum_{x : p(x) > 0} p(x) \, H(Y \mid X = x) . $$
:::

Ở đây có hai đại lượng mang tên gần giống nhau. Số $H(Y \mid X = x)$ là độ bất định về $Y$ sau một quan sát. Còn $H(Y \mid X)$ chỉ là một số, tức là trung bình trên mọi quan sát. Thay $p(x) p(y \mid x) = p(x, y)$ vào định nghĩa, ta được
$$ H(Y \mid X) = \sum_{(x, y) : p(x, y) > 0} p(x, y) \log \frac1{p(y \mid x)} . $$ {#eq:entr-conditional}

Nếu $X$ và $Y$ độc lập, thì $p(y \mid x) = p(y)$, và $H(Y \mid X) = H(Y)$. Nếu $Y = f(X)$, thì mỗi phân phối có điều kiện tập trung tại một chữ cái, và $H(Y \mid X) = 0$.

Biến ở vị trí điều kiện có thể là một cặp hoặc một từ dài hơn. Vậy $H(Y \mid X, Z)$ là entropy có điều kiện của $Y$ khi biết cặp $(X, Z)$, và biến bên trái cũng có thể là một cặp, như trong $H(X, Y \mid Z)$.

::: theorem thm:entr-chain-rule (Quy tắc dây chuyền) {lean="none: đã dự kiến"}
Cho mọi biến đều nhận giá trị trong các bảng chữ cái hữu hạn.

1. Ta có $H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$.
2. Ta có $H(X_1, \ldots, X_n) = \displaystyle\sum_{i=1}^{n} H(X_i \mid X^{i-1})$, trong đó số hạng đầu tiên là $H(X_1)$.
3. Ta có $H(X_1, \ldots, X_n \mid Z) = \displaystyle\sum_{i=1}^{n} H(X_i \mid X^{i-1}, Z)$, trong đó số hạng đầu tiên là $H(X_1 \mid Z)$. Với hai biến, đây là $H(X, Y \mid Z) = H(X \mid Z) + H(Y \mid X, Z)$.
:::

Đây là **quy tắc dây chuyền cho entropy**.

::: proof
*Phần 1.* Cho $p(x, y) > 0$. Khi đó $p(x) > 0$, và lôgarit của $p(x, y) = p(x) \, p(y \mid x)$ cho
$$ \log \frac1{p(x, y)} = \log \frac1{p(x)} + \log \frac1{p(y \mid x)} . $$
Nhân với $p(x, y)$, và lấy tổng trên mọi cặp có $p(x, y) > 0$. Vế trái trở thành $H(X, Y)$. Số hạng cuối trở thành $H(Y \mid X)$, theo @eq:entr-conditional. Trong số hạng ở giữa, tổng của $p(x, y)$ theo $y$ là $p(x)$, nên số hạng này trở thành $\sum_x p(x) \log(1/p(x)) = H(X)$. Để có đẳng thức thứ hai, đổi vai trò của $X$ và $Y$.

*Phần 2.* Với $n = 1$, đây là $H(X_1) = H(X_1)$. Cho $n \ge 2$, và giả sử công thức đúng với $n - 1$ biến. Áp dụng phần 1 cho cặp gồm $X^{n-1}$ và $X_n$, ta được $H(X^n) = H(X^{n-1}) + H(X_n \mid X^{n-1})$. Kết hợp với công thức cho $n - 1$ biến, ta được điều cần chứng minh.

*Phần 3.* Cho $p(z) > 0$, và dùng phần 2 dưới phân phối có điều kiện khi biết $Z = z$. Với một từ $w$ có $p(w \mid z) > 0$, dưới phân phối đó, phân phối của $X_i$ khi biết $X^{i-1} = w$ chính là phân phối khi biết $X^{i-1} = w$ và $Z = z$. Vậy
$$ H(X^n \mid Z = z) = \sum_{i=1}^n \sum_{w : p(w \mid z) > 0} p(w \mid z) \, H(X_i \mid X^{i-1} = w, Z = z) . $$
Nhân với $p(z)$, và lấy tổng trên mọi $z$ có $p(z) > 0$. Vế trái trở thành $H(X^n \mid Z)$. Vì $p(z) \, p(w \mid z) = p(w, z)$, nên số hạng có chỉ số $i$ trở thành $H(X_i \mid X^{i-1}, Z)$.
:::

@fig:entr-chain thể hiện phần 1 bằng một thanh được cắt theo hai cách.

::: figure fig:entr-chain {fig=p5-entr-chain width=0.9}
Quy tắc dây chuyền cho bảng của @ex:entr-table. Thanh có độ dài $H(X, Y) = 2.366$. Cách cắt ở trên là $H(X) + H(Y \mid X) = 1 + 1.366$, và cách cắt ở dưới là $H(Y) + H(X \mid Y) = 1.581 + 0.785$.
:::

::: example ex:entr-table-chain (Trở lại với bảng)
Với bảng của @ex:entr-table, sáu xác suất cho $H(X, Y) = 2.366$. Các hàng có các xác suất $\frac12$ và $\frac12$, nên $H(X) = 1$. Các cột có các xác suất 0.35, 0.35 và 0.3, nên $H(Y) = 1.581$. Quy tắc dây chuyền cho
$$ H(Y \mid X) = 2.366 - 1 = 1.366 , \qquad H(X \mid Y) = 2.366 - 1.581 = 0.785 . $$

Ta kiểm tra số cuối cùng bằng định nghĩa. Khi biết $Y = 1$, chữ cái $X$ có phân phối $(\frac67, \frac17)$, khi biết $Y = 2$ là phân phối $(\frac27, \frac57)$, và khi biết $Y = 3$ là phân phối $(\frac13, \frac23)$. Các entropy là 0.592, 0.863 và 0.918. Trung bình của chúng là $0.35 \cdot 0.592 + 0.35 \cdot 0.863 + 0.3 \cdot 0.918 = 0.785$. @fig:entr-table cho thấy ba số này.

Lưu ý rằng $H(Y \mid X)$ và $H(X \mid Y)$ khác nhau. Phần chung của $X$ và $Y$ thì như nhau khi nhìn từ cả hai phía: $H(X) - H(X \mid Y) = 0.215 = H(Y) - H(Y \mid X)$. Chương 2 đặt tên cho số này.
:::

::: figure fig:entr-table {fig=p5-entr-table width=0.8}
Phân phối đồng thời của @ex:entr-table, với một thanh cho mỗi giá trị của $Y$. Bề rộng của một thanh là $p(y)$, và hai phần của thanh cho thấy phân phối có điều kiện của $X$. Phía trên mỗi thanh ghi $H(X \mid Y = y)$. Trung bình của ba số này, với các bề rộng làm trọng số, là $H(X \mid Y) = 0.785$.
:::

## Các dây chuyền dài

Để tìm entropy của một đối tượng phức tạp, hãy dựng đối tượng đó từng bước một, và cộng độ bất định của mỗi bước.

::: example ex:entr-deck (Một bộ bài đã xáo)
Một bộ bài 52 lá được xáo kỹ, nên mỗi thứ tự trong $52!$ thứ tự có cùng xác suất. Khi đó entropy là $\log 52! = 225.58$ bit. Quy tắc dây chuyền cho cùng số đó, theo từng lá bài. Lá đầu tiên có phân phối đều trên 52 giá trị. Khi biết $i - 1$ lá đầu tiên, lá thứ $i$ có phân phối đều trên $53 - i$ lá còn lại. Vậy
$$ H(X_1, \ldots, X_{52}) = \sum_{i=1}^{52} \log (53 - i) = \log 52! . $$
Các lá bài còn xa mới độc lập. Lá cuối cùng đóng góp $\log 1 = 0$: khi bạn đã thấy 51 lá, bạn biết lá cuối cùng.
:::

::: example ex:entr-switch (Một bóng đèn biết nhớ)
Một bóng đèn sáng hoặc tắt, với xác suất $\frac12$ cho mỗi trạng thái vào ngày 1. Mỗi đêm bóng đèn đổi trạng thái với xác suất 0.1, độc lập với mọi điều đã xảy ra trước đó. Gọi $X_i$ là trạng thái của bóng đèn vào ngày $i$. Khi đó $H(X_1) = 1$. Khi biết quá khứ $x^{i-1}$, trạng thái $X_i$ khác $x_{i-1}$ với xác suất 0.1, nên $H(X_i \mid X^{i-1}) = h(0.1)$ với $i \ge 2$. Do đó
$$ H(X^n) = 1 + (n - 1) \, h(0.1) = 1 + 0.469 \, (n - 1) . $$
Mỗi biến $X_i$, khi xét riêng mà không có các biến khác, là một lần tung đồng xu cân đối và có entropy bằng 1 bit. Nhưng một bản ghi của 1000 ngày chỉ có 469.5 bit, không phải 1000. Chương 4 nghiên cứu các nguồn như vậy.
:::

Định nghĩa và cả ba phần cũng đúng với các bảng chữ cái đếm được, nếu ta cho phép giá trị $\infty$. Mọi số hạng trong chứng minh ít nhất là 0, nên các tổng có thể lấy theo nhóm và theo mọi thứ tự. Vế trái là $\infty$ khi và chỉ khi một số hạng ở vế phải là $\infty$. Chỉ được trừ một số hạng khi số hạng đó hữu hạn.

::: check chk:entr-chain-rule
1. Cho $X$ là kết quả của một con xúc xắc cân đối, và $Y$ cho biết kết quả có chẵn không. Tính $H(X, Y)$, $H(Y \mid X)$ và $H(X \mid Y)$.
2. Bất đẳng thức $H(X, Y) \ge H(X)$ có luôn đúng không? Phần nào của định lý nói điều này?
3. Trong @ex:entr-switch, giá trị của $H(X^n)$ là bao nhiêu nếu mỗi đêm bóng đèn chắc chắn đổi trạng thái?
:::
