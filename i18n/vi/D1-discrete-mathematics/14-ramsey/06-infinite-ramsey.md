---
title: Ramsey vô hạn và cấp số cộng
source: content/D1-discrete-mathematics/14-ramsey/06-infinite-ramsey.md
source_hash: "2a827098"
translator: agent
reviewed_by: ""
---

Cho đến giờ, mỗi phát biểu đều nói về một đồ thị hữu hạn và một con số như $R(s, t)$. Dạng vô hạn của định lý Ramsey không có con số nào. Chứng minh của nó ngắn hơn chứng minh dạng hữu hạn, và nó dùng nguyên lý chuồng bồ câu vô hạn (@thm:pigeonhole-infinite) thay cho phép đếm.

## Định lý vô hạn

Gọi $K_{\mathbb{N}}$ là đồ thị đầy đủ trên tập đỉnh $\mathbb{N}$: hai số tự nhiên bất kỳ được nối bằng một cạnh. Tô màu các cạnh của nó bằng đỏ và xanh.

::: proposition prop:ramsey-infinite-pairs (Định lý Ramsey vô hạn cho các cặp)
Với mọi cách tô màu các cạnh của $K_{\mathbb{N}}$ bằng hai màu, có một tập vô hạn $H \subseteq \mathbb{N}$ sao cho mọi cạnh giữa các phần tử của $H$ đều cùng màu.
:::

::: proof
Ta chọn lần lượt từng bước các đỉnh $v_1, v_2, \dots$, các màu $c_1, c_2, \dots$ và các tập vô hạn $X_0 \supseteq X_1 \supseteq X_2 \supseteq \cdots$. Bắt đầu với $X_0 = \mathbb{N}$.

Ở bước $i \ge 1$, tập $X_{i-1}$ là vô hạn. Gọi $v_i$ là phần tử nhỏ nhất của nó. Mỗi phần tử của $X_{i-1} \setminus \{v_i\}$ được nối với $v_i$ bằng một cạnh đỏ hoặc xanh. Điều này chia tập vô hạn $X_{i-1} \setminus \{v_i\}$ thành hai phần, nên theo @thm:pigeonhole-infinite một trong hai phần là vô hạn. Gọi $X_i$ là một phần vô hạn và $c_i$ là màu của nó.

Bây giờ lấy $i < j$. Khi đó $v_j \in X_{j-1} \subseteq X_i$, nên cạnh $\{v_i, v_j\}$ có màu $c_i$. Màu của một cạnh chỉ phụ thuộc vào đầu mút đứng trước của nó. Dãy $c_1, c_2, \dots$ nhận hai giá trị, nên lại theo @thm:pigeonhole-infinite, có một giá trị, chẳng hạn đỏ, xuất hiện với vô hạn chỉ số $i$. Gọi $H$ là tập các $v_i$ với $c_i$ đỏ. Các $v_i$ phân biệt, nên $H$ là vô hạn. Mỗi cạnh trong $H$ có đầu mút đứng trước là một $v_i$ với $c_i$ đỏ, nên cạnh đó đỏ.
:::

::: lean prop:ramsey-infinite-pairs
:::

@fig:infinite-ramsey minh họa các bước đầu của chứng minh. Mỗi đỉnh được chọn giữ lại phía của phép chia vẫn còn vô hạn, và nó nhận màu của phía đó.

::: figure fig:infinite-ramsey {fig=d1-infinite-ramsey width=0.95}
Bốn bước đầu của chứng minh, cho một cách tô màu ngẫu nhiên các cặp của $0, \dots, 27$, với phần lớn hơn thay cho một phần vô hạn. Đỉnh $v_i$ là phần tử nhỏ nhất của $X_{i-1}$, và $X_i$ là phần vô hạn của $X_{i-1} \setminus \{v_i\}$ được nối với $v_i$ bằng các cạnh cùng một màu $c_i$. Cạnh từ $v_i$ tới mỗi đỉnh đứng sau có màu $c_i$, nên các đỉnh có $c_i$ đỏ tạo thành một tập đỏ.
:::

