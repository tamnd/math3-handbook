---
title: "Thể hiện là gì"
source: content/C7-combinatorial-optimization/01-graph-problems/02-gopt-instance.md
source_hash: "12fbca18"
translator: agent
reviewed_by: ""
---

## Bốn thị trấn

Hãy chỉ lấy các thị trấn A, B, C và H, và hỏi cách ghép cặp tốt nhất. Giữa chúng có sáu khoảng cách.
$$
AB\ 5, \quad AC\ 6, \quad AH\ 5, \quad BC\ 5, \quad BH\ 4, \quad CH\ 9.
$$
Có ba tập khoảng cách là cách ghép cặp: $\{AB, CH\}$, $\{AC, BH\}$ và $\{AH, BC\}$. Tổng của chúng là 14, 10 và 10. Vậy tổng nhỏ nhất là 10, và có hai tập đạt tổng đó.

Câu hỏi nhỏ này có ba phần. Có một tập hữu hạn, ở đây gồm sáu cặp thị trấn. Một số tập con của nó được phép, ở đây là ba trong 64 tập con. Mỗi phần tử có một chi phí, và chi phí của một tập con là tổng các chi phí của các phần tử của nó.

## Định nghĩa

::: definition def:gopt-problem (Bài toán tối ưu tổ hợp) {lean="none: Mathlib không có bài toán tối ưu trên các họ tập hữu hạn"}
Một *thể hiện* gồm ba phần: một tập hữu hạn $E$, gọi là *tập nền*; một họ $\mathcal{F}$ các tập con của $E$, gọi là các *tập chấp nhận được*; và một số $c(e)$ cho mỗi $e \in E$, gọi là *chi phí* của $e$. Chi phí của một tập $F \subseteq E$ là
$$
c(F) = \sum_{e \in F} c(e) .
$$
Nhiệm vụ là tìm một tập chấp nhận được $F$ có chi phí nhỏ nhất, hoặc nói rằng $\mathcal{F}$ rỗng. Một tập như vậy là một *nghiệm tối ưu*. Chi phí của nó là *giá trị tối ưu* $\operatorname{opt}$. Trong một bài toán cực đại hóa, nhiệm vụ là tìm một tập chấp nhận được có chi phí lớn nhất.

Một **bài toán tối ưu tổ hợp** là một tập hợp các thể hiện, trong đó một quy tắc chung xác định $\mathcal{F}$ từ dữ liệu của thể hiện.
:::

Định nghĩa cho phép nhiều hơn những gì bản đồ cần. Một chi phí có thể âm hoặc bằng không. Có thể có nhiều tập cùng tối ưu, như với bốn thị trấn. Một tập chấp nhận được có thể chứa một tập chấp nhận được khác. Tập rỗng có thể chấp nhận được, và khi đó chi phí của nó là 0. Nếu có ít nhất một tập chấp nhận được, thì nghiệm tối ưu tồn tại, vì $E$ chỉ có hữu hạn tập con. Nếu không có tập nào chấp nhận được, thì không có giá trị tối ưu.

Cực đại hóa với các chi phí $c$ chính là cực tiểu hóa với các chi phí $-c$: các tập tối ưu là như nhau, và hai giá trị chỉ khác nhau ở dấu. Vì vậy một định lý về mọi chi phí, kể cả chi phí âm, nói về cả hai chiều cùng một lúc. Một định lý về các chi phí không âm thì không như vậy.

## Năm câu hỏi dưới dạng thể hiện

| Câu hỏi | Tập nền $E$ | Tập $F$ chấp nhận được nếu | Mục tiêu |
| --- | --- | --- | --- |
| đường đi từ A đến G | 12 con đường | $F$ là tập các con đường của một đường đi từ A đến G | nhỏ nhất |
| mạng đường | 12 con đường | các con đường của $F$ nối tất cả các thị trấn | nhỏ nhất |
| ghép cặp | 28 cặp thị trấn | mỗi thị trấn nằm trong đúng một cặp của $F$ | nhỏ nhất |
| lộ trình | 28 cặp thị trấn | $F$ là tập $n$ cặp của một lộ trình | nhỏ nhất |
| chia nhóm | 12 con đường | $F = \delta(U)$ với một tập thị trấn $U$ | lớn nhất |

Ở đây $\delta(U)$ là tập các cạnh có đúng một đầu trong $U$, tức là [[graph-cut|lát cắt]] của $U$. Trong hàng thứ ba và hàng thứ tư, chi phí của một cặp là khoảng cách giữa hai thị trấn của nó.

Mỗi hàng đều có nghĩa với mọi đồ thị có chi phí. Nếu đồ thị không liên thông, thì không tập cạnh nào nối tất cả các đỉnh, và họ của hàng thứ hai rỗng. Một đồ thị có số đỉnh lẻ không có cặp ghép hoàn hảo, nên họ thứ ba rỗng. Ở hàng cuối, họ không bao giờ rỗng, vì $U = \emptyset$ cho tập chấp nhận được $\emptyset$.

