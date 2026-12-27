---
title: "Chỉ số dưới dạng một vết"
source: content/N24-integral-equations/11-index-theorems/06-gkrn-trace.md
source_hash: "9522134f"
translator: agent
reviewed_by: ""
---

Chỉ số là một số nguyên, và các toán tử $I - BA$ và $I - AB$ đo xem $B$ còn cách một nghịch đảo của $A$ bao xa. Nếu hai sai số này có vết, thì hiệu của hai vết là chỉ số. Với một toán tử Toeplitz có ký hiệu trơn, các vết là các tổng của những hệ số Fourier. Theo cách này, ta tìm được tích phân cho số vòng quấn thêm một lần nữa.

## Một công thức cho mọi toán tử

Cho $H$ là một không gian Hilbert. Nếu $X$ và $Y$ là các toán tử Hilbert-Schmidt trên $H$, thì vết của $XY$ được xác định, và $\operatorname{tr} XY = \operatorname{tr} YX$ (@prop:fdet-trace). Vết là tuyến tính: với một tổng của các tích như vậy, ta dùng cùng một cơ sở trực chuẩn và cộng các chuỗi.

::: theorem thm:gkrn-trace-formula (Công thức vết cho chỉ số) {lean="none: thư viện chỉ có vết của các toán tử hạng hữu hạn"}
Cho $A, B \in B(H)$ sao cho $I - BA$ và $I - AB$ đều là tích của hai toán tử Hilbert-Schmidt. Khi đó $A$ là một toán tử Fredholm, và
$$ \operatorname{ind} A = \operatorname{tr}(I - BA) - \operatorname{tr}(I - AB) . $$ {#eq:gkrn-trace-formula}
:::

::: proof
*Kế hoạch.* Với một nghịch đảo đặc biệt $G$ modulo các toán tử hạng hữu hạn, hai vết là hai số chiều trong chỉ số. Sau đó ta chỉ ra rằng hiệu của hai vết là như nhau với $B$ và với $G$. Bước này chỉ dùng $\operatorname{tr} XY = \operatorname{tr} YX$.

*Bước 1. Một nghịch đảo đặc biệt.* Các toán tử Hilbert-Schmidt compact, nên $A$ là một toán tử Fredholm theo @thm:gkrn-atkinson. Gọi $G$ là toán tử của @eq:gkrn-generalized-inverse. Khi đó $I - GA = P_1$ và $I - AG = P_2$ là các phép chiếu hạng hữu hạn, với hạng lần lượt là $\dim \ker A$ và $\operatorname{codim} \operatorname{ran} A$. Ta có thể chọn phần bù của $\ker A$ và phần bù của $\operatorname{ran} A$ là các phần bù trực giao, và khi đó $P_1$ và $P_2$ là các phép chiếu trực giao. Một phép chiếu trực giao hạng hữu hạn có vết bằng hạng của nó: ta tính vết trong một cơ sở trực chuẩn chứa một cơ sở của ảnh. Vậy
$$ \operatorname{tr}(I - GA) - \operatorname{tr}(I - AG) = \operatorname{ind} A . $$

*Bước 2. Hiệu của hai nghịch đảo.* Đặt $D = B - G$. Từ $B = B(AG + P_2) = (BA) G + B P_2$, ta được
$$ D = B P_2 - (I - BA) \, G . $$ {#eq:gkrn-difference}
Theo giả thiết, $I - BA = X_1 Y_1$ với các toán tử Hilbert-Schmidt. Một toán tử hạng hữu hạn là một toán tử Hilbert-Schmidt, và tích của một toán tử Hilbert-Schmidt và một toán tử bị chặn cũng vậy. Do đó $D = X_1 Y + X_2 Y_2$ với bốn toán tử Hilbert-Schmidt $X_1$, $Y = -Y_1 G$, $X_2 = B P_2$ và $Y_2 = P_2$.

*Bước 3. Hiệu của các vết.* Ta có $(I - BA) - (I - GA) = -DA$ và $(I - AB) - (I - AG) = -AD$. Với một tích $XY$ của các toán tử Hilbert-Schmidt, dùng quy tắc của vết hai lần, ta được
$$ \operatorname{tr}(XYA) = \operatorname{tr}\big( X \cdot YA \big) = \operatorname{tr}\big( YA \cdot X \big) = \operatorname{tr}\big( Y \cdot AX \big) = \operatorname{tr}\big( AX \cdot Y \big) = \operatorname{tr}(AXY) . $$ {#eq:gkrn-cycle}
Vậy $\operatorname{tr} DA = \operatorname{tr} AD$, và hiệu của hai vết là như nhau với $B$ và với $G$.
:::

Đây là **công thức vết cho chỉ số**. Vế trái của @eq:gkrn-trace-formula là một số nguyên. Vế phải là hiệu của hai tổng vô hạn, và nó không thay đổi nếu ta chọn một $B$ khác. Ta cũng có thể đọc công thức này là $\operatorname{ind} A = \operatorname{tr}(AB - BA)$, nhưng vết của hoán tử ở đây không nhất thiết bằng 0, vì bản thân $AB$ và $BA$ không có vết.

::: pitfall pit:gkrn-finite-trace (Các ma trận cỡ hữu hạn)
Với các ma trận $A$ và $B$ cỡ $n \times n$, luôn có $\operatorname{tr}(I - BA) = \operatorname{tr}(I - AB)$. Vậy ta không thể tính chỉ số từ các vết của những tích của các góc $T_n(c) \, T_n(a)$ và $T_n(a) \, T_n(c)$. Hai vết bằng nhau với mỗi $n$. Một tích như vậy khác ma trận đơn vị ở gần hàng đầu tiên *và* ở gần hàng cuối cùng. Trong giới hạn $n \to \infty$, chỉ sai số ở gần hàng đầu tiên thuộc về các toán tử trên $H^2$. Trước hết ta phải tính các tích của những ma trận vô hạn, rồi sau đó mới lấy vết.
:::

## Ký hiệu trơn

Với $a \in C(\mathbb{T})$ không có không điểm, đặt $c = \frac1a$. Theo @prop:tplz-product, toán tử $B = T(c)$ thỏa mãn
$$ I - T(c) T(a) = H(c) H(\tilde a) , \qquad I - T(a) T(c) = H(a) H(\tilde c) . $$ {#eq:gkrn-two-errors}
Bốn toán tử Hankel là các toán tử Hilbert-Schmidt nếu các hệ số của $a$ và $c$ giảm nhanh hơn một chút so với các hệ số của một hàm liên tục tổng quát.

::: lemma lem:gkrn-half-derivative (Nghịch đảo của một ký hiệu) {lean="none: thư viện không có không gian hàm này trên đường tròn"}
Giả sử $a \in C(\mathbb{T})$ không có không điểm, và giả sử $\sum_{k \in \mathbb{Z}} |k| \, |a_k|^2 < \infty$. Khi đó $c = \frac1a$ thỏa mãn $\sum_{k \in \mathbb{Z}} |k| \, |c_k|^2 < \infty$.
:::

::: proof
Cho $f \in L^2(\mathbb{T})$. Hàm $z \mapsto f(e^{it} z) - f(z)$ có các hệ số $(e^{ikt} - 1) f_k$. Với $k \ge 1$, ta có $\frac{e^{ikt} - 1}{e^{it} - 1} = 1 + e^{it} + \dots + e^{i(k-1)t}$, và theo đẳng thức Parseval, trung bình theo $t$ của bình phương môđun của nó là $k$. Với $k \le -1$, trung bình này là $|k|$, nhờ phép lấy liên hợp. Vậy
$$ \frac{1}{2\pi} \int_0^{2\pi} \frac{1}{|e^{it} - 1|^2} \int_{\mathbb{T}} |f(e^{it} z) - f(z)|^2 \, dm(z) \, dt = \sum_{k \in \mathbb{Z}} |k| \, |f_k|^2 , $$ {#eq:gkrn-half-derivative}
trong đó cả hai vế có thể là $\infty$. Mọi số hạng đều không âm, nên ta có thể đổi thứ tự tổng và tích phân.

Đặt $\delta = \min |a| > 0$. Khi đó $|c(x) - c(y)| = \frac{|a(y) - a(x)|}{|a(x) a(y)|} \le \delta^{-2} |a(x) - a(y)|$. Vậy vế trái của @eq:gkrn-half-derivative với $f = c$ không vượt quá $\delta^{-4}$ lần vế trái với $f = a$, và số này hữu hạn.
:::

::: corollary cor:gkrn-trace-symbol (Công thức vết cho một toán tử Toeplitz) {lean="none: dựa trên thm:gkrn-trace-formula"}
Giả sử $a \in C(\mathbb{T})$ không có không điểm, giả sử $\sum_{k \in \mathbb{Z}} |k| \, |a_k|^2 < \infty$, và đặt $c = \frac1a$. Khi đó
$$ \operatorname{ind} T(a) = \sum_{k \ge 1} k \, c_k \, a_{-k} - \sum_{k \ge 1} k \, a_k \, c_{-k} = - \sum_{k \in \mathbb{Z}} k \, a_k \, c_{-k} . $$ {#eq:gkrn-trace-sum}
Nếu $a$ khả vi liên tục trên đường tròn, thì số này là
$$ - \frac{1}{2\pi i} \int_{\mathbb{T}} \frac{a'(z)}{a(z)} \, dz . $$ {#eq:gkrn-trace-integral}
:::

::: proof
Theo @lem:gkrn-half-derivative và phần 2 của @cor:tplz-product-error, các toán tử trong @eq:gkrn-two-errors là tích của hai toán tử Hilbert-Schmidt. Vết của chúng là $\sum_{k \ge 1} k \, c_k a_{-k}$ và $\sum_{k \ge 1} k \, a_k c_{-k}$ theo @eq:tplz-product-trace. Bây giờ @thm:gkrn-trace-formula với $A = T(a)$ và $B = T(c)$ cho đẳng thức thứ nhất. Trong tổng thứ nhất, ta thay $k$ bằng $-k$. Điều này cho đẳng thức thứ hai.

Cho $a$ khả vi liên tục, với $a'(z) = \frac{1}{iz} \frac{d}{d\theta} a(e^{i\theta})$ tại $z = e^{i\theta}$. Hàm $z a'(z) = \frac1i \frac{d}{d\theta} a$ liên tục, và các hệ số của nó là $k a_k$ (@prop:fser-derivative). Vậy $\sum k^2 |a_k|^2 < \infty$, và giả thiết về $a$ được thỏa mãn. Với $dz = iz \, d\theta$ và đẳng thức Parseval,
$$ \frac{1}{2\pi i} \int_{\mathbb{T}} \frac{a'(z)}{a(z)} \, dz = \int_{\mathbb{T}} z a'(z) \, c(z) \, dm = \sum_{k \in \mathbb{Z}} k \, a_k \, c_{-k} . $$
:::

Tích phân trong @eq:gkrn-trace-integral là $-\operatorname{wind} a$ theo @eq:rhpr-index-integral. Vậy với các ký hiệu trơn, ta có một chứng minh thứ hai của định lý chỉ số, không dùng phép đồng luân. Chứng minh thứ nhất chỉ cần $a$ liên tục. Chứng minh thứ hai cho thấy nhiều hơn: tích phân ở vế phải trông như có thể là một số bất kỳ, nhưng nó là một số nguyên, vì nó là hiệu của hai số chiều.

::: example ex:gkrn-trace (Tích phân cho 2z + 1)
Cho $a(z) = 2z + 1$. Không điểm $-\frac12$ nằm trong đĩa, và trên đường tròn
$$ c(z) = \frac{1}{2z + 1} = \frac{1}{2z} \cdot \frac{1}{1 + \frac{1}{2z}} = \sum_{k \ge 1} (-1)^{k-1} \, 2^{-k} \, z^{-k} . $$
Vậy $c$ chỉ có các lũy thừa âm, và $T(c) T(a) = I$ một cách chính xác theo @prop:tplz-product. Vết thứ nhất là 0. Trong vết thứ hai, chỉ có $k = 1$ đóng góp: $\sum_{k \ge 1} k a_k c_{-k} = 1 \cdot 2 \cdot \frac12 = 1$. Vậy $\operatorname{ind} T(a) = 0 - 1 = -1$. Tích phân cho cùng kết quả:
$$ - \frac{1}{2\pi i} \int_{\mathbb{T}} \frac{2}{2z + 1} \, dz = -1 $$
theo thặng dư tại $-\frac12$. Toán tử $I - T(a) T(c)$ là phép chiếu lên hạt nhân của $T(c)$ dọc theo ảnh của $T(a)$. Hạt nhân này gồm các hằng số. Vậy phép chiếu có hạng 1 và vết 1.
:::

Với một ký hiệu có cả hai loại hệ số, hai vết không phải là số nguyên. Cho
$$ a(z) = z \, \exp\Big( \frac{4}{5z} - \frac{9z}{10} \Big) . $$ {#eq:gkrn-trace-symbol-example}
Ký hiệu này có số vòng quấn 1. Chương trình tìm được $\operatorname{tr}(I - T(c)T(a)) = 0.0944274$ và $\operatorname{tr}(I - T(a)T(c)) = 1.0944274$. Hiệu là $-1$, sai khác các sai số làm tròn. @fig:gkrn-trace cho thấy các số hạng của các tổng.

```go file=examples/N24/index/index.go region=traces
ak := toeplitz.Coefficients(a, points)
ck := toeplitz.Coefficients(func(z complex128) complex128 { return 1 / a(z) }, points)
for k := 1; k <= terms; k++ {
    left += complex(float64(k), 0) * ck(k) * ak(-k)
    right += complex(float64(k), 0) * ak(k) * ck(-k)
}
return left, right
```

::: figure fig:gkrn-trace {fig=n24-gkrn-trace width=0.8}
Các số hạng $k \, a_k \, c_{-k}$ ứng với ký hiệu @eq:gkrn-trace-symbol-example và $c = \frac1a$. Trong hình, không có cột nào có chiều cao nguyên, nhưng tổng của mọi cột là 1, số vòng quấn của $a$. Các cột với $k \ge 1$ có tổng là $\operatorname{tr}(I - T(a)T(c))$, và các cột với $k \le -1$ có tổng là $-\operatorname{tr}(I - T(c)T(a))$.
:::

Cách tính này cũng dùng được với hai ký hiệu khả vi liên tục $a$ và $b$. Theo @eq:tplz-product-trace,
$$ \operatorname{tr}\big( T(a) T(b) - T(b) T(a) \big) = \sum_{k \in \mathbb{Z}} k \, b_k \, a_{-k} = \frac{1}{2\pi i} \int_{\mathbb{T}} a(z) \, b'(z) \, dz . $$ {#eq:gkrn-commutator-trace}
Với $b = \frac1a$, vế trái là chỉ số của $T(a)$. William Helton và Roger Howe đã nghiên cứu vết của các hoán tử với những toán tử tổng quát hơn [@heltonhowe1975].

::: check chk:gkrn-trace
1. Tính hai vết với $a(z) = z^3$ và $c(z) = z^{-3}$.
2. Chứng minh của @thm:gkrn-trace-formula dùng ở đâu việc các sai số là tích của *hai* toán tử Hilbert-Schmidt?
3. Với $a(z) = 1 - \frac z2$, hãy tìm cả hai vết mà không cần tính toán.
:::
