---
title: "Các mô tả ngắn"
source: content/F5-computability/12-kolmogorov-complexity/01-kolm-descriptions.md
source_hash: "0163c297"
translator: agent
reviewed_by: ""
---

Một chương trình in ra một xâu là một mô tả của xâu đó. Mục này cố định các xâu, các máy và độ dài của một mô tả ngắn nhất, và chứng tỏ rằng việc chọn máy chỉ quan trọng sai khác một hằng số.

## Xâu và máy

Một xâu là một từ hữu hạn trên $\{ 0, 1 \}$, và $|x|$ là độ dài của nó. Ta liệt kê các xâu theo độ dài rồi theo thứ tự của các số nhị phân: $\varepsilon, 0, 1, 00, 01, \dots$. Xâu số $n$ là $\mathrm{str}(n)$, tức các chữ số nhị phân của $n + 1$ bỏ đi chữ số $1$ đứng đầu. Vậy $\mathrm{str}(4) = 01$, vì $5$ viết trong hệ nhị phân là $101$. Ánh xạ ngược là $\mathrm{num}(x)$, số nhị phân $1x$ trừ đi $1$. Có $2^k$ xâu độ dài $k$, và $|\mathrm{str}(n)| = \lfloor \log_2(n + 1) \rfloor$.

Một chương trình được đọc từ băng cần biết các phần của nó kết thúc ở đâu. Với một xâu $s$, đặt $\hat{s} = 1^{|s|} \, 0 \, s$, có độ dài $2|s| + 1$. Bộ đọc đếm các chữ số $1$ cho tới chữ số $0$ đầu tiên rồi đọc đúng chừng ấy bit. Vậy không $\hat{s}$ nào là tiền tố thực sự của một $\hat{t}$ khác, và $\hat{s} \, p$ tách thành $s$ và $p$ theo đúng một cách. Với một số $e$, ta viết $\hat{e}$ cho mã của $\mathrm{str}(e)$.

::: definition def:kolm-complexity (Máy, độ phức tạp)
Một *máy* là một hàm bộ phận tính được $M$ từ các xâu vào các xâu, tức là $M(p) = \mathrm{str}(f(\mathrm{num}(p)))$ với một hàm tính được $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$. Khi $M(p) = x$, xâu $p$ là một *$M$-mô tả* của $x$. Độ phức tạp của $x$ đối với $M$ là
$$ C_M(x) = \min \{ |p| : M(p) = x \}, $$
hoặc $\infty$ khi $x$ không có $M$-mô tả nào. Đặt $M_e(p) = \mathrm{str}(\varphi_e(\mathrm{num}(p)))$, và đặt $U(\hat{e} \, p) = M_e(p)$, với $U$ không xác định trên các xâu không có dạng này. Ta gọi **độ phức tạp Kolmogorov** của $x$ là $C(x) = C_U(x)$.
:::

::: lean def:kolm-complexity
:::

Mỗi máy đều là $M_e$ với một $e$ nào đó, nên $U$ chạy được mọi máy. $U$ là một máy, vì hàm phổ dụng tính được (@thm:halt-universal): với đầu vào $q$, đọc $\hat{e}$ từ đầu $q$, rồi chạy chương trình $e$ trên phần còn lại. Mỗi xâu đều có một $U$-mô tả, nên $C(x)$ là một số.

## Một ngôn ngữ mô tả nhỏ

Máy $D$ có hai loại chương trình. Chương trình $1u$ in ra $u$. Chương trình $0 \, \hat{s} \, u$ in ra $u$ lặp lại $\mathrm{num}(s)$ lần. Các chương trình khác không có đầu ra. Trong Go, `RunD` là máy này, và `DescribeD` tìm một $D$-mô tả ngắn nhất: xâu nguyên văn $1x$, hoặc $u$ lặp lại, với mỗi khối $u$ mà $x = u^k$.

::: algorithm alg:kolm-upper (Các cận trên của $C$)
Đầu vào: một xâu $x$ độ dài $n$.

