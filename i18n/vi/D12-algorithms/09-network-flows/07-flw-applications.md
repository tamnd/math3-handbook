---
title: "Thêm các phép quy về luồng"
source: content/D12-algorithms/09-network-flows/07-flw-applications.md
source_hash: "185bf1e8"
translator: agent
reviewed_by: ""
---

Nhiều bài toán không nhắc tới luồng trở thành bài toán luồng sau một phép dựng nhỏ. Lần nào khuôn mẫu cũng như nhau. Dựng một mạng, chứng minh rằng các luồng nguyên hoặc các lát cắt của nó là các đối tượng của bài toán, và áp dụng @thm:flw-max-flow-min-cut và @thm:flw-integrality. Mục này đưa ra bốn ví dụ. Các bài tập thêm khả năng thông qua trên các đỉnh, nhiều đỉnh phát và đỉnh thu, và các cận dưới trên các cung.

## Đường đi rời nhau và định lý Menger

Có bao nhiêu đường đi từ $s$ tới $t$ trong một đồ thị có hướng không có cung chung? Và phải hỏng bao nhiêu cung thì không còn đường đi nào? Năm 1927, K. Menger chứng minh rằng hai số này bằng nhau, ở dạng cho các đỉnh [@menger1927]. D3, Chương 1 chứng minh định lý bằng quy nạp theo số cạnh. Ở đây nó suy ra từ luồng với các khả năng thông qua đơn vị.

::: theorem thm:flw-menger-arcs (Định lý Menger cho các cung) {lean="none: chứng minh cần các luồng nguyên và cách phân tích chúng thành các đường đi, mà thư viện này chưa phát biểu"}
Cho $s$ và $t$ là hai đỉnh khác nhau của một đồ thị có hướng $G$. Số lớn nhất các đường đi từ $s$ tới $t$ đôi một không có cung chung bằng số ít nhất các cung mà việc bỏ chúng không để lại đường đi nào từ $s$ tới $t$.
:::

::: proof
Cho $k$ là số lớn nhất các đường đi như vậy, và cho $F$ là một tập cung chạm tới mỗi đường đi từ $s$ tới $t$. Mỗi đường đi trong $k$ đường đi chứa một cung của $F$, và các cung này khác nhau. Vậy $|F| \ge k$.

Cho mỗi cung khả năng thông qua 1, và cho $f$ là một luồng cực đại nguyên, theo @thm:flw-integrality. Mỗi cung mang 0 hoặc 1. Ta lấy ra $|f|$ đường đi từ $f$. Nếu các cung có luồng 1 chứa một chu trình, đặt luồng trên chu trình bằng 0. Mỗi đỉnh của chu trình mất 1 đơn vị luồng vào và 1 đơn vị luồng ra, nên đây vẫn là một luồng có cùng giá trị, và nó có ít cung có luồng hơn. Lặp lại cho tới khi các cung có luồng 1 không có chu trình. Nếu $|f| > 0$, bắt đầu tại $s$, đỉnh gửi ra nhiều hơn nhận vào, và đi theo các cung có luồng 1. Mỗi đỉnh $v \ne s, t$ mà hành trình đi vào có luồng ra bằng luồng vào, nên hành trình có thể rời nó. Hành trình không bao giờ lặp lại một đỉnh, vì không có chu trình, nên nó kết thúc tại $t$. Điều này cho một đường đi $P$. Đặt luồng trên $P$ bằng 0 cho một luồng có giá trị $|f| - 1$, vẫn không có chu trình. Lặp lại. $|f|$ đường đi tìm được không có cung chung, vì mỗi cung mang một đơn vị. Vậy $k \ge |f|$.

Theo @thm:flw-max-flow-min-cut, một lát cắt $(S, T)$ nào đó có $c(S, T) = |f|$. Các cung thuận của nó tạo thành một tập $F$ gồm $|f|$ cung, và mỗi đường đi từ $s$ tới $t$ rời $S$ dọc theo một trong số chúng. Vậy kích thước nhỏ nhất của một tập như vậy nhiều nhất là $|f| \le k$. Cùng với phần thứ nhất, cả hai số đều bằng $k$.
:::

Chứng minh là một thuật toán trong $O(nm)$ bước, vì $|f| \le n - 1$ và mỗi lần tăng luồng làm giá trị tăng 1. Mỗi luồng tách thành các đường đi và các chu trình theo cùng cách (@exr:flw-decomposition). Dạng cho các đỉnh của định lý Menger đến từ một phép dựng tách mỗi đỉnh thành hai (@exr:flw-vertex-capacities).

## Lưu thông có nhu cầu

Một số bài toán có nhiều đỉnh phát và nhiều đỉnh thu, mỗi đỉnh có một lượng cung hoặc một nhu cầu cố định.

::: definition def:flw-circulation (Lưu thông có nhu cầu)
Cho $G = (V, E)$ là một đồ thị có hướng với các khả năng thông qua $c$, và cho mỗi đỉnh $v$ một nhu cầu $d(v)$, một số thực. Một **lưu thông có nhu cầu** là một hàm $f$ trên các cặp đỉnh với $0 \le f(u, v) \le c(u, v)$ với mọi cặp và
$$f(V, v) - f(v, V) = d(v) \quad \text{với mỗi } v \in V.$$
:::

