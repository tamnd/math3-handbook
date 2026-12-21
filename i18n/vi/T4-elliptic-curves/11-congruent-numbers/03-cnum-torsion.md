---
title: "Phần xoắn luôn là phần 2-xoắn"
source: content/T4-elliptic-curves/11-congruent-numbers/03-cnum-torsion.md
source_hash: "eb9572f1"
translator: agent
reviewed_by: ""
---

Theo @thm:cnum-congruent-rank, các tam giác có diện tích $n$ nằm trong các điểm có cấp vô hạn của $E_n$. Mục này chứng tỏ rằng $E_n$ không có điểm có cấp hữu hạn nào ngoài $O$, $T_1$, $T_2$ và $T_3$. Khi đó mọi điểm với $y \neq 0$ đều có cấp vô hạn, và một tam giác cho vô số tam giác.

::: theorem thm:cnum-torsion (Phần xoắn của $E_n$)
Với mọi số nguyên $n \geq 1$,
$$ E_n(\mathbb{Q})_{\mathrm{tors}} = \{ O, (0, 0), (n, 0), (-n, 0) \} \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z} . $$
:::

Chứng minh rút gọn theo môđun các số nguyên tố $p \equiv 3 \pmod 4$, ở đó số điểm giống như của $y^2 = x^3 - x$ trong @prop:ecff-x3-minus-x.

::: proof
Bước 1: số điểm. Cho $p \equiv 3 \pmod 4$ là một số nguyên tố với $p \nmid n$, và $f(x) = x^3 - n^2x$ trên $\mathbb{F}_p$. Các nghiệm $0$, $n$, $-n$ của nó phân biệt, vì $p$ lẻ và $p \nmid n$. Hàm $f$ là hàm lẻ, và $\left(\frac{-1}{p}\right) = -1$ theo @thm:qres-supplements. Vậy với $x \notin \{0, \pm n\}$, đúng một trong hai số $f(x)$ và $f(-x) = -f(x)$ là một số chính phương khác không. Khi đó mỗi cặp trong $(p - 3)/2$ cặp $\{x, -x\}$ cho hai điểm, mỗi nghiệm trong ba nghiệm cho một điểm, và $O$ là thêm một điểm. Vậy $\#\tilde{E}_n(\mathbb{F}_p) = (p - 3) + 3 + 1 = p + 1$.

Bước 2: tính chia hết. Ở đây $p \nmid 2(4a^3 + 27b^2) = -8n^6$. Vậy theo @thm:tors-reduction-injective, cấp $m$ của $E_n(\mathbb{Q})_{\mathrm{tors}}$ chia hết $p + 1$, với mọi số nguyên tố $p \equiv 3 \pmod 4$ với $p \nmid n$.

Bước 3: các số nguyên tố. Bốn điểm trong phát biểu tạo thành một nhóm con, nên $4 \mid m$. Giả sử $m \neq 4$. Khi đó $8 \mid m$, hoặc một số nguyên tố lẻ $\ell$ chia hết $m$. Nếu $8 \mid m$, định lý Dirichlet (@thm:cheb-dirichlet) cho một số nguyên tố $p \equiv 3 \pmod 8$ với $p > n$. Khi đó $p + 1 \equiv 4 \pmod 8$, nên $8 \nmid p + 1$, mâu thuẫn. Nếu $\ell \mid m$, định lý phần dư Trung Hoa cho một lớp theo môđun $4\ell$ với $p \equiv 3 \pmod 4$ và $p \equiv 1 \pmod \ell$, nguyên tố cùng nhau với $4\ell$. Định lý Dirichlet cho một số nguyên tố $p > n$ như vậy. Khi đó $p + 1 \equiv 2 \pmod \ell$, nên $\ell \nmid p + 1$, lại mâu thuẫn. Vậy $m = 4$.
:::

