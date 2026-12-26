---
title: Bậc nhỏ nhất
source: content/C3-numerical-linear-algebra/08-sparse-direct/06-spm-min-degree.md
source_hash: "20e1cda7"
translator: agent
reviewed_by: ""
---

Các thứ tự của @sec:spm-rcm nhìn vào toàn bộ đồ thị. Một ý tưởng khác chỉ nhìn vào bước tiếp theo. Việc khử một đỉnh có $d$ đỉnh kề tạo ra nhiều nhất $d(d - 1)/2$ cạnh lấp đầy và tốn $d^{2}$ flop. Một thứ tự tham lam ở mỗi bước khử một đỉnh làm cho số này nhỏ.

## Markowitz, Tinney và Walker

H. M. Markowitz gặp bài toán này năm 1957, trong các ma trận thưa của quy hoạch tuyến tính [@markowitz1957]. Ở mỗi bước của LU, ông chọn phần tử trụ $a_{ij}$ làm cho $(r_i - 1)(c_j - 1)$ nhỏ. Ở đây $r_i$ và $c_j$ là số phần tử khác không trong hàng $i$ và cột $j$ của ma trận còn lại. Tích này chặn phần lấp đầy của bước đó. Đây là [quy tắc Markowitz]{.idx}, đến nay vẫn là quy tắc của LU thưa.

Với một ma trận đối xứng xác định dương, các phần tử trụ nằm trên đường chéo, và $r_i = c_i = d_i + 1$, với $d_i$ là bậc của $i$ trong đồ thị khử. Vậy quy tắc trở thành: khử một đỉnh có bậc nhỏ nhất. W. F. Tinney và J. W. Walker dùng thứ tự này cho các lưới điện năm 1967 [@tinneywalker1967]. **Thứ tự bậc nhỏ nhất** là thứ tự mà quy tắc này cho, với một quy tắc nào đó cho các trường hợp hòa.

::: algorithm alg:spm-min-degree (Bậc nhỏ nhất trên đồ thị khử)
1. $G \leftarrow G(A)$
2. với $t = 1, \dots, n$
3. | $v \leftarrow$ một đỉnh của $G$ có bậc nhỏ nhất, số nhỏ nhất khi hòa
4. | cho $v$ số $t$
5. | nối các đỉnh kề của $v$ với nhau từng đôi một, và bỏ $v$ khỏi $G$
:::

Chương trình `MinDegree` của gói giữ đồ thị khử với một tập các đỉnh kề cho mỗi đỉnh, và một đống các cặp (bậc, đỉnh). Nó bỏ qua các cặp cũ khi chúng ra khỏi đống.

Ví dụ: lấy đồ thị của @fig:spm-graph. Các đỉnh 1 và 5 có bậc 3, các đỉnh còn lại có bậc 2. Quy tắc lấy 2 và nối 1 với 3, rồi lấy 3 và nối 1 với 4. Khi đó 4 có các đỉnh kề 1 và 5, vốn đã được nối với nhau. Quy tắc tiếp tục với 1, 5, 6, 7, 8. Thứ tự $2, 3, 4, 1, 5, 6, 7, 8$ có 4 cạnh lấp đầy, và $L$ có 21 phần tử khác không, so với 24 theo thứ tự tự nhiên.

::: proposition prop:spm-arrow (Ma trận mũi tên) {lean="none: the counts of fill assume no cancellation, and the statement about minimum degree is about an algorithm in pseudocode"}
Cho $A$ đối xứng xác định dương cấp $n \ge 3$, với các phần tử khác không trên đường chéo và ở một hàng và một cột, và các số không ở chỗ khác. Nếu hàng và cột dày đặc đứng đầu, $L$ đầy, với $(n - 1)(n - 2)/2$ phần tử lấp đầy. Nếu chúng đứng cuối, $L$ có $2n - 1$ phần tử khác không của tam giác dưới của $A$ và không có phần tử lấp đầy. Bậc nhỏ nhất cho một thứ tự không có phần tử lấp đầy.
:::

