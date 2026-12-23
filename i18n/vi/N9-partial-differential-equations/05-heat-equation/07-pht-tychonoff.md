---
title: "Ví dụ của Tychonoff"
source: content/N9-partial-differential-equations/05-heat-equation/07-pht-tychonoff.md
source_hash: "ee6bd818"
translator: agent
reviewed_by: ""
---

## Một thanh nóng lên không vì lý do gì

Một thanh có nhiệt độ $0$ ở mọi nơi tại thời điểm $0$, và không có nguồn. Bây giờ ta viết ra một nghiệm khác $0$ tại các thời điểm về sau. Andrey Tychonoff đã tìm ra nó năm 1935, và nó được gọi là **ví dụ của Tychonoff** [@tychonoff1935b]. Nó không mâu thuẫn với @thm:pht-growth, vì nó tăng quá nhanh khi $|x| \to \infty$.

Ý tưởng là đổi vai trò của $x$ và $t$. Ta cho trước nhiệt độ tại điểm $x = 0$ ở mọi thời điểm, chẳng hạn $\varphi(t)$, với $u_x(0, t) = 0$. Ta tìm một chuỗi lũy thừa $u(x, t) = \sum_k c_k(t) x^k$. Phương trình $u_{xx} = u_t$ cho $(k + 2)(k + 1) c_{k+2} = c_k'$, và với $c_0 = \varphi$, $c_1 = 0$ ta được
$$ u(x, t) = \sum_{k=0}^\infty \frac{\varphi^{(k)}(t)}{(2k)!} \, x^{2k} . $$ {#eq:pht-tychonoff}
Ta cần một hàm $\varphi$ bằng $0$ khi $t \le 0$ và khác $0$ về sau. Hàm trơn
$$ \varphi(t) = e^{-1/t^2} \ \text{ với } t > 0 , \qquad \varphi(t) = 0 \ \text{ với } t \le 0 $$ {#eq:pht-flat}
đáp ứng điều đó. Mọi đạo hàm của nó tại $0$ đều bằng $0$ (@ex:tay-flat). Các đạo hàm của nó khi $t > 0$ lớn, và câu hỏi là chuỗi có hội tụ hay không.

::: lemma lem:pht-flat-derivatives (Các đạo hàm của hàm phẳng) {lean="none: Mathlib has no Cauchy estimates for the derivatives of exp(-1/t^2) of all orders in this form"}
Với mọi $k \ge 0$ và $t > 0$,
$$ |\varphi^{(k)}(t)| \le k! \Big( \frac8t \Big)^k e^{-1/(2t^2)} \le k! \, 8^k \Big( \frac ke \Big)^{k/2} , $$ {#eq:pht-flat-bound}
trong đó thừa số cuối bằng $1$ khi $k = 0$.
:::

::: proof
Cố định $t > 0$. Hàm $z \mapsto e^{-1/z^2}$ chỉnh hình khi $z \ne 0$, và với $z > 0$ thực nó bằng $\varphi$. Ta dùng ước lượng Cauchy trên đường tròn $|z - t| = \frac t8$. Trên đường tròn này $z = t(1 + w)$ với $|w| = \frac18$, và
$$ \Big| \frac{1}{(1 + w)^2} - 1 \Big| = \frac{|2w + w^2|}{|1 + w|^2} \le \frac{\frac28 + \frac1{64}}{(\frac78)^2} = \frac{17}{49} < \frac12 . $$
Vậy phần thực của $\frac{1}{(1+w)^2}$ ít nhất bằng $\frac12$, và phần thực của $\frac{1}{z^2}$ ít nhất bằng $\frac{1}{2t^2}$. Do đó $|e^{-1/z^2}| \le e^{-1/(2t^2)}$ trên đường tròn. Theo @thm:cif-estimates với bán kính $\frac t8$, ta được bất đẳng thức thứ nhất.

Với bất đẳng thức thứ hai, đặt $s = \frac1t$. Hàm $s^k e^{-s^2/2}$ trên $s > 0$ đạt cực đại tại nơi $ks^{k-1} = s^{k+1}$, tức là tại $s = \sqrt k$. Giá trị tại đó bằng $k^{k/2} e^{-k/2}$.
:::

::: theorem thm:pht-tychonoff (Ví dụ của Tychonoff) {lean="none: needs the bounds for the derivatives of the flat function and a series of them, which Mathlib does not have"}
Cho $\varphi$ là hàm @eq:pht-flat. Chuỗi @eq:pht-tychonoff hội tụ với mọi $(x, t) \in \mathbb{R}^2$, và tổng $u$ của nó có các tính chất sau.

1. Hàm $u$ có các đạo hàm riêng liên tục mọi cấp trên $\mathbb{R}^2$, và $u_t = u_{xx}$.
2. Ta có $u(x, t) = 0$ với mọi $x$ và mọi $t \le 0$. Nhưng $u(0, t) = e^{-1/t^2} > 0$ khi $t > 0$.
3. Ta có $|u(x, t)| \le \exp\big( \frac{8x^2}{t} - \frac{1}{2t^2} \big) \le e^{32x^4}$ với mọi $x$ và mọi $t > 0$.
4. Trên $\mathbb{R} \times [0, T]$, với bất kỳ $T > 0$ nào, không có các hằng số $A, a$ sao cho $|u(x, t)| \le A e^{a|x|^2}$.
:::

::: proof
Kế hoạch như sau. Bước 1 chứng minh rằng mọi chuỗi đạo hàm hội tụ đều trên mỗi dải $|x| \le R$. Điều này cho phần 1. Các phần còn lại suy ra từ công thức và bổ đề.

Bước 1. Gọi $m_k = k! \, 8^k (\frac ke)^{k/2}$ là chặn trong @eq:pht-flat-bound. Chặn này đúng với mọi $t$ thực, vì $\varphi^{(k)}(t) = 0$ khi $t \le 0$. Lấy đạo hàm một số hạng $i$ lần theo $t$ và $j$ lần theo $x$. Kết quả bằng $0$ nếu $2k < j$, và trong trường hợp còn lại, với $|x| \le R$,
$$ \Big| \varphi^{(k+i)}(t) \, \frac{x^{2k - j}}{(2k - j)!} \Big| \le m_{k+i} \, \frac{R^{2k - j}}{(2k - j)!} . $$
Vế phải không phụ thuộc vào $(x, t)$. Ta chứng minh bằng tiêu chuẩn tỉ số rằng tổng của nó theo $k$ hội tụ. Với $l = k + i \ge 1$,
$$ \frac{m_{l+1}}{m_l} = 8(l + 1) \, \sqrt{\frac{l + 1}{e}} \, \Big( 1 + \frac1l \Big)^{l/2} \le 8(l + 1)^{3/2} , $$
vì $(1 + \frac1l)^l \le e$. Vậy tỉ số của hai chặn liên tiếp không vượt quá
$$ \frac{8(k + i + 1)^{3/2} R^2}{(2k - j + 1)(2k - j + 2)} , $$
và đại lượng này dần tới $0$ khi $k \to \infty$.

Theo tiêu chuẩn Weierstrass (@thm:weierstrass-m-test), mọi chuỗi này hội tụ đều trên $[-R, R] \times \mathbb{R}$. Các số hạng của chúng liên tục. Theo @thm:uniform-limit-derivative, áp dụng cho các tổng riêng theo từng biến một, tổng $u$ có mọi đạo hàm riêng. Các đạo hàm này là tổng của các chuỗi đạo hàm, và chúng liên tục. Vì $R$ tùy ý nên điều này đúng trên $\mathbb{R}^2$. Nói riêng
$$ u_{xx} = \sum_{k=1}^\infty \varphi^{(k)}(t) \, \frac{x^{2k-2}}{(2k-2)!} = \sum_{k=0}^\infty \varphi^{(k+1)}(t) \, \frac{x^{2k}}{(2k)!} = u_t . $$

Phần 2. Khi $t \le 0$ mọi số hạng đều bằng $0$. Khi $x = 0$ chỉ còn lại số hạng $k = 0$.

Phần 3. Ta có $(2k)! \ge (k!)^2$, vì $\binom{2k}{k} \ge 1$. Vậy $\frac{k!}{(2k)!} \le \frac{1}{k!}$, và theo bổ đề
$$ |u(x, t)| \le e^{-1/(2t^2)} \sum_{k=0}^\infty \frac{1}{k!} \Big( \frac{8x^2}{t} \Big)^k = \exp\Big( \frac{8x^2}{t} - \frac{1}{2t^2} \Big) . $$
Xem như một hàm của $s = \frac1t$, số mũ $8x^2 s - \frac{s^2}{2}$ đạt cực đại $32x^4$ tại $s = 8x^2$.

Phần 4. Nếu các hằng số như vậy tồn tại thì @thm:pht-growth, áp dụng cho $u$ và cho $-u$, sẽ cho $u = 0$ trên $\mathbb{R} \times [0, T]$, trái với phần 2.
:::

Vậy một bài toán Cauchy trên $\mathbb{R}$ đã có một nghiệm thì có vô số nghiệm: nếu $u_1$ là một nghiệm thì $u_1 + bu$ là một nghiệm khác với mỗi số $b$.

Số mũ $4$ trong phần 3 chưa phải là tốt nhất. Trong các lũy thừa của $|x|$, số mũ $2$ là ranh giới giữa tính duy nhất và sự thất bại của nó (@exr:pht-tychonoff-1935).

## Các con số

::: example ex:pht-tychonoff (Chuỗi tại một thời điểm)
Lấy $t = 0.3$. Khi đó $u(0, t) = e^{-1/0.09} = 1.5 \cdot 10^{-5}$. Các số trong bảng là các tổng riêng của @eq:pht-tychonoff, được tính với $60$ chữ số thập phân, và hàng cuối là tổng của chuỗi.

| Các số hạng đến | $x = 3$ | $x = 4$ | $x = 5$ |
|---|---|---|---|
| $k = 5$ | $87.1$ | $1.31 \cdot 10^3$ | $1.12 \cdot 10^4$ |
| $k = 10$ | $290$ | $6.95 \cdot 10^4$ | $4.05 \cdot 10^6$ |
| $k = 20$ | $10.3$ | $4.76 \cdot 10^5$ | $7.09 \cdot 10^8$ |
| $k = 40$ | $3.60$ | $-71.2$ | $-7.68 \cdot 10^9$ |
| tất cả | $3.60$ | $0.204$ | $0.729$ |

Các số hạng có cả hai dấu và triệt tiêu nhau gần như hoàn toàn. Tại $x = 5$, số hạng lớn nhất vào khoảng $2.7 \cdot 10^{11}$, còn tổng bằng $0.729$. Vậy khoảng $12$ chữ số bị mất trong phép cộng, ngay cả khi mọi số hạng chính xác đến chữ số cuối cùng. @fig:pht-tychonoff cho thấy các tổng riêng.

Tại thời điểm $0.3$, bản thân tổng vẫn nhỏ. Sự tăng trưởng xuất hiện thành từng đợt ngắn tại các thời điểm nhỏ. Giá trị lớn nhất của $u(x, t)$ trên $0 < t \le 1$ vào khoảng $23$ với $x = 3$, tại $t = 0.16$, và vào khoảng $5 \cdot 10^3$ với $x = 4$, tại $t = 0.084$.
:::

::: figure fig:pht-tychonoff {fig=n9-pht-tychonoff width=0.85}
Các tổng riêng của @eq:pht-tychonoff tại $t = 0.3$ theo $x$, với các số hạng đến $k = 5$, $10$, $20$ và $40$ (nét mảnh), và tổng của chuỗi (nét đậm). Thang dọc tuyến tính từ $-1$ đến $1$ và là thang logarit ở ngoài khoảng đó, theo cả hai chiều. Chỗ một đường mảnh tách khỏi đường đậm dịch sang phải khi thêm số hạng.
:::

Nhiệt đến từ đâu? Khi $t$ nhỏ, nghiệm dao động dữ dội ở xa, với các chỗ nóng và lạnh nằm sát nhau, và khi $t \to 0$ chúng chạy ra vô cực. Có thể nói rằng nhiệt đến từ vô cực. Một thanh thực tế thì hữu hạn, nên nghiệm này không có ý nghĩa đối với nó.

Một điều kiện khác cũng có tác dụng. Năm 1944, David Widder chứng minh rằng một nghiệm $u \ge 0$ được xác định bởi giá trị ban đầu của nó, mà không cần chặn tăng trưởng nào [@widder1944]. @exr:pht-widder dẫn dắt bạn qua chứng minh.

::: check chk:pht-tychonoff
1. Với $\varphi(t) = t^2$, hãy chứng minh rằng $u(x, t) = \sum_k \frac{\varphi^{(k)}(t)}{(2k)!} x^{2k}$ là một đa thức theo $x$ và $t$, và kiểm tra phương trình.
2. Bước nào của chứng minh cần đến chặn trong @eq:pht-flat-bound không chứa $t$?
3. Hàm $v = u_x$ cũng là một nghiệm với giá trị ban đầu $0$. Giá trị $v(0, t)$ bằng bao nhiêu? Có phải $v = 0$ không?
:::
