---
title: Phép dựng gán nhãn
source: content/D2-combinatorics/08-labelled-structures/02-lbl-constructions.md
source_hash: "f6fcfd82"
translator: agent
reviewed_by: ""
---

Tích của Chương 7 đặt hai đối tượng cạnh nhau. Với các đối tượng gán nhãn, điều này cho một đối tượng có hai nhãn 1, hai nhãn 2 và cứ thế, không phải là một đối tượng trên $[n]$. Thay vào đó, tích gán nhãn chia các nhãn cho các phần, và D1 đã tìm ra phép toán của nó trên các chuỗi. Mục này định nghĩa nó và dựng các dãy, tập hợp và chu trình từ nó.

## Tích gán nhãn

::: definition def:lbl-labelled-product (Tích gán nhãn) {lean="none: thư viện này chỉ có dãy đếm của tích có nhãn, chưa có lớp các cặp"}
Cho $\mathcal{A}$ và $\mathcal{B}$ là các lớp gán nhãn, và cho $\alpha \in \mathcal{A}_k$ và $\beta \in \mathcal{B}_m$. Một tích gán nhãn của $\alpha$ và $\beta$ là một cặp $(\iota_S(\alpha), \iota_T(\beta))$, trong đó $S$ và $T$ chia $[k + m]$ thành hai tập với $\lvert S \rvert = k$ và $\lvert T \rvert = m$. **Tích gán nhãn** $\mathcal{A} \star \mathcal{B}$ là lớp mọi tích gán nhãn của các đối tượng của $\mathcal{A}$ và $\mathcal{B}$, với kích thước $k + m$.
:::

Một tích gán nhãn của $\alpha$ và $\beta$ là một đối tượng trên $[k + m]$, nên $\mathcal{A} \star \mathcal{B}$ là một lớp gán nhãn. @fig:lbl-relabel cho thấy một trong các tích của một hoán vị vòng cỡ 3 và một cạnh cỡ 2.

::: figure fig:lbl-relabel {fig=d2-lbl-relabel width=0.9}
Một tích gán nhãn. Bên trái, một chu trình trên $[3]$ và một cạnh trên $[2]$, mỗi cái một màu riêng. Các nhãn $\{2, 4, 5\}$ thuộc về chu trình và $\{1, 3\}$ thuộc về cạnh, với thứ tự được giữ trong mỗi phần. Bên phải là tích, một đối tượng trên $[5]$. 9 cách khác để chọn tập của chu trình cho 9 tích còn lại.
:::

