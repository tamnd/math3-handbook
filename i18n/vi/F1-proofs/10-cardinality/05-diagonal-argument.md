---
title: Lập luận đường chéo
source: content/F1-proofs/10-cardinality/05-diagonal-argument.md
source_hash: "78f5f5e4"
translator: agent
reviewed_by: ""
---

Cho tới đây, mọi tập vô hạn của chương đều đếm được. Có phải mọi tập vô hạn đều đếm được không? Năm 1891, Georg Cantor đưa ra một chứng minh ngắn rằng câu trả lời là không [@cantor1891]. Lấy một dãy gồm các số 0 và 1, chẳng hạn $0, 1, 1, 0, 1, 0, 0, \dots$, một hàng vô hạn các công tắc, mỗi công tắc bật hoặc tắt. Cantor chỉ ra rằng không danh sách nào chứa mọi dãy như vậy. Bạn đưa cho ông danh sách nào đi nữa, ông cũng dựng được một dãy không có mặt trong đó.

## Tập không đếm được

::: definition def:uncountable (Tập không đếm được)
Một tập được gọi là **không đếm được** nếu nó không phải là một tập đếm được.
:::

::: lean def:uncountable
:::

Một tập không đếm được thì vô hạn, vì các tập hữu hạn đều đếm được. Theo @prop:countable-iff-injection, một tập $A$ là không đếm được khi và chỉ khi nó khác rỗng và không có hàm nào từ $\mathbb{N}$ tới $A$ là toàn ánh: mỗi danh sách các phần tử của $A$ đều bỏ sót một phần tử nào đó. Theo @cor:card-subset-countable, một tập chứa một tập con không đếm được thì không đếm được.

Ta viết $\{0, 1\}^{\mathbb{N}}$ cho tập tất cả các dãy $x = (x_0, x_1, x_2, \dots)$ với mỗi $x_k \in \{0, 1\}$, tức là tập các hàm từ $\mathbb{N}$ tới $\{0, 1\}$, như trong @sec:sequences-families.

## Định lý

::: theorem thm:cantor-diagonal (Lập luận đường chéo của Cantor)
Tập $\{0, 1\}^{\mathbb{N}}$ của mọi dãy gồm các số 0 và 1 là không đếm được.
:::

::: proof
Tập này khác rỗng. Theo @prop:countable-iff-injection, chỉ cần chỉ ra rằng không có hàm $f \colon \mathbb{N} \to \{0, 1\}^{\mathbb{N}}$ nào là toàn ánh. Cho $f$ là một hàm như vậy bất kỳ, và viết dãy $f(k)$ dưới dạng $(f(k)_0, f(k)_1, f(k)_2, \dots)$. Định nghĩa một dãy $d$ bởi
$$ d_k = 1 - f(k)_k \qquad \text{với mỗi } k \in \mathbb{N} . $$
Như vậy $d_k$ bằng 1 khi $f(k)_k = 0$, và bằng 0 khi $f(k)_k = 1$. Với mỗi $k$, hai dãy $d$ và $f(k)$ khác nhau ở vị trí $k$, vì $d_k \neq f(k)_k$. Vậy $d \neq f(k)$ với mỗi $k$, và $d$ không phải là một giá trị của $f$. Do đó $f$ không là toàn ánh.
:::

::: lean thm:cantor-diagonal
:::

Viết danh sách $f$ thành một bảng, như trong @fig:diagonal-table. Hàng $k$ là dãy $f(k)$. Chứng minh đọc đường chéo của bảng, tức là các phần tử $f(k)_k$, và lật từng phần tử. Đường chéo đã lật khác hàng 0 ở cột 0, khác hàng 1 ở cột 1, và cứ thế, nên nó không là hàng nào của bảng. Đây là **lập luận đường chéo**. Chứng minh không nói rằng danh sách $f$ là một danh sách tồi; nó chỉ ra rằng mọi danh sách đều bỏ sót một thứ gì đó.

::: figure fig:diagonal-table {fig=f1-diagonal-table width=0.7}
Lập luận đường chéo. Hàng $k$ là dãy $f(k)$, và các ô được tô nền tạo thành đường chéo. Hàng $d$ bên dưới bảng lật từng phần tử trên đường chéo, nên $d$ khác hàng $k$ ở cột $k$, với mọi $k$.
:::

::: example ex:card-diagonal-compute (Một đường chéo tính bằng tay)
Giả sử danh sách bắt đầu bằng $f(0) = (0, 0, 0, 0, \dots)$, $f(1) = (1, 1, 1, 1, \dots)$, $f(2) = (0, 1, 0, 1, \dots)$ và $f(3) = (1, 0, 0, 1, \dots)$. Các phần tử trên đường chéo là $f(0)_0 = 0$, $f(1)_1 = 1$, $f(2)_2 = 0$ và $f(3)_3 = 1$. Đường chéo đã lật bắt đầu bằng $d = (1, 0, 1, 0, \dots)$. Nó khác $f(2)$ ở vị trí 2, dù hai dãy trùng nhau ở các vị trí 1 và 3.
:::

## Tập con của tập số tự nhiên

Một tập con $S$ của $\mathbb{N}$ được mô tả bởi một dãy gồm các số 0 và 1: đặt 1 ở vị trí của các phần tử của $S$ và 0 ở những chỗ khác. Dãy này là **hàm chỉ thị** của $S$,
$$ \chi_S(n) = \begin{cases} 1 & \text{nếu } n \in S, \\ 0 & \text{nếu } n \notin S. \end{cases} $$
Chẳng hạn, tập các số chẵn có hàm chỉ thị $(1, 0, 1, 0, 1, \dots)$, và tập rỗng có hàm chỉ thị $(0, 0, 0, \dots)$.