Hãy nhìn lại hàng thứ nhất. Một đường đi không ghé đỉnh nào hai lần. Khi có chi phí âm, điều kiện này có tác dụng thật sự. Một hành trình có thể chạy mãi quanh một chu trình có chi phí âm, và khi đó không có hành trình ngắn nhất. Các đường đi thì chỉ có hữu hạn, nên một đường đi rẻ nhất luôn tồn tại. Nhưng với chi phí âm, chưa có thuật toán nhanh nào được biết để tìm ra nó. Trong phần bài tập của D12, bạn chứng minh rằng tìm một đường đi qua tất cả các đỉnh là khó (@exr:ckl-ham-path). Với chi phí $-1$ trên mỗi cạnh, một đường đi rẻ nhất là một đường đi có nhiều cạnh nhất. Vì vậy một thuật toán nhanh cho đường đi rẻ nhất, dùng với mọi cặp đầu mút, sẽ tìm ra một đường đi như thế.

Các phần tử của $E$ không nhất thiết là cạnh. Trong bài toán cái túi (@def:dyp-knapsack), $E$ là một tập đồ vật, một tập chấp nhận được nếu trọng lượng của nó nhiều nhất bằng giới hạn, và các giá trị là các chi phí của một bài toán cực đại hóa. Trong @sec:gopt-ratio, tập nền là tập các đỉnh.

## Đầu vào là quy tắc, không phải danh sách

Chương trình liệt kê được 105 cách ghép cặp của tám thị trấn. Không ai viết một danh sách như vậy cho ba mươi thị trấn, vì ở đó có $29 \cdot 27 \cdots 3 \cdot 1 > 6 \cdot 10^{15}$ cách ghép cặp. Cái mà bạn đưa cho một thuật toán là đồ thị cùng các chi phí của nó. Quy tắc “mỗi đỉnh nằm trong đúng một cặp” thuộc về bài toán.

Một thuật toán nhanh hay chậm là so với kích thước đầu vào của nó. Máy tính viết đầu vào bằng các bit, nên ta đếm bit. Một số nguyên $a$ cần một bit cho dấu và nhiều nhất $\log_2 (\lvert a \rvert + 1) + 1$ bit cho các chữ số nhị phân của nó. *Kích thước* của $a$ là số các bit này. Kích thước của một số hữu tỉ ở dạng tối giản là kích thước của tử số cộng với kích thước của mẫu số. Kích thước của một ma trận hoặc một danh sách là tổng kích thước của các phần tử của nó. Một đồ thị có $n$ đỉnh và $m$ cạnh là danh sách các số từ 1 đến $n$ cùng một danh sách gồm $m$ cặp số trong đó.

*Kích thước của một thể hiện* là kích thước của dữ liệu mà quy tắc cần, cộng với kích thước của các chi phí. Với bản đồ, đó là 8 thị trấn, 12 cặp thị trấn và 12 số nhỏ. Ba bit gọi tên được một thị trấn, và ba bit viết được một độ dài không quá 7, nên khoảng $8 \cdot 3 + 12 \cdot (3 + 3 + 3) = 132$ bit mô tả toàn bộ bản đồ.

::: example ex:gopt-sizes (Ba mươi thị trấn)
Ba mươi thị trấn có $30 \cdot 29 / 2 = 435$ khoảng cách. Nếu mỗi khoảng cách nhỏ hơn 1000, thì nó có nhiều nhất 10 chữ số nhị phân, và đầu vào của câu hỏi về lộ trình có khoảng 4350 chữ số. Họ các tập chấp nhận được có hơn $10^{30}$ tập. Một thuật toán $n^3$ bước thực hiện 27000 bước với $n = 30$.
:::

Có những họ không có mô tả ngắn. Khi đó quy tắc là một thủ tục cho sẵn, gọi là *oracle*: bạn đưa cho nó một tập, và nó cho biết tập đó có chấp nhận được hay không. Chương 8 và Chương 9 dùng các thủ tục cho sẵn. Ở đó, kích thước đếm các phần tử của $E$ và các bit của các chi phí, và mỗi lần gọi thủ tục là một bước.

::: pitfall pit:gopt-size-of-numbers (Giá trị của một số không phải là kích thước của nó)
Số 1000000 có kích thước 21, chứ không phải một triệu. Một thuật toán thực hiện một bước cho mỗi đơn vị của một chi phí sẽ chậm ngay trên các đầu vào ngắn. Đó là lý do vì sao cách lập bảng cho bài toán cái túi theo mọi trọng lượng đến $W$ không phải là một thuật toán đa thức (@def:dyp-pseudo-polynomial). Mục 1.8 quay lại điều này.
:::

::: check chk:gopt-instance
1. Hãy viết “tìm một cặp ghép có tổng trọng số lớn nhất trong một đồ thị” dưới dạng một thể hiện. Tập rỗng có chấp nhận được không?
2. Trong hàng mạng đường của bảng, hãy thay các độ dài bằng các chi phí, trong đó một số chi phí âm. Một mạng đường rẻ nhất có thể chứa chu trình không?
3. Dạng nhị phân của 57 có bao nhiêu bit, không kể dấu? Của $2^{57}$ có bao nhiêu bit?
:::
