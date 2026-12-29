---
title: "Định lý Arrow"
source: content/D9-boolean-functions/04-noise-stability/05-nstb-arrow.md
source_hash: "109a524e"
translator: agent
reviewed_by: ""
---

Hàm đa số cho các vòng quẩn, nhưng hàm độc tài thì không bao giờ. Năm 1950, Arrow chứng minh rằng, dưới hai điều kiện mà phần lớn mọi người chấp nhận, hàm độc tài là lựa chọn duy nhất. Ở đây hai điều kiện đó như sau. Các quy tắc $f$, $g$ và $h$ của @def:nstb-election quyết định mỗi cặp chỉ từ các phiếu về cặp đó, và chúng tôn trọng các phiếu nhất trí. Điều này nghĩa là $f(-1, \dots, -1) = -1$ và $f(1, \dots, 1) = 1$, và điều tương tự đúng với $g$ và $h$: nếu tất cả những người bỏ phiếu xếp $a$ trên $b$, thì xã hội xếp $a$ trên $b$. Ta viết $\mathbf{1} = (1, \dots, 1)$. Ta gọi kết quả tiếp theo là **định lý Arrow cho ba ứng viên**.

::: theorem thm:nstb-arrow (Định lý Arrow cho ba ứng viên) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $n \ge 1$, và cho $f, g, h \colon \{-1, 1\}^n \to \{-1, 1\}$ tôn trọng các phiếu nhất trí. Giả sử mọi bộ phiếu đều cho một kết quả hợp lý. Khi đó có một người bỏ phiếu $i$ sao cho $f = g = h = x_i$, nên xã hội chép lại thứ tự xếp hạng của người bỏ phiếu $i$.
:::

::: proof
Chứng minh có hai bước. Trước hết, một cách chọn các bộ phiếu cho thấy $f = g = h$ và $f$ là hàm lẻ. Sau đó @thm:nstb-kalai cho thấy toàn bộ trọng lượng của $f$ nằm ở mức 1.

*Bước 1.* Cho $x \in \{-1, 1\}^n$, và lấy các phiếu theo cặp $x$, $y = -x$ và $z = \mathbf{1}$. Mỗi bộ ba $(x_i, -x_i, 1)$ có các phần tử không đồng thời bằng nhau, nên nó đến từ một thứ tự xếp hạng, và $n$ thứ tự xếp hạng này tạo thành một bộ phiếu. Kết quả của bộ phiếu này là $(f(x), g(-x), h(\mathbf{1})) = (f(x), g(-x), 1)$, và các phần tử của nó không đồng thời bằng nhau. Vậy $f(x)$ và $g(-x)$ không cùng bằng $1$. Theo cùng cách đó, các phiếu theo cặp $x$, $-x$ và $z = -\mathbf{1}$ cho thấy chúng không cùng bằng $-1$. Vậy
$$ g(-x) = -f(x) \quad \text{với mọi } x . $$
Cũng lập luận đó, với các vai trò đổi chỗ cho nhau, cho $h(-y) = -g(y)$ với mọi $y$, từ các phiếu $(\pm\mathbf{1}, y, -y)$, và $f(-z) = -h(z)$ với mọi $z$, từ các phiếu $(-z, \pm\mathbf{1}, z)$. Bây giờ đặt $x = -t$ trong đẳng thức thứ nhất: $g(t) = -f(-t)$. Khi đó $h(t) = -g(-t) = f(t)$, và $f(t) = -h(-t) = -f(-t)$. Vậy $f$ là hàm lẻ, và khi đó $g(t) = -f(-t) = f(t)$. Vậy $f = g = h$.

*Bước 2.* Mọi bộ phiếu đều cho kết quả hợp lý, nên xác suất của một kết quả hợp lý bằng $1$, và @eq:nstb-kalai cho $\operatorname{Stab}_{-1/3}[f] = -\frac{1}{3}$. Hàm $f$ là hàm lẻ, nên $\hat{f}(S) = 0$ với mỗi $S$ có kích thước chẵn, vì $\chi_S(-x) = \chi_S(x)$ với các $S$ như vậy. Vậy theo @eq:nstb-stability,
$$ -\frac{1}{3} = \operatorname{Stab}_{-1/3}[f] = \sum_{k \text{ lẻ}} \Big( -\frac{1}{3} \Big)^k W^k[f] \ge -\frac{1}{3} \sum_{k \text{ lẻ}} W^k[f] = -\frac{1}{3} . $$
Với $k \ge 3$ lẻ, $(-\frac{1}{3})^k > -\frac{1}{3}$. Vậy đẳng thức buộc $W^k[f] = 0$ với mọi $k \ge 3$ lẻ, và $W^1[f] = 1$. Theo @lem:nstb-degree-one, $f = x_i$ hoặc $f = -x_i$ với một $i$ nào đó. Quy tắc $-x_i$ có giá trị $1$ tại $-\mathbf{1}$, còn $f$ tôn trọng các phiếu nhất trí. Vậy $f = x_i$.

Cuối cùng, các quy tắc $f = g = h = x_i$ cho kết quả $(x_i, y_i, z_i)$ của người bỏ phiếu $i$, và đó là thứ tự xếp hạng của người bỏ phiếu $i$.
:::

