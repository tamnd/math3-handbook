---
title: "Toán tử Hankel"
source: content/N24-integral-equations/10-toeplitz-szego/04-tplz-hankel.md
source_hash: "3bef3584"
translator: agent
reviewed_by: ""
---

Công thức $T(ab) - T(a) T(b) = H(a) H(\tilde b)$ chuyển sai số của tích vào hai toán tử Hankel. Mục này chỉ ra rằng sai số ấy nhỏ trong nhiều trường hợp: nó là một toán tử compact nếu một trong hai ký hiệu liên tục.

## Khi nào một toán tử Hankel là compact

::: proposition prop:tplz-hankel-compact (Toán tử Hankel compact) {lean="none: thư viện không có toán tử Hankel"}
Cho $a \in L^\infty(\mathbb{T})$.

1. Nếu $a$ liên tục, thì $H(a)$ compact.
2. Toán tử $H(a)$ là một toán tử Hilbert-Schmidt khi và chỉ khi $\sum_{k \ge 1} k \, |a_k|^2 < \infty$. Trong trường hợp này
$$ \lVert H(a) \rVert_{\mathrm{HS}}^2 = \sum_{k=1}^{\infty} k \, |a_k|^2 . $$ {#eq:tplz-hankel-hs}
:::

::: proof
1. Cho $a$ liên tục. Trung bình Fejér $\sigma_N a$ có hệ số $\big( 1 - \frac{|k|}{N+1} \big) a_k$ với $|k| \le N$, và hệ số 0 với các $k$ khác (@prop:fejr-fejer-formula). Vậy ma trận của $H(\sigma_N a)$ chỉ có hữu hạn phần tử khác 0, và $H(\sigma_N a)$ có hạng hữu hạn. Ta có $\lVert H(b) \rVert \le \lVert b \rVert_\infty$ với mỗi $b \in L^\infty(\mathbb{T})$, vì $J$ bảo toàn chuẩn và $\lVert P \rVert = 1$. Vậy
$$ \lVert H(a) - H(\sigma_N a) \rVert \le \lVert a - \sigma_N a \rVert_\infty \longrightarrow 0 $$
theo định lý Fejér (@thm:fejr-fejer). Một giới hạn theo chuẩn của các toán tử hạng hữu hạn là compact (@prop:fred-ideal).

2. Bình phương của chuẩn Hilbert-Schmidt là tổng của $|a_{j+k+1}|^2$ theo mọi $j, k \ge 0$ (@def:cst-hilbert-schmidt). Số $l = j + k + 1$ xuất hiện với đúng $l$ cặp $(j, k)$.
:::

::: corollary cor:tplz-product-error (Sai số của một tích) {lean="none: thư viện không có toán tử Toeplitz và toán tử Hankel"}
Cho $a, b \in L^\infty(\mathbb{T})$.

1. Nếu $a$ hoặc $b$ liên tục, thì $T(ab) - T(a) T(b)$ compact.
2. Nếu $\sum_{k \ge 1} k \, |a_k|^2 < \infty$ và $\sum_{k \ge 1} k \, |b_{-k}|^2 < \infty$, thì $T(ab) - T(a) T(b)$ là một tích của hai toán tử Hilbert-Schmidt, và vết của nó là
$$ \operatorname{tr} \big( T(ab) - T(a) T(b) \big) = \sum_{k=1}^{\infty} k \, a_k \, b_{-k} . $$ {#eq:tplz-product-trace}
:::

::: proof
Theo @prop:tplz-product, hiệu này là $H(a) H(\tilde b)$. Nếu $a$ liên tục, thì nhân tử thứ nhất compact. Nếu $b$ liên tục, thì $\tilde b$ liên tục và nhân tử thứ hai compact. Theo @prop:fred-ideal, phần 1 được chứng minh. Với phần 2, cả hai nhân tử đều là toán tử Hilbert-Schmidt theo @prop:tplz-hankel-compact, vì $\tilde b_k = b_{-k}$. Trong cơ sở $1, z, z^2, \dots$, vết theo @prop:fdet-trace là
$$ \sum_{j \ge 0} \sum_{k \ge 0} a_{j+k+1} \, \tilde b_{k+j+1} = \sum_{l \ge 1} l \, a_l \, b_{-l} . $$
:::

Trong phần 2, mỗi điều kiện, cho $a$ và cho $b$, chỉ nói về một nửa các hệ số. Số ở @eq:tplz-product-trace là tổng trong số mũ của định lý giới hạn mạnh. Trong @sec:tplz-strong-szego, tổng ấy xuất phát từ chính công thức này.

## Ma trận Hilbert

Ma trận Hilbert có các phần tử $\frac{1}{j + k + 1}$, $j, k \ge 0$. N7 đã chỉ ra rằng ma trận này bị chặn trên $\ell^2$ với chuẩn không vượt quá $\pi$ (@thm:bop-hilbert-inequality). Đây là một ma trận Hankel, và một ký hiệu cho ta một chứng minh thứ hai.

::: example ex:tplz-hilbert (Ma trận Hilbert và ký hiệu của nó)
Ta tìm một hàm bị chặn $a$ với $a_k = \frac1k$ khi $k \ge 1$. Ý tưởng đầu tiên là $\sum_{k \ge 1} \frac{z^k}{k} = - \log(1 - z)$, nhưng hàm này không bị chặn ở gần $z = 1$. Một ma trận Hankel không dùng các hệ số với $k \le 0$. Vậy ta được tự chọn các hệ số đó, và ta lấy
$$ a(e^{i\theta}) = i(\pi - \theta) , \qquad 0 < \theta < 2\pi . $$
Với $k \ne 0$, tích phân từng phần cho
$$ a_k = \frac{i}{2\pi} \int_0^{2\pi} (\pi - \theta) e^{-ik\theta} \, d\theta = \frac{i}{2\pi} \cdot \frac{2\pi}{ik} = \frac1k , $$
và $a_0 = 0$. Vậy $H(a)$ là ma trận Hilbert, và $\lVert H(a) \rVert \le \lVert a \rVert_\infty = \pi$. Ký hiệu có bước nhảy tại $z = 1$, từ $-i\pi$ đến $i\pi$.

Ma trận Hilbert không compact. Đặt $f_n = n^{-1/2} (1 + z + \dots + z^{n-1})$. Đây là một vectơ đơn vị, và
$$ \langle f_n, H(a) f_n \rangle = \frac1n \sum_{j, k = 0}^{n-1} \frac{1}{j + k + 1} \ge \frac1n \cdot \frac{n^2}{2n} = \frac12 . $$
Mặt khác, $\langle g, f_n \rangle \to 0$ với mỗi đa thức $g$, và vì các $f_n$ là vectơ đơn vị nên điều này đúng với mỗi $g \in H^2$. Vậy $f_n$ hội tụ yếu tới 0. Nếu $H(a)$ compact, thì $\lVert H(a) f_n \rVert_2 \to 0$ theo @prop:fred-weak-to-norm. Điều này mâu thuẫn với cận dưới $\frac12$.
:::

Chuẩn này đúng bằng $\pi$ (@exr:tplz-hilbert-norm). Các góc hữu hạn tiến đến chuẩn đó rất chậm. Giá trị kỳ dị lớn nhất của góc cỡ $n$ là 1.907 với $n = 20$, 2.274 với $n = 200$ và 2.501 với $n = 2000$. @fig:tplz-hankel so sánh các giá trị kỳ dị này với các giá trị kỳ dị ứng với một ký hiệu trơn.

::: figure fig:tplz-hankel {fig=n24-tplz-hankel width=0.8}
Các giá trị kỳ dị $s_1, \dots, s_9$ trên thang lôgarit. Các điểm thấp nhất ứng với $H(a)$, trong đó $a(z) = e^z$. Ba dãy điểm còn lại ứng với các góc của ma trận Hilbert có cỡ $n = 20$, $200$ và $2000$, từ dưới lên trên.
:::

Với $a(z) = e^z$, các phần tử là $\frac{1}{(j+k+1)!}$, và các giá trị kỳ dị giảm nhanh hơn mọi cấp số nhân. Với ma trận Hilbert, từng giá trị kỳ dị của các góc đều tăng theo $n$.

## Ký hiệu tốt nhất

Các hàm khác nhau có cùng các hệ số $a_1, a_2, \dots$ cho cùng một toán tử Hankel. Chuẩn của toán tử không vượt quá chuẩn max của mỗi hàm trong số đó. Zeev Nehari chứng minh rằng cận tốt nhất trong các cận này chính là chuẩn của toán tử. Ta phát biểu mà không chứng minh định lý của ông và định lý của Philip Hartman về tính compact. Các chứng minh có trong [@nehari1957], [@hartman1958] và [@bottchersilbermann2006, Chương 2].

::: theorem thm:tplz-nehari (Định lý Nehari) {lean="none: thư viện không có toán tử Hankel, và cuốn sách phát biểu định lý này mà không chứng minh"}
Cho $\alpha_1, \alpha_2, \dots$ là các số phức. Ma trận $(\alpha_{j+k+1})_{j, k \ge 0}$ cho một toán tử bị chặn trên $H^2$ khi và chỉ khi có một hàm $b \in L^\infty(\mathbb{T})$ sao cho $b_k = \alpha_k$ với mọi $k \ge 1$. Trong trường hợp này, chuẩn của toán tử là giá trị nhỏ nhất của $\lVert b \rVert_\infty$ trên mọi hàm $b$ như vậy, và có một hàm $b$ đạt được giá trị đó.
:::

::: theorem thm:tplz-hartman (Định lý Hartman) {lean="none: thư viện không có toán tử Hankel, và cuốn sách phát biểu định lý này mà không chứng minh"}
Cho $a \in L^\infty(\mathbb{T})$. Toán tử $H(a)$ compact khi và chỉ khi có một hàm liên tục $b$ trên $\mathbb{T}$ sao cho $b_k = a_k$ với mọi $k \ge 1$.
:::

Ta gọi kết quả thứ nhất là **định lý Nehari**. Định lý này nói rằng ví dụ ở trên đã tìm ra ký hiệu tốt nhất. Mỗi hàm bị chặn $b$ có $b_k = \frac1k$ với mọi $k \ge 1$ đều có $\lVert b \rVert_\infty \ge \pi$, vì chuẩn của ma trận Hilbert là $\pi$. Kết quả thứ hai là mệnh đề đảo của phần 1 trong @prop:tplz-hankel-compact, ở dạng tốt nhất có thể. Vậy không có hàm liên tục nào có các hệ số $\frac1k$ với $k \ge 1$.

::: pitfall pit:tplz-hankel-symbol (Ký hiệu không duy nhất)
Một toán tử Toeplitz xác định ký hiệu của nó, và $\lVert T(a) \rVert = \lVert a \rVert_\infty$. Cả hai khẳng định này đều không đúng với toán tử Hankel. Toán tử $H(a)$ bằng 0 với $a = z^{-1}$, và cũng bằng 0 với mỗi hằng số $a$. Đừng kết luận từ một ký hiệu lớn rằng toán tử Hankel lớn, hoặc từ một ký hiệu không liên tục rằng $H(a)$ không compact. Nếu $\overline{a} \in H^\infty$, thì $H(a) = 0$, kể cả khi $a$ không liên tục.
:::

::: check chk:tplz-hankel
1. Viết ra ma trận của $H(z^3)$. Hạng và chuẩn Hilbert-Schmidt của ma trận này là bao nhiêu?
2. Cho $a_k = 2^{-k}$ với $k \ge 1$. Tính $\lVert H(a) \rVert_{\mathrm{HS}}$ bằng @eq:tplz-hankel-hs. Ma trận này có hạng 1. Điều đó nói gì về $\lVert H(a) \rVert$?
3. Toán tử $T(ab) - T(a) T(b)$ có compact với $a = z + z^{-1}$ và mỗi $b \in L^\infty(\mathbb{T})$ không?
:::
