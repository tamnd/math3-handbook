---
title: Các thứ tự làm giảm dải băng
source: content/C3-numerical-linear-algebra/08-sparse-direct/05-spm-rcm.md
source_hash: "b6697b95"
translator: agent
reviewed_by: ""
---

Thứ tự băng của lưới lấp đầy gần như toàn bộ dải băng (@prop:spm-band-grid). Một dải băng là một vật chứa thô, vì chỉ một hàng có một phần tử khác không ở xa cũng đặt độ rộng cho mọi hàng. Một vật chứa mịn hơn cho mỗi hàng bắt đầu tại phần tử khác không đầu tiên của chính nó.

::: definition def:spm-envelope (Bao)
Cho $A$ đối xứng với đường chéo khác không. Với mỗi hàng $i$, cho $f_i = \min \{ j : a_{ij} \ne 0 \}$, nên $f_i \le i$. **Bao của ma trận** $A$ là tập

$$\operatorname{Env}(A) = \{ (i, j) : f_i \le j < i \}.$$

Kích thước của nó là $\lvert \operatorname{Env}(A) \rvert = \sum_i (i - f_i)$, và nửa độ rộng băng là $\beta = \max_i (i - f_i)$.
:::

::: lean def:spm-envelope
:::

Bao còn được gọi là profile. Vì $i - f_i \le \beta$, $\lvert \operatorname{Env}(A) \rvert \le n \beta$, và bao có thể nhỏ hơn nhiều so với dải băng. Một bộ giải theo bao lưu mỗi hàng của $L$ từ $f_i$ tới $i$ thành một mảnh liền nhau, không có chỉ số cho từng phần tử.

::: theorem thm:spm-envelope-fill (Phần lấp đầy nằm trong bao)
Cho $A$ đối xứng xác định dương với $A = LL^{\mathsf T}$. Nếu $l_{ij} \ne 0$ với $j < i$, thì $(i, j) \in \operatorname{Env}(A)$. Hơn nữa $l_{i f_i} \ne 0$, nên hàng $i$ của $L$ bắt đầu ở cùng cột $f_i$ như hàng $i$ của $A$.
:::

::: proof
Cho $l_{ij} \ne 0$ với $j < i$. Theo @thm:spm-fill-path, $G(A)$ có một đường đi $i, v_1, \dots, v_t = j$ với $v_s < j$ khi $s < t$. Khi đó $a_{i v_1} \ne 0$ và $v_1 \le j$, nên $f_i \le j$. Với phần thứ hai, $a_{i f_i} \ne 0$, và mọi phần tử khác không của $A$ là một phần tử khác không của $L$.
:::

::: lean thm:spm-envelope-fill
:::

Vậy một bộ giải theo bao không cần giai đoạn ký hiệu nào ngoài các số $f_i$. Nhưng nó cũng lưu các số không của bao không bị lấp đầy.

## Cuthill-McKee và thứ tự ngược của nó

Một bao nhỏ đòi hỏi mỗi đỉnh có số gần với số của các đỉnh kề của nó. Tìm kiếm theo chiều rộng cho một cách đánh số như vậy. Đánh số một đỉnh xuất phát $s$ trước, rồi các đỉnh kề của nó, rồi các đỉnh kề chưa được đánh số của chúng, và cứ thế. Các đỉnh chia thành các tầng, và một cạnh nối hai đỉnh của cùng một tầng hoặc của hai tầng liền nhau. Vậy nếu không tầng nào có nhiều hơn $w$ đỉnh, nửa độ rộng băng nhỏ hơn $2w$.

E. Cuthill và J. McKee đề xuất thứ tự này năm 1969 [@cuthill1969]. Họ bắt đầu tại một đỉnh có bậc thấp, ở rìa của đồ thị. Trong mỗi tầng, họ lấy các đỉnh kề của mỗi đỉnh theo thứ tự bậc tăng dần. A. George nhận thấy rằng thứ tự ngược thường cho một bao nhỏ hơn nhiều [@georgeliu1981, Chapter 4]. **Thứ tự Cuthill-McKee ngược** là thứ tự ngược này. Nó có cùng độ rộng băng, vì phép đảo ngược giữ nguyên mỗi $\lvert i - j \rvert$.

