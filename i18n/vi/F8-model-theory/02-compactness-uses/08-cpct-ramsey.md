---
title: "Trật tự trong các tập lớn"
source: content/F8-model-theory/02-compactness-uses/08-cpct-ramsey.md
source_hash: "1985237e"
translator: agent
reviewed_by: ""
---

Tô mỗi cặp số tự nhiên bằng màu đỏ hoặc màu xanh. Theo @thm:club-ramsey, có một tập vô hạn trong đó mọi cặp có cùng một màu, dù cách tô màu theo quy tắc nào. Ta cần định lý này cho các tập con lớn hơn và cho nhiều màu hơn, và ta muốn biết nó nói gì về các tập hữu hạn.

## Định lý vô hạn

Với một tập $X$ và $k \geq 1$, cho $[X]^k$ là tập mọi tập con của $X$ có đúng $k$ phần tử. Với một hàm $c$ trên $[X]^k$, một tập $H \subseteq X$ là *thuần nhất* nếu $c$ là hằng trên $[H]^k$. Định lý sau đây là **định lý Ramsey vô hạn**.

::: theorem thm:cpct-infinite-ramsey (Định lý Ramsey cho các tập vô hạn)
Cho $X$ là một tập vô hạn, cho $k, r \geq 1$, và cho $c \colon [X]^k \to \{1, \dots, r\}$. Khi đó $X$ có một tập con thuần nhất vô hạn.
:::

::: proof
Ta dùng quy nạp theo $k$. Với $k = 1$, hàm $c$ tô màu các phần tử của $X$. Một tập vô hạn không phải là hợp của $r$ tập hữu hạn, nên có vô hạn phần tử có cùng một màu.

Giả sử định lý đúng với $k$, và cho $c \colon [X]^{k + 1} \to \{1, \dots, r\}$. Ta chọn các phần tử $x_0, x_1, \dots$ và các tập vô hạn $X = X_0 \supseteq X_1 \supseteq \cdots$. Khi đã có $X_i$, chọn $x_i \in X_i$, và tô màu các tập con $s$ có $k$ phần tử của $X_i \setminus \{x_i\}$ bởi
$$ c_i(s) = c(\{x_i\} \cup s) . $$
Theo giả thiết quy nạp, có một tập vô hạn $X_{i + 1} \subseteq X_i \setminus \{x_i\}$ mà trên đó $c_i$ chỉ nhận một giá trị $d_i$.

Các $x_i$ đôi một khác nhau, và $x_j \in X_{i + 1}$ với mọi $j > i$. Có một màu $d$ bằng $d_i$ với vô hạn chỉ số $i$. Đặt $H = \{x_i : d_i = d\}$. Lấy $k + 1$ phần tử của $H$, và cho $x_i$ là phần tử có chỉ số nhỏ nhất. Các phần tử còn lại tạo thành một tập $s \subseteq X_{i + 1}$. Vậy màu là $c_i(s) = d_i = d$.
:::

::: lean thm:cpct-infinite-ramsey
:::

::: example ex:cpct-divides (Chia hết hay không chia hết)
Cho $X = \{2, 3, 4, \dots\}$ và tô màu một cặp $x < y$ bằng câu trả lời cho câu hỏi “số $x$ có chia hết $y$ không?”. @fig:cpct-ramsey cho thấy ba bước của chứng minh. Ta lấy $x_0 = 2$. Có vô hạn bội của 2, và cũng có vô hạn số lẻ. Ta quyết định chọn các số lẻ, nên $d_0$ là “không”. Tiếp theo ta lấy số nhỏ nhất còn lại và bỏ đi các bội của nó, và cứ tiếp tục như vậy. Đây là sàng Eratosthenes, và $x_0, x_1, x_2, \dots$ là các số nguyên tố. Không số nguyên tố nào chia hết một số nguyên tố khác, nên $H$ là tập mọi số nguyên tố. Nếu ở mỗi bước ta giữ lại các bội, ta được $2, 4, 8, 16, \dots$ và màu “có”. Định lý chỉ hứa một trong các màu, còn ở đây cả hai màu đều xuất hiện.
:::

