---
title: "Đồng dư thức và nghiệm"
source: content/T5-local-fields/03-hensels-lemma/06-lhen-congruences.md
source_hash: "624efed7"
translator: agent
reviewed_by: ""
---

Trong mục này, $K$ là một [[local-field|trường địa phương]] với phần tử đơn trị hóa $\pi$ và với $q$ phần tử trong trường thặng dư $k$. Ta so sánh các nghiệm trong $\mathcal{O}$ của các đa thức với các nghiệm của chúng modulo các lũy thừa $\pi^m$. Đối với $\mathbb{Z}_p$, đây là quan hệ giữa các nghiệm $p$-adic và các đồng dư thức.

::: definition def:lhen-primitive (Nghiệm nguyên thủy)
Một điểm $a = (a_1, \dots, a_n) \in \mathcal{O}^n$ là nguyên thủy nếu $\max \lvert a_i \rvert = 1$, tức là nếu có một $a_i$ khả nghịch. Cho $f \in \mathcal{O}[x_1, \dots, x_n]$ là một dạng, tức là một đa thức thuần nhất có bậc ít nhất là $1$. Một **nghiệm nguyên thủy của một dạng** là một điểm nguyên thủy $a$ với $f(a) = 0$. Một nghiệm nguyên thủy modulo $\pi^m$ là một điểm nguyên thủy với $f(a) \equiv 0 \pmod{\pi^m}$.
:::

::: lean def:lhen-primitive
:::

Mọi nghiệm khác không của một dạng trong $K^n$ trở thành nguyên thủy sau khi chia cho một tọa độ có giá trị tuyệt đối lớn nhất.