Một chương trình kiểm tra định lý với $n = 2$. Trong $16^3 = 4096$ bộ ba quy tắc $(f, g, h)$, có đúng $94$ bộ ba cho một kết quả hợp lý với mỗi bộ phiếu trong $36$ bộ phiếu. Chỉ có $2$ bộ ba trong số đó tôn trọng các phiếu nhất trí, đó là $f = g = h = x_1$ và $f = g = h = x_2$.

::: pitfall pit:nstb-unanimous (Các quy tắc bỏ qua những người bỏ phiếu)
Không có điều kiện phiếu nhất trí thì định lý sai. Các quy tắc hằng $f = g = 1$ và $h = -1$ cho thứ tự xếp hạng $b > a$, $c > b$, $c$ trên $a$, tức là $c > b > a$, với mọi bộ phiếu. Hàm phản độc tài $f = g = h = -x_i$ cho thứ tự ngược lại của thứ tự xếp hạng của người bỏ phiếu $i$, và đó cũng là một thứ tự xếp hạng. Bước 1 dùng điều kiện phiếu nhất trí tại $\pm\mathbf{1}$, và Bước 2 dùng nó để loại $-x_i$.
:::

Bây giờ giả sử có $m \ge 3$ ứng viên $1, 2, \dots, m$, và mỗi người bỏ phiếu xếp hạng tất cả các ứng viên. Với mỗi cặp $u < w$, một quy tắc $f_{uw} \colon \{-1, 1\}^n \to \{-1, 1\}$ đọc vectơ $x$ với $x_i = -1$ khi người bỏ phiếu $i$ xếp $u$ trên $w$. Giá trị $f_{uw}(x) = -1$ nghĩa là xã hội xếp $u$ trên $w$. Kết quả là *hợp lý* nếu các kết quả theo cặp này tạo thành một thứ tự xếp hạng của $m$ ứng viên.

::: corollary cor:nstb-arrow-many (Định lý Arrow cho nhiều ứng viên) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $n \ge 1$ và $m \ge 3$, và cho mỗi quy tắc $f_{uw}$ tôn trọng các phiếu nhất trí. Nếu mọi bộ phiếu đều cho một kết quả hợp lý, thì có một người bỏ phiếu $i$ sao cho $f_{uw} = x_i$ với mọi cặp $u < w$.
:::

::: proof
Lấy ba ứng viên $u < v < w$, và đặt lại tên cho họ là $a = u$, $b = v$ và $c = w$. Mỗi bộ phiếu gồm các thứ tự xếp hạng của $a$, $b$, $c$ đến từ một bộ phiếu của $m$ ứng viên: đặt các ứng viên khác dưới cả $a$, $b$ và $c$, theo một thứ tự cố định. Các phiếu về $a$ và $c$ có $z_i = -1$ khi người bỏ phiếu $i$ xếp $c$ trên $a$, nên theo quy ước của $f_{uw}$, chúng là $-z$. Đặt $f = f_{uv}$, $g = f_{vw}$ và $h(z) = -f_{uw}(-z)$. Khi đó $h(z) = -1$ khi và chỉ khi xã hội xếp $c$ trên $a$, và $h$ tôn trọng các phiếu nhất trí. Một thứ tự xếp hạng của $m$ ứng viên sắp thứ tự $a$, $b$ và $c$, nên $(f, g, h)$ cho một kết quả hợp lý với mỗi bộ phiếu của ba ứng viên. Theo @thm:nstb-arrow, có một người bỏ phiếu $i$ với $f_{uv} = x_i$, $f_{vw} = x_i$ và $-f_{uw}(-z) = z_i$, tức là $f_{uw}(t) = t_i$. Vậy cả ba quy tắc của bộ ba ứng viên này là tọa độ $x_i$.

Gọi $i(T)$ là người bỏ phiếu này với bộ ba ứng viên $T$. Hai bộ ba có hai ứng viên chung thì có chung một quy tắc $f_{uw}$, và $x_i = x_j$ chỉ khi $i = j$. Vậy chúng có cùng một người bỏ phiếu. Hai bộ ba bất kỳ $T$ và $T'$ được nối với nhau bởi một chuỗi các bộ ba, trong đó mỗi bước thay đổi một ứng viên. Vậy $i(T)$ là cùng một người bỏ phiếu $i$ với mọi bộ ba, và mỗi cặp nằm trong một bộ ba, vì $m \ge 3$.
:::

Chứng minh của @thm:nstb-arrow chỉ dùng các trọng lượng Fourier ở Bước 2. @exr:nstb-decisive-arrow cho một chứng minh không dùng chúng. Chứng minh đó theo dõi một người bỏ phiếu mà một lần đổi phiếu của người đó làm thay đổi kết quả.

::: check chk:nstb-arrow

1. Các quy tắc $f = g = h = \mathrm{Maj}_3$ có thỏa các điều kiện của @thm:nstb-arrow không? Điều kiện nào không thỏa?
2. Cho $n = 1$. Những bộ ba $(f, g, h)$ nào tôn trọng các phiếu nhất trí?
3. Ở Bước 1, vì sao bộ phiếu với các phiếu $x$, $-x$ và $\mathbf{1}$ được phép với mọi $x$?
:::
