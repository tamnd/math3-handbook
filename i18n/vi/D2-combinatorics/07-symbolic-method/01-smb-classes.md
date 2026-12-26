---
title: Lớp tổ hợp
source: content/D2-combinatorics/07-symbolic-method/01-smb-classes.md
source_hash: "f66c25ca"
translator: agent
reviewed_by: ""
---

Các đối tượng của một phép đếm đi kèm một kích thước: số nút của một cây, độ dài của một từ, tổng của một phân hoạch. Mục này cố định ngôn ngữ cho những họ như vậy. Sau đó nó cho hai phép dựng đầu tiên, tổng và tích, và quy tắc biến chúng thành tổng và tích của các hàm sinh.

## Lớp và hàm sinh của chúng

::: definition def:smb-class (Lớp tổ hợp)
Một **lớp tổ hợp** là một tập $\mathcal{A}$ cùng một hàm kích thước $\alpha \mapsto \lvert \alpha \rvert$ từ $\mathcal{A}$ vào các số nguyên $n \ge 0$ sao cho mỗi tập $\mathcal{A}_n = \{ \alpha \in \mathcal{A} : \lvert \alpha \rvert = n \}$ là hữu hạn. Dãy đếm của nó là $a_n = \lvert \mathcal{A}_n \rvert$, và hàm sinh của nó là
$$ A(x) = \sum_{\alpha \in \mathcal{A}} x^{\lvert \alpha \rvert} = \sum_{n \ge 0} a_n x^n . $$ {#eq:smb-class-gf}
:::

::: lean def:smb-class
:::

Hai tổng trong @eq:smb-class-gf bằng nhau vì các đối tượng cỡ $n$ cho $a_n$ số hạng $x^n$. Tổng thứ nhất là góc nhìn của chương này: một hàm sinh là một tổng trên các đối tượng, và một phép toán trên các đối tượng trở thành một phép toán trên các tổng. Hai lớp là đẳng cấu, viết $\mathcal{A} \cong \mathcal{B}$, nếu có một song ánh giữa chúng giữ nguyên kích thước. Các lớp đẳng cấu có cùng dãy đếm, nên khi đếm ta có thể thay một lớp bằng một lớp đẳng cấu với nó.

Hai lớp nhỏ là các viên gạch xây dựng. Lớp trung hòa $\mathcal{E}$ có một đối tượng cỡ 0, nên $E(x) = 1$. Lớp nguyên tử $\mathcal{Z}$ có một đối tượng cỡ 1, gọi là một nguyên tử, nên $Z(x) = x$. Một nguyên tử có thể là một nút của một cây, một chữ cái của một từ hay một đơn vị của một số nguyên. Ta vẽ các nguyên tử thành các chấm hay các hộp.

## Tổng và tích

::: definition def:smb-sum-product (Tổng và tích của các lớp)
Cho $\mathcal{A}$ và $\mathcal{B}$ là các lớp.

1. Tổng $\mathcal{A} + \mathcal{B}$ là hợp của một bản sao của $\mathcal{A}$ và một bản sao của $\mathcal{B}$ không giao nhau, mỗi đối tượng giữ kích thước cũ của nó. Ta có thể lấy các bản sao $\{1\} \times \mathcal{A}$ và $\{2\} \times \mathcal{B}$.
2. Tích $\mathcal{A} \times \mathcal{B}$ là tập các cặp $(\alpha, \beta)$ với $\alpha \in \mathcal{A}$ và $\beta \in \mathcal{B}$, với kích thước $\lvert (\alpha, \beta) \rvert = \lvert \alpha \rvert + \lvert \beta \rvert$.
:::

::: lean def:smb-sum-product
:::

Các bản sao trong tổng có ý nghĩa khi các lớp có chung đối tượng. Chẳng hạn $\mathcal{Z} + \mathcal{Z}$ có hai đối tượng cỡ 1, và ta có thể đọc nó là bảng chữ cái $\{0, 1\}$. @fig:smb-sum-product vẽ một tích.

::: figure fig:smb-sum-product {fig=d2-smb-sum-product width=0.9}
Một tích của hai lớp. Lớp $\mathcal{A}$ có một đối tượng cỡ 1 và hai đối tượng cỡ 2, tô một màu, và $\mathcal{B}$ có một đối tượng cỡ 1 và một đối tượng cỡ 3, tô một màu khác. Lưới cho thấy mọi cặp, mỗi cặp với kích thước $\lvert \alpha \rvert + \lvert \beta \rvert$ của nó, và các cặp cỡ 4 được đóng khung.
:::

::: theorem thm:smb-sum-product (Tổng và tích) {lean="none: thư viện này chỉ có phát biểu cho các lớp có hữu hạn đối tượng, chưa có cho mọi lớp"}
Cho $\mathcal{A}$ và $\mathcal{B}$ là các lớp có hàm sinh $A(x)$ và $B(x)$. Khi đó $\mathcal{A} + \mathcal{B}$ và $\mathcal{A} \times \mathcal{B}$ là các lớp, và hàm sinh của chúng là $A(x) + B(x)$ và $A(x) B(x)$.
:::

::: proof
Một đối tượng cỡ $n$ của tổng là một đối tượng cỡ $n$ của một trong hai bản sao, nên có $a_n + b_n$ đối tượng như vậy, một số hữu hạn. Một cặp cỡ $n$ là một cặp đối tượng có các cỡ $k$ và $n - k$ với một $0 \le k \le n$ nào đó, nên có $\sum_{k=0}^{n} a_k b_{n-k}$ cặp như vậy. Đây là hệ số của $x^n$ trong $A(x) B(x)$, theo quy tắc tích @eq:gf-convolution. Trong ngôn ngữ của @eq:smb-class-gf,
$$ \sum_{(\alpha, \beta)} x^{\lvert \alpha \rvert + \lvert \beta \rvert} = \sum_{\alpha} x^{\lvert \alpha \rvert} \sum_{\beta} x^{\lvert \beta \rvert} = A(x) B(x) . $$
:::

Trong lưới của @fig:smb-sum-product, $A(x) = x + 2x^2$ và $B(x) = x + x^3$, nên $A(x) B(x) = x^2 + 2x^3 + x^4 + 2x^5$, và lưới có đúng một cặp cỡ 4.

Một phép dựng tạo ra một lớp mới từ các lớp đã cho. Ta gọi nó là một **phép dựng chấp nhận được** nếu dãy đếm của lớp mới chỉ phụ thuộc vào các dãy đếm của các lớp đã cho. Theo @thm:smb-sum-product, tổng và tích là chấp nhận được, và các phép toán trên hàm sinh là tổng và tích. Các phép dựng chấp nhận được là nền tảng của [phương pháp ký hiệu]{.idx}. Để đếm một lớp, hãy mô tả nó bằng các phép dựng chấp nhận được từ $\mathcal{E}$ và $\mathcal{Z}$, rồi áp dụng phép toán của mỗi phép dựng lên các hàm sinh. Các mục tiếp theo lần lượt thêm các phép dựng của @fig:smb-opening.

## Các từ có độ dài cố định

Các từ độ dài $k$ trên một bảng chữ cái gồm $m$ chữ cái tạo thành tích $(\mathcal{Z} + \dots + \mathcal{Z})^k$ với $m$ số hạng trong tổng, nên hàm sinh của chúng là $(mx)^k$. Đây là quy tắc nhân của D1. Tương tự, các cặp gồm một cây nhị phân và một từ độ dài 2 trên $\{0, 1\}$ có hàm sinh $4x^2 C(x)$, trong đó $C(x)$ là chuỗi của các số Catalan. Tích hữu ích cho các đối tượng có một số phần cố định. Mục tiếp theo cho phép số phần bất kỳ.

::: check chk:smb-classes
1. Lớp $\mathcal{A}$ có các đối tượng cỡ $n$ là các tập con của $[n]$, với mỗi $n \ge 0$. $A(x)$ là gì?
2. Tìm số đối tượng cỡ 5 trong $\mathcal{A} \times \mathcal{A}$ với lớp của phần 1.
3. Tập tất cả các từ hữu hạn trên $\{0, 1\}$, với kích thước 1 cho mỗi từ, có phải là một lớp tổ hợp không?
:::