Chứng minh này giống chứng minh của @prop:pig-infinite-monotone, với một cách tô màu tổng quát thay cho phép so sánh hai số. Để thấy điều này, tô cặp $\{i, j\}$ với $i < j$ màu đỏ nếu $a_i < a_j$ và màu xanh nếu $a_i \ge a_j$. Một tập vô hạn đỏ cho một dãy con tăng ngặt, và một tập vô hạn xanh cho một dãy con không tăng. Vậy @prop:pig-infinite-monotone là một trường hợp riêng của @prop:ramsey-infinite-pairs (@exr:ram-infinite-monotone).

::: remark rem:ram-infinite-to-finite (Từ vô hạn đến hữu hạn)
Định lý vô hạn cũng cho định lý hữu hạn, nhưng không kèm cận. Giả sử với một $s$ nào đó, với mỗi $n$ đều có một cách tô màu của $K_n$ không có $K_s$ đơn sắc nào. Một lập luận compact ghép các cách tô màu này thành một cách tô màu của $K_{\mathbb{N}}$ không có $K_s$ đơn sắc nào, trái với @prop:ramsey-infinite-pairs. Lập luận này không cho giá trị nào của $R(s, s)$. Chứng minh trực tiếp của @thm:ramsey-upper-bound cho cận $4^{s-1}$.
:::

Định lý vô hạn đúng với mọi số hữu hạn màu. Nó cũng đúng cho các cách tô màu các tập con $k$ phần tử của $\mathbb{N}$ thay cho các cặp. Đây là dạng mà Ramsey đã chứng minh năm 1930 [@ramsey1930].

## Định lý van der Waerden

Định lý Schur tìm ra $x$, $y$, $x + y$ cùng một màu. Một mẫu hình khác là cấp số cộng. Một *cấp số cộng $k$ số hạng* là một tập $\{a, a + d, \dots, a + (k - 1)d\}$ với $d \ge 1$. Năm 1927, B. L. van der Waerden đã chứng minh định lý sau [@waerden1927].

::: theorem thm:van-der-waerden (Định lý van der Waerden)
Với mỗi $r \ge 1$ và $k \ge 1$ có một số $W(r, k)$ sao cho mọi cách tô màu $\{1, \dots, W(r, k)\}$ bằng $r$ màu đều có một cấp số cộng $k$ số hạng đơn sắc.
:::

::: lean thm:van-der-waerden
:::

Ta không chứng minh định lý ở đây. Chứng minh của nó dùng một phép quy nạp theo $k$ trong đó số màu tăng rất nhanh, và các cận thu được từ đó là khổng lồ [@graham1990]. Trường hợp nhỏ nhất thì dễ phát biểu.

::: example ex:ram-vdw (Hai màu và ba số hạng)
Cách tô màu $R\,R\,B\,B\,R\,R\,B\,B$ của $1, \dots, 8$ không có cấp số cộng 3 số hạng đơn sắc nào. Các số đỏ là $1, 2, 5, 6$. Hai số hạng đầu của một cấp số cộng xác định số hạng thứ ba. Các cặp số đỏ cho $(1, 2) \to 3$, $(1, 5) \to 9$, $(1, 6) \to 11$, $(2, 5) \to 8$, $(2, 6) \to 10$ và $(5, 6) \to 7$, và không số nào trong $3, 7, 8, 9, 10, 11$ là đỏ. Các số xanh là các số đỏ cộng thêm 2, nên chúng cũng không có cấp số cộng nào. Vậy $W(2, 3) > 8$. Thật ra $W(2, 3) = 9$ (@exr:ram-vdw-9).
:::

Định lý Ramsey, định lý Schur và định lý van der Waerden có cùng một dạng. Mỗi định lý nói rằng một cấu trúc đủ lớn, khi được cắt thành một số cố định các phần, có một phần chứa một mẫu hình cho trước. Mẫu hình đó là một clique, một nghiệm của $x + y = z$, hoặc một cấp số cộng. Đây là chủ đề của lý thuyết Ramsey [@graham1990].

::: check chk:ram-infinite
1. Trong chứng minh của @prop:ramsey-infinite-pairs, vì sao $X_{i-1}$ phải vô hạn chứ không chỉ khác rỗng?
2. Tô cặp $\{i, j\}$ các số tự nhiên màu đỏ nếu $i + j$ chẵn và màu xanh nếu nó lẻ. Tìm một tập vô hạn đỏ. Có tập vô hạn xanh nào không?
3. Kiểm tra rằng cách tô màu $R\,R\,B\,B\,R\,R\,B\,B$ không có cấp số cộng 3 số hạng xanh nào.
:::