::: proof
Đồ thị là một hình sao với tâm $h$. Nếu $h = 1$, mọi cặp $i > j \ge 2$ được nối bởi đường đi lấp đầy $i, 1, j$. Đó là $\binom{n - 1}{2}$ phần tử lấp đầy. Nếu $h = n$ và $j < i < n$, mọi đường đi từ $i$ tới $j$ đều đi qua $n > j$, nên $l_{ij} = 0$. Với phần cuối, mọi đỉnh khác $h$ đều có bậc 1. Khử một đỉnh như vậy không tạo phần tử lấp đầy và để lại một hình sao nhỏ hơn. Vậy quy tắc bỏ các đỉnh kia trước, cho tới khi còn lại hai đỉnh.
:::

@fig:spm-arrow cho thấy hai thứ tự cực đoan.

::: figure fig:spm-arrow {fig=c3-spm-arrow width=0.95}
Ma trận mũi tên cấp 8. (a) Hàng và cột dày đặc đứng đầu: $L$ đầy, với 36 phần tử khác không, 21 trong số đó là phần tử lấp đầy (màu nhấn), và cây khử là đường đi $1, 2, \dots, 8$. (b) Hàng và cột dày đặc đứng cuối: $L$ có 15 phần tử khác không của $A$ và không có phần tử lấp đầy, và cây khử là một hình sao, với 8 là cha của mọi đỉnh khác.
:::

Đường đi trong (a) không cho phép công việc song song nào. Hình sao trong (b) cho phép tính bảy cột đầu tiên cùng lúc. Trên một cây, bậc nhỏ nhất không tạo phần tử lấp đầy: một lá có bậc 1, và việc bỏ nó để lại một cây. Trên lưới, mọi thứ tự đều tạo phần tử lấp đầy, và bậc nhỏ nhất là một phương pháp heuristic. Trên lưới $30 \times 30$, nó cho 10,351 phần tử khác không, ít nhất trong bốn thứ tự của ta (@fig:spm-orderings). Trên lưới $100 \times 100$, nó cho 221,032 phần tử khác không và 15,328,720 flop, lại là tốt nhất trong bốn thứ tự.

## Đồ thị thương và bậc xấp xỉ

Chương trình trên có hai chi phí tăng nhanh một cách tệ hại. Đồ thị khử nhận thêm các cạnh lấp đầy, nên bộ nhớ của nó tăng. Và bậc của mọi đỉnh kề thay đổi sau mỗi bước.

Các đỉnh kề của một đỉnh bị khử tạo thành một clique. Một clique gồm $d$ đỉnh có $d(d - 1)/2$ cạnh, nhưng một danh sách $d$ đỉnh của nó mô tả được nó. Đồ thị thương giữ các danh sách như vậy, gọi là các element, và hai đỉnh được nối với nhau khi chúng được nối trong $G(A)$ hoặc cùng thuộc một element. Nó không bao giờ cần nhiều bộ nhớ hơn $G(A)$ [@georgeliu1981, Chapter 5].

Bậc nhỏ nhất xấp xỉ, của P. Amestoy, T. Davis và I. Duff, thay mỗi bậc bằng một cận trên rẻ để cập nhật [@amestoy1996]. Nó cũng khử cùng lúc các đỉnh có cùng các đỉnh kề. Các thứ tự của nó tốt gần bằng bậc nhỏ nhất chính xác, và nó nhanh hơn nhiều. AMD và các biến thể của nó là các thứ tự mặc định của nhiều bộ giải thưa.

Vì sao không tính thứ tự tốt nhất? M. Yannakakis đã chứng minh năm 1981 rằng bài toán này là NP-đầy đủ: cho một mẫu và một số $m$, có hay không một thứ tự với nhiều nhất $m$ phần tử lấp đầy [@yannakakis1981]? Vì vậy các bộ giải thưa dùng các phương pháp heuristic. Mục tiếp theo đưa ra một phương pháp được chứng minh là tốt cho lưới.

::: check chk:spm-min-degree
1. Bậc nhỏ nhất lấy đỉnh nào đầu tiên trong lưới $3 \times 3$, và nó tạo ra cạnh lấp đầy nào?
2. Chứng minh rằng tích Markowitz $(r_i - 1)(c_j - 1)$ chặn số phần tử lấp đầy của một bước của LU.
3. Bậc nhỏ nhất lấy đỉnh 2 đầu tiên trong @fig:spm-graph. Nó sẽ tạo ra những cạnh lấp đầy nào nếu nó lấy đỉnh 1 đầu tiên?
:::