::: lean def:flw-circulation
:::

Một đỉnh có $d(v) > 0$ tiêu thụ $d(v)$ đơn vị, và một đỉnh có $d(v) < 0$ cung cấp $-d(v)$ đơn vị. Cộng điều kiện trên mọi $v$ cho $0 = \sum_v d(v)$, như trong @sec:flw-networks. Vậy tổng lượng cung phải bằng tổng nhu cầu $D = \sum_{d(v) > 0} d(v)$, và từ đây ta giả thiết điều này. Ở đây đồ thị không có đỉnh phát hay đỉnh thu. Hãy thêm chúng vào.

::: proposition prop:flw-circulation (Lưu thông bằng một luồng) {lean="none: thư viện này chỉ có một chiều, chưa có sự tồn tại của lưu thông từ điều kiện trên các lát cắt"}
Cho $\sum_v d(v) = 0$. Thêm vào $G$ một đỉnh phát $s^*$ với một cung $(s^*, v)$ có khả năng thông qua $-d(v)$ cho mỗi $v$ có $d(v) < 0$, và một đỉnh thu $t^*$ với một cung $(v, t^*)$ có khả năng thông qua $d(v)$ cho mỗi $v$ có $d(v) > 0$. Khi đó một lưu thông có nhu cầu tồn tại khi và chỉ khi luồng cực đại từ $s^*$ tới $t^*$ có giá trị $D$. Điều này xảy ra khi và chỉ khi
$$\sum_{v \in A} d(v) \le c(V \setminus A, A) \quad \text{với mỗi tập } A \subseteq V.$$
Nếu mọi khả năng thông qua và nhu cầu đều là số nguyên và có một lưu thông, thì có một lưu thông nguyên.
:::

::: proof
Một lưu thông $f$ cho một luồng có giá trị $D$: đặt $-d(v)$ trên mỗi cung $(s^*, v)$ và $d(v)$ trên mỗi cung $(v, t^*)$. Khi đó mỗi đỉnh có luồng vào bằng luồng ra. Ngược lại, một luồng có giá trị $D$ làm đầy mọi cung tại $s^*$ và tại $t^*$, vì khả năng thông qua của chúng có tổng bằng $D$ ở mỗi phía. Thu hẹp của nó trên $G$ là một lưu thông.

Lát cắt của mạng mới với $S = \{s^*\} \cup (V \setminus A)$ có khả năng thông qua
$$\sum_{v \in A,\, d(v) < 0} \bigl( -d(v) \bigr) + \sum_{v \notin A,\, d(v) > 0} d(v) + c(V \setminus A, A).$$
Nó ít nhất là $D$ khi và chỉ khi $c(V \setminus A, A) \ge \sum_{v \in A} d(v)$. Mỗi lát cắt của mạng mới có dạng này với một $A$ nào đó. Lát cắt với $T = \{t^*\}$ có khả năng thông qua $D$, nên luồng cực đại nhiều nhất là $D$. Theo @thm:flw-max-flow-min-cut, nó bằng $D$ khi và chỉ khi mọi lát cắt có khả năng thông qua ít nhất là $D$. Khẳng định cuối là @thm:flw-integrality.
:::

Điều kiện nói rằng nhu cầu của mỗi tập $A$ nhiều nhất bằng lượng có thể chảy vào $A$. Với $A = V$ và $A = \emptyset$, nó cho $0 \le 0$. Các cận dưới trên luồng của các cung cũng quy về nhu cầu (@exr:flw-lower-bounds).

## Chọn dự án

Một công ty có thể thực hiện bốn dự án $P_1, \dots, P_4$ với các lợi nhuận $10, 7, 1, 3$. Các dự án cần các công cụ $T_1, T_2, T_3$ có giá $4, 8, 5$, và một công cụ phục vụ mọi dự án cần nó. Công ty nên thực hiện những dự án nào? Việc chọn một tập $A$ các dự án buộc phải mua mỗi công cụ mà một dự án của $A$ cần. Lợi nhuận ròng là lợi nhuận của $A$ trừ giá của các công cụ này.

Dựng một mạng với đỉnh phát $s$, một đỉnh cho mỗi dự án và mỗi công cụ, và đỉnh thu $t$. Nó có một cung $(s, P_i)$ với khả năng thông qua bằng lợi nhuận $p_i$, một cung $(T_j, t)$ với khả năng thông qua bằng giá $c_j$, và một cung $(P_i, T_j)$ có khả năng thông qua $\infty$ khi $P_i$ cần $T_j$. Trong thực tế, $\infty$ là một số bất kỳ lớn hơn $\sum_i p_i$.

::: proposition prop:flw-project-selection (Chọn dự án bằng một lát cắt cực tiểu) {lean="none: phát biểu dùng mạng của một bài toán chọn dự án, mà thư viện này chưa phát biểu"}
Cho $P = \sum_i p_i$. Lợi nhuận ròng lớn nhất của một tập dự án bằng $P - c(S, T)$ với một lát cắt cực tiểu $(S, T)$, và các dự án trong $S$ tạo thành một tập tốt nhất.
:::

