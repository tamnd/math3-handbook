---
title: "Định lý Calderón-Zygmund"
source: content/N13-harmonic-analysis/04-singular-integrals/04-hcz-main.md
source_hash: "ba863a82"
translator: agent
reviewed_by: ""
---

Xuất phát điểm của @thm:hcz-weak là một cận trên $L^2$. Với một tích chập, bây giờ ta tìm cận này từ chính nhân của nó. Cho $K$ là một hàm Borel trên $\mathbb{R}^n \setminus \{0\}$, và cho $A > 0$. Ta dùng ba điều kiện.
$$ |K(x)| \le A \, |x|^{-n} \qquad (x \ne 0) , $$ {#eq:hcz-size}
$$ \int_{|x| > 2|y|} |K(x - y) - K(x)| \, dx \le A \qquad (y \in \mathbb{R}^n) , $$ {#eq:hcz-smooth}
$$ \bigg| \int_{r < |x| < R} K(x) \, dx \bigg| \le A \qquad (0 < r < R) . $$ {#eq:hcz-cancel}
Điều kiện thứ nhất chặn độ lớn, và điều kiện thứ hai là điều kiện Hörmander. Điều kiện thứ ba là điều kiện triệt tiêu. Theo @eq:hcz-log nó sai với $|x|^{-n}$, và nó đúng nếu $K$ có trung bình $0$ trên mỗi mặt cầu quanh $0$.

Tích phân của $K(y) f(x - y)$ không hội tụ tuyệt đối, nên ta cắt bỏ một hình cầu quanh $0$. Với $0 < \varepsilon < R$ cho
$$ T_{\varepsilon,R} f(x) = \int_{\varepsilon < |y| < R} K(y) f(x - y) \, dy , \qquad T_\varepsilon f(x) = \int_{|y| > \varepsilon} K(y) f(x - y) \, dy . $$ {#eq:hcz-truncation}
Đây là các tích phân bị cắt của tích chập với $K$. Nhân của $T_{\varepsilon,R}$ thuộc $L^1$, nên $T_{\varepsilon,R}$ đưa mỗi $L^p$ vào chính nó. Chuẩn mà bất đẳng thức Young cho tăng như $\log \frac R\varepsilon$. Với $f \in L^p$ và $1 \le p < \infty$, $T_\varepsilon f(x)$ hội tụ tuyệt đối với mỗi $x$ theo bất đẳng thức Hölder, vì $|y|^{-n} 1_{\{|y| > \varepsilon\}}$ bị chặn và thuộc $L^{p'}$.

## Cận trên $L^2$

Một phép cắt tạo ra một bước nhảy của nhân. Bước nhảy chỉ tốn một hằng số, vì nó nằm trong các lớp vỏ cầu mà hai bán kính có tỉ số bị chặn.

::: lemma lem:hcz-truncated (Các nhân bị cắt) {lean="none: new; Mathlib has no conditions on singular kernels"}
Cho $K$ thỏa mãn @eq:hcz-size và @eq:hcz-smooth, và cho $k = K 1_{\{\varepsilon < |x| < R\}}$ với $0 < \varepsilon < R$. Khi đó
$$ \int_{|x| > 2|y|} |k(x - y) - k(x)| \, dx \le (1 + 2 n \omega_n \log 3) \, A \qquad (y \in \mathbb{R}^n) . $$
:::

::: proof
Cho $|x| > 2|y|$, nên $\frac12 |x| < |x - y| < \frac32 |x|$. Nếu cả $x$ và $x - y$ nằm trong lớp vỏ $S = \{\varepsilon < |x| < R\}$, thì hàm dưới dấu tích phân là $|K(x - y) - K(x)|$, và các $x$ này đóng góp không quá $A$. Nếu không điểm nào thuộc $S$, hàm dưới dấu tích phân bằng $0$.

Cho chỉ có $x$ thuộc $S$. Khi đó $|x - y| \le \varepsilon$ hoặc $|x - y| \ge R$, nên $\varepsilon < |x| < 2 \varepsilon$ hoặc $\frac23 R < |x| < R$. Theo @eq:hcz-size và @eq:hcz-log các $x$ này đóng góp không quá $A n \omega_n (\log 2 + \log \frac32) = A n \omega_n \log 3$. Cho chỉ có $w = x - y$ thuộc $S$. Khi đó $|x| \le \varepsilon$ hoặc $|x| \ge R$, nên $\varepsilon < |w| < \frac32 \varepsilon$ hoặc $\frac12 R < |w| < R$. Phần đóng góp lại không quá $A n \omega_n \log 3$.
:::

::: lemma lem:hcz-l2 (Các tích phân bị cắt trên $L^2$) {lean="none: new; Mathlib has no singular integrals"}
Cho $K$ thỏa mãn @eq:hcz-size, @eq:hcz-smooth và @eq:hcz-cancel. Khi đó với mọi $0 < \varepsilon < R$ và $\xi \in \mathbb{R}^n$
$$ \bigg| \int_{\varepsilon < |x| < R} K(x) \, e^{-2\pi i x \cdot \xi} \, dx \bigg| \le C_n A . $$ {#eq:hcz-l2}
Vậy $\lVert T_{\varepsilon,R} f \rVert_2 \le C_n A \lVert f \rVert_2$ với mọi $f \in L^2(\mathbb{R}^n)$.
:::

Chứng minh là @exr:hcz-l2. Tích phân được tách tại $|x| = \frac{1}{|\xi|}$, độ dài một chu kỳ của sóng. Với $|x|$ nhỏ hơn, sóng gần bằng $1$, và @eq:hcz-cancel áp dụng được. Với $|x|$ lớn hơn, một phép dịch đi $z = \frac{\xi}{2|\xi|^2}$ đổi dấu của sóng. Vậy tích phân là một nửa của một tích phân với $k(x) - k(x - z)$, và @lem:hcz-truncated chặn nó. Điều kiện về độ lớn @eq:hcz-size chặn sai số với $|x|$ nhỏ, và chặn cả lớp vỏ mà phép dịch để thừa ra.

Cận trên $L^2$ suy ra từ định lý Plancherel, vì $T_{\varepsilon,R}$ có nhân tử trong @eq:hcz-l2. Điều kiện @eq:hcz-cancel cũng là cần. Tích phân của nó là giá trị của nhân tử này tại $\xi = 0$, nên giá trị tuyệt đối của tích phân đó không quá chuẩn của $T_{\varepsilon,R}$ trên $L^2$ (@exr:fpde-multiplier-norm).

## Định lý

::: theorem thm:hcz-main (Định lý Calderón-Zygmund) {lean="none: new; the Carleson project bounds truncated operators, but Mathlib has no singular integrals"}
Cho $K$ là một hàm Borel trên $\mathbb{R}^n \setminus \{0\}$ thỏa mãn @eq:hcz-size, @eq:hcz-smooth và @eq:hcz-cancel với hằng số $A$.

1. Với mọi $\varepsilon > 0$, $\alpha > 0$ và $1 < p < \infty$,
$$ \lVert T_\varepsilon f \rVert_p \le C_n \, A \max(p, p') \, \lVert f \rVert_p \quad (f \in L^p) , \qquad |\{|T_\varepsilon f| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1 \quad (f \in L^1) . $$ {#eq:hcz-main}
Các cận này cũng đúng cho $T_{\varepsilon,R}$ với $0 < \varepsilon < R$.
2. Giả sử giới hạn $L = \lim_{\varepsilon \to 0} \int_{\varepsilon < |x| < 1} K(x) \, dx$ tồn tại. Khi đó có một toán tử tuyến tính $T$ trên tổng của mọi $L^p(\mathbb{R}^n)$ với $1 \le p < \infty$ sao cho $T_\varepsilon f \to Tf$ trong $L^p$ với $f \in L^p$, $1 < p < \infty$, và $T_\varepsilon f \to Tf$ theo độ đo với $f \in L^1$. Nó thỏa mãn các cận @eq:hcz-main.
3. Dưới điều kiện của phần 2, $T$ có nhân $K(x - y)$ ngoài đường chéo, và $T(f(\cdot - h))(x) = (Tf)(x - h)$ với $h \in \mathbb{R}^n$. Với $f \in C^1(\mathbb{R}^n)$ có giá compact, $T_\varepsilon f(x)$ hội tụ tại mỗi $x$, đều theo $x$.
:::

::: proof
*Phần 1.* Toán tử $T_{\varepsilon,R}$ có nhân $k(x - y)$ với $k = K 1_{\{\varepsilon < |x| < R\}}$, một hàm bị chặn. Theo @lem:hcz-truncated và @lem:hcz-l2 các giả thiết của @thm:hcz-weak đúng với hằng số $C_n A$. Nhân $k(y - x)$ ứng với hàm $k(-x)$, vốn thỏa mãn cùng các điều kiện, nên phần 3 của định lý đó cũng áp dụng được. Theo bất đẳng thức Young $T_{\varepsilon,R}$ liên tục trên mỗi $L^p$, $1 \le p < \infty$. Vậy nó là thác triển mà @thm:hcz-weak nói đến, và nó có các cận @eq:hcz-main.

Với $f \in L^p$ và $R \to \infty$ ta có $T_{\varepsilon,R} f(x) \to T_\varepsilon f(x)$ tại mỗi $x$. Bổ đề Fatou cho $|T_{\varepsilon,R} f|^p$ cho cận mạnh của $T_\varepsilon$. Ở nơi $|T_\varepsilon f(x)| > \alpha$ ta có $|T_{\varepsilon,R} f(x)| > \alpha$ với mọi $R$ đủ lớn. Vậy bổ đề Fatou cho các hàm chỉ thị cho cận yếu.

*Phần 2, các hàm tốt.* Cho $f \in C^1(\mathbb{R}^n)$ có giá compact, và cho $0 < \varepsilon < 1$. Khi đó
$$ T_\varepsilon f(x) = \int_{|y| \ge 1} K(y) f(x - y) \, dy + \int_{\varepsilon < |y| < 1} K(y) \big( f(x - y) - f(x) \big) \, dy + f(x) \int_{\varepsilon < |y| < 1} K(y) \, dy . $$ {#eq:hcz-three-parts}
Trong tích phân thứ hai hàm dưới dấu tích phân không quá $A \sup |\nabla f| \, |y|^{1-n}$, một hàm khả tích trên $\{|y| < 1\}$. Vậy khi $\varepsilon \to 0$ số hạng thứ hai và thứ ba hội tụ, đều theo $x$. Chúng bằng $0$ nếu $x$ cách giá của $f$ một khoảng ít nhất $1$. Do đó $T_\varepsilon f$ hội tụ tại mỗi $x$, đều theo $x$, và các hiệu $T_\varepsilon f - T_{\varepsilon'} f$ tiến tới $0$ trong mỗi $L^p$ với $1 \le p \le \infty$. Gọi $Tf$ là giới hạn. Theo @eq:hcz-main và bổ đề Fatou $Tf$ thỏa mãn cùng các cận.

*Phần 2, mọi hàm.* Cho $1 < p < \infty$, $f \in L^p$ và $s > 0$. Theo @prop:lsp-mollify và @thm:lsp-dense có một hàm $h \in C^1$ có giá compact với $\lVert f - h \rVert_p < s$. Khi đó
$$ \lVert T_\varepsilon f - T_{\varepsilon'} f \rVert_p \le 2 C_n A \max(p, p') \, s + \lVert T_\varepsilon h - T_{\varepsilon'} h \rVert_p . $$
Vậy $T_\varepsilon f$ là một họ Cauchy trong $L^p$, và nó có một giới hạn $Tf$ trong $L^p$. Cận vẫn đúng khi qua giới hạn.

Với $p = 1$ toán tử $T$ thỏa mãn cận yếu trên $L^1 \cap L^2$. Thật vậy, với $f$ trong không gian này $T_\varepsilon f \to Tf$ trong $L^2$, nên một dãy con hội tụ hầu khắp nơi, và ta dùng bổ đề Fatou như trước. Theo @lem:hcz-extension nó thác triển được lên $L^1$. Với $f \in L^1$, $s > 0$ và $h$ như trên với $\lVert f - h \rVert_1 < s$, tập mà trên đó $|T_\varepsilon f - Tf| > 3\alpha$ có độ đo không quá
$$ |\{|T_\varepsilon (f - h)| > \alpha\}| + |\{|T_\varepsilon h - Th| > \alpha\}| + |\{|T(h - f)| > \alpha\}| \le \frac{2 C_n A}{\alpha} s + |\{|T_\varepsilon h - Th| > \alpha\}| . $$
Số hạng cuối tiến tới $0$ khi $\varepsilon \to 0$. Vậy $T_\varepsilon f \to Tf$ theo độ đo. Với một tổng $f = \sum_j f_j$ của các hàm thuộc hữu hạn không gian $L^{p_j}$, cho $Tf = \sum_j Tf_j$. Đây là giới hạn theo độ đo của $T_\varepsilon f = \sum_j T_\varepsilon f_j$ trên mỗi tập có độ đo hữu hạn, nên nó không phụ thuộc vào cách chọn các $f_j$.

*Phần 3.* Cho $f \in L^2$ bằng $0$ ngoài tập compact $E$, và cho $x \notin E$. Với mỗi $\varepsilon$ nhỏ hơn khoảng cách từ $x$ đến $E$ ta có $T_\varepsilon f(x) = \int K(x - y) f(y) \, dy$. Một dãy con của $T_\varepsilon f$ hội tụ tới $Tf$ hầu khắp nơi, và điều này cho @eq:hcz-off-diagonal. Mỗi $T_\varepsilon$ giao hoán với các phép tịnh tiến, nên $T$ cũng vậy.
:::

Đây là **định lý Calderón-Zygmund**. Các toán tử $T_\varepsilon$ và $T$ được gọi là các tích phân kỳ dị. Nếu $K(x - y)$ là một nhân Calderón-Zygmund, thì @eq:hcz-size và @eq:hcz-smooth đúng với một hằng số lớn hơn theo @eq:hcz-kernel-hormander. Vậy một $K$ như thế, với @eq:hcz-cancel và một giới hạn $L$, cho một toán tử Calderón-Zygmund.

Với $n = 1$ và $K(x) = \frac{1}{\pi x}$ tích phân trong @eq:hcz-cancel bằng $0$. Ở đây $T = H$: cả hai liên tục trên $L^2$, và với $f \in C^1(\mathbb{R})$ có giá compact, cả hai là giới hạn của $T_\varepsilon f(x)$ với hầu khắp $x$ (@prop:plch-principal-value). Vậy ta lại suy ra định lý M. Riesz (@thm:hht-riesz), mà không cần các hàm giải tích. Ta cũng cần điều sau:
$$ H_\varepsilon f(x) = \frac1\pi \int_{|y| > \varepsilon} \frac{f(x - y)}{y} \, dy \ \to \ Hf \quad \text{trong } L^p(\mathbb{R}) , \qquad \lVert H_\varepsilon f \rVert_p \le h_p \lVert f \rVert_p , $$ {#eq:hcz-hilbert}
với $1 < p < \infty$, trong đó hằng số $h_p$ không phụ thuộc vào $\varepsilon$ và $f$.

## Khi các tích phân bị cắt không hội tụ

Cận @eq:hcz-cancel không nói rằng các tích phân có giới hạn.

::: example ex:hcz-imaginary-power (Một lũy thừa ảo)
Cho $s \ne 0$ là số thực và $K(x) = |x|^{-n + is}$ trên $\mathbb{R}^n$. Khi đó $|K(x)| = |x|^{-n}$ và $|\nabla K(x)| = |{-n} + is| \, |x|^{-n-1}$, nên hai điều kiện đầu đúng (@exr:hcz-gradient). Theo tọa độ cực
$$ \int_{r < |x| < R} |x|^{-n + is} \, dx = n \omega_n \int_r^R t^{is - 1} \, dt = \frac{n \omega_n}{is} \big( R^{is} - r^{is} \big) . $$ {#eq:hcz-imaginary}
Số này có giá trị tuyệt đối không quá $\frac{2 n \omega_n}{|s|}$. Vậy các tích phân bị cắt là bị chặn trên mỗi $L^p$, $1 < p < \infty$. Nhưng $\varepsilon^{is} = e^{is \log \varepsilon}$ chạy vòng quanh đường tròn đơn vị khi $\varepsilon \to 0$, và nó không có giới hạn. Trong @eq:hcz-three-parts số hạng cuối là $\frac{n \omega_n}{is} (1 - \varepsilon^{is}) f(x)$, và hai số hạng kia hội tụ. Vậy với $f \in C^1(\mathbb{R}^n)$ có giá compact, $T_\varepsilon f(x)$ không hội tụ tại điểm $x$ nào có $f(x) \ne 0$: nó tiến gần tới một đường tròn bán kính $\frac{n \omega_n}{|s|} |f(x)|$, và quay trên đó. Trong @fig:hcz-truncations ta vẽ điều này.
:::

::: figure fig:hcz-truncations {fig=n13-hcz-truncations width=0.95}
Các tích phân bị cắt $T_\varepsilon f(0) = \int_{\varepsilon < |y| < 1} |y|^{-1 + is} dy$ với $n = 1$, $s = 1$ và $f = 1_{[-1, 1]}$. Trái: phần thực (nét liền) và phần ảo (nét đứt) theo $\log \frac1\varepsilon$, cả hai có chu kỳ $2\pi$. Phải: các giá trị đó trong mặt phẳng phức, trên đường tròn có tâm $-2i$ và bán kính $2$. Bốn điểm ứng với $\log \frac1\varepsilon = 0$, $\frac\pi2$, $\pi$ và $\frac{3\pi}{2}$, và sau đó các giá trị lặp lại.
:::

Với một nhân như vậy ta vẫn có thể chọn một dãy $\varepsilon_j \to 0$ mà dọc theo nó các tích phân bị cắt hội tụ (@exr:hcz-sequence). Các dãy khác nhau có thể cho các toán tử khác nhau, và hiệu của chúng là một bội của toán tử đồng nhất.

::: check chk:hcz-main
1. Điều kiện nào trong ba điều kiện sai với $|x|^{-n}$, và điều kiện nào sai với $|x|^{-n} \sin |x|$?
2. Cho $K$ thỏa mãn ba điều kiện với hằng số $A$. Chứng minh rằng $K_t(x) = t^{-n} K(x / t)$ cũng vậy, với mỗi $t > 0$.
3. Cho $K(-x) = -K(x)$. Chứng minh rằng @eq:hcz-cancel đúng và $L = 0$.
:::
