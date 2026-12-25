---
title: "Hầu bất biến, nhưng không bất biến"
source: content/G17-geometric-group-theory/08-property-t/01-kazh-opening.md
source_hash: "cfb84de4"
translator: agent
reviewed_by: ""
---

Cho $\mathbb{Z}$ tác động lên không gian Hilbert $\ell^2(\mathbb{Z})$ bằng các phép tịnh tiến: $k$ biến $f$ thành hàm $\pi(k)f$ với $(\pi(k)f)(x) = f(x - k)$. Một hàm được mọi phép tịnh tiến giữ cố định là hàm hằng. Một hàm hằng với $\sum |f(x)|^2 < \infty$ là $0$. Vậy không hàm nào bất biến, trừ hàm $0$.

Nhưng có những hàm hầu bất biến. Với $n \geq 1$, cho $f_n$ có giá trị $\frac{1}{\sqrt n}$ tại $0, 1, \dots, n - 1$ và giá trị $0$ tại các điểm khác. Khi đó $\|f_n\| = 1$. Với $0 \leq k \leq n$, các hàm $f_n$ và $\pi(k)f_n$ khác nhau tại $2k$ điểm (@fig:kazh-opening), nên
$$ \| \pi(k)f_n - f_n \|^2 = \frac{2k}{n} . $$ {#eq:kazh-shift}
Với mỗi tập hữu hạn các phép tịnh tiến và mỗi $\varepsilon > 0$, ta tìm được một $n$ sao cho mọi phép tịnh tiến này dịch chuyển $f_n$ một khoảng nhỏ hơn $\varepsilon$.

Một nhóm hữu hạn thì khác. Cho $G$ có $m$ phần tử, và giả sử mỗi $g \in G$ dịch chuyển một vectơ $v$ có độ dài $1$ một khoảng nhỏ hơn $1$. Trung bình cộng $\bar v = \frac1m \sum_g \pi(g)v$ được nhóm giữ cố định. Khoảng cách từ nó đến $v$ nhỏ hơn $1$, nên nó khác $0$. Ở đây, một vectơ hầu bất biến có một vectơ bất biến ở gần nó.

Với những nhóm vô hạn nào thì một vectơ hầu bất biến luôn có một lý do như vậy? Câu hỏi này nói về mọi tác động của nhóm lên các không gian Hilbert cùng một lúc. Vậy không hiển nhiên rằng một nhóm vô hạn có thể có tính chất này. Kazhdan định nghĩa nó vào năm 1967 [@kazhdan1967].

Trước hết, ta rút ra các hệ quả của tính chất này. Một nhóm như vậy là hữu hạn sinh, và nó giữ cố định một điểm mỗi khi nó tác động lên một không gian Hilbert hoặc lên một cây. Sau đó ta chứng minh tính chất này theo ba cách. Cách thứ nhất dùng các trị riêng của một đồ thị hữu hạn, cách thứ hai dùng chuyển động của các độ đo trên một xuyến. Cách thứ ba dùng một phương trình trong vành nhóm mà một máy tính có thể tìm ra.

::: check chk:kazh-opening
1. Với những $n$ nào thì mỗi phép tịnh tiến theo $1$, $2$ và $3$ dịch chuyển $f_n$ một khoảng nhỏ hơn $\frac{1}{10}$?
2. Cho $\mathbb{Z}$ tác động lên $\mathbb{C}$ sao cho $1$ tác động như phép nhân với $i$. Phần tử $1$ dịch chuyển một số $v$ bao xa? Những phần tử nào của $\mathbb{Z}$ giữ cố định $v$?
3. Trong lập luận cho một nhóm hữu hạn, ta dùng tính hữu hạn của nhóm ở đâu?
:::