::: figure fig:cpct-ramsey {fig=f8-cpct-ramsey width=0.95}
Ba bước với cách tô màu theo quan hệ chia hết. Mỗi hàng cho thấy phần nhỏ hơn 32 của một tập vô hạn $X_i$. Số đầu tiên của hàng là $x_i$, nằm trong vòng tròn. Các số mà nó chia hết bị bỏ đi ở hàng tiếp theo. Số trong vòng tròn có màu “không” với mọi số ở các hàng bên dưới.
:::

## Định lý hữu hạn

::: corollary cor:cpct-finite-ramsey (Định lý Ramsey cho các tập hữu hạn)
Với mọi $k, r, m \geq 1$, có một số $n$ sao cho với mỗi tập $X$ có ít nhất $n$ phần tử, mỗi $c \colon [X]^k \to \{1, \dots, r\}$ có một tập thuần nhất có $m$ phần tử.
:::

::: proof
Ta có thể giả sử $m \geq k$, vì một tập con của một tập thuần nhất là thuần nhất. Giả sử không có số $n$ như vậy. Một tập có một cách tô màu xấu thì có các tập con ở mọi cỡ nhỏ hơn, và cách tô ấy cũng xấu trên các tập con này. Vậy với mỗi $n$, có một cách tô màu của $[\{1, \dots, n\}]^k$ không có tập thuần nhất nào có $m$ phần tử.

*Bước 1, các ký hiệu mới.* Lấy các hằng $a_1, a_2, \dots$ và các vị từ $k$ ngôi $P_1, \dots, P_r$.

*Bước 2, các câu.* Cho $\Sigma$ nói rằng các $a_i$ đôi một khác nhau, và rằng với mọi $i_1 < \dots < i_k$, đúng một trong các vị từ $P_1, \dots, P_r$ đúng với $(a_{i_1}, \dots, a_{i_k})$. Với mọi $i_1 < \dots < i_m$ và mỗi màu $j$, cho $\Sigma$ nói rằng $P_j$ không đúng với tất cả các bộ $k$ phần tử tăng lấy từ $a_{i_1}, \dots, a_{i_m}$.

*Bước 3, một phần hữu hạn.* Phần ấy chỉ nhắc tới các hằng trong số $a_1, \dots, a_n$ với một $n$ nào đó.

*Bước 4, một mô hình của phần hữu hạn.* Lấy miền $\{1, \dots, n\}$, cho $a_i$ là $i$, và đọc các $P_j$ từ một cách tô màu không có tập thuần nhất nào có $m$ phần tử.

Theo tính compact, tập $\Sigma$ có một mô hình. Mô hình này cho một cách tô màu của $[\mathbb{N}_{\geq 1}]^k$ bằng $r$ màu: màu của $\{i_1 < \dots < i_k\}$ là số $j$ mà $P_j$ đúng. Cách tô màu ấy không có tập thuần nhất nào có $m$ phần tử, trái với @thm:cpct-infinite-ramsey.
:::

::: lean cor:cpct-finite-ramsey
:::

Chứng minh chỉ ra rằng $n$ tồn tại, nhưng nó không cho một cận nào, kể cả với $k = r = 2$ và $m = 3$, khi $n = 6$ là số nhỏ nhất. D4 chứng minh các cận bằng cách đếm. F13 nghiên cứu một thay đổi nhỏ của phát biểu hữu hạn, do Paris và Harrington đưa ra; với phát biểu đã thay đổi này, số học Peano không có chứng minh nào.

::: check chk:cpct-ramsey

1. Tô màu một cặp $x < y$ trong $\mathbb{N}$ bằng chữ số nhị phân cuối cùng của $x + y$. Với mỗi màu có một tập thuần nhất vô hạn, hãy tìm một tập như vậy.
2. Chứng minh của @thm:cpct-infinite-ramsey dùng ở chỗ nào việc có hữu hạn màu?
3. Chỉ ra rằng năm điểm là không đủ với $k = r = 2$ và $m = 3$.
:::