1. Đặt $p = 1x$.
2. Với mỗi ước $d$ của $n$ mà $x = u^{n/d}$ với $d$ bit đầu tiên $u$ của $x$: nếu $q = 0 \, \widehat{n/d} \, u$ ngắn hơn $p$ thì đặt $p \leftarrow q$.
3. Trả về $p$, một $D$-mô tả ngắn nhất của $x$. Một cận thứ hai là $8$ lần số byte mà `compress/flate` tạo ra từ $x$ (@sec:kolm-uses).
:::

Với mẫu lặp $(01)^{32}$ của @fig:kolm-opening, số lần lặp là $k = 32$, $\mathrm{str}(32) = 00001$ và $\widehat{32} = 11111000001$, nên chương trình $0 \, \widehat{32} \, 01$ có $1 + 11 + 2 = 14$ bit. Các chữ số của $\pi$ và các lần tung đồng xu không có dạng $u^k$ với $k \ge 2$, nên các $D$-mô tả ngắn nhất của chúng là các xâu nguyên văn, dài $65$ bit. $C_D$ tính được nhờ @alg:kolm-upper, nhưng nó chỉ nhìn thấy một loại mẫu lặp.

## Định lý bất biến

Một máy tốt hơn tìm ra nhiều mẫu hơn. Máy $U$ tốt ngang với mọi máy, sai khác một hằng số.

::: theorem thm:kolm-invariance (Định lý bất biến)
Với mỗi máy $M$ có một hằng số $c_M$ sao cho $C(x) \le C_M(x) + c_M$ với mọi xâu $x$. Nếu $e$ là một chỉ số của $M$, ta có thể lấy $c_M = |\hat{e}| = 2 \lfloor \log_2(e + 1) \rfloor + 1$.
:::

::: proof
Đặt $M = M_e$. Nếu $M(p) = x$ thì $U(\hat{e} \, p) = M_e(p) = x$, và $|\hat{e} \, p| = |\hat{e}| + |p|$. Hãy lấy $p$ có độ dài $C_M(x)$.
:::

::: lean thm:kolm-invariance
:::

Đây là **định lý bất biến**. Hằng số phụ thuộc vào $M$ và vào $U$, không phụ thuộc vào $x$. Một máy $U'$ được dựng theo cùng cách từ một phép đánh số khác cũng thỏa mãn nó, nên $|C_U(x) - C_{U'}(x)| \le c$ với một hằng số $c$ và mọi $x$. Các phát biểu về $C$ “sai khác một hằng số cộng” không phụ thuộc vào lựa chọn này. @fig:kolm-invariance minh họa chứng minh.

::: figure fig:kolm-invariance {fig=f5-kolm-invariance width=0.9}
Chứng minh của định lý bất biến. Một mô tả $p$ của $x$ cho máy $M_e$ trở thành mô tả $\hat{e} \, p$ của $x$ cho $U$. Cái giá là $|\hat{e}|$ bit, như nhau với mọi $x$.
:::

::: proposition prop:kolm-upper (Các cận trên)
1. Có một hằng số $c$ với $C(x) \le |x| + c$ với mọi $x$.
2. Với mỗi hàm tính được $f$ từ các xâu vào các xâu, có một hằng số $c_f$ với $C(f(x)) \le C(x) + c_f$ với mọi $x$.
:::

::: proof
1. Áp dụng @thm:kolm-invariance cho máy $M(p) = p$, mà với nó $C_M(x) = |x|$.
2. Đặt $M(p) = f(U(p))$. Khi đó $M$ là một máy, và một $U$-mô tả $p$ của $x$ là một $M$-mô tả của $f(x)$. Vậy $C_M(f(x)) \le C(x)$, và @thm:kolm-invariance cho khẳng định.
:::

::: lean prop:kolm-upper
:::

Theo ý 1 và @thm:kolm-invariance áp dụng cho $D$, $C(x) \le \min(|x|, C_D(x)) + c$. Với $x = (01)^k$, điều này cho $C(x) \le 2 \log_2(k + 1) + c'$, nhỏ hơn rất nhiều so với $|x| = 2k$.

::: check chk:kolm-descriptions
1. Hãy tính $\mathrm{str}(10)$, $\mathrm{num}(110)$ và mã $\hat{s}$ của $s = 110$.
2. $D$ in ra gì với $0 \, 100 \, 1$ và với $0 \, 10$?
3. Vì sao định lý bất biến không cho $C(x) \le C_M(x)$, không có hằng số?
:::
