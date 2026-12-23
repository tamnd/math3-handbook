---
title: "Một đồ thị không có tam giác có thể xa đồ thị hai phía đến đâu?"
source: content/D7-extremal-combinatorics/01-turan-stability/07-tstb-bipartite-distance.md
source_hash: "19681b34"
translator: agent
reviewed_by: ""
---

Cận $\frac{n^2}{4} - m$ của @thm:tstb-furedi là tốt cho các đồ thị có nhiều cạnh. Với một đồ thị có $m = \frac{n^2}{8}$ cạnh, nó chỉ nói rằng ta có thể xóa mọi cạnh. Trong mục này ta tìm một cận tốt với mỗi $m$. Cận đó lớn nhất với $m$ nào, và những đồ thị không có tam giác nào xa đồ thị hai phía nhất? Câu hỏi thứ hai còn mở.

## Hai cách xóa cạnh

Cách thứ nhất dùng được cho mọi đồ thị. Theo @prop:large-cut, mỗi đồ thị có $m$ cạnh đều có một lát cắt với ít nhất $\frac{m}{2}$ cạnh. Có nhiều nhất $\frac{m}{2}$ cạnh còn lại, và khi bỏ chúng đi thì đồ thị là đồ thị hai phía.

Cách thứ hai dùng điều kiện không có tam giác. Với một đỉnh $v$, lân cận $N(v)$ là một tập độc lập. Ta xóa mọi cạnh nằm bên trong phần bù $V \setminus N(v)$. Còn lại một đồ thị hai phía với hai phía $N(v)$ và $V \setminus N(v)$. Nếu các láng giềng của $v$ có bậc lớn thì chỉ ít cạnh bị xóa. Erdős, Faudree, Pach và Spencer đã lấy trung bình trên mọi $v$ [@erdosfaudree1988].