Chứng minh dùng định lý Dirichlet, mà T1 phát biểu và trích dẫn. Với một $n$ cho trước, thường hai số nguyên tố là đủ. Nếu $3 \nmid n$, thì $p = 3$ cho $\#\tilde{E}_n(\mathbb{F}_3) = 4$ và $m = 4$ ngay lập tức. Với $n = 6$, các số nguyên tố 7 và 11 cho 8 và 12, với ước chung lớn nhất là 4; đó là các số nguyên tố mà @sec:tdsc-examples dùng cho $n = 1, 2, 3$. @exr:cnum-torsion-proof đưa ra một chứng minh thứ hai qua định lý Mazur, không cần Dirichlet.

## Một tam giác cho vô số tam giác

::: proposition prop:cnum-infinitely-many (Vô số tam giác)
Nếu $n$ là một số đồng dư, thì có vô số tam giác vuông với các cạnh hữu tỉ và diện tích $n$, không có hai tam giác nào có cùng các cạnh.
:::

::: proof
Cho $(a, b, c)$ là một tam giác có diện tích $n$, và $P$ là điểm của nó theo @thm:cnum-triangles-points. Theo @thm:cnum-torsion, $P$ không phải là một điểm xoắn, vì $y(P) \neq 0$. Vậy các bội $kP$ với $k \geq 1$ phân biệt, và không bội nào là điểm xoắn, nên mỗi bội có $y \neq 0$. Mỗi bội cho một bộ ba của $\mathcal{T}_n$, và các điểm phân biệt cho các bộ ba phân biệt. Lấy giá trị tuyệt đối gửi một bộ ba tới một tam giác có diện tích $n$, và nhiều nhất tám bộ ba có cùng một tam giác. Vậy có vô số tam giác xuất hiện.
:::

Với $n = 6$, lấy $P = (-3, 9)$. Các bội đầu tiên của nó là
$$ 2P = \left( \frac{25}{4}, -\frac{35}{8} \right) , \qquad 3P = \left( -\frac{1587}{1369}, -\frac{321057}{50653} \right) , \qquad 4P = \left( \frac{1442401}{19600}, \frac{1726556399}{2744000} \right) . $$
Các tam giác của $P$, $2P$ và $3P$ có các cạnh
$$ (3, 4, 5) , \qquad \left( \frac{7}{10}, \frac{120}{7}, \frac{1201}{70} \right) , \qquad \left( \frac{3404}{1551}, \frac{4653}{851}, \frac{7776485}{1319901} \right) . $$
Chẳng hạn $\frac12 \cdot \frac{7}{10} \cdot \frac{120}{7} = 6$, và $49/100 + 14400/49 = (2401 + 1440000)/4900 = 1442401/4900 = (1201/70)^2$. Số chữ số của $kP$ tăng gần như $k^2$, đúng như độ cao chính tắc của Chương 4 dự đoán. @fig:cnum-curve cho thấy các điểm.

::: figure fig:cnum-curve {fig=t4-cnum-curve width=0.95}
Đường cong $y^2 = x^3 - 36x$ với $-6 \le x \le 19$. Tám chấm rỗng là các điểm của tám bộ ba của tam giác 3, 4, 5: $(-3, \pm 9)$, $(-2, \pm 8)$, $(12, \pm 36)$ và $(18, \pm 72)$. Các chấm đặc là $2P = (25/4, -35/8)$ và $3P \approx (-1.16, -6.34)$ với $P = (-3, 9)$, và các dấu chéo là ba điểm cấp 2.
:::

## Tam giác có diện tích 157

