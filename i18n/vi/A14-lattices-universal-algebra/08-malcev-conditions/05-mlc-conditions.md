---
title: "Các điều kiện Mal'cev"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/05-mlc-conditions.md
source_hash: "db7cd076"
translator: agent
reviewed_by: ""
---

@thm:mlc-malcev và @thm:mlc-hagemann-mitschke có một dạng chung. Một tính chất của các tương đẳng của mọi thành viên của một đa tạp đúng khi và chỉ khi tồn tại các hạng thức thỏa mãn một số đồng nhất thức. Các đồng nhất thức nói về các ký hiệu phép toán mới, và các hạng thức của đa tạp phải thế vào chỗ của các ký hiệu đó.

::: definition def:mlc-condition (Điều kiện Mal'cev) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $f_1, \dots, f_r$ là các ký hiệu phép toán có số ngôi $n_1, \dots, n_r$, và cho $\Sigma$ là một tập hữu hạn các đồng nhất thức trên $X_k$ theo các ký hiệu này. Cặp $U = (f_1, \dots, f_r; \Sigma)$ là một *điều kiện Mal'cev mạnh*. Một đa tạp $\mathcal{V}$ *thỏa mãn* $U$ khi có các hạng thức $t_j \in T(X_{n_j})$ của ngôn ngữ của $\mathcal{V}$ sao cho $\mathcal{V} \models s^* \approx s'^*$ với mỗi đồng nhất thức $s \approx s'$ trong $\Sigma$. Ở đây $s^*$ là hạng thức nhận được từ $s$ khi ta đặt $t_j$ vào chỗ của mỗi ký hiệu $f_j$.

Một **điều kiện Mal'cev** là một dãy $U_1, U_2, \dots$ các điều kiện Mal'cev mạnh sao cho mỗi đa tạp thỏa mãn $U_i$ đều thỏa mãn $U_{i+1}$. Một đa tạp thỏa mãn điều kiện Mal'cev đó khi nó thỏa mãn ít nhất một $U_i$.
:::

Chi tiết hơn, ta định nghĩa $s^*$ bằng đệ quy theo $s$. Một biến giữ nguyên, và $f_j(r_1, \dots, r_{n_j})^*$ là ảnh của $t_j$ qua đồng cấu biến $x_l$ thành $r_l^*$ với $1 \leq l \leq n_j$. Burris và Sankappanavar mô tả các điều kiện Mal'cev bằng lời, như các tính chất của đa tạp được cho bởi sự tồn tại của các hạng thức thỏa mãn các đồng nhất thức [@burrissankappanavar1981, Chapter II, p. 77]. Sau đây là các ví dụ đã gặp, và hai ví dụ sẽ gặp sau.

1. *Có tương đẳng giao hoán.* Một ký hiệu ba ngôi $f_1$, và $\Sigma$ gồm $f_1(x_1, x_1, x_2) \approx x_2$ và $f_1(x_1, x_2, x_2) \approx x_1$. Lấy $U_i$ bằng điều kiện này với mọi $i$. Theo @thm:mlc-malcev, một đa tạp thỏa mãn điều kiện này khi và chỉ khi đa tạp đó có tương đẳng giao hoán.
2. *$n$-giao hoán với ít nhất một $n$.* Cho $U_i$ có $i$ ký hiệu ba ngôi và các đồng nhất thức @eq:mlc-hm với $n = i + 1$. Theo @exr:mlc-n-plus-one, $U_i$ kéo theo $U_{i+1}$. Theo @thm:mlc-hagemann-mitschke, một đa tạp thỏa mãn điều kiện Mal'cev này khi và chỉ khi nó là $n$-giao hoán với ít nhất một $n \geq 2$.
3. *Có tương đẳng môđula.* Các hạng thức Day của @def:mlc-day-terms cho một điều kiện Mal'cev với các ký hiệu $4$ ngôi (@thm:mlc-day).
4. *Có tương đẳng phân phối.* Chương 9 cho các hạng thức của Jónsson cho các đa tạp có dàn tương đẳng phân phối.

::: proposition prop:mlc-condition-satisfied (Kiểm tra một điều kiện mạnh) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{K}$ là một lớp các đại số, $\mathcal{V} = \mathsf{V}(\mathcal{K})$, và $U = (f_1, \dots, f_r; \Sigma)$ là một điều kiện Mal'cev mạnh với $\Sigma$ trên $X_k$. Cho $t_1, \dots, t_r$ là các hạng thức như trong @def:mlc-condition. Các điều sau tương đương:

(a) $\mathcal{V} \models s^* \approx s'^*$ với mỗi $s \approx s'$ trong $\Sigma$;

(b) $F_{\mathcal{V}}(X_k) \models s^* \approx s'^*$ với mỗi $s \approx s'$ trong $\Sigma$;

(c) mỗi thành viên của $\mathcal{K}$ thỏa mãn $s^* \approx s'^*$ với mỗi $s \approx s'$ trong $\Sigma$.

Vậy $\mathcal{V}$ thỏa mãn $U$ khi và chỉ khi, với ít nhất một cách chọn các hạng thức $t_j$, $F_{\mathcal{V}}(X_k)$ thỏa mãn các đồng nhất thức $s^* \approx s'^*$.
:::

::: proof
Các hạng thức $s^*$ và $s'^*$ nằm trong $T(X_k)$. (a) $\Rightarrow$ (b): $F_{\mathcal{V}}(X_k) \in \mathsf{SP}(\mathcal{V}) = \mathcal{V}$ theo @thm:hsp-free-universal (1). (b) $\Rightarrow$ (a) là @prop:hsp-free-identities cho lớp $\mathcal{V}$, chiều từ (c) đến (a) ở đó. (a) $\Rightarrow$ (c) đúng vì $\mathcal{K} \subseteq \mathcal{V}$. (c) $\Rightarrow$ (a): các toán tử $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$ bảo toàn các đồng nhất thức (@lem:hsp-identities-preserved), và $\mathcal{V} = \mathsf{HSP}(\mathcal{K})$ theo @thm:hsp-tarski.
:::

Trong (c), một cách chọn các hạng thức phải dùng được cho mọi thành viên của $\mathcal{K}$. Câu cuối của mệnh đề suy ra từ (a) $\Leftrightarrow$ (b), áp dụng cho mỗi cách chọn các hạng thức.

Với một đại số hữu hạn, mệnh đề cho một phép kiểm tra. Cho $A$ là một đại số hữu hạn của một ngôn ngữ hữu hạn. Theo @thm:mlc-malcev và mệnh đề với $\mathcal{K} = \{A\}$, $\mathsf{V}(A)$ có tương đẳng giao hoán khi và chỉ khi có ít nhất một phép toán hạng thức ba ngôi của $A$ là một phép toán Mal'cev. Theo @prop:hsp-locally-finite, các phép toán hạng thức ba ngôi lập thành đại số con của $A^{A^3}$ sinh bởi ba phép chiếu. Đại số con này hữu hạn, nên một chương trình có thể liệt kê nó và kiểm tra từng thành viên.

::: example ex:mlc-test (Chạy phép kiểm tra)
Chương trình trong `examples/A14/malcev` chạy phép kiểm tra này. Dàn $\mathbf{2}$ có $18$ phép toán hạng thức ba ngôi (@ex:hsp-free-distributive), và không có phép toán nào trong số đó là phép toán Mal'cev. Lý do là mỗi phép toán hạng thức của $\mathbf{2}$ bảo toàn thứ tự, còn một phép toán Mal'cev $f$ có $f(1, 0, 0) = 1 > 0 = f(1, 1, 0)$. Đại số $\mathbf{2}_\to$ của @ex:mlc-implication cũng không có phép toán hạng thức Mal'cev nào. Mỗi hình vuông trong $12$ hình vuông Latinh cấp $3$ đều có một phép toán như thế, như @prop:mlc-quasigroup dự đoán, khi các phép chia là các hạng thức theo phép nhân (@exr:mlc-finite-quasigroup).
:::

@fig:mlc-conditions tổng hợp các phép kéo theo giữa các điều kiện trong chương này.

::: figure fig:mlc-conditions {fig=a14-mlc-conditions width=0.85}
Các phép kéo theo giữa các tính chất của đa tạp, cùng với các hạng thức biểu diễn các tính chất đó. Một đa tạp có tương đẳng giao hoán là $n$-giao hoán với mỗi $n \geq 2$, và nó có tương đẳng môđula. Các đa tạp có tương đẳng phân phối của Chương 9 cũng có tương đẳng môđula. Các đa tạp nhóm, dàn và đại số kéo theo đánh dấu nơi một số mũi tên không đảo ngược được.
:::

::: check chk:mlc-conditions

1. Hãy viết điều kiện cho một hạng thức Mal'cev dưới dạng $(f_1; \Sigma)$. Các số $r$, $n_1$ và $k$ bằng bao nhiêu?
2. Cho $A$ là một đại số hữu hạn mà mọi phép toán hạng thức ba ngôi của nó đều bảo toàn một thứ tự $\leq$ trên $A$ sao cho $a < b$ với ít nhất một cặp $a, b$. Hãy chứng tỏ rằng $\mathsf{V}(A)$ không có tương đẳng giao hoán. Hãy so sánh với @exr:alc-malcev-term (3).
:::
