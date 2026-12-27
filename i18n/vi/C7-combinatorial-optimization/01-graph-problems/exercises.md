---
title: "Bài tập"
source: content/C7-combinatorial-optimization/01-graph-problems/exercises.md
source_hash: "c0a4b478"
translator: agent
reviewed_by: ""
---

::: exercise exr:gopt-k8 {level=1}
Hãy đếm các cặp ghép hoàn hảo của đồ thị đầy đủ có 8 đỉnh. Sau đó cho một công thức với $2k$ đỉnh.
:::

::: exercise exr:gopt-independent {level=1}
Hãy viết “tìm một tập độc lập lớn nhất trong một đồ thị” dưới dạng một thể hiện: tập nền, các tập chấp nhận được, các chi phí, mục tiêu. Kích thước của thể hiện là gì? Họ có thể rỗng không?
:::

::: exercise exr:gopt-half-matching {level=1}
Hãy tìm một đồ thị có một cặp ghép tối đại chỉ có số cạnh bằng một nửa số cạnh của một cặp ghép lớn nhất. Chứng minh rằng một cặp ghép tối đại không bao giờ có ít hơn một nửa.
:::

::: exercise exr:gopt-path-closure {level=1}
Một đường đi $a, b, c, d$ có các chi phí $ab = 2$, $bc = 3$ và $cd = 1$. Hãy vẽ bao đóng mêtric của nó, rồi tìm lộ trình ngắn nhất và hành trình khép kín tương ứng.
:::

::: exercise exr:gopt-add-constant {level=2}
Cộng một hằng số vào chi phí của mỗi phần tử. Chứng minh rằng các nghiệm tối ưu không đổi nếu mọi tập chấp nhận được có cùng số phần tử. Cho một thể hiện mà ở đó chúng thay đổi. Trong năm câu hỏi của @sec:gopt-opening, những câu nào chắc chắn không bị ảnh hưởng?
:::

::: exercise exr:gopt-rational-costs {level=2}
Một thủ tục cho giá trị tối ưu chỉ nhận các chi phí nguyên. Các chi phí trong thể hiện của bạn là hữu tỉ. Hãy tìm một nghiệm tối ưu với $\lvert E \rvert + 1$ lần gọi, và cho một cận của kích thước các chi phí trong các lần gọi.
:::

::: exercise exr:gopt-cover-tight {level=2}
Với mỗi $k \ge 1$, hãy tìm một đồ thị liên thông có $2k$ đỉnh mà trên đó thuật toán của @thm:gopt-vertex-cover-two trả về một phủ kích thước $2 \beta(G)$, dù nó lấy cặp ghép tối đại nào.
:::

::: exercise exr:gopt-greedy-cover {level=2}
Thuật toán tham lam cho phủ đỉnh lấy một đỉnh có nhiều cạnh nhất, xóa các cạnh của nó và lặp lại. Cho $L$ là một tập gồm $k$ đỉnh. Với mỗi $i = 2, \dots, k$, thêm $\lfloor k / i \rfloor$ đỉnh mới, và nối mỗi đỉnh mới đó với $i$ đỉnh của $L$, sao cho không có hai đỉnh mới nào ứng với cùng một $i$ có chung một đỉnh kề. Chứng minh rằng thuật toán tham lam có thể lấy tất cả các đỉnh mới và không lấy đỉnh nào của $L$. Suy ra rằng nó không có tỉ số hằng.
:::

::: exercise exr:gopt-integer-np {level=2}
Đầu vào là một ma trận hữu tỉ $A$, một vectơ hữu tỉ $b$ và một số nguyên $U \ge 0$. Chứng minh rằng câu hỏi “Có vectơ nguyên $x$ nào với $Ax \le b$ và $\lvert x_j \rvert \le U$ với mọi $j$ không?” thuộc NP. Vì sao lập luận của bạn không chứng minh được rằng nó thuộc coNP?
:::

::: exercise exr:gopt-fractions {level=2}
Một phép khử, áp dụng cho một ma trận $n \times n$ có các phần tử nguyên nhiều nhất $\ell$ bit, giữ mỗi phần tử dưới dạng một cặp (tử số, mẫu số) và không bao giờ rút gọn. Chứng minh rằng cận mà bạn có được cho độ dài tăng khoảng 4 lần với mỗi phần tử trụ. So sánh với các số của @fig:gopt-squaring, và với cận của @thm:gopt-gauss.
:::

::: exercise exr:gopt-value-table {level=2}
Hãy điền bảng $L(i, p)$ của @sec:gopt-knapsack cho ba đồ vật có các giá trị 3, 2, 4 và các trọng lượng 4, 3, 6. Tập nào tốt nhất với giới hạn 9?
:::

::: exercise exr:gopt-greedy-knapsack {level=2}
Mọi trọng lượng đều dương và nhiều nhất bằng $W$. Sắp các đồ vật theo $v_i / w_i$ giảm dần và lấy chúng theo thứ tự này cho đến khi một đồ vật, gọi là đồ vật $j$, không còn mang được. Trả về tập tốt hơn trong hai tập: các đồ vật trước $j$, và $\{j\}$. Chứng minh rằng tỉ số là $\frac12$. Bạn được gì với năm đồ vật của @sec:gopt-knapsack?
:::

