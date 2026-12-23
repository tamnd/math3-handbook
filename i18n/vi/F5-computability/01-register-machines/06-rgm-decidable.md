---
title: Tập quyết định được
source: content/F5-computability/01-register-machines/06-rgm-decidable.md
source_hash: "4b1994c8"
translator: agent
reviewed_by: ""
---

Bài toán quyết định của Hilbert đòi hỏi một thuật toán trả lời có hoặc không. Một câu trả lời loại này là một hàm với hai giá trị $1$ và $0$, nên các câu hỏi có thuật toán là các tập có hàm chỉ thị tính được. Mục này định nghĩa các tập đó và chỉ ra rằng chúng đóng với các phép toán Boole.

## Tập quyết định được

Nhắc lại từ F1 rằng hàm chỉ thị $\chi_A$ của một tập con $A$ của $\mathbb{N}^k$ bằng $1$ trên $A$ và bằng $0$ ngoài $A$. Nó là một hàm toàn phần.

::: definition def:rgm-decidable (Tập quyết định được)
Một tập con $A$ của $\mathbb{N}^k$ là một **tập quyết định được** khi hàm chỉ thị $\chi_A \colon \mathbb{N}^k \to \mathbb{N}$ của nó là tính được. Một tính chất của $k$ số là một vị từ quyết định được khi tập các bộ có tính chất đó là quyết định được.
:::

::: lean def:rgm-decidable
:::

Vậy $A$ là quyết định được khi có một chương trình dừng trên mọi đầu vào $x$, với $1$ trong $R_0$ khi $x \in A$ và $0$ khi $x \notin A$. Một chương trình như vậy quyết định $A$. Các tập quyết định được cũng được gọi là các tập tính được hay các tập đệ quy.

Mọi tập hữu hạn đều quyết định được: một chương trình có thể so sánh đầu vào lần lượt với từng phần tử, dùng $\mathrm{dec}$ làm phép thử bằng $0$. Tập các số chẵn là quyết định được, nhờ chương trình IsEven của gói, chương trình này đảo $R_0$ giữa $1$ và $0$ một lần cho mỗi đơn vị của $x$. Tập các số nguyên tố là quyết định được: chương trình macro IsPrime thử các ước $d = 2, \dots, x - 1$, với một lời gọi Rem cho mỗi ước, và trả về $0$ ngay khi có một ước chia hết $x$. Phần khai triển của nó có $73$ lệnh. Tập các cặp $(x, y)$ với $x < y$ cũng quyết định được, vì $x < y$ đúng khi $(x + 1) \mathbin{\dot -} y = 0$.

## Tính đóng với các phép toán Boole

::: theorem thm:rgm-decidable-closure (Tính đóng của các tập quyết định được) {lean="none: chứng minh cần các macro, mà thư viện này chưa phát biểu"}
Cho $A$ và $B$ là các tập con quyết định được của $\mathbb{N}^k$. Khi đó phần bù $\mathbb{N}^k \setminus A$, hợp $A \cup B$ và giao $A \cap B$ là quyết định được.
:::

::: proof
Cho $P_A$ và $P_B$ là các chương trình tính $\chi_A$ và $\chi_B$. Các hàm chỉ thị của ba tập là
$$ \chi_{\mathbb{N}^k \setminus A} = 1 \mathbin{\dot -} \chi_A, \qquad \chi_{A \cap B} = \chi_A \cdot \chi_B, \qquad \chi_{A \cup B} = 1 \mathbin{\dot -} \big( (1 \mathbin{\dot -} \chi_A)(1 \mathbin{\dot -} \chi_B) \big). $$
Mỗi hàm là một hàm hợp của $\chi_A$, $\chi_B$, hằng $1$, phép trừ cắt cụt và phép nhân. Các hàm này tính được theo giả thiết và theo các chương trình của @sec:rgm-computable, nên các hàm hợp tính được theo @prop:rgm-macro. Chúng là toàn phần, vì $\chi_A$ và $\chi_B$ là toàn phần.
:::

