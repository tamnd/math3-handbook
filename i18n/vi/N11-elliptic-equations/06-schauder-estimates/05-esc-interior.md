---
title: "Ước lượng bên trong"
source: content/N11-elliptic-equations/06-schauder-estimates/05-esc-interior.md
source_hash: "dbfc8fcc"
translator: agent
reviewed_by: ""
---

## Đóng băng hệ số

Cho $u$ là nghiệm của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ với một ma trận biến thiên $A$. Cố định một điểm $x_0$ và đặt $A_0 = A(x_0)$. Khi đó $A \nabla u = A_0 \nabla u - (A_0 - A) \nabla u$, và do đó
$$ -\operatorname{div}(A_0 \nabla u) = f - \operatorname{div} \big( F + (A_0 - A) \nabla u \big) . $$ {#eq:esc-frozen}
Đây là việc **đóng băng hệ số**. Bây giờ phương trình có một ma trận hằng, và cái giá phải trả là một số hạng mới ở vế phải. Số hạng này chứa $\nabla u$ mà ta chưa biết. Nhưng nó có thừa số $|A_0 - A| \le C R^\gamma$ trên hình cầu $B_R(x_0)$, và thừa số này cũng tốt như dữ liệu (@fig:esc-freezing).

::: figure fig:esc-freezing {fig=n11-esc-freezing width=0.95}
Đóng băng trên khoảng $(-R, R)$ với $R = \frac12$. (a) Hệ số $a(x) = 1 + |x|^{1/2} \operatorname{sign}(x) \cdot 0.8$ và giá trị đóng băng của nó $a(0) = 1$. (b) Nghiệm của $(a u')' = 0$ với $u(\pm R) = \pm R$, và đường thẳng là nghiệm của phương trình đã đóng băng.
:::

::: theorem thm:esc-divergence (Gradient liên tục Hölder)
Cho $A$ thỏa mãn $A \xi \cdot \xi \ge a_0 |\xi|^2$ trên $B_1$, với các phần tử thuộc $C^{0,\gamma}(\bar B_1)$ có chuẩn không vượt quá $\Lambda$. Cho $f \in L^\infty(B_1)$, và cho $F \in C^{0,\gamma}(\bar B_1)$ nhận giá trị trong $\mathbb{R}^n$. Nếu $u \in H^1(B_1)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ trong $B_1$, thì $u \in C^{1,\gamma}(\bar B_{1/2})$ và
$$ \lVert u \rVert_{C^{1,\gamma}(\bar B_{1/2})} \le C \big( \lVert u \rVert_{L^2(B_1)} + \sup |f| + \lVert F \rVert_{C^{0,\gamma}(\bar B_1)} \big) . $$ {#eq:esc-divergence}
Hằng số $C$ chỉ phụ thuộc vào $n$, $\gamma$, $a_0$ và $\Lambda$. Ma trận $A$ không cần đối xứng.
:::

Kế hoạch là chặn $J(\nabla u, B_r(x_0))$ bởi $C r^{n+2\gamma}$ và dùng @thm:esc-campanato. Lúc đầu ta chỉ biết rằng $\nabla u \in L^2$. Vì vậy ta đi theo ba bước: trước hết là tích phân của $|\nabla u|^2$ trên các hình cầu nhỏ, sau đó là một cận cho $|\nabla u|$ với một mất mát nhỏ, và cuối cùng là số mũ đầy đủ.

::: proof
*Năng lượng.* Lấy $\zeta^2 u$ làm hàm thử, trong đó $\zeta \in C_c^\infty(B_1)$ và $\zeta = 1$ trên $B_{7/8}$, như trong chứng minh của @prop:edq-caccioppoli. Có thêm một số hạng là $\int F \cdot \nabla (\zeta^2 u) \, dx$, và nó không vượt quá $\frac{a_0}{4} \int \zeta^2 |\nabla u|^2 \, dx + C \int_{B_1} (|F|^2 + u^2) \, dx$. Vậy $\int_{B_{7/8}} |\nabla u|^2 \, dx \le C K^2$, trong đó $K$ là biểu thức trong ngoặc ở vế phải của @eq:esc-divergence.

Bây giờ cho $x_0 \in B_{3/4}$ và $0 < r \le R \le R_0 \le \frac18$, với $R_0$ sẽ được chọn sau. Mọi hình cầu có tâm $x_0$. Trong @eq:esc-frozen đặt $F_1 = F + (A_0 - A) \nabla u$. Theo các quy tắc cho $J$,
$$ J(F_1, B_R) \le 2 J(F, B_R) + 2 \int_{B_R} |A_0 - A|^2 |\nabla u|^2 \, dx \le C K^2 R^{n+2\gamma} + C R^{2\gamma} \int_{B_R} |\nabla u|^2 \, dx . $$ {#eq:esc-frozen-error}
Ngoài ra $R^2 \int_{B_R} f^2 \, dx \le C K^2 R^{n+2} \le C K^2 R^{n+2\gamma}$.

*Bước 1.* Đặt $\varphi(r) = \int_{B_r} |\nabla u|^2 \, dx$. Theo @eq:esc-comparison-size,
$$ \varphi(r) \le C \Big( \Big( \frac rR \Big)^n + R_0^{2\gamma} \Big) \varphi(R) + C K^2 R^{n+2\gamma} . $$
Đặt $\delta = \frac{\gamma}{4}$. Khi đó $0 < n - 2\delta < n$, và $R^{n+2\gamma} \le R^{n-2\delta}$. Chọn $R_0$ nhỏ đến mức $R_0^{2\gamma} \le \varepsilon_0$ trong @lem:esc-iteration với $a = n$ và $b = n - 2\delta$. Bổ đề cho $\varphi(r) \le C K^2 r^{n - 2\delta}$ với $r \le R_0$. Từ đây trở đi $R_0$ cố định, và nó chỉ phụ thuộc vào $n$, $\gamma$, $a_0$ và $\Lambda$.

*Bước 2.* Đặt $\psi(r) = J(\nabla u, B_r)$. Theo @eq:esc-comparison, @eq:esc-frozen-error và Bước 1,
$$ \psi(r) \le C \Big( \frac rR \Big)^{n+2} \psi(R) + C K^2 R^{n + 2\gamma - 2\delta} . $$
Dùng @lem:esc-iteration với $a = n + 2$, $b = n + 2(\gamma - \delta)$ và $\varepsilon = 0$. Vì $\psi(R_0) \le \varphi(R_0) \le C K^2$, ta được $\psi(r) \le C K^2 r^{n + 2(\gamma - \delta)}$. Điều này đúng với mọi $x_0 \in B_{3/4}$. Theo @thm:esc-campanato với $U = B_{7/8}$ và $V = B_{3/4}$, $\nabla u$ liên tục trên $B_{3/4}$ và $\sup_{B_{3/4}} |\nabla u| \le C K$.

*Bước 3.* Cho $x_0 \in B_{1/2}$. Với $R \le R_0$, hình cầu $B_R$ nằm trong $B_{3/4}$, nên bây giờ $\varphi(R) \le C K^2 R^n$. Khi đó @eq:esc-frozen-error có vế phải $C K^2 R^{n+2\gamma}$. Lặp lại Bước 2 với $\delta = 0$; ta được phép làm vậy vì $n + 2\gamma < n + 2$. Vậy $\psi(r) \le C K^2 r^{n+2\gamma}$ với $r \le R_0$. Theo @thm:esc-campanato, $|\nabla u(x) - \nabla u(y)| \le C K |x - y|^\gamma$ với $x, y \in B_{1/2}$ mà $|x - y| \le \frac12 R_0$. Với các khoảng cách lớn hơn, vế trái không vượt quá $2 C K$, và số này không vượt quá $C K |x - y|^\gamma$ với một $C$ khác.

Cận của $\sup_{B_{1/2}} |u|$ được suy ra từ $\sup |\nabla u| \le CK$ và $\lVert u \rVert_{L^2(B_1)} \le K$.
:::

Các số hạng cấp thấp cũng xử lý được. Nếu $u \in H^1(B_1)$ bị chặn cùng với $\nabla u$, thì $b \cdot \nabla u + cu$ với $b$ và $c$ bị chặn có thể được chuyển vào $f$. Ta sẽ không cần trường hợp tổng quát.

## Đạo hàm cấp hai

Với các toán tử ở dạng không divergence, ta lấy đạo hàm phương trình đã đóng băng. Nghiệm của phương trình đó là $u$, hàm trong bổ đề là $w = \partial_k u$, và vế phải trở thành divergence của một trường liên tục Hölder.

::: theorem thm:esc-interior (Ước lượng Schauder bên trong)
Cho $L$ có các cận $a_0$, $\Lambda$ trên $B_1$, cho $f \in C^{0,\gamma}(\bar B_1)$, và cho $u \in C^2(B_1)$ là một nghiệm bị chặn của $Lu = f$ trong $B_1$. Khi đó $u \in C^{2,\gamma}(\bar B_{1/2})$ và
$$ \lVert u \rVert_{C^{2,\gamma}(\bar B_{1/2})} \le C \big( \sup_{B_1} |u| + \lVert f \rVert_{C^{0,\gamma}(\bar B_1)} \big) , $$ {#eq:esc-interior}
trong đó $C$ chỉ phụ thuộc vào $n$, $\gamma$, $a_0$ và $\Lambda$.
:::

Đây là **ước lượng Schauder** bên trong. Để chứng minh, ta cần thêm một bổ đề nhỏ, dùng để hấp thụ một số hạng trên một hình cầu lớn hơn.

::: lemma lem:esc-absorb (Hấp thụ trên một hình cầu lớn hơn)
Cho $h \colon [\frac12, \frac34] \to [0, \infty)$ bị chặn, cho $m > 0$ và $K \ge 0$, và giả sử $h(s) \le \frac12 h(t) + K (t - s)^{-m}$ với $\frac12 \le s < t \le \frac34$. Khi đó $h(\frac12) \le C K$, trong đó $C$ chỉ phụ thuộc vào $m$.
:::

::: proof
Lấy $\tau \in (0, 1)$ với $\tau^{-m} = \frac32$, và đặt $s_0 = \frac12$, $s_{j+1} = s_j + \frac14 (1 - \tau) \tau^j$. Khi đó $s_j < \frac34$. Dùng giả thiết $k$ lần:
$$ h(s_0) \le 2^{-k} h(s_k) + K \Big( \frac{4}{1 - \tau} \Big)^m \sum_{j=0}^{k-1} \Big( \frac34 \Big)^j , $$
vì $2^{-j} \tau^{-jm} = (\frac34)^j$. Cho $k \to \infty$.
:::

::: proof {of=thm:esc-interior}
*Phương trình của một đạo hàm.* Cố định $x_0 \in B_1$ và đặt $A_0 = A(x_0)$. Phương trình $Lu = f$ nói rằng
$$ -\sum_{i,j} a_{ij}(x_0) \, \partial_{ij} u = g , \qquad g = f + \sum_{i,j} \big( a_{ij} - a_{ij}(x_0) \big) \partial_{ij} u - b \cdot \nabla u - cu . $$ {#eq:esc-frozen-second}
Đặt $w = \partial_k u$. Với $\varphi \in C_c^\infty(B_1)$, nhân với $-\partial_k \varphi$ và lấy tích phân. Vì $A_0$ là hằng, ta có thể lấy tích phân từng phần hai lần, cả khi $u$ chỉ thuộc lớp $C^2$ (xấp xỉ $u$ bằng các hàm trơn ở gần giá của $\varphi$):
$$ \int A_0 \nabla w \cdot \nabla \varphi \, dx = \int \sum_{i,j} a_{ij}(x_0) \, \partial_{ij} u \, \partial_k \varphi \, dx = -\int g \, \partial_k \varphi \, dx . $$
Vậy $-\operatorname{div}(A_0 \nabla w) = -\operatorname{div} F$ với $F = -g e_k$, theo nghĩa của @eq:esc-divergence-source.

*Một cặp hình cầu.* Cho $\frac12 \le s < t \le \frac78$ và đặt $N_t = \sup_{B_t} (|u| + |\nabla u| + |D^2 u|)$. Số này hữu hạn vì $u \in C^2(B_1)$. Cho $x_0 \in B_s$ và đặt $R_0 = t - s$. Trên $B_R(x_0)$, $R \le R_0$, các hàm $u$ và $\nabla u$ thay đổi không quá $R N_t$. Vậy
$$ |g(x) - g(x_0)| \le C R^\gamma \big( [f]_\gamma + N_t \big) , \qquad J(F, B_R(x_0)) \le C R^{n + 2\gamma} \big( [f]_\gamma + N_t \big)^2 . $$
Thay điều này vào @eq:esc-comparison, lấy tổng theo $k$, và dùng @lem:esc-iteration với $a = n + 2$, $b = n + 2\gamma$ và $\varepsilon = 0$. Với $r \le R_0$
$$ J \big( D^2 u, B_r(x_0) \big) \le C \Big( \frac{r}{R_0} \Big)^{n+2\gamma} R_0^n N_t^2 + C r^{n+2\gamma} \big( [f]_\gamma + N_t \big)^2 \le C \, \frac{r^{n + 2\gamma}}{R_0^{2\gamma}} \big( [f]_\gamma + N_t \big)^2 , $$
vì $J(D^2 u, B_{R_0}(x_0)) \le C R_0^n N_t^2$. Theo @thm:esc-campanato, với $B_t$ và $B_s$ làm $U$ và $V$, và xét trực tiếp trường hợp $|x - y| > \frac12 R_0$, ta được
$$ [D^2 u]_{\gamma; B_s} \le \frac{C_1}{(t - s)^\gamma} \big( [f]_\gamma + N_t \big) . $$ {#eq:esc-one-pair}

*Hấp thụ.* Theo @eq:esc-one-pair với $t = \frac78$, hàm $h(s) = [D^2 u]_{\gamma; B_s}$ bị chặn trên $[\frac12, \frac34]$. Đặc biệt $u \in C^{2,\gamma}(\bar B_{3/4})$, và @lem:esc-interpolation áp dụng được trên $B_t$ với $t \le \frac34$. Với $\delta \le \frac14$ bổ đề cho $N_t \le C_2 \delta^\gamma h(t) + C \delta^{-2} \sup |u|$. Chọn $\delta = c (t - s)$ với một hằng số nhỏ $c$, sao cho $C_1 (t - s)^{-\gamma} \, C_2 \delta^\gamma \le \frac12$. Khi đó
$$ h(s) \le \frac12 h(t) + C (t - s)^{-2-\gamma} \big( \sup |u| + \lVert f \rVert_{C^{0,\gamma}} \big) . $$
@lem:esc-absorb chặn $h(\frac12)$, và @lem:esc-interpolation trên $B_{1/2}$ chặn các đạo hàm cấp thấp hơn.
:::

Chứng minh này cho hai kết quả cùng lúc. Phần định tính nói rằng một nghiệm thuộc lớp $C^2$ thì thuộc lớp $C^{2,\gamma}$. Phần định lượng là một ước lượng chỉ chứa $\sup |u|$ và dữ liệu.

::: example ex:esc-root-coefficient (Một hệ số có chứa căn)
Xét $-(1 + |x|^{1/2}) \, \Delta u = 1$ trong đĩa đơn vị với $u = 0$ trên đường tròn. Nghiệm là hàm xuyên tâm, và $(r u')' = -\frac{r}{1 + r^{1/2}}$. Ở gần $0$ ta có $\frac{r}{1 + r^{1/2}} = r - r^{3/2} + \dots$, và do đó
$$ \frac{u'}{r} = -\frac12 + \frac25 \, r^{1/2} + \dots , \qquad u'' = -\frac12 + \frac35 \, r^{1/2} + \dots . $$
Các đạo hàm cấp hai liên tục Hölder với số mũ $\frac12$ chứ không với số mũ nào lớn hơn. Đây là số mũ của hệ số. Định lý không cho ít hơn, và ví dụ không cho phép nhiều hơn.
:::

## Các hình cầu khác, các tập khác

Bằng phép co giãn, ước lượng đúng trên mỗi hình cầu. Với $u$ trên $B_R(x_0)$ và $R \le 1$, đặt $v(y) = u(x_0 + Ry)$. Khi đó $v$ là nghiệm của một phương trình với các hệ số $a_{ij}$, $R b_i$ và $R^2 c$ tại điểm $x_0 + Ry$, mà các chuẩn vẫn không vượt quá $\Lambda$, và với vế phải $R^2 f$. Vậy
$$ R \sup_{B_{R/2}} |\nabla u| + R^2 \sup_{B_{R/2}} |D^2 u| + R^{2+\gamma} [D^2 u]_{\gamma; B_{R/2}} \le C \big( \sup_{B_R} |u| + R^2 \sup_{B_R} |f| + R^{2+\gamma} [f]_{\gamma; B_R} \big) $$ {#eq:esc-interior-scaled}
với các hình cầu tâm $x_0$. Nếu $V \Subset U$ và $L$ có các cận $a_0$, $\Lambda$ trên $U$, hãy phủ $\bar V$ bằng các hình cầu bán kính $R = \min(1, \frac12 \operatorname{dist}(V, \partial U))$ và kết hợp các ước lượng. Các điểm cách nhau hơn $\frac R2$ được so sánh bằng cận trên đúng. Vậy
$$ \lVert u \rVert_{C^{2,\gamma}(\bar V)} \le C \big( \sup_U |u| + \lVert f \rVert_{C^{0,\gamma}(\bar U)} \big) . $$ {#eq:esc-interior-set}
Bây giờ $C$ còn phụ thuộc vào khoảng cách giữa $V$ và $\partial U$.

::: check chk:esc-interior
1. Trong Bước 1 của chứng minh của @thm:esc-divergence, vì sao ta không thể lấy $\delta = 0$?
2. Chứng minh của @thm:esc-interior dùng việc $a_{ij}(x_0)$ không phụ thuộc vào $x$ ở chỗ nào?
3. Với $L = -\Delta$ trên $\mathbb{R}^n$, cho $R \to \infty$ trong @eq:esc-interior-scaled. Điều gì còn lại nếu $u$ và $f$ bị chặn?
4. Ước lượng có $\sup |u|$ ở vế phải. Hãy cho một ví dụ mà $f = 0$ và vế trái không bằng $0$.
:::