::: exercise exr:gopt-bareiss {level=3 source=bareiss1968}
Cho $A$ là một ma trận nguyên $n \times n$ mà các định thức con ở góc trên bên trái $d_1, \dots, d_{n-1}$ đều khác 0, và $d_0 = 1$. Đặt $a^{(0)} = A$ và, với $i, j > k$,
$$
a^{(k)}_{ij} = \frac{a^{(k-1)}_{kk} a^{(k-1)}_{ij} - a^{(k-1)}_{ik} a^{(k-1)}_{kj}}{d_{k-1}} .
$$
Chứng minh rằng tất cả các số này là số nguyên, rằng $a^{(k-1)}_{kk} = d_k$, và rằng $a^{(n-1)}_{nn} = \det A$. Hãy chạy cách tính này trên ma trận của @ex:gopt-elimination.
:::

::: exercise exr:gopt-some-towns {level=3}
Cho $G$ là một đồ thị liên thông với $n$ đỉnh và các chi phí không âm, và $T$ là một tập gồm $k \ge 2$ đỉnh. Hãy tìm một hành trình khép kín ngắn nhất ghé mọi đỉnh của $T$ với $O(n^3 + 2^k k^2)$ bước, và chứng minh cách tìm là đúng. Câu trả lời cho các thị trấn A, F và H của bản đồ là gì?
:::

::: exercise exr:gopt-small-values {level=3}
Trong một bài toán cực đại hóa, mọi chi phí là số nguyên không âm, mỗi thể hiện có một tập chấp nhận được, và $\operatorname{opt}$ nhiều nhất là $q(L)$ với một đa thức $q$ và kích thước $L$ của thể hiện. Chứng minh rằng một sơ đồ xấp xỉ hoàn toàn đa thức sẽ cho một thuật toán đa thức giải đúng bài toán. Áp dụng điều này cho bài toán tập độc lập lớn nhất.
:::

::: exercise exr:gopt-three-families {level=4 source=garey1979}
Trong một đồ thị có hướng $D = (V, A)$ với $n$ đỉnh, xét ba họ các tập cung. Một tập thuộc $\mathcal{F}_1$ nếu nó có nhiều nhất một cung *đi ra khỏi* mỗi đỉnh. Nó thuộc $\mathcal{F}_2$ nếu nó có nhiều nhất một cung *đi vào* mỗi đỉnh. Nó thuộc $\mathcal{F}_3$ nếu nó không có chu trình, trong đó hướng không được tính đến và hai cung giữa cùng hai đỉnh tạo thành một chu trình.

1. Chứng minh rằng việc kiểm tra mỗi họ trong ba họ là dễ, và mỗi họ chứa mọi tập con của các phần tử của nó.
2. Với một họ, hãy tìm một phần tử có nhiều cung nhất bằng một thuật toán tham lam.
3. Chứng minh rằng một tập trong $\mathcal{F}_1 \cap \mathcal{F}_2 \cap \mathcal{F}_3$ là một hợp của các đường đi có hướng không có đỉnh chung. Khi nào nó có $n - 1$ cung?
4. Hãy quy dẫn bài toán chu trình Hamilton có hướng (@thm:ckl-hamiltonian) về câu hỏi “Có phần tử chung nào với $n - 1$ cung không?” Hãy tách một đỉnh thành hai.
5. Suy ra rằng tìm một phần tử chung lớn nhất của ba họ như vậy là NP-khó. Chương 8 nói gì về hai họ?
:::

::: exercise exr:gopt-own-map {level=2 compute=true}
Hãy vẽ một bản đồ có sáu đến chín thị trấn và chọn độ dài của các con đường. Trả lời năm câu hỏi của @sec:gopt-opening bằng tay, tốt đến đâu hay đến đó. Sau đó dùng gói `examples/C7/bruteforce` để có các câu trả lời chính xác. Bạn đã cách câu trả lời tốt nhất bao xa, và ở câu hỏi nào?
:::

::: exercise exr:gopt-lean-cover {level=2 lean=true}
Hãy chứng minh trong Lean: nếu $M$ là một cặp ghép của một đồ thị đơn hữu hạn và $C$ là một phủ đỉnh, thì số đỉnh của $M$ nhiều nhất là $2 \lvert C \rvert$. Kết hợp nó với nửa còn lại của @thm:gopt-vertex-cover-two: nếu không thể thêm cạnh nào vào $M$, thì các đỉnh của nó là một phủ.
:::

## Cùng trao đổi

- Câu hỏi nào trong cuộc sống hằng ngày của bạn có quá nhiều ứng viên để tìm kiếm vét cạn, và bạn quyết định như thế nào?
- Một người bạn nói: “Máy tính mỗi năm một nhanh hơn, nên thuật toán hàm mũ không phải là vấn đề.” Bạn trả lời thế nào?
- *Dạy lại.* Dùng hai đồ thị của @fig:gopt-certificates để giải thích vì sao “không” cần một loại chứng chỉ khác với “có”.
- Dự án: Lấy các thị trấn quanh nhà bạn, tìm các khoảng cách, và tính lộ trình ngắn nhất. So sánh nó với lộ trình mà gia đình bạn sẽ đi.