Chẳng hạn, tập các số nguyên tố lẻ là quyết định được, như giao của các số nguyên tố với phần bù của các số chẵn. Bằng quy nạp, hợp và giao hữu hạn của các tập quyết định được cũng quyết định được. Một hợp vô hạn thì không nhất thiết: mọi tập con của $\mathbb{N}$ là một hợp của các tập một phần tử, các tập này quyết định được, và @sec:rgm-counting chỉ ra rằng phần lớn các tập con của $\mathbb{N}$ không quyết định được.

## Tập các xâu và tập các công thức

Một tập các xâu trên $\{ 1, \dots, b \}$ là quyết định được khi tập các mã $\operatorname{str}_b(w)$ của chúng theo @prop:rgm-strings là quyết định được. Theo phần 3 của mệnh đề đó, việc chọn giữa các mã của @sec:rgm-coding không thay đổi việc những tập nào là quyết định được.

Các công thức của logic mệnh đề trong F2 là các xâu trên một bảng chữ cái hữu hạn, khi các biến $p_1, p_2, \dots$ được viết bằng một chữ cái $p$ theo sau là các chữ số của chỉ số. Thuật toán bảng chân trị (@alg:plf-truth-table) kiểm tra một công thức có hằng đúng hay không trong hữu hạn bước, bằng cách tính giá trị của công thức (@alg:plf-eval) dưới mỗi phép gán trong $2^n$ phép gán chân trị của nó (@def:plf-truth-assignment). Các bước của nó tác động lên các xâu và các bảng hữu hạn, những thứ có mã, nên nó có thể được viết thành một chương trình trên các mã, và tập các công thức hằng đúng là quyết định được. Viết đầy đủ chương trình đó thì dài, và luận đề Church-Turing của Chương 4 cho phép ta bỏ qua việc đó. Điều tương tự đúng với tập các xâu là công thức, và với các phép suy dẫn của F2 (@prop:inc-derivation-check).

## Dừng như một câu trả lời

Một chương trình có thể trả lời bằng cách dừng hoặc chạy mãi, thay cho $1$ hoặc $0$. Chương trình HaltsIfEven của gói dừng trên $x$ đúng khi $x$ chẵn:
$$ 1\ \mathrm{dec}(1, 4), \quad 2\ \mathrm{dec}(1, 5), \quad 3\ \mathrm{dec}(2, 1), \quad 4\ \mathrm{halt}, \quad 5\ \mathrm{dec}(2, 5). $$
Với một tập quyết định được, câu trả lời này không yếu hơn: từ một chương trình $P_A$ quyết định $A$, chương trình macro
$$ 1\ R_0 \leftarrow P_A(R_1, \dots, R_k), \quad 2\ \mathrm{dec}(0, 4), \quad 3\ \mathrm{halt}, \quad 4\ \mathrm{goto}\ 4 $$
dừng đúng trên $A$. Chiều ngược lại không đúng, và đây là chủ đề của Phần II của cuốn sách. Một chương trình dừng đúng trên $A$ trả lời có trong hữu hạn bước, nhưng câu trả lời không thì không bao giờ tới; phép tìm kiếm qua các phép suy dẫn trong @sec:rgm-algorithms thuộc loại này. Các tập mà trên đó một chương trình nào đó dừng là các tập liệt kê được bằng thuật toán của Chương 8, và bài toán dừng của Chương 6 là một tập như vậy mà không quyết định được.

::: check chk:rgm-decidable
1. Tập con rỗng của $\mathbb{N}$ có quyết định được không? Còn $\mathbb{N}$ thì sao?
2. Cho một tập quyết định được vô hạn có phần bù hữu hạn, và một tập quyết định được vô hạn có phần bù vô hạn.
3. Một chương trình dừng trên $x$ với $5$ trong $R_0$ khi $x$ là số nguyên tố và với $0$ trong trường hợp ngược lại. Nó có quyết định các số nguyên tố theo nghĩa của @def:rgm-decidable không? Tập các số nguyên tố có quyết định được không?
:::
