---
title: "Một đèn giao thông"
source: content/N9-partial-differential-equations/10-conservation-laws/01-pcs-opening.md
source_hash: "59170159"
translator: agent
reviewed_by: ""
---

## Mật độ và thông lượng

Ta nhìn một con đường dài từ rất xa và mô tả các xe bằng một mật độ. Cho $u(x, t)$ là số xe trên một đơn vị độ dài gần điểm $x$ tại thời điểm $t$, chia cho giá trị lớn nhất có thể của nó, nên $0 \le u \le 1$. Giá trị $u = 0$ là một con đường trống, và $u = 1$ là một hàng xe nối đuôi sát nhau.

Số xe đi qua một điểm trong một đơn vị thời gian là thông lượng: mật độ nhân với tốc độ. Người lái xe đi chậm hơn khi đường đông hơn. Quy tắc đơn giản nhất là tốc độ bằng $1 - u$, lấy đơn vị là tốc độ trên đường trống. Khi đó thông lượng là
$$ f(u) = u(1 - u) . $$ {#eq:pcs-traffic}
Thông lượng bằng $0$ với đường trống và với một hàng xe, và nó đạt giá trị lớn nhất $\frac14$ tại $u = \frac12$. Mô hình này là của Lighthill và Whitham [@lighthillwhitham1955] và của Richards [@richards1956].

Không xe nào tự xuất hiện hay biến mất. Vậy số xe trong một khoảng $[a, b]$ chỉ thay đổi do thông lượng qua hai đầu mút của nó:
$$ \frac{d}{dt} \int_a^b u(x, t) \, dx = f(u(a, t)) - f(u(b, t)) . $$ {#eq:pcs-balance}
Nếu $u$ thuộc lớp $C^1$ thì vế trái là $\int_a^b u_t \, dx$ và vế phải là $-\int_a^b f(u)_x \, dx$. Điều này đúng với mọi khoảng, nên $u_t + f(u)_x = 0$.

Cho $f \in C^1(\mathbb{R})$ và cho $g$ là một hàm trên $\mathbb{R}$. Phương trình
$$ u_t + f(u)_x = 0 \quad (x \in \mathbb{R}, \; t > 0) , \qquad u(x, 0) = g(x) , $$ {#eq:pcs-law}
là một **luật bảo toàn vô hướng** với thông lượng $f$ và dữ kiện $g$. Ví dụ nổi tiếng nhất là $f(u) = \frac12 u^2$. Phương trình
$$ u_t + uu_x = 0 $$ {#eq:pcs-burgers}
là **phương trình Burgers**. Mô hình giao thông là cùng phương trình đó viết bằng các chữ khác: nếu $v$ là nghiệm của @eq:pcs-burgers thì $u = \frac12 (1 - v)$ là nghiệm của @eq:pcs-law với thông lượng @eq:pcs-traffic, vì $u_t + (1 - 2u)u_x = -\frac12 (v_t + vv_x)$. Một giá trị $v$ lớn ứng với đường trống.

## Ba tốc độ

Ở những nơi $u$ thuộc lớp $C^1$, luật bảo toàn nói rằng $u_t + f'(u)u_x = 0$. Theo Chương 2, một giá trị $u$ đi dọc theo một đường thẳng với tốc độ $f'(u)$, trong mô hình giao thông là tốc độ $1 - 2u$. Tốc độ này nhỏ hơn tốc độ $1 - u$ của các xe. Khi $u > \frac12$ nó âm: khi xe đông, tin tức truyền ngược về phía sau.

Cuối hàng xe có một tốc độ thứ ba. Cho các xe tới với mật độ $\alpha$, trong đó $0 < \alpha < 1$. Chúng mang tới $f(\alpha) = \alpha(1 - \alpha)$ xe trong một đơn vị thời gian. Trong hàng xe mật độ bằng $1$. Vậy nếu hàng dài thêm một đoạn $\ell$ thì nó chứa thêm $\ell$ xe, trong đó $\alpha \ell$ xe đã ở trên đoạn đường này từ trước. Do đó $(1 - \alpha)\ell' = \alpha(1 - \alpha)$ và $\ell' = \alpha$. Cuối hàng xe di chuyển với tốc độ $-\alpha$. Với $\alpha = \frac14$, tốc độ này là $-\frac14$, như trong @fig:pcs-opening. Nó không phải tốc độ $1 - 2\alpha = \frac12$ của các giá trị phía trước nó, cũng không phải tốc độ $1 - 2 = -1$ của các giá trị phía sau nó.

Hãy chú ý điều ta đã dùng: phương trình cân bằng @eq:pcs-balance, chứ không phải phương trình vi phân. Phương trình cân bằng có nghĩa với một hàm có bước nhảy.

## Không tránh được các bước nhảy

Bước nhảy cũng xuất hiện khi không có một sự kiện đột ngột nào như đèn đỏ. Cho $f \in C^2(\mathbb{R})$ và $g \in C^1(\mathbb{R})$. Ta áp dụng @thm:pfo-breaking với $a = f'$. Hàm $F = f' \circ g$ cho tốc độ của giá trị xuất phát tại $x$. Nếu $m = \inf F'$ âm và hữu hạn thì @eq:pcs-law có một nghiệm $C^1$ cho tới thời điểm $T = -\frac1m$ và không có nghiệm như vậy trên một khoảng dài hơn.

::: example ex:pcs-breaking (Dữ kiện trơn vẫn bị vỡ)
1. Với phương trình Burgers, $F = g$. Nghiệm kết thúc nếu $g$ giảm ở một chỗ nào đó. Với $g(x) = \sin x$, nghiệm kết thúc tại $T = 1$ (@ex:pfo-breaking-sine).
2. Trong mô hình giao thông, $F = 1 - 2g$ và $F' = -2g'$. Nghiệm kết thúc nếu $g$ tăng ở một chỗ nào đó, tức là nếu có những xe chạy về phía dòng xe đông hơn. Thời điểm đó là $T = \frac{1}{2 \sup g'}$. Nếu mật độ tăng từ $0.2$ lên $0.6$ với độ dốc lớn nhất $0.1$ thì $T = 5$.
:::

Tại thời điểm $T$, các giá trị không tiến ra vô cùng. Độ dốc thì có, và sau $T$ các đường thẳng của Chương 2 sẽ cho ba giá trị tại một điểm (@pit:pfo-crossing). Xe thật có một mật độ tại mỗi điểm, và mật độ này nhảy. Vậy ta cần một khái niệm nghiệm cho phép bước nhảy mà vẫn giữ được sự cân bằng.

::: check chk:pcs-opening
1. Các xe rời một hàng xe kín chỗ khi đèn xanh. Tín hiệu khởi hành chạy ngược qua hàng xe nhanh đến mức nào?
2. Mật độ xe là $\frac12 + \frac14 \sin x$ tại $t = 0$. Khi nào nghiệm trơn kết thúc?
3. Cho $v$ là nghiệm của @eq:pcs-burgers. Chứng tỏ rằng $v(x - ct, t) + c$ cũng là nghiệm, với mọi số $c$.
:::