::: theorem thm:lbl-product (Tích gán nhãn)
Cho $\mathcal{A}$ và $\mathcal{B}$ là các lớp gán nhãn. Khi đó $\mathcal{A} \star \mathcal{B}$ có hàm sinh mũ $A(x) B(x)$. Dãy đếm của nó là
$$ c_n = \sum_{k=0}^{n} \binom{n}{k} a_k b_{n-k} . $$ {#eq:lbl-product}
:::

::: proof
Một tích gán nhãn xác định $S$, là tập các nhãn của phần thứ nhất của nó, và nó xác định $\alpha$ và $\beta$, là các phép rút gọn của hai phần của nó. Vậy các bộ ba $(\alpha, \beta, S)$ khác nhau cho các tích khác nhau. Với $\lvert \alpha \rvert = k$ và $\lvert \beta \rvert = n - k$ có $\binom{n}{k}$ cách chọn $S$, và điều này cho @eq:lbl-product. Theo @prop:gf-binomial-convolution, dãy $c_n$ có hàm sinh mũ $A(x) B(x)$.
:::

::: lean thm:lbl-product
:::

Tích có tính kết hợp sai khác đẳng cấu. Một tích của $k$ đối tượng chia các nhãn thành $k$ tập theo một thứ tự cố định, và tích của $k$ lớp có chuỗi $A_1(x) \cdots A_k(x)$. Tích với $\mathcal{U}$, lớp các bình, thêm một tập nhãn không mang cấu trúc nào. Chẳng hạn, một hoán vị là một hoán vị không điểm bất động của một tập nhãn nào đó cùng với một bình các điểm bất động, nên $\mathcal{P} \cong \mathcal{D} \star \mathcal{U}$. Đây là phương trình $1/(1 - x) = D(x) \exp x$ mà D1 đã dùng cho các hoán vị không điểm bất động.

## Dãy

Cho $\mathcal{A}$ là một lớp gán nhãn với $a_0 = 0$. Lớp $\operatorname{SEQ}_k(\mathcal{A})$ là tích $\mathcal{A} \star \dots \star \mathcal{A}$ với $k$ thừa số, và $\operatorname{SEQ}(\mathcal{A})$ là tổng của các lớp này trên mọi $k \ge 0$. Theo @thm:lbl-product, chuỗi của nó là $\sum_k A(x)^k = 1/(1 - A(x))$, như với các dãy không gán nhãn. Điều kiện $a_0 = 0$ làm cho tổng hữu hạn ở mỗi kích thước, như trong @thm:smb-sequence.

Các hoán vị theo ký hiệu một dòng là các dãy nguyên tử. Thật vậy, $\operatorname{SEQ}_n(\mathcal{Z})$ có một đối tượng cho mỗi cách đặt các nhãn $1, \dots, n$ lên $n$ nguyên tử thành một hàng, và $1/(1 - x)$ là chuỗi của $\mathcal{P}$. Các bình khác rỗng $\mathcal{U}_{\ge 1}$ có chuỗi $\exp x - 1$, và $\operatorname{SEQ}(\mathcal{U}_{\ge 1})$ là lớp các phân hoạch tập hợp có thứ tự, các phân hoạch của $[n]$ thành các khối theo một thứ tự cho trước. Chuỗi của chúng là
$$ \frac{1}{1 - (\exp x - 1)} = \frac{1}{2 - \exp x} , $$ {#eq:lbl-fubini}
với các số đếm $1, 1, 3, 13, 75, 541$ với $n \le 5$. Chúng là các [số Fubini]{.idx}, các tổng theo $k$ của các số toàn ánh $\operatorname{Sur}(n, k)$ của D1.

## Tập hợp và chu trình

Các đối tượng của $\operatorname{SEQ}_k(\mathcal{A})$ có một phần thứ nhất, một phần thứ hai và cứ thế. Nhiều cấu trúc có các phần không có thứ tự, như các chu trình của một hoán vị hay các khối của một phân hoạch tập hợp.

::: definition def:lbl-set-construction (Tập hợp và chu trình gán nhãn) {lean="none: thư viện này chỉ có các dãy đếm của phép dựng tập hợp và chu trình, chưa có các lớp đối tượng"}
Cho $\mathcal{A}$ là một lớp gán nhãn với $a_0 = 0$, và cho $k \ge 0$. Một đối tượng $(\gamma_1, \dots, \gamma_k)$ của $\operatorname{SEQ}_k(\mathcal{A})$ có các phần $\gamma_1, \dots, \gamma_k$.

1. Lớp $\operatorname{SET}_k(\mathcal{A})$ có các tập $\{\gamma_1, \dots, \gamma_k\}$ gồm các phần của các đối tượng này. **Phép dựng tập hợp** $\operatorname{SET}(\mathcal{A})$ là tổng của các lớp này trên $k \ge 0$.
2. Với $k \ge 1$, lớp $\operatorname{CYC}_k(\mathcal{A})$ có các đối tượng của $\operatorname{SEQ}_k(\mathcal{A})$ sai khác phép quay, sao cho $(\gamma_1, \dots, \gamma_k)$ và $(\gamma_{j+1}, \dots, \gamma_k, \gamma_1, \dots, \gamma_j)$ cho cùng một chu trình. **Phép dựng chu trình gán nhãn** $\operatorname{CYC}(\mathcal{A})$ là tổng của các lớp này trên $k \ge 1$.
:::

Các phần của một đối tượng gán nhãn có các tập nhãn không giao nhau, và mỗi phần khác rỗng vì $a_0 = 0$. Vậy các phần là $k$ đối tượng khác nhau. Đây là điều đứng sau định lý tiếp theo, và nó không đúng với các đối tượng không gán nhãn, nơi hai phần có thể bằng nhau.

::: theorem thm:lbl-set-cycle (Tập hợp và chu trình) {lean="none: needs `exp` and `log` of power series under `subst` (no `log` in Mathlib)"}
Cho $\mathcal{A}$ là một lớp gán nhãn với $a_0 = 0$. Khi đó
$$ \operatorname{SET}_k(\mathcal{A})(x) = \frac{A(x)^k}{k!} , \qquad \operatorname{CYC}_k(\mathcal{A})(x) = \frac{A(x)^k}{k} , $$
và do đó
$$ \operatorname{SET}(\mathcal{A})(x) = \exp A(x) , \qquad \operatorname{CYC}(\mathcal{A})(x) = \log \frac{1}{1 - A(x)} . $$ {#eq:lbl-set-cycle}
:::

::: proof
Cho $\{\gamma_1, \dots, \gamma_k\}$ là một đối tượng của $\operatorname{SET}_k(\mathcal{A})$. Các phần của nó là $k$ đối tượng khác nhau, nên đúng $k!$ dãy của $\operatorname{SEQ}_k(\mathcal{A})$ cho nó, mỗi dãy ứng với một thứ tự của các phần. Mọi dãy này có cùng kích thước. Vậy ở mỗi kích thước, số đối tượng của $\operatorname{SET}_k(\mathcal{A})$ bằng $1/k!$ lần số đối tượng của $\operatorname{SEQ}_k(\mathcal{A})$, và chuỗi của nó là $A(x)^k/k!$.

Với một chu trình, một phép quay $j$ vị trí với $0 < j < k$ chuyển phần $\gamma_1$ đến một vị trí khác. Dãy mới có một phần khác ở vị trí đầu, nên nó là một dãy khác. Vậy đúng $k$ dãy cho mỗi chu trình, và $\operatorname{CYC}_k(\mathcal{A})$ có chuỗi $A(x)^k/k$. Các tổng theo $k$ là các chuỗi @eq:smb-exp-log với $A(x)$ thay cho $A$.
:::

@fig:lbl-dictionary đặt các phép dựng gán nhãn cạnh các phép dựng không gán nhãn của Chương 7. Tổng và dãy có cùng phép toán ở cả hai cột. Đa tập và vòng của Chương 7 cần các chuỗi $B(x^k)$ cho các đối tượng lặp lại. Trong cột gán nhãn không có đối tượng nào lặp lại, và chỉ còn lại số hạng với $k = 1$.

::: figure fig:lbl-dictionary {fig=d2-lbl-dictionary width=1.0}
Hai từ điển cạnh nhau. Mỗi hàng gọi tên một phép dựng, với phép toán trên các hàm sinh thường ở cột không gán nhãn và phép toán trên các hàm sinh mũ ở cột gán nhãn. Các phép toán gán nhãn là các số hạng với $k = 1$ của các phép toán không gán nhãn, được tô màu ở cả hai cột.
:::

## Các ví dụ đầu tiên

Từ điển cho các chuỗi của các lớp của @sec:lbl-classes từ nguyên tử.

1. Một bình cỡ $n$ là một tập $n$ nguyên tử, nên $\mathcal{U} = \operatorname{SET}(\mathcal{Z})$ và $U(x) = \exp x$.
2. Một hoán vị vòng là một chu trình các nguyên tử, nên $\mathcal{K} = \operatorname{CYC}(\mathcal{Z})$ và $K(x) = \log \frac{1}{1 - x}$.
3. Một hoán vị là tập các chu trình của nó, theo [[cycle-decomposition|phân tích chu trình]] và tính duy nhất của nó (@thm:cycle-decomposition-unique). Vậy $\mathcal{P} \cong \operatorname{SET}(\operatorname{CYC}(\mathcal{Z}))$, và $\exp \log \frac{1}{1 - x} = \frac{1}{1 - x}$ theo @lem:smb-exp-log.
4. Một phân hoạch tập hợp là một tập các bình khác rỗng, các khối của nó. Vậy $\mathcal{S} = \operatorname{SET}(\mathcal{U}_{\ge 1})$, và
$$ \sum_{n \ge 0} B_n \frac{x^n}{n!} = \exp \bigl( \exp x - 1 \bigr) . $$ {#eq:lbl-bell-egf}

Chuỗi @eq:lbl-bell-egf là tổng mà @exr:gf-bell-egf của D1 đã tìm từng số hạng một, giờ trên một dòng. Đạo hàm của nó là $\exp x \exp(\exp x - 1)$, theo phần 2 của @lem:smb-exp-log, và các hệ số cho hệ thức truy hồi $B_{n+1} = \sum_k \binom{n}{k} B_k$ của D1.

::: check chk:lbl-constructions
1. $\mathcal{Z} \star \mathcal{K}$ có bao nhiêu đối tượng cỡ 5, và chúng là gì?
2. Dùng @eq:lbl-fubini để tính số phân hoạch tập hợp có thứ tự của $[4]$, và kiểm tra nó bằng $\sum_k \operatorname{Sur}(4, k)$.
3. Mô tả các hoán vị có đúng 2 chu trình bằng một phép dựng, và tìm số của chúng với $n = 4$.
:::
