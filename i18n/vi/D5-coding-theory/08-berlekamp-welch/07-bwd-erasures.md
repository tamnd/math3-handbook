---
title: "Lỗi xóa và giới hạn của giải mã duy nhất"
source: content/D5-coding-theory/08-berlekamp-welch/07-bwd-erasures.md
source_hash: "7e4b2a0f"
translator: agent
reviewed_by: ""
---

Đôi khi bên nhận biết rằng một chữ cái bị hỏng, chẳng hạn vì bộ giải mã của một mã trong báo thất bại. Một lỗi xóa như vậy chỉ tốn một nửa so với một lỗi.

::: proposition prop:bwd-erasures (Lỗi và lỗi xóa)
Cho một từ mã của $\operatorname{RS}_q[n, k]$ được gửi đi, cho $s$ chữ cái bị xóa, và cho $e$ chữ cái trong các chữ cái còn lại bị sai. Nếu $2e + s \le n - k$ thì @alg:bwd-welch, áp dụng cho $n - s$ chữ cái còn lại cùng các điểm của chúng, trả về thông điệp.
:::

::: proof
Khi bỏ các vị trí bị xóa đi, từ được gửi là một từ mã của $\operatorname{RS}_q[n - s, k]$ với các điểm còn lại. Ta có $n - s \ge k + 2e \ge k$, nên đây là một mã Reed-Solomon. Trong $n - s$ chữ cái này có $e \le (n - s - k)/2$ lỗi, và @thm:bwd-welch áp dụng được.
:::

::: lean prop:bwd-erasures
:::

::: algorithm alg:bwd-erasures (Lỗi và lỗi xóa)
1. đầu vào: các điểm, $k$, một từ $y$ và tập các vị trí bị xóa
2. bỏ các vị trí bị xóa khỏi tập điểm và khỏi $y$; nếu còn lại ít hơn $k$ chữ cái, báo thất bại
3. chạy @alg:bwd-welch trên phần còn lại, và tính $n$ giá trị của đa thức mà nó trả về
:::

::: lean alg:bwd-erasures
:::

Điều này khớp với phép đếm cho một mã bất kỳ (@prop:chan-erasures). Với $s = n - k$, không lỗi nào được phép xảy ra, và thuật toán là phép nội suy qua $k$ chữ cái (@fig:bwd-erasures).

::: figure fig:bwd-erasures {fig=d5-bwd-erasures width=0.7}
Các cặp gồm $s$ lỗi xóa và $e$ lỗi mà một mã Reed-Solomon với $n - k = 16$ sửa được. Chúng là các điểm nằm trên và nằm dưới đường thẳng $2e + s = 16$.
:::

Mã ngắn hơn nói chung không phải là mã cyclic. Để giữ lại các bộ giải mã dùng hội chứng, ta có thể dùng các hội chứng của một mã GRS (Mục 8.3). Ta cũng có thể nhân $S$ với một đa thức của các số định vị bị xóa (@exr:bwd-erasure-locator).

## Mã BCH

Các không điểm của một mã BCH trên $\mathbb{F}_q$ nằm trong một trường mở rộng, và các hội chứng của nó cũng vậy.

::: proposition prop:bwd-bch-decode (Giải mã mã BCH) {lean="none: dựa trên thm:bwd-pgz, thm:bwd-sugiyama và thm:bwd-massey"}
Cho $C$ là mã BCH độ dài $n$ trên $\mathbb{F}_q$ với khoảng cách thiết kế $\delta \ge 3$ và số mũ đầu $b = 1$. Cho $\alpha$ là phần tử cấp $n$ trong định nghĩa của nó, và đặt $t = \lfloor (\delta - 1)/2 \rfloor$. Nếu $y = c + e$ với $c \in C$ và $\operatorname{wt}(e) \le t$ thì các bộ giải mã của các Mục 8.4 đến 8.6 tìm được $e$ từ $S_j = y(\alpha^j)$, $1 \le j \le 2t$.
:::

::: proof
Gọi $F$ là trường mở rộng chứa $\alpha$. Vì $2t \le \delta - 1$, các số $1, \dots, 2t$ nằm trong tập xác định. Vậy $c(\alpha^j) = 0$, và $S_j = e(\alpha^j) = \sum_l Y_l X_l^j$ với các $X_l = \alpha^{i_l} \in F$ phân biệt và các $Y_l \in \mathbb{F}_q$ khác không. Các Mục 8.3 đến 8.6 chỉ dùng mã thông qua công thức này, với $F$ đóng vai trò trường. Vậy chúng cho $\Lambda$, và công thức Forney cho các giá trị.
:::

Với $q = 2$, mọi giá trị lỗi đều bằng 1, nên chỉ cần các không điểm của $\Lambda$, và không cần đến đa thức tính giá trị. Ngoài ra $S_{2j} = S_j^2$ (@prop:ffc-conjugate-spectrum), nên chỉ cần tính các hội chứng có chỉ số lẻ.

::: example ex:bwd-bch (Ba bit sai)
Mã BCH nhị phân $[15, 5, 7]$ của @ex:rsb-fifteen có $t = 3$. Cho $\alpha^4 = \alpha + 1$, và cho các bit 2, 5 và 11 bị sai. Các hội chứng $S_1, \dots, S_6$ là $\alpha^6, \alpha^{12}, \alpha^8, \alpha^9, \alpha^{10}, \alpha$. Ở đây $S_6 = S_3^2 = \alpha^{16} = \alpha$. Thuật toán Berlekamp-Massey tìm được $L = 3$ và
$$ \Lambda = 1 + \alpha^6 x + \alpha^2 x^2 + \alpha^3 x^3 = (1 + \alpha^2 x)(1 + \alpha^5 x)(1 + \alpha^{11} x) . $$
:::

Với nhiều hơn $t$ lỗi, một bộ giải mã vẫn có thể cho ra các chữ cái. Chương trình kiểm tra rằng chúng nằm trong $\mathbb{F}_q$ và từ mới có mọi không điểm $\alpha^1, \dots, \alpha^{\delta - 1}$. Nếu không, nó báo thất bại. Với 1365 kiểu gồm 4 lỗi trong @ex:bwd-bch, nó trả về một từ mã sai 525 lần và báo thất bại 840 lần.

## Vượt quá một nửa khoảng cách

Với nhiều hơn $(n - k)/2$ lỗi, hai từ mã có thể gần $y$ như nhau. Chương 13 trả về một danh sách ngắn gồm mọi từ mã trong một bán kính lớn hơn, và bắt đầu từ các phương trình của Mục 8.2. Một cách khác dùng độ tin cậy của từng chữ cái. Phép giải mã khoảng cách tối thiểu tổng quát của Forney [@forney1966gmd] xóa các chữ cái kém tin cậy nhất rồi giải mã, và lặp lại việc này với nhiều lỗi xóa hơn.

Chương này không bàn về các bộ giải mã cần ít hơn khoảng $t^2$ phép toán, vốn dùng phép nhân nhanh các đa thức. Chương này cũng không bàn về mạch.

::: check chk:bwd-erasures
1. Mã $\operatorname{RS}_{256}[255, 223]$ sửa được bao nhiêu lỗi nếu 10 chữ cái bị xóa?
2. Một mã BCH nhị phân có $\delta = 6$. Các bộ giải mã sửa được bao nhiêu lỗi, và chúng dùng bao nhiêu hội chứng?
3. Chứng minh của @prop:bwd-erasures dùng riêng $e$ và riêng $s$ ở đâu?
:::
