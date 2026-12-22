---
title: "Nơi định lý không còn đúng"
source: content/A9-lie-algebras/05-semisimple-weyl/07-ssla-limits.md
source_hash: "c251b914"
translator: agent
reviewed_by: ""
---

Định lý Weyl có ba giả thiết: $L$ nửa đơn, đặc số là $0$, và số chiều hữu hạn. Thiếu bất kỳ giả thiết nào trong số đó thì nó sai.

## Một đại số không nửa đơn

::: example ex:ssla-no-complement (Đường thẳng sinh bởi $e$)
Cho $L = \mathbb{C}e \subseteq \mathfrak{b}_2$ tác động lên $\mathbb{C}^2$ với $e = E_{12}$. Đường thẳng $W = \mathbb{C}e_1$ là một môđun con. Cho $u = ae_1 + be_2$ với $b \neq 0$ sinh ra một đường thẳng khác. Khi đó $eu = be_1$ không nằm trong $\mathbb{C}u$. Vậy $W$ là đường thẳng bất biến duy nhất (@fig:ssla-no-complement), và nó không có phần bù. Điều tương tự đúng cho toàn bộ $\mathfrak{b}_2$.
:::

::: figure fig:ssla-no-complement {fig=a9-ssla-no-complement width=0.75}
Tác động của $e$ lên $\mathbb{C}^2$, vẽ trong mặt phẳng thực. Toán tử $e$ đưa mỗi $u = ae_1 + be_2$ đến $be_1$. Đường thẳng nằm ngang bất biến. Ba đường thẳng khác được vẽ, và trên mỗi đường mũi tên $eu$ rời khỏi đường thẳng.
:::

Thật ra chiều ngược lại của định lý Weyl đúng. Nếu $L \neq 0$ và mọi môđun con của mọi môđun hữu hạn chiều trên $\mathbb{C}$ có một phần bù, thì $L$ nửa đơn (@exr:ssla-converse).

## Đặc số $p$

::: example ex:ssla-char-p (Các đa thức bậc $p$)
Cho $k$ có đặc số $p > 0$, và cho $V$ là không gian các đa thức thuần nhất bậc $p$ trong $k[X, Y]$. Đại số $\mathfrak{sl}_2(k)$ tác động bằng các phép suy dẫn
$$ e = X\partial_Y, \qquad f = Y\partial_X, \qquad h = X\partial_X - Y\partial_Y . $$
Vì $\partial_X X^p = pX^{p-1} = 0$ và $\partial_Y Y^p = 0$, không gian $W$ sinh bởi $X^p$ và $Y^p$ là một môđun con tầm thường. Bây giờ
$$ e(X^{p-1}Y) = X^p, \qquad f(XY^{p-1}) = Y^p . $$
Giả sử $V = W \oplus U$ với một môđun con $U$, và viết $X^{p-1}Y = w + u$. Khi đó $X^p = ew + eu = eu \in U$. Nhưng $X^p \in W$ và $X^p \neq 0$, một mâu thuẫn. Vậy $W$ không có phần bù.
:::

Điều này đúng cho mỗi số nguyên tố $p$. Với $p > 2$ đại số $\mathfrak{sl}_2(k)$ đơn (@thm:lalg-sl2-simple), nên đặc số chính là lý do. @exr:sltw-char-three xét môđun này với $p = 3$. Với $p = 3$ ta có thể thấy một bước của chứng minh bị hỏng. Vết của $c_V$ là $\dim L = 3 = 0$ trong $k$, nên đẳng thức $\lambda \dim W = \dim L$ của @lem:ssla-codim-one không còn cho $\lambda \neq 0$. Tiêu chuẩn Cartan cũng không còn đúng trong đặc số $p$.

## Số chiều vô hạn

::: example ex:ssla-infinite (Một môđun vô hạn chiều)
Cho $V$ có cơ sở $w_0, w_1, w_2, \dots$ trên $\mathbb{C}$, và đặt
$$ hw_i = -2iw_i, \qquad fw_i = (i + 1)w_{i+1}, \qquad ew_i = (1 - i)w_{i-1}, $$
với $w_{-1} = 0$. Đây là các quy tắc @eq:ssla-vm với $m = 0$, không có điểm kết thúc. Hãy kiểm tra $[e, f] = h$. Ta có $efw_i = -(i + 1)iw_i$ và $few_i = (1 - i)iw_i$, và hiệu là $-2iw_i$. Hai hệ thức còn lại đúng vì $e$ và $f$ dịch trị riêng $-2i$ của $h$ đi $2$ và $-2$. Vậy $V$ là một môđun của $\mathfrak{sl}_2$.