::: corollary cor:card-power-nat-uncountable (Các tập con của tập số tự nhiên)
Hàm $S \mapsto \chi_S$ là một song ánh từ $\mathcal{P}(\mathbb{N})$ tới $\{0, 1\}^{\mathbb{N}}$. Do đó $\mathcal{P}(\mathbb{N})$ không đếm được.
:::

::: proof
Hàm ngược đưa một dãy $x$ tới tập $\{n \in \mathbb{N} \mid x_n = 1\}$. Tập các vị trí của các số 1 trong $\chi_S$ là $S$, và hàm chỉ thị của $\{n \mid x_n = 1\}$ là $x$. Vậy hai hàm là ngược của nhau, và $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$. Nếu $\mathcal{P}(\mathbb{N})$ đếm được, thì $\{0, 1\}^{\mathbb{N}}$ cũng đếm được, trái với @thm:cantor-diagonal.
:::

::: lean cor:card-power-nat-uncountable
:::

Trong ngôn ngữ tập hợp, lập luận đường chéo phát biểu như sau: với một danh sách $S_0, S_1, S_2, \dots$ các tập con của $\mathbb{N}$, tập $D = \{k \in \mathbb{N} \mid k \notin S_k\}$ khác mỗi $S_k$ ở phần tử $k$. Mục tiếp theo dùng dạng này cho một tập bất kỳ thay cho $\mathbb{N}$.

## Các số thực

Mỗi dãy $x \in \{0, 1\}^{\mathbb{N}}$ cho số thực $0.x_0 x_1 x_2 \dots$ viết dưới dạng thập phân, một số trong $[0, 1)$ mà mọi chữ số đều là 0 hoặc 1. Hai dãy khác nhau cho hai số khác nhau. Những số duy nhất có hai khai triển thập phân là những số có một khai triển kết thúc bằng một dãy chữ số 9, chẳng hạn $0.0999\dots = 0.1$, và các dãy này không có chữ số 9 nào. N1, Chương 1 chỉ ra rằng mỗi dãy chữ số là khai triển thập phân của một số thực. Ta dùng sự kiện về hai khai triển mà không chứng minh. Vậy hàm từ $\{0, 1\}^{\mathbb{N}}$ tới $[0, 1)$ là đơn ánh.

::: example ex:card-reals-uncountable (Tập các số thực không đếm được)
Nếu $[0, 1)$ đếm được, sẽ có một đơn ánh $g \colon [0, 1) \to \mathbb{N}$. Hợp với đơn ánh ở trên, nó cho một đơn ánh từ $\{0, 1\}^{\mathbb{N}}$ tới $\mathbb{N}$, nên $\{0, 1\}^{\mathbb{N}}$ sẽ đếm được, điều này sai. Vậy $[0, 1)$ không đếm được, và $\mathbb{R}$, tập chứa nó, cũng vậy. N1, Chương 1 đưa ra một chứng minh thứ hai, bằng các khoảng lồng nhau.
:::

Vì $\mathbb{Q}$ đếm được còn $\mathbb{R}$ thì không, hầu hết các số thực là số vô tỉ (@exr:card-irrationals-uncountable). Và vì tập các văn bản hữu hạn là đếm được (@sec:unions-products), hầu hết các số thực hoàn toàn không có một mô tả hữu hạn nào. Mỗi số mà bạn có thể gọi tên hay tính ra đều thuộc một tập chỉ đếm được.

::: pitfall pit:card-diagonal-rationals
Áp dụng lập luận cho một danh sách $r_0, r_1, r_2, \dots$ các số hữu tỉ trong $[0, 1)$, viết dưới dạng thập phân: thay đổi chữ số thứ $k$ của $r_k$. Bạn được một số thực không có trong danh sách. Đây không phải là một mâu thuẫn. Số mới không phải là số hữu tỉ, nên nó không cần có mặt trong một danh sách các số hữu tỉ. Lập luận đường chéo chỉ ra rằng một danh sách bỏ sót một phần tử nào đó của tập mà bạn quan tâm; bạn phải kiểm tra rằng đối tượng mới thuộc tập đó.
:::

::: pitfall pit:card-diagonal-nines
Với cả mười chữ số thập phân, quy tắc “thay đổi mỗi chữ số trên đường chéo” có thể không dùng được. Nếu các chữ số mới kết thúc bằng một dãy chữ số 9, số mới có thể có một khai triển thứ hai nằm trong danh sách. Chẳng hạn, $0.1999\dots$ và $0.2000\dots$ là cùng một số. Hãy chọn chữ số mới từ hai chữ số khác 0 và 9, chẳng hạn $d_k = 5$ trừ khi chữ số trên đường chéo là 5, và $d_k = 4$ nếu nó là 5. Chứng minh của ta tránh được vấn đề này, vì nó chỉ dùng các chữ số 0 và 1.
:::

::: check chk:card-diagonal
1. Danh sách bắt đầu bằng $f(0) = (1, 1, 0, 0, \dots)$, $f(1) = (0, 0, 0, 0, \dots)$, $f(2) = (1, 0, 1, 1, \dots)$. Cho ba số hạng đầu tiên của $d$.
2. Viết hàm chỉ thị của tập các bội của 3 tới số hạng thứ bảy của nó.
3. Tập tất cả các dãy gồm các số 0 và 1 mà bằng 0 kể từ một vị trí nào đó có đếm được không? Dùng @sec:unions-products.
:::