::: proof
Cho $A$ là một tập dự án và $R(A)$ là tập các công cụ mà chúng cần. Lát cắt với $S = \{s\} \cup A \cup R(A)$ không có cung thuận nào có khả năng thông qua $\infty$, vì mỗi công cụ mà $A$ cần đều nằm trong $S$. Khả năng thông qua của nó là
$$\sum_{P_i \notin A} p_i + \sum_{T_j \in R(A)} c_j = P - \Bigl( \sum_{P_i \in A} p_i - \sum_{T_j \in R(A)} c_j \Bigr),$$
tức là $P$ trừ lợi nhuận ròng của $A$. Ngược lại, một lát cắt có khả năng thông qua hữu hạn không có cung $(P_i, T_j)$ nào từ $S$ tới $T$. Vậy tập $A$ các dự án trong $S$ có $R(A) \subseteq S$, và khả năng thông qua ít nhất là $P$ trừ lợi nhuận ròng của $A$. Vậy khả năng thông qua nhỏ nhất của một lát cắt là $P$ trừ lợi nhuận ròng lớn nhất.
:::

@fig:flw-project-selection cho thấy ví dụ. Lát cắt cực tiểu có khả năng thông qua $1 + 3 + 4 + 8 = 16$, và $P = 21$. Kế hoạch tốt nhất thực hiện $P_1$ và $P_2$, mua $T_1$ và $T_2$, và thu về $17 - 12 = 5$. J.-C. Picard giải dạng tổng quát của bài toán này, một tập đóng có trọng số lớn nhất trong một đồ thị có hướng, bằng một lát cắt cực tiểu [@picard1976].

::: figure fig:flw-project-selection {fig=d12-flw-project-selection width=0.95}
Các dự án với lợi nhuận $10, 7, 1, 3$ và các công cụ với giá $4, 8, 5$ dưới dạng một mạng. Các cung màu xám từ một dự án tới các công cụ nó cần có khả năng thông qua vô hạn. Lát cắt cực tiểu, với phía tô bóng, cắt bốn cung có màu nhấn, tổng khả năng thông qua 16. Kế hoạch tốt nhất thực hiện $P_1$ và $P_2$ và thu về $21 - 16 = 5$.
:::

## Loại một đội

Trong một giải đấu, mỗi trận cho một trận thắng cho một trong hai đội. Đội $i$ tới nay có $w_i$ trận thắng, và còn $g_{ij}$ trận với đội $j$. Đội $k$ có còn thể kết thúc với số trận thắng ít nhất bằng mỗi đội khác không? Cho $W = w_k + \sum_j g_{kj}$, số trận thắng của $k$ nếu nó thắng mọi trận của mình. Nếu $w_i > W$ với một $i$ nào đó, thì $k$ bị loại. Ngược lại, dựng một mạng với đỉnh phát $s$, một đỉnh cho mỗi cặp $\{i, j\}$ các đội khác $k$, một đỉnh cho mỗi đội $i \ne k$, và đỉnh thu $t$. Nó có các cung

- $(s, \{i, j\})$ có khả năng thông qua $g_{ij}$, số trận còn lại giữa $i$ và $j$;
- $(\{i, j\}, i)$ và $(\{i, j\}, j)$ có khả năng thông qua $\infty$, cho đội thắng của mỗi trận như vậy;
- $(i, t)$ có khả năng thông qua $W - w_i$, số trận thắng mà đội $i$ còn có thể thêm.

Một luồng nguyên làm đầy mọi cung tại $s$ gán một đội thắng cho mỗi trận còn lại, và giữ mỗi đội $i$ ở nhiều nhất $W$ trận thắng. Ngược lại, các kết quả trận đấu như vậy cho một luồng như vậy. Vậy đội $k$ còn có thể đứng đầu, hoặc đồng hạng đầu, khi và chỉ khi luồng cực đại có giá trị $\sum_{\{i, j\}} g_{ij}$. B. L. Schwartz đưa ra phương pháp này năm 1966 [@schwartz1966]. Một lát cắt cực tiểu cũng giải thích vì sao một đội bị loại. Phía $S$ của nó chỉ ra một tập $R$ các đội mà các trận giữa chúng với nhau cho chúng số trận thắng trung bình nhiều hơn $W$ (@exr:flw-elimination).

::: check chk:flw-applications
1. Một đồ thị có hướng có các cung $sa$, $sb$, $ab$, $at$, $bt$. Tìm số lớn nhất các đường đi rời cung từ $s$ tới $t$, và một tập cung có cùng kích thước cắt mọi đường đi.
2. Trong mạng của @prop:flw-circulation, tại sao một luồng có giá trị $D$ làm đầy mỗi cung tại $s^*$?
3. Trong @fig:flw-project-selection, cho lợi nhuận ròng của kế hoạch thực hiện cả bốn dự án.
:::
