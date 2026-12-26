---
title: Dãy
source: content/D2-combinatorics/07-symbolic-method/02-smb-sequence.md
source_hash: "c75a0bbf"
translator: agent
reviewed_by: ""
---

Một từ là một dãy các chữ cái, một hợp thành là một dãy các phần, và một phép lát một dải là một dãy các viên lát. Phép dựng dãy tạo ra tất cả chúng cùng lúc. Phép toán của nó trên các hàm sinh là chuỗi hình học hình thức $1/(1 - A)$, và mục này dùng nó để đếm các hợp thành với đủ loại hạn chế.

## Phép dựng dãy

::: definition def:smb-sequence (Phép dựng dãy)
Cho $\mathcal{B}$ là một lớp không có đối tượng nào cỡ 0. **Phép dựng dãy** $\operatorname{SEQ}(\mathcal{B})$ là lớp các dãy hữu hạn $(\beta_1, \dots, \beta_k)$ với $k \ge 0$ và mỗi $\beta_i \in \mathcal{B}$, với kích thước $\lvert \beta_1 \rvert + \dots + \lvert \beta_k \rvert$. Vậy
$$ \operatorname{SEQ}(\mathcal{B}) = \mathcal{E} + \mathcal{B} + \mathcal{B} \times \mathcal{B} + \mathcal{B} \times \mathcal{B} \times \mathcal{B} + \cdots . $$
:::

::: lean def:smb-sequence
:::

Dãy rỗng, với $k = 0$, là đối tượng cỡ 0. Điều kiện $b_0 = 0$ là cần thiết. Nếu $\mathcal{B}$ có một đối tượng $\varepsilon$ cỡ 0, thì các dãy $(\varepsilon)$, $(\varepsilon, \varepsilon)$, $(\varepsilon, \varepsilon, \varepsilon)$ và cứ thế đều có cỡ 0, và $\operatorname{SEQ}(\mathcal{B})$ sẽ không phải là một lớp.

