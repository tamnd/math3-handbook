---
title: "Đếm đơn thức trên một mặt nón"
source: content/A7-commutative-algebra/09-hilbert-samuel/01-hsam-opening.md
source_hash: "45cd49e2"
translator: agent
reviewed_by: ""
---

Cho $k$ là một trường. Một dạng bậc $n$ là một đa thức mà mọi hạng tử đều có bậc $n$. Trong $k[x, y]$, các dạng bậc $n$ có cơ sở $x^n, x^{n - 1}y, \dots, y^n$, nên chúng tạo thành một không gian có số chiều $n + 1$. Với $r$ biến, số chiều là $\binom{n + r - 1}{r - 1}$. A6, @prop:talg-hilbert-series, gom các số này vào một chuỗi:
$$ \sum_{n \ge 0} \binom{n + r - 1}{r - 1} t^n = \frac{1}{(1 - t)^r} . $$ {#eq:hsam-free-series}
Số $r$ có thể đọc được ở hai chỗ. Chuỗi có một cực điểm cấp $r$ tại $t = 1$, và các hệ số tăng như một đa thức bậc $r - 1$.

## Các dạng trên mặt nón

Bây giờ ta thu hẹp các dạng theo $x, y, z$ lên mặt nón $xz = y^2$ của @fig:hsam-opening. Hai dạng trùng nhau ở đó, như các phần tử của vành $S = k[x, y, z]/(xz - y^2)$, khi chúng sai khác một bội của $xz - y^2$. Còn lại bao nhiêu dạng bậc $n$ độc lập?

Quan hệ $y^2 = xz$ khử mọi bình phương của $y$. Vậy mỗi lớp bậc $n$ là một tổ hợp của các đơn thức
$$ x^a z^b \ (a + b = n), \qquad x^a y z^b \ (a + b = n - 1) , $$ {#eq:hsam-cone-basis}
với số lượng lần lượt là $n + 1$ và $n$. Để thấy chúng độc lập, ta gửi $x \mapsto u^2$, $y \mapsto uv$, $z \mapsto v^2$. Phép gửi này tôn trọng quan hệ, nên nó xác định một đồng cấu vành $S \to k[u, v]$. Các đơn thức của @eq:hsam-cone-basis được gửi tới $u^{2a}v^{2b}$ và $u^{2a + 1}v^{2b + 1}$, tức là $2n + 1$ đơn thức khác nhau có bậc $2n$ theo $u, v$. Vậy các dạng bậc $n$ trên mặt nón có số chiều đúng bằng $2n + 1$, với mọi $n \ge 0$.

Sự tăng trưởng là tuyến tính, như với mặt phẳng, dù mặt nón có nhiều dạng hơn mặt phẳng ở mỗi bậc $n \ge 1$. Bậc của sự tăng trưởng nhìn thấy số chiều $2$ của mặt. Hệ số $2$ nhìn thấy một điều khác: phương trình có bậc $2$, và trên một trường đóng đại số, một đường thẳng tổng quát của không gian cắt mặt nón tại hai điểm.

## Kế hoạch

@sec:hsam-graded dựng các vành phân bậc, và gắn một vành như vậy với mỗi vành địa phương. @sec:hsam-hilbert chứng minh rằng các số đếm là đa thức với $n$ đủ lớn. @sec:hsam-samuel chuyển kết quả này sang một vành địa phương Noether $A$ qua độ dài của các thương $A/\mathfrak{m}^n$. @sec:hsam-three và @sec:hsam-dimension so sánh bậc tăng trưởng với các xích iđêan nguyên tố. Hai mục cuối nghiên cứu các phần tử cắt ra điểm đóng, và hệ số cao nhất.

Mọi vành đều giao hoán và có $1$. Ta viết $\ell(M)$ cho độ dài của một môđun, và $\ell_A(M)$ khi cần nêu tên vành $A$.

::: check chk:hsam-opening
1. Liệt kê các đơn thức của @eq:hsam-cone-basis với $n = 2$, cùng ảnh của chúng trong $k[u, v]$.
2. Có bao nhiêu dạng bậc $n$ độc lập trên mặt phẳng $z = 0$ trong không gian, và trên đường thẳng $y = z = 0$?
3. Hợp của hai đường thẳng $xy = 0$ trong mặt phẳng có vành $k[x, y]/(xy)$. Đếm các dạng bậc $n$ của nó.
:::
