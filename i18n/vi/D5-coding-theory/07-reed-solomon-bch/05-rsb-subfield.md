---
title: "Mã con trên trường con và vết"
source: content/D5-coding-theory/07-reed-solomon-bch/05-rsb-subfield.md
source_hash: "5135a6bf"
translator: agent
reviewed_by: ""
---

Một mã Reed-Solomon cần nhiều chữ cái. Với một kênh nhị phân, ta có thể chỉ lấy các từ mã có mọi chữ cái là 0 hoặc 1.

## Từ trên trường nhỏ

::: definition def:rsb-subfield-subcode (Mã con trên trường con)
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_{q^m}$. **Mã con trên trường con** của nó trên $\mathbb{F}_q$ là
$$ C|_{\mathbb{F}_q} = C \cap \mathbb{F}_q^n . $$
:::

::: lean def:rsb-subfield-subcode
:::

Đây là một mã tuyến tính trên $\mathbb{F}_q$. Nếu nó khác $\{0\}$ thì khoảng cách tối thiểu của nó ít nhất bằng khoảng cách tối thiểu của $C$. Mã này lớn đến đâu?

::: proposition prop:rsb-subfield-dimension (Số chiều của một mã con trên trường con) {lean="none: chứng minh cần một ma trận kiểm tra được khai triển trên trường con, và một cận của hạng trên hai trường; chứng minh dài"}
Cho $C$ là một mã $[n, k]$ trên $\mathbb{F}_{q^m}$. Khi đó
$$ n - m(n - k) \le \dim_{\mathbb{F}_q} C|_{\mathbb{F}_q} \le k . $$ {#eq:rsb-subfield-dimension}
:::

::: proof
Cho $H$ là một ma trận kiểm tra của $C$ với $n - k$ hàng, và cho $\beta_1, \dots, \beta_m$ là một cơ sở của $\mathbb{F}_{q^m}$ trên $\mathbb{F}_q$. Viết một hàng của $H$ thành $\sum_s \beta_s h^{(s)}$ với $h^{(s)} \in \mathbb{F}_q^n$. Với $x \in \mathbb{F}_q^n$, tích của hàng này với $x$ là $\sum_s (h^{(s)} \cdot x) \beta_s$. Tích này bằng 0 đúng khi cả $m$ phương trình $h^{(s)} \cdot x = 0$ đều thỏa mãn. Vậy $C|_{\mathbb{F}_q}$ được cho bởi $m(n - k)$ phương trình tuyến tính trên $\mathbb{F}_q$, và số chiều của nó ít nhất là $n - m(n - k)$.

Với cận trên, hãy lấy các từ trong $\mathbb{F}_q^n$ độc lập trên $\mathbb{F}_q$. Ma trận có các từ đó làm hàng có một ma trận con vuông cỡ đầy đủ với định thức khác không, và định thức này không đổi trong trường lớn hơn. Vậy các từ đó độc lập trong $C$, và có nhiều nhất $k$ từ như vậy.
:::

::: proposition prop:rsb-bch-subfield (Mã BCH nằm trong mã Reed-Solomon) {lean="none: dựa trên thm:rsb-cyclic-rs"}
Cho $n = q^m - 1 \ge 2$, cho $\alpha$ sinh ra $\mathbb{F}_{q^m}^\times$, và cho $2 \le \delta \le n$. Mã BCH độ dài $n$ trên $\mathbb{F}_q$ với khoảng cách thiết kế $\delta$ là mã con trên trường con của $\operatorname{RS}_{q^m}[n, n - \delta + 1]$ với các điểm $1, \alpha, \dots, \alpha^{n-1}$.
:::

::: proof
Cho $c \in \mathbb{F}_q^n$. Theo @thm:rsb-cyclic-rs và @thm:cycc-zeros, $c$ thuộc mã Reed-Solomon đúng khi $c(\alpha^j) = 0$ với $j = 1, \dots, \delta - 1$. Theo @prop:ffc-conjugate-spectrum, $C_{qj} = C_j^q$ với phép biến đổi của một từ trên $\mathbb{F}_q$. Vậy khi đó $c(\alpha^j) = 0$ với mọi $j$ thuộc các lớp kề $K_1, \dots, K_{\delta - 1}$. Điều này nói rằng $c$ thuộc mã BCH. Chiều ngược lại là rõ ràng, vì các lớp kề này chứa $1, \dots, \delta - 1$.
:::

@fig:rsb-subfield so sánh hai số chiều với độ dài 15.

::: figure fig:rsb-subfield {fig=d5-rsb-subfield width=1}
Các từ nhị phân bên trong $\operatorname{RS}_{16}[15, k]$. Với mỗi $k$, cột sáng là số chiều $k$ trên $\mathbb{F}_{16}$, và cột tối là số chiều của mã con nhị phân trên $\mathbb{F}_2$.
:::

Với $k = 11$, ta có $\delta = 5$, và mã con nhị phân là mã $[15, 7, 5]$. Ở đó cận $n - m(n - k) = 15 - 16$ không nói gì. Các không điểm liên hợp làm cho các mã BCH lớn hơn mức mà cận tổng quát cho thấy.

## Vết của mã đối ngẫu

Với một từ $y = (y_1, \dots, y_n)$ trên $\mathbb{F}_{q^m}$, đặt $\operatorname{Tr}(y) = (\operatorname{Tr}(y_1), \dots, \operatorname{Tr}(y_n))$, với vết từ $\mathbb{F}_{q^m}$ xuống $\mathbb{F}_q$ của @eq:ffc-trace. Với một mã tuyến tính $D$ trên $\mathbb{F}_{q^m}$, tập $\operatorname{Tr}(D) = \{\operatorname{Tr}(y) : y \in D\}$ là một mã tuyến tính trên $\mathbb{F}_q$.

::: theorem thm:rsb-delsarte (Định lý Delsarte) {lean="none: chứng minh cần dạng vết giữa hai trường và một lập luận với không gian đối ngẫu trên cả hai trường; chứng minh dài"}
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_{q^m}$. Khi đó
$$ \bigl( C|_{\mathbb{F}_q} \bigr)^{\perp} = \operatorname{Tr}(C^{\perp}) . $$ {#eq:rsb-delsarte}
Mã đối ngẫu ở vế trái được lấy trong $\mathbb{F}_q^n$, còn mã đối ngẫu ở vế phải được lấy trong $\mathbb{F}_{q^m}^n$.
:::

::: proof
Ta chứng minh rằng mã đối ngẫu của $\operatorname{Tr}(C^{\perp})$ trong $\mathbb{F}_q^n$ là $C|_{\mathbb{F}_q}$. Khẳng định suy ra bằng cách lấy đối ngẫu (@prop:lcod-double-dual).

Với $x \in \mathbb{F}_q^n$ và $y \in \mathbb{F}_{q^m}^n$, vết là $\mathbb{F}_q$-tuyến tính, nên
$$ x \cdot \operatorname{Tr}(y) = \sum_i x_i \operatorname{Tr}(y_i) = \operatorname{Tr}(x \cdot y) . $$ {#eq:rsb-trace-dot}
Nếu $x \in C|_{\mathbb{F}_q}$ và $y \in C^{\perp}$ thì vế phải bằng $\operatorname{Tr}(0) = 0$. Vậy $x$ trực giao với $\operatorname{Tr}(C^{\perp})$.

Ngược lại, cho $x \in \mathbb{F}_q^n$ trực giao với $\operatorname{Tr}(C^{\perp})$, và cho $y \in C^{\perp}$. Với mỗi $\lambda \in \mathbb{F}_{q^m}$, từ $\lambda y$ cũng thuộc $C^{\perp}$. Vậy $\operatorname{Tr}(\lambda (x \cdot y)) = 0$ với mọi $\lambda$. Theo @thm:ffc-trace-functionals, chỉ có $a = 0$ cho phiếm hàm $\lambda \mapsto \operatorname{Tr}(a \lambda) = 0$. Vậy $x \cdot y = 0$. Điều này đúng với mọi $y \in C^{\perp}$, nên $x \in (C^{\perp})^{\perp} = C$.
:::

::: example ex:rsb-trace-dual (Mã đối ngẫu của mã sửa hai lỗi)
Cho $C = \operatorname{RS}_{32}[31, 27]$ với các điểm $\alpha^0, \dots, \alpha^{30}$. Theo @thm:rsb-cyclic-rs, ma trận kiểm tra của nó có các hàng $(\alpha^{ij})_i$ với $j = 1, 2, 3, 4$. Vậy mã đối ngẫu của mã $[31, 21, 5]$ gồm các từ có các chữ cái
$$ \operatorname{Tr}(a_1 X + a_2 X^2 + a_3 X^3 + a_4 X^4) \qquad (X = \alpha^i) . $$
Ta có $\operatorname{Tr}(z^2) = \operatorname{Tr}(z)$, và mọi phần tử đều là một bình phương. Vậy ta có thể chuyển $a_2 X^2$ và $a_4 X^4$ vào số hạng đầu. Các từ là $\operatorname{Tr}(aX + bX^3)$ với $a, b \in \mathbb{F}_{32}$. Có $2^{10}$ từ như vậy, đúng như số chiều $31 - 21 = 10$ đòi hỏi.
:::

## Mã alternant và mã Goppa

Một mã con trên trường con của một mã GRS được gọi là một mã alternant. Các điểm và các hệ số nhân của nó được chọn tự do, nên có nhiều mã như vậy hơn hẳn các mã BCH. Các mã Goppa là một phần của họ này. Ở đó một đa thức $G$ trên $\mathbb{F}_{q^m}$, không có nghiệm nào trong số các điểm $\alpha_i$, cho các hệ số nhân. Một từ $c \in \mathbb{F}_q^n$ thuộc mã Goppa khi tổng của các $c_i/(x - \alpha_i)$ bằng 0 modulo $G$. Chương 12 của [@macwilliams1977] nghiên cứu các mã này. Chúng dùng chung các phương pháp đa thức của Chương 8.

::: check chk:rsb-subfield
1. Cho $C$ là mã lặp độ dài $n$ trên $\mathbb{F}_{q^m}$. Tìm $C|_{\mathbb{F}_q}$ và $\operatorname{Tr}(C)$.
2. @prop:rsb-subfield-dimension cho cận nào đối với mã con nhị phân của $\operatorname{RS}_{16}[15, 13]$, và số chiều đúng là bao nhiêu?
3. Chứng minh của @thm:rsb-delsarte dùng ở đâu sự kiện $C^{\perp}$ đóng với phép nhân với mọi phần tử của $\mathbb{F}_{q^m}$?
:::