Vì $ew_1 = 0$, không gian $W$ sinh bởi $w_1, w_2, \dots$ là một môđun con. Một phần bù sẽ có số chiều $1$, nên nó sẽ là một môđun tầm thường. Nhưng $f$ là đơn ánh trên $V$, và nó không tác động bằng $0$ lên đường thẳng nào. Vậy $W$ không có phần bù.
:::

Chương 11 nghiên cứu các môđun loại này cho mọi đại số nửa đơn. Ở đây $ef + \tfrac12h^2 + fe$ bằng $0$ trên toàn bộ $V$, nên nó không thể tách $W$ khỏi thương.

## Định lý Levi và định lý Ado

Một đại số Lie $L$ hữu hạn chiều tổng quát có iđêan giải được $\operatorname{Rad} L$, và thương $L/\operatorname{Rad} L$ là $0$ hoặc nửa đơn.

Định lý Levi nói rằng trên một trường có đặc số $0$ có một đại số con $S$ với
$$ L = S \oplus \operatorname{Rad} L \quad \text{như các không gian vectơ} . $$ {#eq:ssla-levi}
Vậy $S$ đẳng cấu với $L/\operatorname{Rad} L$. Nói chung $S$ không phải là một iđêan (@ex:nsol-levi-affine). Ta không chứng minh định lý này, nhưng có thể chỉ ra nó gắn với chương này thế nào.

Cho $L$ trên $\mathbb{C}$, và giả sử $R = \operatorname{Rad} L$ abel. Đặt $S_0 = L/R$. Chọn một ánh xạ tuyến tính $\sigma : S_0 \to L$ cho một đại diện của mỗi lớp. Không gian $R$ là một môđun trên $S_0$ bởi $xr = [\sigma(x), r]$. Điều này không phụ thuộc vào $\sigma$, vì $R$ abel. Ánh xạ
$$ \omega(x, y) = [\sigma(x), \sigma(y)] - \sigma([x, y]) $$
có giá trị trong $R$. Ta muốn đổi $\sigma$ để $\omega$ trở thành $0$, vì khi đó $\sigma(S_0)$ là một đại số con. Đồng nhất thức Jacobi cho một điều kiện lên $\omega$, và bổ đề tiếp theo nói rằng điều kiện này là đủ.

Bổ đề thứ hai của Whitehead nói như sau. Cho $S_0$ là một đại số Lie nửa đơn trên một trường có đặc số $0$, và $R$ là một môđun hữu hạn chiều. Cho $\omega : S_0 \times S_0 \to R$ song tuyến tính với $\omega(x, x) = 0$ và
$$ x\omega(y, z) + y\omega(z, x) + z\omega(x, y) = \omega([x, y], z) + \omega([y, z], x) + \omega([z, x], y) . $$
Khi đó có một ánh xạ tuyến tính $g : S_0 \to R$ với
$$ \omega(x, y) = xg(y) - yg(x) - g([x, y]) . $$ {#eq:ssla-whitehead-two}

Với $g$ này, đặt $\sigma' = \sigma - g$. Khi đó $[\sigma'(x), \sigma'(y)] = [\sigma(x), \sigma(y)] - xg(y) + yg(x)$, và theo @eq:ssla-whitehead-two đó là $\sigma'([x, y])$. Vậy $\sigma'(S_0)$ là một đại số con, và @eq:ssla-levi đúng. Khi đó một phép quy nạp theo $\dim L$ cho trường hợp $R$ không abel. Chứng minh của bổ đề thứ hai cũng dùng một phần tử Casimir. [@jacobson1962, Chapter III] chứng minh cả hai bổ đề của Whitehead và định lý Levi.

Định lý Ado nói rằng mọi đại số Lie $L$ hữu hạn chiều trên một trường có đặc số $0$ có một môđun trung thành hữu hạn chiều. Vậy $L$ đẳng cấu với một đại số con của một $\mathfrak{gl}_n$ nào đó. Khi tâm của $L$ bằng $0$, như với $L$ nửa đơn, môđun phụ hợp trung thành. Cái khó là một đại số có tâm khác không. Một chứng minh có trong [@jacobson1962, Chapter VI].

::: check chk:ssla-limits
1. Cho $L = \mathbb{C}h$ tác động lên một môđun bằng một toán tử chéo hóa được. Mọi môđun con có phần bù không?
2. Trong @ex:ssla-char-p với $p = 2$, viết các ma trận của $e$ và $f$ trong cơ sở $X^2, XY, Y^2$.
3. Tìm một đại số con $S$ như trong @eq:ssla-levi cho $\mathfrak{gl}_n(\mathbb{C})$.
:::