Số 157 là một số nguyên tố với $157 \equiv 5 \pmod 8$, nên nó là số đồng dư theo định lý của Heegner và Monsky trong Mục 11.6 (@prop:cnum-heegner). Tìm một tam giác thì khó. Zagier đã tính được một tam giác từ một điểm của $E_{157}$ [@koblitz1993, Chapter I]:
$$ a = \frac{6803298487826435051217540}{411340519227716149383203} , \qquad b = \frac{411340519227716149383203}{21666555693714761309610} , $$
$$ c = \frac{224403517704336969924557513090674863160948472041}{8912332268928859588025535178967163570016480830} . $$
Các cạnh góc vuông của nó vào khoảng 16.54 và 18.99, và cạnh huyền vào khoảng 25.18. Tử số và mẫu số của $a$ có 25 và 24 chữ số, của $b$ có 24 và 23, và của $c$ có 48 và 46 (@fig:cnum-157). Theo @thm:cnum-triangles-points, bộ ba $(-b, -a, c)$ đến từ điểm có
$$ x = -\frac{166136231668185267540804}{2825630694251145858025} \approx -58.80 , $$
mà $y$ của nó có tử số 36 chữ số và mẫu số 33 chữ số.

::: figure fig:cnum-157 {fig=t4-cnum-157 width=0.95}
Số chữ số trong các tam giác có diện tích 5, 6, 7 và 157, vẽ thành các cột. Với mỗi cạnh, cột bên trái là tử số và cột bên phải là mẫu số. Các cạnh của các tam giác có diện tích 5, 6 và 7 có nhiều nhất 3 chữ số. Với 157, các cột của $a$, $b$ và $c$ có độ dài 25 và 24, 24 và 23, 48 và 46.
:::

## Tìm kiếm các điểm

Một điểm có độ cao nhỏ được tìm bằng một phép tìm kiếm. Chương 5 chỉ ra chỗ cần tìm. Cho $n$ không có ước chính phương và $P = (x, y)$ là một điểm với $y \neq 0$. Theo @thm:tdsc-image-finite áp dụng cho $e_1 = 0$, phần không có ước chính phương $d$ của $x$ có các ước nguyên tố nằm trong $n$. Vậy $x = du^2/t^2$ với $d \mid n$ sai khác một dấu và các số nguyên nguyên tố cùng nhau $u, t \geq 1$. Khi đó
$$ x^3 - n^2x = \frac{du^2 (du^2 - nt^2)(du^2 + nt^2)}{t^6} , $$
và $P$ tồn tại khi và chỉ khi $R = d(du^2 - nt^2)(du^2 + nt^2)$ là một số chính phương.

::: algorithm alg:cnum-search (Tìm các điểm có độ cao nhỏ)
Đầu vào: một số nguyên $n \geq 1$ không có ước chính phương và một cận $H$.
1. với $h = 1, 2, \dots, H$:
2. | với các $u, t \geq 1$ nguyên tố cùng nhau có $\max(u, t) = h$, và $d = \pm$ mỗi ước của $n$:
3. | | $R \gets d(du^2 - nt^2)(du^2 + nt^2)$
4. | | nếu $R > 0$ là một số chính phương: trả về $(du^2/t^2, \ u\sqrt{R}/t^3)$
5. báo rằng không tìm thấy điểm nào
:::

Hàm `Search` trong `examples/T4/congruent/search.go` cài đặt thuật toán này. Với $H = 10$, nó tìm được $(-4, 6)$ trên $E_5$, $(-2, 8)$ trên $E_6$ và $(112/9, 980/27)$ trên $E_7$, tức điểm của bộ ba $(35/12, 24/5, 337/60)$. Một lần thất bại không chứng minh được gì. Với điểm của $E_{157}$ ở trên, $d = -1$, $u = 407598125202$ và $t = 53156661805$. Vậy phép tìm kiếm sẽ cần $H$ gần $4 \cdot 10^{11}$, và khoảng $10^{23}$ cặp $(u, t)$.

::: check chk:cnum-torsion
1. Hãy tính $\#\tilde{E}_5(\mathbb{F}_3)$, và suy ra phần xoắn của $E_5$ mà không dùng định lý Dirichlet.
2. Vì sao $(12, 36)$ không thể là một điểm có cấp hữu hạn trên $E_6$?
3. Trong phép tìm kiếm với $n = 6$, những $d$, $u$ và $t$ nào cho điểm $(12, 36)$?
:::
