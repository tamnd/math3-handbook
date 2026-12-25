---
title: Tham số
source: content/D2-combinatorics/07-symbolic-method/05-smb-parameters.md
source_hash: "c1190629"
translator: agent
reviewed_by: ""
---

Một phép đếm theo kích thước cho biết có bao nhiêu đối tượng. Thường ta cũng muốn biết một đối tượng điển hình trông thế nào: một hợp thành có bao nhiêu phần, hay một cây có bao nhiêu lá. Một biến thứ hai $u$ ghi lại một tham số như vậy. Từ điển của các phép dựng chuyển sang các chuỗi hai biến, và các đạo hàm theo $u$ cho trung bình và phương sai của tham số.

## Hàm sinh hai biến

::: definition def:smb-bgf (Hàm sinh hai biến) {lean="none: thư viện này chỉ có chuỗi cho lớp có tất cả hữu hạn đối tượng"}
Cho $\mathcal{A}$ là một lớp và cho $\chi$ là một hàm từ $\mathcal{A}$ vào các số nguyên $k \ge 0$, một tham số. Gọi $a_{n,k}$ là số đối tượng cỡ $n$ có $\chi = k$. **Hàm sinh hai biến** của $\mathcal{A}$ và $\chi$ là
$$ A(x, u) = \sum_{\alpha \in \mathcal{A}} x^{\lvert \alpha \rvert} u^{\chi(\alpha)} = \sum_{n, k \ge 0} a_{n,k} \, x^n u^k . $$ {#eq:smb-bgf}
:::

Có hữu hạn đối tượng cỡ $n$, nên hệ số của $x^n$ là một đa thức $A_n(u) = \sum_k a_{n,k} u^k$, và $A(x, 1) = A(x)$. Để tìm $A(x, u)$, đánh dấu các phần mà $\chi$ đếm. Mỗi phần như vậy nhận trọng số $u$ bên cạnh $x$ của nó. Khi $\chi$ cộng lại qua các thành phần của một tổng, một tích hay một dãy, các chứng minh của @thm:smb-sum-product và @thm:smb-sequence vẫn đúng khi thay $x^{\lvert \alpha \rvert}$ bởi $x^{\lvert \alpha \rvert} u^{\chi(\alpha)}$.

Chẳng hạn, một hợp thành là một dãy các phần, và để đếm các phần, đánh dấu mỗi phần bằng $u$:
$$ C(x, u) = \frac{1}{1 - u \frac{x}{1 - x}} = \sum_{k \ge 0} u^k \frac{x^k}{(1 - x)^k} . $$ {#eq:smb-composition-bgf}
Hệ số của $x^n u^k$ là $\binom{n-1}{k-1}$, số đếm của @prop:smb-compositions. Tương tự, các từ trên $\{0, 1\}$ với một dấu trên mỗi chữ 1 có chuỗi $1/(1 - x - ux)$, và hệ số của $x^n u^k$ là $\binom{n}{k}$.

## Số Narayana

::: definition def:smb-narayana (Số Narayana)
Với $n \ge 1$ và $1 \le k \le n$, **số Narayana** $N(n, k)$ là số cây phẳng có $n$ cạnh và $k$ lá. Một lá là một đỉnh không có con.
:::

::: lean def:smb-narayana
:::

Trong ánh xạ đường viền của @thm:invol-catalan-bijections, một lá là một bước xuống theo sau ngay bởi bước quay lại, một đỉnh nhọn $UD$ của đường Dyck. Vậy $N(n, k)$ cũng đếm các đường Dyck nửa độ dài $n$ có $k$ đỉnh nhọn, như trong @exr:invol-narayana-count. @fig:smb-narayana sắp 14 cây phẳng có 4 cạnh theo số lá của chúng.

::: figure fig:smb-narayana {fig=d2-smb-narayana width=1.0}
14 cây phẳng có 4 cạnh trên bốn hàng, theo số lá từ 1 đến 4. Các hàng có $1, 6, 6, 1$ cây, các số Narayana $N(4, k)$. Các lá được tô màu.
:::

Với $x$ cho các đỉnh và $u$ cho các lá, một cây phẳng là một lá hoặc một gốc với một dãy khác rỗng các cây. Vậy
$$ P(x, u) = xu + x \frac{P(x, u)}{1 - P(x, u)} , $$ {#eq:smb-narayana-bgf}
và @exr:smb-narayana-bgf tính các hàng đầu tiên từ phương trình này. Bổ đề vòng của Chương 1 cho một dạng đóng.

::: proposition prop:smb-narayana (Công thức Narayana) {lean="none: needs a bijection or Lagrange inversion"}
Với $n \ge 1$ và $1 \le k \le n$,
$$ N(n, k) = \frac{1}{n} \binom{n}{k} \binom{n}{k-1} . $$ {#eq:smb-narayana}
:::

::: proof
Ta đếm các đường Dyck có $k$ đỉnh nhọn. Gọi $W$ là tập các từ có $n + 1$ chữ $U$ và $n$ chữ $D$, và đọc mỗi từ quanh một vòng tròn $2n + 1$ vị trí. Một từ vòng có số dãy liền tối đại của $U$ bằng số dãy liền tối đại của $D$, xen kẽ nhau quanh vòng tròn, và các đỉnh nhọn vòng của nó là các vị trí mà một dãy liền của $U$ gặp dãy liền tiếp theo của $D$. Gọi $W_k$ là các từ có $k$ đỉnh nhọn vòng.

Đếm các cặp gồm một từ của $W_k$ và một trong $k$ dãy liền của $U$ của nó. Từ dãy liền được đánh dấu, đọc quanh vòng tròn. Điều này cho một hợp thành của $n + 1$ thành $k$ phần, độ dài các dãy liền của $U$, và một hợp thành của $n$ thành $k$ phần, độ dài các dãy liền của $D$. Cùng với vị trí của dãy liền được đánh dấu, từ 0 đến $2n$, các dữ liệu này xác định cặp, và mỗi cách chọn dữ liệu đều xảy ra. Vậy theo @prop:smb-compositions,
$$ k \, \lvert W_k \rvert = (2n + 1) \binom{n}{k-1} \binom{n-1}{k-1} . $$
Một phép quay giữ nguyên các đỉnh nhọn vòng. Theo bổ đề vòng (@thm:invol-cycle-lemma) với tổng 1, mỗi từ có đúng một phép quay tốt trong $2n + 1$ phép quay của nó. Vậy các phép quay này là các từ khác nhau, vì một từ bằng một phép quay khác của chính nó sẽ có nhiều hơn một phép quay tốt. Như trong chứng minh của @cor:invol-catalan-third-proof, các từ tốt là các từ $UP$ với $P$ là một đường Dyck, và số từ tốt của $W_k$ là $\lvert W_k \rvert/(2n + 1)$. Từ $UP$ có số đỉnh nhọn vòng bằng số đỉnh nhọn của $P$. Nó bắt đầu bằng $U$ và kết thúc bằng $D$, nên chỗ nối hai đầu của nó không phải là đỉnh nhọn, và chữ đầu tiên của $P$ là $U$. Vậy
$$ N(n, k) = \frac{1}{k} \binom{n}{k-1} \binom{n-1}{k-1} = \frac{1}{n} \binom{n}{k} \binom{n}{k-1} , $$
vì $\frac{1}{k} \binom{n-1}{k-1} = \frac{1}{n} \binom{n}{k}$.
:::

Công thức đối xứng dưới $k \mapsto n + 1 - k$, như các hàng $1, 6, 6, 1$ của @fig:smb-narayana. Tổng của hàng $n$ là $C_n$.

## Trung bình và phương sai

Cố định $n$ với $a_n > 0$, và chọn ngẫu nhiên một đối tượng cỡ $n$, mỗi đối tượng với xác suất $1/a_n$. Đây là một không gian xác suất hữu hạn theo nghĩa của D1, Chương 15, và $\chi$ là một [[random-variable-finite|biến ngẫu nhiên]] trên đó. [[expectation-finite|Kỳ vọng]] và [[variance-finite|phương sai]] của nó đến từ các đạo hàm của $A(x, u)$ theo $u$, lấy từng hệ số một.

::: theorem thm:smb-mean-variance (Trung bình và phương sai từ đạo hàm) {lean="none: thư viện này chỉ có kết quả cho lớp có tất cả hữu hạn đối tượng"}
Gọi $A_u$ và $A_{uu}$ là đạo hàm cấp một và cấp hai của $A(x, u)$ theo $u$. Khi đó
$$ \mathbb{E} \chi = \frac{[x^n] A_u(x, 1)}{a_n} , \qquad \mathbb{E} \bigl( \chi (\chi - 1) \bigr) = \frac{[x^n] A_{uu}(x, 1)}{a_n} , $$ {#eq:smb-mean}
và $\operatorname{Var} \chi = \mathbb{E} \bigl( \chi(\chi - 1) \bigr) + \mathbb{E} \chi - (\mathbb{E} \chi)^2$.
:::

::: proof
Hệ số của $x^n$ trong $A_u$ là $A_n'(u) = \sum_k k \, a_{n,k} u^{k-1}$, bằng $\sum_k k \, a_{n,k}$ tại $u = 1$. Mỗi đối tượng có $\chi = k$ có xác suất $1/a_n$, nên tổng này là $a_n \mathbb{E} \chi$. Tương tự $A_n''(1) = \sum_k k(k - 1) a_{n,k}$. Cuối cùng $\operatorname{Var} \chi = \mathbb{E}(\chi^2) - (\mathbb{E} \chi)^2$ và $\chi^2 = \chi(\chi - 1) + \chi$.
:::

Với số phần của một hợp thành, @eq:smb-composition-bgf cho
$$ C_u(x, 1) = \frac{\frac{x}{1 - x}}{\bigl( 1 - \frac{x}{1 - x} \bigr)^2} = \frac{x (1 - x)}{(1 - 2x)^2} , $$
có hệ số của $x^n$ là $n 2^{n-1} - (n - 1) 2^{n-2} = (n + 1) 2^{n-2}$. Chia cho $2^{n-1}$, số phần trung bình là $(n + 1)/2$. @exr:smb-parts-variance tìm phương sai $(n - 1)/4$. Vậy số phần của một hợp thành điển hình của $n$ là khoảng $n/2$, sai lệch trong vài lần $\sqrt{n}/2$. @fig:smb-parameter cho thấy phân phối với $n = 20$.

::: figure fig:smb-parameter {fig=d2-smb-parameter width=0.8}
Số hợp thành của 20 có $k$ phần, $\binom{19}{k-1}$, dưới dạng các cột với $k = 1, \dots, 20$. Đường nét đứt đánh dấu trung bình $10.5$, và dải tô bóng là một độ lệch chuẩn $\sqrt{19}/2 \approx 2.18$ ở mỗi phía.
:::

Các cột là một phân phối nhị thức, vì một hợp thành là một cách chọn các nhát cắt, mỗi khe trong $n - 1$ khe được cắt hoặc không. Phương pháp của @thm:smb-mean-variance không cần một hình ảnh như vậy. Nó dùng được cho các lá của cây phẳng (@exr:smb-mean-leaves), và trong Chương 11 cho các tham số có phân phối không có công thức đơn giản.

::: check chk:smb-parameters
1. Tìm chuỗi hai biến của các từ trên $\{a, b, c\}$ với một dấu trên mỗi chữ $a$, và số chữ $a$ trung bình trong một từ độ dài $n$.
2. Dùng @eq:smb-narayana để tính hàng $N(5, k)$ với $k = 1, \dots, 5$, và kiểm tra rằng tổng của nó là $C_5$.
3. Trong chuỗi hợp thành, $C(x, -1)$ đếm gì?
:::
