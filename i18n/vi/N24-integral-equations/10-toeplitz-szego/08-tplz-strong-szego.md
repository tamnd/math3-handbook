---
title: "Định lý giới hạn mạnh"
source: content/N24-integral-equations/10-toeplitz-szego/08-tplz-strong-szego.md
source_hash: "0cd48ed7"
translator: agent
reviewed_by: ""
---

Định lý giới hạn thứ nhất cho giới hạn của $D_{n+1}/D_n$. Chính các định thức cho thông tin tinh hơn. Với ký hiệu ở đầu chương, $D_n / 2^n$ có giới hạn $\frac43$, còn với $|1 - z|^2$ thì cùng thương đó, $D_n / G^n = n + 1$, không có giới hạn. Mục này tìm giới hạn của $D_n / G^n$ khi ký hiệu có một lôgarit với các hệ số Fourier đủ nhỏ.

## Ký hiệu có lôgarit

Cho $b$ là một hàm trên $\mathbb{T}$ với
$$ \sum_{k \in \mathbb{Z}} |b_k| < \infty \qquad \text{và} \qquad \sum_{k \in \mathbb{Z}} |k| \, |b_k|^2 < \infty . $$ {#eq:tplz-smooth}
Theo điều kiện thứ nhất, $b$ liên tục (@thm:fser-absolute-convergence). Một hàm có đạo hàm cấp hai liên tục thỏa mãn cả hai điều kiện, vì khi đó $|b_k| \le \frac{C}{k^2}$. Gọi $\mathcal{W}$ là tập mọi hàm như vậy, với chuẩn
$$ \lVert b \rVert_{\mathcal{W}} = \sum_k |b_k| + \Big( \sum_k |k| \, |b_k|^2 \Big)^{1/2} . $$

::: lemma lem:tplz-algebra (Một đại số các ký hiệu) {lean="none: thư viện không có đại số các hàm này trên đường tròn"}
Nếu $b, c \in \mathcal{W}$, thì $bc \in \mathcal{W}$ và $\lVert bc \rVert_{\mathcal{W}} \le \lVert b \rVert_{\mathcal{W}} \lVert c \rVert_{\mathcal{W}}$. Hơn nữa, $e^b \in \mathcal{W}$.
:::

::: proof
Các hệ số của tích là $(bc)_k = \sum_l b_l c_{k-l}$. Vậy $\sum_k |(bc)_k| \le \sum_l |b_l| \cdot \sum_l |c_l|$. Vì $\sqrt{|k|} \le \sqrt{|l|} + \sqrt{|k - l|}$, ta có
$$ \sqrt{|k|} \, |(bc)_k| \le \sum_l \sqrt{|l|} \, |b_l| \, |c_{k-l}| + \sum_l |b_l| \, \sqrt{|k-l|} \, |c_{k-l}| . $$
Mỗi tổng ở vế phải là tích chập của một dãy trong $\ell^1$ và một dãy trong $\ell^2$. Theo bất đẳng thức tam giác trong $\ell^2$, chuẩn của tích chập này trong $\ell^2$ không vượt quá tích của hai chuẩn. Đặt $\beta_1 = \sum_k |b_k|$ và $\beta_2 = \big( \sum_k |k| |b_k|^2 \big)^{1/2}$, và đặt $\gamma_1$, $\gamma_2$ tương tự cho $c$. Ta được
$$ \lVert bc \rVert_{\mathcal{W}} \le \beta_1 \gamma_1 + \beta_2 \gamma_1 + \beta_1 \gamma_2 \le (\beta_1 + \beta_2)(\gamma_1 + \gamma_2) . $$
Vậy $\lVert b^n \rVert_{\mathcal{W}} \le \lVert b \rVert_{\mathcal{W}}^n$. Không gian $\mathcal{W}$ đầy đủ, vì đây là một không gian dãy có trọng số. Do đó chuỗi $\sum_n \frac{b^n}{n!}$ hội tụ trong $\mathcal{W}$. Chuỗi này cũng hội tụ đều tới $e^b$, nên $e^b \in \mathcal{W}$.
:::

Bây giờ cho $a = e^b$ với $b \in \mathcal{W}$. Ta tách $b$ thành trung bình của nó và hai nửa, rồi lấy hàm mũ:
$$ b_+ = \sum_{k \ge 1} b_k z^k , \quad b_- = \sum_{k \ge 1} b_{-k} z^{-k} , \qquad a_+ = e^{b_+} , \quad a_- = e^{b_-} , \quad G = e^{b_0} , \qquad a = G \, a_- \, a_+ . $$ {#eq:tplz-factors}
Các hàm $b_+$ và $a_+^{\pm 1} = e^{\pm b_+}$ thuộc $H^\infty$, vì tích của các hàm trong $H^\infty$ thuộc $H^\infty$ và chuỗi của hàm mũ hội tụ đều. Tương tự, $\overline{b_-}$ và $\overline{a_-^{\pm 1}}$ thuộc $H^\infty$. Tất cả các hàm này có trung bình bằng 1 hoặc 0: $(a_\pm^{\pm 1})_0 = 1$ và $(b_\pm)_0 = 0$.

::: pitfall pit:tplz-no-log (Một ký hiệu không có không điểm chưa chắc là một hàm mũ)
Hàm $z$ liên tục và không có không điểm trên đường tròn, nhưng hàm này không có dạng $e^b$ với $b$ liên tục. Một hàm $b$ như vậy phải là $i\theta$ cộng một hằng số, và hàm này nhảy một lượng $2\pi i$ sau một vòng. Định lý giới hạn mạnh sai với các ký hiệu loại này. Với $a = z \big( \frac52 - z - \frac1z \big)$, các định thức là $D_n(a) = (-1)^n$ (@exr:tplz-winding-one). Nhân tử $z$ có môđun 1, nhưng nó phá hủy sự tăng như $2^n$.
:::

## Định lý

::: theorem thm:tplz-strong-szego (Định lý giới hạn mạnh của Szegő) {lean="none: thư viện không có định thức Toeplitz của một ký hiệu và không có định thức của toán tử"}
Cho $a = e^b$, trong đó $\sum_k |b_k| < \infty$ và $\sum_k |k| \, |b_k|^2 < \infty$. Khi đó
$$ \lim_{n \to \infty} \frac{D_n(a)}{G^n} = \exp \Big( \sum_{k=1}^{\infty} k \, b_k \, b_{-k} \Big) , \qquad G = e^{b_0} . $$ {#eq:tplz-strong-szego}
:::

::: proof
Ý tưởng: hai nhân tử $a_+$ và $a_-$ cho các ma trận tam giác với số 1 trên đường chéo. Nếu ta nhân ma trận của $T(a)$ với các nghịch đảo của chúng từ đúng phía, thì góc của tích là tích của các góc, và định thức không thay đổi. Toán tử mới là toán tử đồng nhất cộng một toán tử lớp vết, và nó là một tích của bốn hàm mũ.

*Bước 1: các nhân tử.* Đặt $X = T(b_+)$ và $Y = T(b_-)$. Với các hàm trong $H^\infty$, toán tử Toeplitz là phép nhân, nên $T(b_+^n) = X^n$. Chuỗi của hàm mũ hội tụ đều, nên $T(a_+^{\pm 1}) = e^{\pm X}$. Theo trường hợp thứ hai của @prop:tplz-product, ta cũng có $T(b_-^n) = Y^n$ và $T(a_-^{\pm 1}) = e^{\pm Y}$. Với @eq:tplz-three-factors cho các ký hiệu $a_-$, $1$ và $a_+$, ta được
$$ T(a) = G \, T(a_-) \, T(a_+) = G \, e^{Y} e^{X} . $$ {#eq:tplz-ul}
Đặt
$$ A = \frac1G \, T(a_+^{-1}) \, T(a) \, T(a_-^{-1}) = e^{-X} e^{Y} e^{X} e^{-Y} . $$ {#eq:tplz-four}

*Bước 2: các góc.* Gọi $\Pi_n$ là phép chiếu của $H^2$ lên không gian các đa thức bậc nhỏ hơn $n$. Ma trận của $L = T(a_+^{-1})$ là tam giác dưới với số 1 trên đường chéo. Trong $n$ hàng đầu của ma trận này, chỉ $n$ cột đầu khác 0, nên $\Pi_n L = \Pi_n L \Pi_n$. Ma trận của $U = T(a_-^{-1})$ là tam giác trên với số 1 trên đường chéo, và $U \Pi_n = \Pi_n U \Pi_n$. Do đó
$$ \Pi_n A \Pi_n = \frac1G \, (\Pi_n L \Pi_n) (\Pi_n T(a) \Pi_n) (\Pi_n U \Pi_n) . $$
Ma trận thứ nhất và ma trận thứ ba có định thức 1. Vậy
$$ \det (\Pi_n A \Pi_n) = \frac{D_n(a)}{G^n} , $$ {#eq:tplz-corner-det}
trong đó định thức là định thức của một ma trận cỡ $n$.

*Bước 3: hoán tử.* Vì $\overline{b_-} \in H^\infty$ và $b_+ \in H^\infty$, @prop:tplz-product cho
$$ T(b_-) T(b_+) = T(b_- b_+) , \qquad T(b_+) T(b_-) = T(b_+ b_-) - H(b_+) H(\tilde b_-) . $$
Vậy $YX - XY = H(b_+) H(\tilde b_-)$. Theo @prop:tplz-hankel-compact và @eq:tplz-smooth, cả hai nhân tử đều là toán tử Hilbert-Schmidt. Vết là $\sum_{k \ge 1} k \, b_k b_{-k}$, theo @eq:tplz-product-trace.

*Bước 4: giới hạn.* Theo @thm:tplz-exponentials, $A - I$ là một toán tử lớp vết, và $\det A = \exp \sum_{k \ge 1} k \, b_k b_{-k}$. Theo phần 1 của @thm:fdet-trace-class-determinant, $\det(\Pi_n A \Pi_n) \to \det A$. Cùng với @eq:tplz-corner-det, đây là điều phải chứng minh.
:::

Đây là **định lý giới hạn mạnh của Szegő**. Hai lôgarit liên tục của $a$ khác nhau một hằng số $2\pi i m$ với $m$ là một số nguyên. Vậy $G$ và giới hạn không phụ thuộc vào cách chọn $b$. Harold Widom là người đầu tiên chứng minh định lý này bằng toán tử [@widom1976]. Chứng minh ở trên theo một phiên bản đơn giản hơn của Estelle Basor và William Helton, được bài tổng quan [@deiftitskrasovsky2013] trình bày. @fig:tplz-triangular cho thấy vì sao trong bước 2, góc cỡ $n$ của một tích ba nhân tử là một tích của các góc.

::: figure fig:tplz-triangular {fig=n24-tplz-triangular width=0.95}
Ba nhân tử trong bước 2: ma trận tam giác dưới của $T(a_+^{-1})$, ma trận của $T(a)$, và ma trận tam giác trên của $T(a_-^{-1})$. Các hình vuông nét đậm là các góc cỡ $n$. Trong tích, $n$ hàng đầu ở bên trái và $n$ cột đầu ở bên phải chỉ gặp góc của ma trận ở giữa.
:::

Thứ tự trong @eq:tplz-ul là cốt yếu. Toán tử tam giác trên $T(a_-)$ đứng ở bên trái. Trong tích $T(a_+) T(a_-)$, với nhân tử tam giác dưới ở bên trái, góc là tích của các góc, và định thức của góc này đúng bằng 1 với mỗi $n$. Đây là cách phân tích thông thường của một ma trận bằng phép khử. Nhưng $G \, T(a_+) T(a_-)$ không phải là $T(a)$. Số mũ trong định lý đo xem thứ tự quan trọng đến mức nào. Số mũ này là vết của hoán tử $YX - XY$ của hai lôgarit $X = T(b_+)$ và $Y = T(b_-)$ của hai nhân tử.

::: algorithm alg:tplz-constants (Các hằng số của định lý giới hạn mạnh)
Đầu vào: một hàm `b` trả về hệ số Fourier $b_k$ của $b = \log a$, và số các số hạng. Đầu ra: $G = e^{b_0}$ và giới hạn trong @eq:tplz-strong-szego. Đây là hàm `Constants` của gói `examples/N24/toeplitz`.

```go file=examples/N24/toeplitz/toeplitz.go region=constants
sum := complex(0, 0)
for k := 1; k <= terms; k++ {
    sum += complex(float64(k), 0) * b(k) * b(-k)
}
return cmplx.Exp(b(0)), cmplx.Exp(sum)
```
:::

## Ba ký hiệu

Với ký hiệu ở đầu chương $\frac52 - z - \frac1z$, ta đã tìm được $b_0 = \log 2$ và $b_k = - \frac{2^{-|k|}}{|k|}$ trong @sec:tplz-opening. Cả hai điều kiện đều đúng, và giới hạn của $D_n / 2^n$ là $\exp \sum_{k \ge 1} \frac{4^{-k}}{k} = \frac43$. Vậy cả hai câu hỏi ở đầu chương đều đã có câu trả lời.

::: example ex:tplz-exponential-symbol (Số e là một giới hạn của các định thức)
Cho $a(z) = e^{z + 1/z}$. Ở đây $b_1 = b_{-1} = 1$, và mọi $b_k$ khác đều bằng 0. Vậy $G = 1$, và giới hạn của $D_n(a)$ là $e^1 = 2.718281828\dots$. Tích của hai chuỗi hàm mũ cho các phần tử $a_k = \sum_{m \ge 0} \frac{1}{m! \, (m + |k|)!}$. Toán tử $A$ là toán tử trong @ex:tplz-four-shifts.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $D_n(a)$ | 2.27959 | 2.66638 | 2.71486 | 2.71814 | 2.718278 | 2.7182817 |
| $e - D_n(a)$ | $4.4 \cdot 10^{-1}$ | $5.2 \cdot 10^{-2}$ | $3.4 \cdot 10^{-3}$ | $1.4 \cdot 10^{-4}$ | $4.1 \cdot 10^{-6}$ | $8.6 \cdot 10^{-8}$ |

Các định thức hội tụ nhanh hơn mọi lũy thừa $q^n$ với $0 < q < 1$.
:::

::: example ex:tplz-constant-determinants (Các định thức không thay đổi)
Cho $a = \frac{1}{|1 - z/2|^2}$. Từ chuỗi hình học, ta được $a_k = \frac43 \, 2^{-|k|}$, chẳng hạn $a_0 = \sum_{k \ge 0} 4^{-k} = \frac43$. Lúc này $b_k = \frac{2^{-|k|}}{|k|}$ với $k \ne 0$ và $b_0 = 0$. Vậy $G = 1$, và định lý giới hạn mạnh cho giới hạn $\frac43$. Ở đây các định thức là $D_n(a) = \frac43$ với mỗi $n \ge 1$. Thật vậy, với $n \ge 1$ ta được phép dùng đa thức $q = 1 - \frac z2$ trong @lem:tplz-least, và $\int |q|^2 a \, dm = 1$. Thương $D_{n+1}/D_n$ không nhỏ hơn $G(a) = 1$, nên bằng 1. Và $D_1 = a_0 = \frac43$.
:::

Với một hàm thực $b$, ta có $b_{-k} = \overline{b_k}$. Khi đó $a > 0$, và giới hạn là $\exp \sum_{k \ge 1} k |b_k|^2 \ge 1$. Các thương $D_{n+1}/D_n$ không nhỏ hơn $G$, theo @lem:tplz-least và @thm:tplz-first-szego. Vậy các số $D_n / G^n$ không bao giờ giảm, và chúng tiến tới giới hạn, như trong @fig:tplz-ratios.

## Một công thức chính xác

Alexei Borodin và Andrei Okounkov đã tìm ra một đồng nhất thức mà trong đó ta thấy được định lý giới hạn với $n$ hữu hạn [@borodinokounkov2000]. Trước họ, Jeffrey Geronimo và Kenneth Case đã có một công thức loại này [@geronimocase1979].

::: theorem thm:tplz-borodin-okounkov (Borodin và Okounkov) {lean="none: thư viện không có định thức Toeplitz của một ký hiệu, và cuốn sách phát biểu định lý này mà không chứng minh"}
Cho $a = e^b$ như trong @thm:tplz-strong-szego, với $E = \exp \sum_{k \ge 1} k \, b_k b_{-k}$. Đặt $c = \frac{a_-}{a_+}$ và $d = \frac{a_+}{a_-}$, và đặt $Q_n = I - \Pi_n$. Khi đó với mỗi $n \ge 1$,
$$ D_n(a) = G^n \, E \, \det \big( I - Q_n H(c) H(\tilde d) Q_n \big) . $$ {#eq:tplz-borodin-okounkov}
:::

Ta không chứng minh định lý này, nhưng ta có thể thấy nó xuất phát từ đâu. Nghịch đảo của $A$ là $e^{Y} e^{-X} \cdot e^{-Y} e^{X} = T(c) \, T(d)$. Theo @prop:tplz-product và $cd = 1$, toán tử này là $I - H(c) H(\tilde d)$. Với một ma trận khả nghịch $A$, góc của $A$ và góc đối diện của $A^{-1}$ liên hệ với nhau bằng đồng nhất thức $\det \Pi_n A \Pi_n = \det A \cdot \det Q_n A^{-1} Q_n$. Nếu ta áp dụng đồng nhất thức này cho toán tử $A$ của ta, thì vế trái là $D_n / G^n$, và $\det A = E$.

Công thức này cũng cho độ lớn của sai số. Toán tử $Q_n H(c) H(\tilde d) Q_n$ chỉ chứa các hệ số $c_k$ và $d_{-k}$ với $k > n$. Với ký hiệu $e^{z + 1/z}$, chúng giảm như $\frac{1}{k!}$. Điều này giải thích hàng cuối của bảng trong @ex:tplz-exponential-symbol. Số hạng lớn nhất trong vết của $H(c) H(\tilde d)$ trên phần này là $c_{n+1} d_{-(n+1)}$, nên $e - D_n$ xấp xỉ $\frac{e}{((n+1)!)^2}$. Với $n = 5$, số này là $5.2 \cdot 10^{-6}$, còn bảng cho $4.1 \cdot 10^{-6}$.

::: check chk:tplz-strong-szego
1. Định lý nói gì với $a = e^{xz + y/z}$, trong đó $x, y \in \mathbb{C}$? Với những $x, y$ nào thì giới hạn bằng 1?
2. Trong hai ma trận của $T(a_+)$ và $T(a_-)$, ma trận nào là tam giác dưới? Tính tích của hai góc cỡ 2 theo cả hai thứ tự với $a_+ = 1 - \frac z2$ và $a_- = 1 - \frac{1}{2z}$. Có tích nào trong hai tích này bằng $\frac12 T_2(a)$ với ký hiệu ở đầu chương không?
3. Định lý có áp dụng được cho $a = |1 - z|^2$ không?
:::
