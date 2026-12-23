---
title: "Định lý của Mikhlin và Hörmander"
source: content/N13-harmonic-analysis/06-multipliers/05-hml-mikhlin.md
source_hash: "5ddff546"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$ một quãng tám $2^j \le |\xi| < 2^{j+1}$ là một lớp vỏ, và một điều kiện tương tự như điều kiện về biến phân cần đến các đạo hàm của $m$. Cần bao nhiêu đạo hàm? Ta cắt $m$ thành các mảnh, mỗi quãng tám một mảnh. Các nhân của các mảnh phải khả tích, với cùng một cận cho mọi quãng tám. Theo bất đẳng thức Cauchy-Schwarz, một hàm $K$ trên $\mathbb{R}^n$ khả tích ở vô cực nếu $|x|^k K \in L^2$ với $k > \frac n2$. Theo định lý Plancherel điều này đòi hỏi $k$ đạo hàm của $m$ trong $L^2$. Số nguyên nhỏ nhất lớn hơn $\frac n2$ là $[\frac n2] + 1$.

::: theorem thm:hml-mikhlin (Mikhlin và Hörmander) {lean="none: new; Mathlib has no singular integrals"}
Cho $k = [\frac n2] + 1$, cho $m$ có các đạo hàm liên tục đến cấp $k$ trên $\mathbb{R}^n \setminus \{0\}$, và cho $A \ge 0$. Giả sử $|m| \le A$ và
$$ \sup_{R > 0} \, R^{2|\beta| - n} \int_{R < |\xi| < 2R} |\partial^\beta m(\xi)|^2 \, d\xi \le A^2 \qquad (1 \le |\beta| \le k) . $$ {#eq:hml-octave-condition}
Khi đó với $1 < p < \infty$ ta có $m \in \mathcal{M}_p(\mathbb{R}^n)$ với $\lVert m \rVert_{\mathcal{M}_p} \le C_n \max(p, p') A$. Với $f \in L^1 \cap L^2$ và $\alpha > 0$ ta có $|\{|T_m f| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1$. Hằng số $C_n$ chỉ phụ thuộc vào $n$. Nói riêng, các cận này đúng, với một $C_n$ khác, nếu
$$ |\partial^\beta m(\xi)| \le A \, |\xi|^{-|\beta|} \qquad (\xi \ne 0, \; |\beta| \le k) . $$ {#eq:hml-mikhlin}
:::

Đây là **định lý nhân tử Mikhlin**. Mikhlin chứng minh một định lý với một điều kiện có dạng này vào năm 1956 [@mikhlin1956]. Dạng của Hörmander năm 1960 có cấp $[\frac n2] + 1$, và trung bình của bình phương trên mỗi quãng tám thay cho cận trên đúng [@hormander1960]. Lớp vỏ $R < |\xi| < 2R$ có độ đo cỡ $R^n$, nên @eq:hml-mikhlin kéo theo @eq:hml-octave-condition với $A$ được thay bởi $C_n A$. Cả hai điều kiện đều không thay đổi nếu ta thay $m(\xi)$ bởi $m(t\xi)$.

Ý tưởng của chứng minh là chỉ ra rằng nhân của $T_m$ thỏa mãn điều kiện Hörmander @eq:hcz-hormander. Nhân của chính $m$ chỉ là một phân bố. Vậy ta cắt $m$ thành các mảnh trơn $m_j$, mỗi quãng tám một mảnh, và ước lượng từng nhân $K_j$ trong $L^1$.

::: proof
Gọi $\hat\psi$ là hàm của @eq:hlp-cutoff. Hàm này trơn, bằng $0$ ở ngoài $\frac12 \le |\xi| \le 2$, có các giá trị trong $[0, 1]$, và $\sum_{j \in \mathbb{Z}} \hat\psi(2^{-j} \xi) = 1$ với $\xi \ne 0$ theo @eq:hlp-telescope. Đặt $m_j(\xi) = m(\xi) \, \hat\psi(2^{-j} \xi)$, và gọi $K_j$ là biến đổi ngược của $m_j$.

*Bước 1: đạo hàm trong $L^2$.* Theo quy tắc đạo hàm của tích, $\partial^\beta m_j$ là một tổng của các hằng số nhân với $\partial^\gamma m(\xi) \; 2^{-j|\beta - \gamma|} (\partial^{\beta - \gamma} \hat\psi)(2^{-j}\xi)$ với $\gamma \le \beta$. Giá của $m_j$ được phủ bởi bao đóng của hai lớp vỏ trong @eq:hml-octave-condition, với $R = 2^{j-1}$ và $R = 2^j$. Với $\gamma \ne 0$ chuẩn của $\partial^\gamma m$ trong $L^2$ trên chúng không quá $C A \, 2^{j(n/2 - |\gamma|)}$. Với $\gamma = 0$ điều này suy ra từ $|m| \le A$. Do đó
$$ \lVert \partial^\beta m_j \rVert_2 \le C A \, 2^{j(n/2 - |\beta|)} \qquad (|\beta| \le k) . $$ {#eq:hml-pieces}
Ở đây mọi đạo hàm của $m$ xuất hiện qua các tích phân trên các quãng tám.

*Bước 2: nhân trong $L^1$.* Hàm $m_j$ có giá compact và có các đạo hàm liên tục đến cấp $k$. Vậy $\partial^\beta m_j$ là biến đổi của $(-2\pi i x)^\beta K_j$. Vì $|x|^{2k} \le C \sum_{|\beta| = k} |x^\beta|^2$, định lý Plancherel và @eq:hml-pieces với $|\beta| = k$ và $\beta = 0$ cho
$$ \int |x|^{2k} |K_j|^2 \, dx \le C A^2 \, 2^{j(n - 2k)} , \qquad \int |K_j|^2 \, dx \le C A^2 \, 2^{jn} . $$ {#eq:hml-kernel-l2}
Ta có $2k > n$, nên $\int_{|x| > r} |x|^{-2k} dx = C r^{n - 2k}$ (@prop:cvar-power-integrable). Theo bất đẳng thức Cauchy-Schwarz
$$ \int_{|x| > r} |K_j| \, dx \le C r^{\frac n2 - k} \cdot A \, 2^{j(\frac n2 - k)} = C A \, (2^j r)^{\frac n2 - k} \qquad (r > 0) . $$ {#eq:hml-kernel-tail}
Tích phân trên $|x| \le 2^{-j}$ không quá $C 2^{-jn/2} \lVert K_j \rVert_2 \le CA$. Với $r = 2^{-j}$ ta được $\lVert K_j \rVert_1 \le CA$.

Biến đổi của $\partial_l K_j$ là $2\pi i \xi_l m_j$. Trên giá của $m_j$ ta có $|\xi_l| \le 2^{j+1}$, nên các bước như trên cho thêm một thừa số $2^j$. Do đó $\lVert \nabla K_j \rVert_1 \le C A \, 2^j$.

*Bước 3: điều kiện Hörmander.* Cho $J \ge 1$, $m^J = \sum_{|j| \le J} m_j$ và $K^J = \sum_{|j| \le J} K_j$. Khi đó $|m^J| \le |m| \le A$. Với $y \ne 0$ ta khẳng định
$$ \int_{|x| > 2|y|} |K^J(x - y) - K^J(x)| \, dx \le C A , $$ {#eq:hml-hormander}
với $C$ không phụ thuộc vào $J$ và $y$. Với một $j$ có hai cận. Nếu $|x| > 2|y|$, thì $|x - y| > |y|$, nên theo @eq:hml-kernel-tail tích phân của $|K_j(x - y) - K_j(x)|$ không quá $CA (2^j |y|)^{\frac n2 - k}$. Vì $K_j(x - y) - K_j(x) = -\int_0^1 y \cdot \nabla K_j(x - sy) \, ds$, tích phân đó cũng không quá $|y| \, \lVert \nabla K_j \rVert_1 \le CA \, 2^j |y|$. Ta dùng cận thứ hai với $2^j |y| \le 1$ và cận thứ nhất với $2^j |y| > 1$. Vì $\frac n2 - k \le -\frac12$, cả hai tổng theo $j$ đều bị trội bởi các chuỗi cấp số nhân, và @eq:hml-hormander được chứng minh.

*Bước 4: các cận.* Vì $K^J \in L^1 \cap L^2$, ta có $T_{m^J} f = f * K^J$ với $f \in L^2$, với nhân $K^J(x - y)$ và cận $A$ trên $L^2$. Sau một phép tịnh tiến, @eq:hml-hormander là điều kiện @eq:hcz-hormander. Nhân chuyển vị $K^J(y - x)$ ứng với ký hiệu $m^J(-\xi)$, và ký hiệu này thỏa mãn cùng các giả thiết. Vậy @thm:hcz-weak cho cả hai khẳng định với $m^J$, với các hằng số không phụ thuộc vào $J$. Cuối cùng $m^J \to m$ với $\xi \ne 0$. Quy tắc 5 cho $\lVert m \rVert_{\mathcal{M}_p} \le C_n \max(p, p') A$. Để chứng minh cận yếu, cho $f \in L^1 \cap L^2$. Khi đó $T_{m^J} f \to T_m f$ trong $L^2$, và hầu khắp nơi với một dãy con. Vậy hàm chỉ thị của $\{|T_m f| > \alpha\}$ không quá giới hạn dưới của các hàm chỉ thị của $\{|T_{m^J} f| > \alpha\}$, và bổ đề Fatou cho cận.
:::

Các cấp $|\beta| \le k$ chỉ xuất hiện qua @eq:hml-pieces, và $2k > n$ xuất hiện hai lần: trong tích phân của $|x|^{-2k}$, và trong tổng theo các quãng tám với $2^j |y| > 1$. Với $n = 1$ ta có $k = 1$. Số đạo hàm không thể nhỏ hơn $\frac n2$, như @exr:hml-sharp cho thấy. Với $n = 1$ điều kiện @eq:hml-line-condition chính là @eq:hml-mikhlin.

::: example ex:hml-mikhlin (Ký hiệu thuần nhất và lũy thừa ảo)
1. Cho $m$ trơn trên $\mathbb{R}^n \setminus \{0\}$ với $m(t\xi) = m(\xi)$ khi $t > 0$. Khi đó $\partial^\beta m(t\xi) = t^{-|\beta|} \partial^\beta m(\xi)$. Vậy @eq:hml-mikhlin đúng, ở đó $A$ là giá trị lớn nhất của các $|\partial^\beta m|$ trên mặt cầu đơn vị. Các ví dụ là các ký hiệu $-i \xi_j / |\xi|$ của các phép biến đổi Riesz và $\xi_i \xi_j / |\xi|^2$. Ta không cần công thức nào cho nhân.
2. Cho $m(\xi) = |\xi|^{is}$ với $s \in \mathbb{R}$. Bằng quy nạp $\partial^\beta m = |\xi|^{is - 2|\beta|} P_\beta(s, \xi)$, ở đó $P_\beta$ là một đa thức thuần nhất bậc $|\beta|$ theo $\xi$, và các hệ số của nó là các đa thức theo $s$ có bậc không quá $|\beta|$. Vậy @eq:hml-mikhlin đúng với $A = C (1 + |s|)^k$, và
$$ \lVert \, |\xi|^{is} \rVert_{\mathcal{M}_p} \le C_n \max(p, p') (1 + |s|)^{[n/2] + 1} . $$ {#eq:hml-imaginary}
Toán tử được viết là $(-\Delta)^{is/2}$, sai khác thừa số $(2\pi)^{is}$ có môđun $1$. Chuẩn của nó trên $L^2$ là $1$ với mọi $s$. Lời giải của @exr:hml-imaginary có chứng minh, và có một lũy thừa nhỏ hơn của $1 + |s|$ với $p$ gần $2$.
:::

::: pitfall
Điều kiện phải đúng ở gần $0$ và ở gần vô cực với cùng một hằng số. Ký hiệu $\frac{\xi_1}{1 + |\xi|^2}$ trơn và thỏa mãn nó. Ký hiệu trơn $e^{i\xi_1}$ thì không: đạo hàm của nó không giảm khi $|\xi| \to \infty$. Nó là một nhân tử có chuẩn $1$ với mọi $p$, vì $T_m$ là một phép tịnh tiến, nhưng định lý không thấy điều này.
:::

::: check chk:hml-mikhlin
1. Với số chiều $1$, $2$, $3$ và $4$, @thm:hml-mikhlin cần bao nhiêu đạo hàm?
2. Kiểm tra điều kiện @eq:hml-mikhlin với $m(\xi) = \frac{|\xi|^2}{1 + |\xi|^2}$ và $|\beta| = 1$.
3. Với $n$ chẵn và $k = \frac n2$, chứng minh sẽ hỏng ở đâu?
:::