::: algorithm alg:spm-rcm (Thứ tự Cuthill-McKee ngược)
1. trong khi còn đỉnh nào đó chưa được đánh số
2. | $s \leftarrow$ một đỉnh chưa được đánh số có bậc nhỏ nhất; đánh số tiếp theo cho nó
3. | với mỗi đỉnh đã được đánh số $v$ của thành phần này, theo thứ tự các số
4. | | đánh số tiếp theo cho các đỉnh kề chưa được đánh số của $v$, theo thứ tự bậc tăng dần
5. đảo ngược thứ tự của mọi số
:::

Chương trình `RCM` của gói phá thế hòa bằng số nhỏ nhất. Nó tốn $O(n + \operatorname{nnz}(A))$ cộng với việc sắp xếp các đỉnh kề. Các đỉnh xuất phát tốt hơn đến từ việc tìm một đỉnh giả ngoại vi, việc này lặp lại phép tìm kiếm từ đỉnh cuối cùng tìm được [@georgeliu1981, Chapter 4].

Ví dụ: @fig:spm-rcm bắt đầu từ lưới $10 \times 10$ theo một thứ tự ngẫu nhiên, ở đó phần lấp đầy lan ra khắp hình vuông. Cuthill-McKee ngược bắt đầu tại một góc, có bậc 2. Các tầng là các đường chéo của lưới, với $1, 2, \dots, 10, 9, \dots, 1$ điểm.

::: figure fig:spm-rcm {fig=c3-spm-rcm width=0.95}
Ma trận 5 điểm của lưới $10 \times 10$ với các ẩn theo một thứ tự ngẫu nhiên, và cùng ma trận đó sau thứ tự Cuthill-McKee ngược, mỗi ma trận cùng với cấu trúc của nhân tử Cholesky của nó. Theo thứ tự ngẫu nhiên, nửa độ rộng băng là 94 và $L$ có 1,275 phần tử khác không. Sau khi sắp thứ tự, nửa độ rộng băng là 10, bao có 705 phần tử, và $L$ có $805 = 705 + 100$ phần tử khác không: nhân tử lấp đầy đúng bao của nó.
:::

Trên lưới $30 \times 30$, thứ tự tự nhiên và Cuthill-McKee ngược đều có nửa độ rộng băng 30. Nhưng bao có 18,415 phần tử so với 26,129, và $L$ có 19,315 phần tử khác không so với 27,029. Trên lưới $100 \times 100$, các số đếm là 681,550 so với 1,000,099. Vậy Cuthill-McKee ngược cải thiện hằng số đứng trước $k^{3}$, nhưng không cải thiện lũy thừa của $k$. Các tầng của lưới có khoảng $k$ điểm, nên mỗi hàng trong $k^{2}$ hàng có khoảng $k$ phần tử trong bao.

::: pitfall pit:spm-band-measure
Độ rộng băng là một thước đo kém cho phần lấp đầy. Trong @fig:spm-rcm, nửa độ rộng băng của Cuthill-McKee ngược là 10, bằng nửa độ rộng băng của thứ tự tự nhiên, nhưng nhân tử của nó có 805 phần tử khác không so với 1,009. Để so sánh các thứ tự, hãy đếm $\operatorname{nnz}(L)$ bằng @alg:spm-symbolic, việc này rẻ.
:::

::: check chk:spm-rcm
1. Các $f_i$ và bao của một ma trận ba đường chéo cấp $n$ là gì?
2. Tìm kích thước của bao của ma trận mũi tên cấp $n$ khi hàng và cột dày đặc đứng đầu, và khi hàng và cột dày đặc đứng cuối.
3. Vì sao việc đảo ngược một thứ tự không thể thay đổi độ rộng băng của nó?
:::