::: theorem thm:smb-sequence (Phép dựng dãy) {lean="none: needs `Nat.card` of the fibers of lists of an infinite class, long"}
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$. Khi đó $\operatorname{SEQ}(\mathcal{B})$ là một lớp, và hàm sinh của nó là
$$ \operatorname{SEQ}(\mathcal{B})(x) = \frac{1}{1 - B(x)} . $$ {#eq:smb-sequence}
:::

::: proof
Vì $b_0 = 0$, mỗi đối tượng của $\mathcal{B}$ có kích thước ít nhất 1, và một dãy cỡ $n$ có nhiều nhất $n$ số hạng. Vậy các dãy cỡ $n$ nằm trong hợp hữu hạn của các tích $\mathcal{B}^k$ với $k \le n$, và có hữu hạn dãy như vậy. Theo @thm:smb-sum-product, các dãy có $k$ số hạng có hàm sinh $B(x)^k$. Vì $B(x)^k$ không có số hạng nào dưới $x^k$, tổng $\sum_{k \ge 0} B(x)^k$ là một chuỗi lũy thừa hình thức, có hệ số của $x^n$ là một tổng hữu hạn trên $k \le n$. Nó là nghịch đảo của $1 - B(x)$, như trong chuỗi hình học hình thức của @thm:geometric-series-formal, vì $(1 - B) \sum_{k=0}^{K} B^k = 1 - B^{K+1}$ trùng với 1 ở dưới $x^{K+1}$.
:::

Các từ trên một bảng chữ cái gồm $m$ chữ cái là $\operatorname{SEQ}(\mathcal{Z} + \dots + \mathcal{Z})$, nên hàm sinh của chúng là $1/(1 - mx)$ và có $m^n$ từ độ dài $n$. Các ngôn ngữ chính quy của @sec:tfm-automata được dựng từ các chữ cái bằng tổng, tích và phép dựng dãy, và đó là một lý do vì sao các hàm sinh của chúng là hữu tỉ.

## Hợp thành

::: definition def:smb-composition (Hợp thành)
Một **hợp thành của một số nguyên** $n \ge 0$ là một dãy $(c_1, \dots, c_k)$ các số nguyên dương với $c_1 + \dots + c_k = n$. Các $c_i$ là các phần của nó, và $k$ là số phần.
:::

::: lean def:smb-composition
:::

Một [[integer-partition|phân hoạch]] là một hợp thành khi bỏ qua thứ tự của các phần. Các hợp thành của 3 là $3$, $2 + 1$, $1 + 2$ và $1 + 1 + 1$, trong khi 3 chỉ có ba phân hoạch. @fig:smb-compositions vẽ các hợp thành của 4.

::: figure fig:smb-compositions {fig=d2-smb-compositions width=0.85}
8 hợp thành của 4 dưới dạng một thanh gồm 4 hộp đơn vị được cắt thành các mảnh. Mỗi mảnh là một phần và có màu riêng. Một hợp thành là một cách chọn các nhát cắt trong 3 khe giữa các hộp, nên có $2^3$ hợp thành.
:::

::: proposition prop:smb-compositions (Đếm các hợp thành) {lean="none: thư viện này chỉ có số các hợp thành, chưa có hàm sinh"}
Cho $S$ là một tập các số nguyên dương và gọi $c_S(n)$ là số hợp thành của $n$ có mọi phần thuộc $S$. Khi đó
$$ \sum_{n \ge 0} c_S(n) \, x^n = \frac{1}{1 - \sum_{s \in S} x^s} . $$ {#eq:smb-compositions}
Với $S$ là tập tất cả các số nguyên dương, chuỗi là $(1 - x)/(1 - 2x)$, và $n \ge 1$ có $2^{n-1}$ hợp thành. Đúng $\binom{n-1}{k-1}$ hợp thành trong số đó có $k$ phần.
:::

::: proof
Gọi $\mathcal{I}_S$ là lớp các số nguyên thuộc $S$, với $s$ có cỡ $s$. Hàm sinh của nó là $\sum_{s \in S} x^s$, và các hợp thành có các phần thuộc $S$ là $\operatorname{SEQ}(\mathcal{I}_S)$. Vậy @eq:smb-compositions chính là @eq:smb-sequence. Với tất cả các số nguyên dương, $\sum_{s \ge 1} x^s = x/(1 - x)$, và
$$ \frac{1}{1 - \frac{x}{1 - x}} = \frac{1 - x}{1 - 2x} = 1 + \sum_{n \ge 1} 2^{n-1} x^n . $$
Các hợp thành có $k$ phần là $\mathcal{I}^k$, với chuỗi $x^k/(1 - x)^k$, và hệ số của $x^n$ trong chuỗi này là $\binom{n-1}{k-1}$ theo @eq:gf-negative-powers.
:::

Hình vẽ của @fig:smb-compositions cho cùng các số đếm mà không cần chuỗi. Một hợp thành của $n$ là một tập các nhát cắt trong $n - 1$ khe của một thanh, và một hợp thành có $k$ phần là một tập $k - 1$ nhát cắt. Chuỗi phát huy tác dụng khi các phần bị hạn chế.

- Các phần thuộc $\{1, 2\}$: chuỗi là $1/(1 - x - x^2)$ và số đếm là số Fibonacci $F_{n+1}$. Đây là các phép lát một dải $1 \times n$ bằng các ô vuông và các quân domino, và cũng là các phép lát domino của dải $2 \times n$ của @prop:tfm-domino-2n.
- Các phần lẻ: $\sum_{s \text{ lẻ}} x^s = x/(1 - x^2)$, và chuỗi là $(1 - x^2)/(1 - x - x^2)$. Các hệ số của nó là $F_n$ với $n \ge 1$, như @exr:smb-odd-parts yêu cầu bạn chứng tỏ.
- Các phần ít nhất bằng 2: chuỗi là $(1 - x)/(1 - x - x^2)$, và số đếm là $F_{n-1}$ với $n \ge 2$.

## Dãy có hạn chế

Các biến thể của $\operatorname{SEQ}$ cố định số số hạng. Lớp $\operatorname{SEQ}_k(\mathcal{B}) = \mathcal{B}^k$ các dãy có đúng $k$ số hạng có chuỗi $B(x)^k$, và $\operatorname{SEQ}_{\ge k}(\mathcal{B})$ có chuỗi $B(x)^k/(1 - B(x))$. Vậy lớp $\mathcal{I}$ các số nguyên dương là $\operatorname{SEQ}_{\ge 1}(\mathcal{Z})$, với chuỗi $x/(1 - x)$: một số nguyên là một dãy khác rỗng các đơn vị. Phép dựng có thể lồng nhau. Một hợp thành là $\operatorname{SEQ}(\operatorname{SEQ}_{\ge 1}(\mathcal{Z}))$, và chuỗi của @prop:smb-compositions là phép toán $1/(1 - A)$ áp dụng cho $A = x/(1 - x)$.

Một từ trên $\{0, 1\}$ không có hai số một kề nhau là một dãy các khối $0$ và $10$, theo sau bởi một số $1$ cuối có thể có hoặc không. Vậy lớp đó là $\operatorname{SEQ}(\mathcal{Z} + \mathcal{Z}^2) \times (\mathcal{E} + \mathcal{Z})$, với chuỗi $(1 + x)/(1 - x - x^2)$. Chương 6 đã tìm ra cùng chuỗi đó bằng một ma trận chuyển. Ở đây mô tả chính là chứng minh, không cần chọn trạng thái nào.

::: check chk:smb-sequence
1. Có bao nhiêu hợp thành của 6 có mọi phần thuộc $\{1, 3\}$?
2. Có bao nhiêu hợp thành của 7 có đúng 3 phần?
3. Mô tả các từ trên $\{a, b\}$ trong đó mỗi dãy liền của $a$ có độ dài chẵn bằng các phép dựng, và tìm chuỗi của chúng.
:::