::: proposition prop:lhen-compactness (Chỉ cần xét các đồng dư thức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ là một trường địa phương, và cho $f_1, f_2, \dots$ là hữu hạn hoặc vô hạn đa thức trong $\mathcal{O}[x_1, \dots, x_n]$.

1. Chúng có một nghiệm chung trong $\mathcal{O}^n$ khi và chỉ khi với mỗi $m \geq 1$, chúng có một nghiệm chung modulo $\pi^m$.
2. Nếu tất cả đều là dạng thì chúng có một nghiệm chung khác $0$ trong $K^n$ khi và chỉ khi với mỗi $m \geq 1$, chúng có một nghiệm nguyên thủy chung modulo $\pi^m$.
:::

::: proof
Trong cả hai phần, một chiều có được nhờ phép rút gọn. Với chiều kia, gọi $Z_m$ là tập tất cả $a \in \mathcal{O}^n$ với $f_i(a) \equiv 0 \pmod{\pi^m}$ với mọi $i$. Với mỗi $i$, điều kiện chỉ phụ thuộc vào $a$ modulo $\pi^m$, nên $Z_m$ là hợp của một số lớp trong hữu hạn lớp modulo $\pi^m$. Các lớp này đóng, nên $Z_m$ đóng. Ta có $Z_1 \supseteq Z_2 \supseteq \cdots$, và theo giả thiết không có $Z_m$ nào rỗng. Không gian $\mathcal{O}^n$ compact theo @thm:lcmp-locally-compact và @thm:tcpt-finite-product. Vậy giao của mọi $Z_m$ khác rỗng, và các điểm của giao này là các nghiệm chung.

Đối với phần 2, ta thay $\mathcal{O}^n$ bằng tập các điểm nguyên thủy. Tập này là phần bù của tập mở $\mathfrak{m}^n$, nên nó đóng và compact. Lập luận trên cho một nghiệm chung nguyên thủy.
:::

Mệnh đề không nói $m$ phải lớn đến mức nào. Theo chiều ngược lại, chỉ cần một nghiệm modulo $\pi$ nếu nghiệm đó trơn.

::: proposition prop:lhen-smooth (Nghiệm trơn nâng được) {lean="none: chứng minh cần bổ đề Hensel cho nhiều ẩn, mà Mathlib không có"}
Cho $K$ là một trường địa phương và $f \in \mathcal{O}[x_1, \dots, x_n]$. Ta gọi một nghiệm $a$ của $f$ modulo $\pi^m$ là trơn nếu $\partial f/\partial x_j(a) \not\equiv 0 \pmod \pi$ với một $j$ nào đó.

1. Mọi nghiệm trơn modulo $\pi$ là rút gọn của một nghiệm trong $\mathcal{O}^n$.
2. Trên mỗi nghiệm trơn modulo $\pi^m$ có đúng $q^{n - 1}$ nghiệm modulo $\pi^{m + 1}$, và chúng đều trơn. Vậy nếu $N$ là số nghiệm trơn modulo $\pi$ thì có $N q^{(n - 1)(m - 1)}$ nghiệm trơn modulo $\pi^m$.
:::

::: proof
1. Chọn $j$ sao cho đạo hàm tương ứng khác $0$ modulo $\pi$, và giữ cố định các tọa độ khác của một điểm nâng của $a$. Khi đó $f$ là một đa thức theo $x_j$ có một nghiệm đơn modulo $\pi$, và @prop:lhen-newton nâng nghiệm này.
2. Lấy $a \in \mathcal{O}^n$ đại diện cho nghiệm modulo $\pi^m$. Các điểm nằm trên nó là $a + \pi^mh$ với $h$ trong $\mathcal{O}^n$ modulo $\pi$. Vì $2m \geq m + 1$,
$$ f(a + \pi^mh) \equiv f(a) + \pi^m\sum_j \frac{\partial f}{\partial x_j}(a)\,h_j \pmod{\pi^{m + 1}} . $$ {#eq:lhen-smooth}
Ta viết $f(a) = \pi^mr$. Điều kiện là phương trình tuyến tính $\sum_j \partial f/\partial x_j(a)\,h_j \equiv -r \pmod \pi$ trên $k$. Phương trình này có một hệ số khác $0$, nên nó có $q^{n - 1}$ nghiệm. Các đạo hàm modulo $\pi$ không đổi, nên các nghiệm mới là trơn.
:::

Với $m = 1$, các nghiệm trơn là các điểm trơn của lược đồ $\bar f = 0$ trên $k$ theo nghĩa của hình học. Trên các điểm này, ánh xạ từ tập các nghiệm modulo $\pi^{m + 1}$ tới tập các nghiệm modulo $\pi^m$ ở đâu cũng có dạng như nhau.

::: example ex:lhen-cubic-curve (Một đường cong bậc ba modulo 5, 25 và 125)
Xét $f(x, y) = y^2 - x^3 - x - 1$ trên $\mathbb{Z}_5$. Modulo $5$, nó có $8$ nghiệm
$$ (0, \pm1) , \quad (2, \pm1) , \quad (3, \pm1) , \quad (4, \pm2) . $$
Tại tất cả các nghiệm này, $\partial f/\partial y = 2y \neq 0$, nên chúng đều trơn. Theo @prop:lhen-smooth, có $40$ nghiệm modulo $25$ và $200$ nghiệm modulo $125$. Trên $(0, 1)$, các nghiệm modulo $25$ là $(0, 1)$, $(5, 16)$, $(10, 6)$, $(15, 21)$, $(20, 11)$. Phương trình cho $(5s, 1 + 5t)$ là $2t \equiv s \pmod 5$, một đường thẳng trong hình vuông gồm tất cả $25$ điểm nâng (@fig:lhen-smooth).
:::

::: figure fig:lhen-smooth {fig=t5-lhen-smooth width=0.95}
Bên trái: $8$ nghiệm của $y^2 = x^3 + x + 1$ modulo $5$. Bên phải: $25$ điểm modulo $25$ nằm trên $(0, 1)$. Năm điểm được tô là các nghiệm modulo $25$, và chúng tạo thành một đường thẳng.
:::

::: example ex:lhen-node (Một điểm kỳ dị)
Các phương trình $y^2 = x^3 + x^2$ và $y^2 = x^3 + x^2 + 5$ trùng nhau modulo $5$. Ở đó chúng có $4$ nghiệm, gồm ba nghiệm trơn $(3, \pm1)$ và $(4, 0)$ và nghiệm kỳ dị $(0, 0)$. Trên $(0, 0)$, phương trình thứ nhất nhận tất cả $25$ điểm nâng làm nghiệm modulo $25$, và có $225$ nghiệm modulo $125$. Phương trình thứ hai không có nghiệm nào ở đó, vì với $x = 5s$ và $y = 5t$, hai vế sai khác nhau $5$ modulo $25$ (@fig:lhen-node). Trên một nghiệm kỳ dị, số điểm nâng phụ thuộc vào các chữ số tiếp theo của các hệ số. Ở đó, một nghiệm modulo $\pi$ không cho kết luận nào.
:::

::: figure fig:lhen-node {fig=t5-lhen-node width=0.95}
$25$ điểm modulo $25$ nằm trên nghiệm kỳ dị $(0, 0)$ modulo $5$, đối với hai phương trình có cùng rút gọn. Với $y^2 = x^3 + x^2$, tất cả đều là nghiệm modulo $25$. Với $y^2 = x^3 + x^2 + 5$, không có điểm nào là nghiệm. Quy tắc của @prop:lhen-smooth sẽ cho năm nghiệm.
:::

Làm thế nào để biết một phương trình đã cho có nghiệm trong $\mathcal{O}^n$ hay không? Với một phương trình $f = 0$, ta tìm nghiệm modulo $\pi, \pi^2, \dots$ Nếu với một $m$ nào đó không có nghiệm thì không có nghiệm nào trong $\mathcal{O}^n$. Nếu ta tìm được $a$ và $j$ với $\lvert f(a) \rvert < \lvert \partial f/\partial x_j(a) \rvert^2$ thì có một nghiệm. Một trong hai điều này xảy ra nếu $f$ không có nghiệm trong $\mathcal{O}^n$ hoặc có một nghiệm mà tại đó một đạo hàm khác $0$. Chương 12 làm điều này cho các dạng toàn phương, ở đó một vài chữ số là đủ.

::: pitfall pit:lhen-primitive-needed (Các nghiệm của một dạng modulo một lũy thừa)
Với một dạng bậc $d$, mọi điểm của $\pi^r\mathcal{O}^n$ là một nghiệm modulo $\pi^{dr}$. Vậy một dạng bậc $d \geq 2$ có nghiệm khác không modulo $\pi^m$ với mọi $m \geq 2$: lấy $r = m - 1$. Dạng $x^2 + y^2$ trên $\mathbb{Z}_3$ có nghiệm $(3, 3)$ modulo $9$, nhưng không có nghiệm nguyên thủy nào, và trong $\mathbb{Q}_3^2$ nó chỉ có nghiệm $(0, 0)$. Từ "nguyên thủy" trong @prop:lhen-compactness là cần thiết.
:::

::: check chk:lhen-congruences
1. $x^2 + y^2 - 1$ có bao nhiêu nghiệm modulo $3$, $9$ và $27$?
2. Chứng tỏ rằng $x^2 - 2y^2$ không có nghiệm nguyên thủy modulo $4$. Từ đó suy ra điều gì cho phương trình $x^2 = 2y^2$ trong $\mathbb{Q}_2$?
3. Phương trình $x^2 = 17$ có $4$ nghiệm modulo $16$. Vì sao không áp dụng được @prop:lhen-smooth?
:::