::: theorem thm:tstb-efps (Erdős, Faudree, Pach và Spencer)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh, $m$ cạnh và không có tam giác. Khi đó $G$ trở thành đồ thị hai phía sau khi xóa không quá
$$ \min \left( \frac{m}{2},\; m - \frac{4m^2}{n^2} \right) $$ {#eq:tstb-efps}
cạnh. Nói riêng, xóa không quá $\frac{n^2}{16}$ cạnh là luôn luôn đủ.
:::

::: proof
Kế hoạch: cận thứ nhất là lát cắt lớn. Với cận thứ hai, ta tính số cạnh trung bình nằm bên trong phần bù của $N(v)$, rồi lấy một đỉnh $v$ không tệ hơn mức trung bình.

Cận $\frac{m}{2}$ là @prop:large-cut. Với cận thứ hai, đặt $R_v = V \setminus N(v)$. Vì $N(v)$ là tập độc lập, không cạnh nào có cả hai đầu mút trong $N(v)$, nên có đúng $\sum_{u \in N(v)} d(u)$ cạnh có một đầu mút trong $N(v)$. Do đó
$$ e(R_v) = m - \sum_{u \in N(v)} d(u) . $$
Trong tổng trên mọi $v$, số hạng $d(u)$ xuất hiện $d(u)$ lần. Theo bất đẳng thức Cauchy-Schwarz và @thm:handshake,
$$ \frac{1}{n} \sum_v e(R_v) = m - \frac{1}{n} \sum_u d(u)^2 \le m - \frac{1}{n} \cdot \frac{(2m)^2}{n} = m - \frac{4m^2}{n^2} . $$
Có một đỉnh $v$ mà giá trị $e(R_v)$ không vượt quá trung bình. Ta xóa các cạnh nằm bên trong $R_v$ với đỉnh $v$ này.

Với khẳng định cuối, đặt $c = m/n^2$. Nếu $c \le \frac{1}{8}$ thì $\frac{m}{2} \le \frac{n^2}{16}$. Hàm số $c - 4c^2$ có đạo hàm $1 - 8c$, nên nó không tăng khi $c \ge \frac{1}{8}$, và ở đó nó không vượt quá $\frac{1}{8} - \frac{4}{64} = \frac{1}{16}$.
:::

@fig:tstb-efps cho thấy hai cận này. Chúng gặp nhau tại $m = \frac{n^2}{8}$, nơi cả hai đều bằng $\frac{n^2}{16}$.

::: figure fig:tstb-efps {fig=d7-tstb-efps width=0.85}
Hai cận của @thm:tstb-efps chia cho $n^2$, xem là các hàm số của $c = m/n^2$ với $0 \le c \le \frac{1}{4}$: đường thẳng $\frac{c}{2}$ và đường cong $c - 4c^2$. Chúng cắt nhau tại $c = \frac{1}{8}$ với giá trị $\frac{1}{16}$. Cận nhỏ hơn được vẽ đậm. Đường chấm có độ cao $\frac{1}{25}$ của giả thuyết, và dấu chấm tại $c = \frac{1}{5}$ là đồ thị thổi phồng của chu trình 5 đỉnh.
:::

::: example ex:tstb-efps-pentagon (Đồ thị thổi phồng của chu trình 5 đỉnh)
Cho $n = 10$ và $m = 20$. Hai cận là $\frac{20}{2} = 10$ và $20 - \frac{4 \cdot 400}{100} = 4$. Theo @ex:tstb-pentagon, với đồ thị này ta phải xóa đúng 4 cạnh, nên cận thứ hai đạt được. Điều tương tự đúng với mỗi đồ thị thổi phồng có các phần kích thước $a$: ở đây $m = 5a^2$ và $n = 5a$, và $5a^2 - \frac{4 \cdot 25a^4}{25a^2} = a^2$.
:::

## Giả thuyết của Erdős

Trong mỗi ví dụ đã biết, xóa không quá $\frac{n^2}{25}$ cạnh là đủ. Erdős đưa ra giả thuyết rằng điều này là một định lý.

::: remark rem:tstb-conjecture (Giả thuyết của Erdős)
Mỗi đồ thị có $n$ đỉnh và không có tam giác đều trở thành đồ thị hai phía sau khi xóa không quá $\frac{n^2}{25}$ cạnh. Đây là một bài toán mở. Nếu giả thuyết đúng thì con số này là tốt nhất với mỗi $n$ chia hết cho 5, do đồ thị thổi phồng của chu trình 5 đỉnh.
:::

Giả thuyết đúng với các đồ thị có nhiều cạnh. Với $m \ge \frac{n^2}{5}$, nó suy ra từ @thm:tstb-efps, theo @exr:tstb-dense-conjecture. Với $m$ nhỏ, nó cũng đúng: nếu $m \le \frac{2n^2}{25}$ thì $\frac{m}{2} \le \frac{n^2}{25}$. Giữa hai khoảng này, cận của định lý lớn hơn $\frac{n^2}{25}$, như @fig:tstb-efps cho thấy.

Balogh, Clemen và Lidický đã chứng minh hai kết quả theo hướng này [@balogh2021]. Hai kết quả sau đây được phát biểu mà không chứng minh. Mỗi đồ thị có $n$ đỉnh và không có tam giác trở thành đồ thị hai phía sau khi xóa không quá $\frac{n^2}{23.5}$ cạnh. Giả thuyết đúng nếu số cạnh nhiều nhất là $0.2486 \binom{n}{2}$ hoặc ít nhất là $0.3197 \binom{n}{2}$, với $n$ lớn. Tính theo $c = m/n^2$, các khoảng này vào khoảng $c \le 0.124$ và $c \ge 0.160$. Chứng minh của họ dùng các đại số cờ, phương pháp của Chương 10.

::: pitfall pit:tstb-two-questions (Hai câu hỏi khác nhau)
Số cạnh phải xóa không đạt giá trị lớn nhất khi số cạnh của đồ thị gần giá trị lớn nhất. Đồ thị $K_{n/2, n/2}$ là đồ thị hai phía, nên ta không phải xóa cạnh nào. Các đồ thị xa đồ thị hai phía nhất, theo những gì ta biết, chỉ có $\frac{n^2}{5}$ cạnh. Một phát biểu dạng “kém số cạnh lớn nhất một ít cạnh” nói về đầu bên phải của @fig:tstb-efps, còn giả thuyết nói về điểm cao nhất.
:::

::: check chk:tstb-bipartite-distance
1. Một đồ thị không có tam giác có 20 đỉnh và 60 cạnh. @thm:tstb-efps cho điều gì? Giả thuyết nói gì?
2. Xét chu trình 5 đỉnh thêm một đỉnh mới nối với một đỉnh của chu trình. Tính $e(R_v)$ với mỗi đỉnh $v$ của đồ thị này.
3. Chứng minh rằng $m - \frac{4m^2}{n^2}$ không bao giờ lớn hơn $\frac{n^2}{4} - m$. Với $m$ nào thì hai số bằng nhau?
:::
