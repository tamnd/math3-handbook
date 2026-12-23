---
title: "Phương trình hàm"
source: content/T3-analytic-number-theory/04-characters-l-functions/07-anch-functional.md
source_hash: "7a61d486"
translator: agent
reviewed_by: ""
---

Với $\zeta(s)$, quy tắc $\theta(\frac1t) = \sqrt t \, \theta(t)$ cho $\xi(s) = \xi(1 - s)$. Dưới đây ta định nghĩa một hàm L đầy đủ $\xi(s, \chi)$. Với đặc trưng modulo $5$ có $\chi(2) = i$ và $s = 0.3 + 2i$, thương của $\xi(s, \chi)$ và $\xi(1 - s, \bar\chi)$ là $0.85065 + 0.52573 i$. Giá trị tuyệt đối của nó là $1$, và nó bằng tổng Gauss của Mục 4.5 chia cho $i\sqrt5$. Bây giờ ta xem tổng Gauss xuất hiện ở đây như thế nào.

## Một hàm theta cho một đặc trưng

Với một đặc trưng lẻ, tổng $\sum \chi(n) e^{-\pi n^2 t}$ theo mọi số nguyên bằng $0$, vì các số hạng ứng với $n$ và $-n$ triệt tiêu. Một thừa số $n$ khắc phục được điều này. Trong các Mục 4.7 tới 4.9, chữ $a$ là *tính chẵn lẻ* của $\chi$: $a = 0$ nếu $\chi(-1) = 1$, và $a = 1$ nếu $\chi(-1) = -1$. Với một đặc trưng nguyên thủy $\chi$ modulo $q > 1$ và $t > 0$, đặt
$$ \theta(t, \chi) = \sum_{n \in \mathbb{Z}} n^a \chi(n) \, e^{-\pi n^2 t/q} , \qquad W(\chi) = \frac{g(\chi)}{i^a \sqrt q} . $$ {#eq:anch-theta}
Số $W(\chi)$ là **số gốc của đặc trưng** $\chi$.

::: lemma lem:anch-theta (Hàm theta của một đặc trưng)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$ với tính chẵn lẻ $a$. Khi đó với mọi $t > 0$
$$ \theta(t, \chi) = W(\chi) \, t^{-\frac12 - a} \, \theta\Big( \frac1t, \bar\chi \Big) , $$ {#eq:anch-theta-rule}
và $|W(\chi)| = 1$, $W(\chi) W(\bar\chi) = 1$.
:::

::: proof
Các khẳng định về $W$ là @eq:anch-gauss-size: $W(\chi) W(\bar\chi) = \frac{\chi(-1) q}{i^{2a} q} = 1$.

Để chứng minh quy tắc, viết $n = q(m + \frac rq)$ với $1 \le r \le q$. Khi đó
$$ \theta(t, \chi) = q^a \sum_{r = 1}^q \chi(r) \sum_{m \in \mathbb{Z}} \Big( m + \frac rq \Big)^a e^{-\pi (m + r/q)^2 \, qt} . $$
Theo @cor:anzf-theta-shift với $qt$ thay cho $t$ và độ tịnh tiến $\frac rq$, tổng bên trong là
$$ (-i)^a (qt)^{-\frac12 - a} \sum_{m \in \mathbb{Z}} m^a e^{-\pi m^2/(qt)} \, e\Big( \frac{mr}{q} \Big) . $$
Bây giờ lấy tổng theo $r$. Theo @eq:anch-gauss-shift, $\sum_r \chi(r) e(\frac{mr}{q}) = \bar\chi(m) g(\chi)$ với *mọi* số nguyên $m$. Điều này cần $\chi$ nguyên thủy. Các lũy thừa của $q$ và $i$ cho thừa số $W(\chi) \, t^{-\frac12 - a}$.
:::

## Phương trình

::: theorem thm:anch-functional-equation (Phương trình hàm)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$ với tính chẵn lẻ $a$. Hàm
$$ \xi(s, \chi) = \Big( \frac q\pi \Big)^{\frac{s + a}{2}} \Gamma\Big( \frac{s + a}{2} \Big) L(s, \chi) $$ {#eq:anch-xi}
thác triển thành một hàm nguyên, và với mọi $s$
$$ \xi(s, \chi) = W(\chi) \, \xi(1 - s, \bar\chi) . $$ {#eq:anch-functional-equation}
:::

::: proof
*Bước 1: một tích phân với $\sigma > 1$.* Phép đổi biến $v = \frac{\pi n^2 t}{q}$ cho, với $n \ge 1$,
$$ \int_0^\infty e^{-\pi n^2 t/q} \, t^{\frac{s + a}{2} - 1} \, dt = \Big( \frac q\pi \Big)^{\frac{s + a}{2}} \Gamma\Big( \frac{s + a}{2} \Big) \, n^{-s - a} . $$
Nhân với $n^a \chi(n)$ rồi lấy tổng theo $n \ge 1$. Phép tính tương tự với các giá trị tuyệt đối cho một kết quả hữu hạn, nên có thể đổi thứ tự tổng và tích phân. Trong $\theta(t, \chi)$, các số hạng ứng với $n$ và $-n$ bằng nhau, và số hạng ứng với $n = 0$ bằng $0$. Vậy $\xi(s, \chi) = \frac12 \int_0^\infty \theta(t, \chi) \, t^{\frac{s + a}{2} - 1} \, dt$.

*Bước 2: phần ở gần 0.* Trong tích phân trên $[0, 1]$, đặt $t = \frac1u$ và dùng @eq:anch-theta-rule tại $\frac1u$, tức là $\theta(\frac1u, \chi) = W(\chi) u^{\frac12 + a} \theta(u, \bar\chi)$. Số mũ của $u$ trở thành $\frac12 + a - \frac{s + a}{2} - 1 = \frac{1 - s + a}{2} - 1$. Do đó
$$ 2 \xi(s, \chi) = \int_1^\infty \Big( \theta(u, \chi) \, u^{\frac{s + a}{2} - 1} + W(\chi) \, \theta(u, \bar\chi) \, u^{\frac{1 - s + a}{2} - 1} \Big) du . $$ {#eq:anch-xi-integral}

*Bước 3: mọi $s$.* Với $u \ge 1$ ta có $|\theta(u, \chi)| \le C e^{-\pi u/q}$, trong đó hằng số $C$ phụ thuộc vào $q$. Vậy tích phân hội tụ với mọi $s$, đều địa phương. Theo @prop:cif-integral-holomorphic và @thm:cif-weierstrass, nó là một hàm nguyên, và nó thác triển $\xi(s, \chi)$.

*Bước 4: tính đối xứng.* Thay $s$ bằng $1 - s$ và $\chi$ bằng $\bar\chi$ trong @eq:anch-xi-integral. Tính chẵn lẻ không đổi. Hai số hạng dưới dấu tích phân trở thành $\theta(u, \bar\chi) u^{\frac{1 - s + a}{2} - 1}$ và $W(\bar\chi) \theta(u, \chi) u^{\frac{s + a}{2} - 1}$. Nhân với $W(\chi)$ và dùng $W(\chi) W(\bar\chi) = 1$.
:::

Ở đây không có cực điểm, vì $\chi(0) = 0$ loại bỏ số hạng $n = 0$, là số hạng tạo ra các cực điểm của $\zeta$.

::: corollary cor:anch-real-root-number (Đặc trưng thực)
Với mỗi biệt thức cơ bản $D$ ta có $W(\chi_D) = 1$, nên $\xi(s, \chi_D) = \xi(1 - s, \chi_D)$.
:::

::: proof
Theo @thm:anch-real-characters, tính chẵn lẻ là $0$ với $D > 0$ và là $1$ với $D < 0$. Theo @cor:anch-real-gauss, $g(\chi_D) = i^a \sqrt{|D|}$.
:::

Viết theo $L$, phương trình hàm là
$$ L(s, \chi) = W(\chi) \Big( \frac q\pi \Big)^{\frac12 - s} \frac{\Gamma\big( \frac{1 - s + a}{2} \big)}{\Gamma\big( \frac{s + a}{2} \big)} \, L(1 - s, \bar\chi) . $$ {#eq:anch-l-asymmetric}
Cho $a_0 < b_0$. Theo @cor:anzf-gamma-size, thừa số đứng trước $L(1 - s, \bar\chi)$ có giá trị tuyệt đối
$$ \Big( \frac{q |t|}{2\pi} \Big)^{\frac12 - \sigma} \Big( 1 + O\Big( \frac{1}{|t|} \Big) \Big) \qquad (a_0 \le \sigma \le b_0 , \ |t| \ge 2) , $$ {#eq:anch-factor-size}
với một hằng số chỉ phụ thuộc vào $a_0$ và $b_0$. Vậy tăng môđun có tác dụng như tăng chiều cao.

::: pitfall pit:anch-conjugate (Hai hàm khác nhau)
Với một đặc trưng phức, $L(s, \chi)$ và $L(s, \bar\chi)$ là hai hàm khác nhau. Vì thế phương trình không cho một tính đối xứng nào của riêng từng hàm qua phép $s \mapsto 1 - s$. Nhưng $\overline{L(\bar s, \chi)} = L(s, \bar\chi)$, nên
$$ \xi(s, \chi) = W(\chi) \, \overline{\xi(1 - \bar s, \chi)} . $$ {#eq:anch-xi-reflection}
Ánh xạ $s \mapsto 1 - \bar s$ là phép đối xứng qua đường thẳng $\sigma = \frac12$.
:::

::: check chk:anch-functional
1. Giả sử có một đặc trưng thực nguyên thủy với $W(\chi) = -1$. Khi đó ta suy ra điều gì về $\theta(1, \chi)$ và về $L(\frac12, \chi)$?
2. Tìm $L(0, \chi_{-3})$ từ $L(1, \chi_{-3}) = \frac{\pi}{3\sqrt3}$ và phương trình hàm.
:::
