---
title: "Hai đồ thị không đẳng cấu"
source: content/D14-computational-complexity/10-interactive-proofs/03-ipsp-non-isomorphism.md
source_hash: "ede3c83c"
translator: agent
reviewed_by: ""
---

## Bài toán và giao thức

Các đồ thị trong mục này là đơn đồ thị và có các đỉnh $1, \dots, n$ với $n \geq 1$. Với một hoán vị $\pi$ của $\{1, \dots, n\}$, gọi $\pi(G)$ là đồ thị có các cạnh $\{\pi(u), \pi(v)\}$ với mọi cạnh $\{u, v\}$ của $G$. Vậy $G \cong H$ khi và chỉ khi $H = \pi(G)$ với một $\pi$ nào đó.

[[graph-non-isomorphism-problem|**Bài toán hai đồ thị không đẳng cấu**]] là tập $\mathrm{GNI}$ gồm tất cả các cặp $\langle G_0, G_1 \rangle$ của hai đồ thị không đẳng cấu. Tập các cặp đồ thị đẳng cấu là $\mathrm{GI}$. Tập này thuộc $\mathrm{NP}$, với một hoán vị làm chứng chỉ. Vậy $\mathrm{GNI} \in \mathrm{coNP}$. (Một từ không phải là một cặp đồ thị thì không thuộc tập nào trong hai tập, và một máy phát hiện ra điều này trong thời gian đa thức.)

::: theorem thm:ipsp-gni (Goldreich, Micali, Wigderson) {lean="none: Mathlib có đẳng cấu của các đồ thị, nhưng chưa có chứng minh tương tác"}
Ta có $\mathrm{GNI} \in \mathrm{IP}$. Có một bộ kiểm chứng với nhiều nhất hai vòng, chấp nhận mỗi từ thuộc tập với xác suất $1$ khi trao đổi với một bên chứng minh nào đó, và chấp nhận mỗi từ không thuộc tập với xác suất nhiều nhất là $\frac13$ khi trao đổi với mỗi bên chứng minh.
:::

Giao thức này là của [@gmw1991].

::: proof
*Bộ kiểm chứng.* Bộ kiểm chứng bác bỏ một từ không phải là một cặp đồ thị. Nếu hai đồ thị có số đỉnh khác nhau, bộ kiểm chứng chấp nhận mà không hỏi gì. Nếu không, cả hai đồ thị có các đỉnh $1, \dots, n$. Trong mỗi vòng của hai vòng, bộ kiểm chứng chọn ngẫu nhiên một bit $b \in \{0, 1\}$ và một hoán vị $\pi$, độc lập với mọi thứ trước đó, rồi gửi $H = \pi(G_b)$. Bộ kiểm chứng chấp nhận nếu cả hai câu trả lời đều là $b$ đúng.

Một hoán vị có phân phối đều cần các số có phân phối đều trên $\{1, \dots, j\}$ với $j \leq n$. Các đồng xu cân đối không cho đúng các số như vậy. Trước hết ta giả sử bộ kiểm chứng có những số này, và cuối chứng minh ta sẽ quay lại với các đồng xu.

*Tính đầy đủ.* Cho $G_0 \not\cong G_1$. Khi đó $H \cong G_b$ và $H \not\cong G_{1-b}$. Bên chứng minh trung thực duyệt qua mọi hoán vị và trả lời bằng chỉ số $i$ duy nhất có $H \cong G_i$. Chỉ số này là $b$. Các cặp có số đỉnh khác nhau thuộc tập, và chúng được chấp nhận.

*Tính đúng đắn.* Cho $G_0 \cong G_1$, nên $G_1 = \sigma(G_0)$ với một $\sigma$ nào đó. Ta khẳng định rằng $H$ độc lập với $b$. Với mỗi đồ thị $K$
$$ \Pr[\pi(G_1) = K] = \Pr[(\pi \circ \sigma)(G_0) = K] = \Pr[\pi(G_0) = K] , $$
vì $\pi \circ \sigma$ có phân phối đều nếu $\pi$ có phân phối đều. Vậy $H$ có cùng một phân phối với $b = 0$ và với $b = 1$, và sau khi đã biết $H = K$, bit $b$ vẫn là $0$ hoặc $1$, mỗi trường hợp với xác suất $\frac12$.

Cố định một bên chứng minh, và cố định mọi lựa chọn của vòng thứ nhất. Trong vòng thứ hai, câu trả lời là một hàm của thông điệp thứ nhất và của $H$. Thông điệp thứ nhất đã cố định và $H$ độc lập với $b$, nên câu trả lời đúng với xác suất $\frac12$. Điều tương tự cũng đúng trong vòng thứ nhất. Gộp lại, cả hai câu trả lời đều đúng với xác suất $\frac14$.

*Các đồng xu.* Bộ kiểm chứng tạo hoán vị bằng các phép đổi chỗ: với $j = n, \dots, 2$, bộ kiểm chứng đổi chỗ phần tử ở vị trí $j$ với phần tử ở một vị trí ngẫu nhiên $i \leq j$. Bộ kiểm chứng lấy $i$ từ một khối gồm $\ell = 2 \lceil \log n \rceil + 5$ đồng xu, đọc như một số có số dư theo môđun $j$ là $i - 1$. Các số dư không có phân phối đều chỉ vì $2^\ell \bmod j$ khối cuối cùng. Số khối này nhỏ hơn $n$, và $2^\ell \geq 32 n^2$. Nếu gặp một khối như vậy, bộ kiểm chứng chấp nhận ngay. Trong hai vòng, bộ kiểm chứng cần ít hơn $2n$ số, nên việc này xảy ra với xác suất nhiều nhất là $2n \cdot \frac{n}{32 n^2} = \frac{1}{16}$. Nếu không gặp khối nào như vậy, thì mọi số đều có phân phối đều và chứng minh ở trên đúng. Vậy tính đầy đủ vẫn có xác suất $1$, và sai số của tính đúng đắn nhiều nhất là $\frac14 + \frac1{16} = \frac{5}{16} < \frac13$.
:::

## Điều mà bên chứng minh không được thấy

Chứng minh của tính đúng đắn dùng một tính chất của bên chứng minh: câu trả lời là một hàm của các thông điệp độc lập với $b$. Nếu bên chứng minh thấy mọi đồng xu, bên này đọc được $b$ và luôn thắng. Nhưng @sec:ipsp-set-size có một giao thức cho cùng tập này với đồng xu công khai.

Định lý không nói gì về các tập khác trong $\mathrm{coNP}$, vì chỉ các bài toán có tính đối xứng mới có bản sao $H$. Các tập đầy đủ cần một phương pháp khác (@sec:ipsp-sum-check). Định lý nói về một tập cố định, và đúng với mọi lời sấm, vì bộ kiểm chứng không cần lời sấm nào.

::: check chk:ipsp-non-isomorphism
1. Ở chỗ nào chứng minh dùng việc $G_0$ và $G_1$ có cùng các đỉnh $1, \dots, n$?
2. Bộ kiểm chứng đặt cả hai câu hỏi vào một thông điệp và nhận cả hai câu trả lời cùng một lúc. Với các hoán vị có phân phối đều, sai số của một từ không thuộc tập có còn là $\frac14$ không?
3. Bộ kiểm chứng chọn $b = 1$ với xác suất $\frac34$. Với các hoán vị có phân phối đều, sai số của một vòng là bao nhiêu?
:::
