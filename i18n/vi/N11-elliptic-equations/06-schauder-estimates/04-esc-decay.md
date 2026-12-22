---
title: "Hệ số hằng"
source: content/N11-elliptic-equations/06-schauder-estimates/04-esc-decay.md
source_hash: "c4ef83d8"
translator: agent
reviewed_by: ""
---

## Sự giảm trên các hình cầu

Cho $A_0$ là một ma trận hằng với $A_0 \xi \cdot \xi \ge a_0 |\xi|^2$ và $|A_0 \xi| \le a_1 |\xi|$. Một nghiệm của $-\operatorname{div}(A_0 \nabla v) = 0$ thì trơn. Vì vậy nó gần như là hằng trong một hình cầu nhỏ. Bổ đề tiếp theo diễn đạt điều này bằng tích phân dao độ.

::: lemma lem:esc-decay (Sự giảm với hệ số hằng)
Cho $v \in L^2(B_R)$ thuộc $H^1(B_\rho)$ và là một nghiệm yếu của $-\operatorname{div}(A_0 \nabla v) = 0$ trong $B_\rho$, với mỗi $\rho < R$. Khi đó với $0 < r \le R$
$$ \int_{B_r} v^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} v^2 \, dx , \qquad J(v, B_r) \le C \Big( \frac rR \Big)^{n+2} J(v, B_R) . $$ {#eq:esc-decay}
Hằng số $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
:::

::: proof
Hàm $v(Rx)$ thỏa mãn một phương trình với cùng $A_0$, nên ta lấy $R = 1$. Với $r > \frac12$, các bất đẳng thức đúng với $C = 2^{n+2}$, vì các tích phân tăng theo bán kính. Cho $r \le \frac12$.

Theo @thm:edq-interior-smooth, $v$ trơn trong $B_1$. Vì $A_0$ là hằng, mọi đạo hàm $\partial^\alpha v$ thỏa mãn cùng phương trình đó. Lấy các bán kính $1 > \rho_0 > \rho_1 > \dots > \rho_k = \frac12$ cách đều nhau, và dùng @prop:edq-caccioppoli cho $v$, cho các đạo hàm cấp một của nó, và cứ thế. Mỗi bước chặn thêm các đạo hàm cao hơn một cấp trong $L^2$ trên một hình cầu nhỏ hơn. Vậy $\lVert v \rVert_{H^k(B_{1/2})} \le C \lVert v \rVert_{L^2(B_1)}$ với một hằng số chỉ phụ thuộc vào $n$, $k$, $a_0$ và $a_1$. Với $k > \frac n2 + 1$, phần 3 của @thm:esm-embedding cho
$$ \sup_{B_{1/2}} \big( |v| + |\nabla v| \big) \le C \lVert v \rVert_{L^2(B_1)} . $$ {#eq:esc-smooth-bound}
Bất đẳng thức thứ nhất của @eq:esc-decay được suy ra, vì $\int_{B_r} v^2 \, dx \le \omega_n r^n \sup_{B_{1/2}} v^2$. Với bất đẳng thức thứ hai, áp dụng @eq:esc-smooth-bound cho $v - m$, trong đó $m$ là trung bình của $v$ trên $B_1$. Đây cũng là một nghiệm. Theo quy tắc thứ nhất trong @eq:esc-oscillation-rules,
$$ J(v, B_r) \le \int_{B_r} |v - v(0)|^2 \, dx \le \omega_n r^n \cdot r^2 \sup_{B_{1/2}} |\nabla v|^2 \le C r^{n+2} \int_{B_1} |v - m|^2 \, dx . $$
:::

Nếu $v$ là một nghiệm trong $H^1(B_R)$, thì mỗi $\partial_i v$ là một nghiệm trong $L^2(B_R)$. Vậy bổ đề cũng đúng cho các thành phần của $\nabla v$, với $|\nabla v|^2$ và $J(\nabla v, \cdot)$ thay cho $v^2$ và $J(v, \cdot)$. Với các hàm điều hòa, ta có thể chứng minh @eq:esc-decay bằng các giá trị trung bình và với các hằng số tốt nhất (@exr:esc-harmonic-decay).

## So sánh

Bây giờ cho $w$ là nghiệm của một phương trình có cùng ma trận đó và có vế phải. Trong mỗi hình cầu, ta tách $w$ thành một nghiệm của phương trình thuần nhất và một phần dư bằng $0$ trên mặt cầu.

::: lemma lem:esc-comparison (So sánh với phương trình thuần nhất)
Cho $g \in L^2(B_R)$ và $F \in L^2(B_R)$ nhận giá trị trong $\mathbb{R}^n$, $R > 0$. Cho $w \in H^1(B_R)$ là một nghiệm yếu của $-\operatorname{div}(A_0 \nabla w) = g - \operatorname{div} F$ trong $B_R$, tức là
$$ \int_{B_R} A_0 \nabla w \cdot \nabla \varphi \, dx = \int_{B_R} (g \varphi + F \cdot \nabla \varphi) \, dx \qquad \text{với mọi } \varphi \in H_0^1(B_R) . $$ {#eq:esc-divergence-source}
Khi đó với $0 < r \le R$, và với một hằng số $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$,
$$ J(\nabla w, B_r) \le C \Big( \frac rR \Big)^{n+2} J(\nabla w, B_R) + C \, J(F, B_R) + C R^2 \int_{B_R} g^2 \, dx , $$ {#eq:esc-comparison}
$$ \int_{B_r} |\nabla w|^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} |\nabla w|^2 \, dx + C \, J(F, B_R) + C R^2 \int_{B_R} g^2 \, dx . $$ {#eq:esc-comparison-size}
:::

::: proof
Theo @thm:ewk-existence có $z \in H_0^1(B_R)$ với $-\operatorname{div}(A_0 \nabla z) = g - \operatorname{div} F$. Khi đó $v = w - z$ là nghiệm của phương trình thuần nhất. Gọi $F_{B_R}$ là trung bình của $F$. Với $\varphi \in H_0^1(B_R)$, tích phân của $F_{B_R} \cdot \nabla \varphi$ bằng $0$. Vậy lấy $z$ làm hàm thử, ta được
$$ a_0 \int_{B_R} |\nabla z|^2 \, dx \le \int_{B_R} |F - F_{B_R}| \, |\nabla z| \, dx + \int_{B_R} |g| \, |z| \, dx . $$
Theo bất đẳng thức Poincaré @prop:psv-poincare, $\lVert z \rVert_{L^2(B_R)} \le 2R \lVert \nabla z \rVert_{L^2(B_R)}$. Do đó $\int_{B_R} |\nabla z|^2 \, dx \le C J(F, B_R) + C R^2 \int_{B_R} g^2 \, dx$.

Theo các quy tắc @eq:esc-oscillation-rules và theo @lem:esc-decay cho $\nabla v$,
$$ J(\nabla w, B_r) \le 2 J(\nabla v, B_r) + 2 \int_{B_r} |\nabla z|^2 \, dx \le C \Big( \frac rR \Big)^{n+2} J(\nabla v, B_R) + 2 \int_{B_R} |\nabla z|^2 \, dx , $$
và $J(\nabla v, B_R) \le 2 J(\nabla w, B_R) + 2 \int_{B_R} |\nabla z|^2 \, dx$. Đây là @eq:esc-comparison. Chứng minh của @eq:esc-comparison-size cũng như vậy, với $\int |\nabla v|^2 \, dx$ thay cho $J(\nabla v, \cdot)$.
:::

Số hạng thứ nhất trở nên nhỏ khi hình cầu co lại. Các số hạng khác không chứa thừa số $\frac rR$, nhưng chúng nhỏ nếu $R$ nhỏ. Một tổng trên các thang phải kết hợp hai điều này.

## Bổ đề lặp

::: lemma lem:esc-iteration (Phép lặp trên các thang)
Cho $0 < b < a$ và $A \ge 1$. Có các hằng số $\varepsilon_0 > 0$ và $C$ chỉ phụ thuộc vào $A$, $a$ và $b$, với tính chất sau. Cho $\varphi \colon (0, R_0] \to [0, \infty)$ là hàm tăng, cho $B \ge 0$ và $0 \le \varepsilon \le \varepsilon_0$, và giả sử
$$ \varphi(r) \le A \Big( \Big( \frac rR \Big)^a + \varepsilon \Big) \varphi(R) + B R^b \qquad \text{với mọi } 0 < r \le R \le R_0 . $$ {#eq:esc-iteration-hypothesis}
Khi đó
$$ \varphi(r) \le C \Big( \Big( \frac rR \Big)^b \varphi(R) + B r^b \Big) \qquad \text{với mọi } 0 < r \le R \le R_0 . $$ {#eq:esc-iteration}
:::

Điều ta được nằm ở số hạng cuối: $R^b$ đã trở thành $r^b$. Số mũ của số hạng thứ nhất bây giờ là $b$, và đó là một mất mát mà ta chấp nhận được. @fig:esc-iteration cho thấy các giá trị trên thang lôgarit.

::: figure fig:esc-iteration {fig=n11-esc-iteration width=0.85}
Phép lặp với $a = 2$, $b = 1$, $A = 1$, $B = 1$, $\varepsilon = 0$ và $\theta = \frac14$, tại các bán kính $\theta^k$, trên thang lôgarit ở cả hai trục. Các chấm là những giá trị lớn nhất mà hệ thức truy hồi cho phép nếu $\varphi(1) = 4$. Đường nét đứt có hệ số góc $2$, đường chấm chấm có hệ số góc $1$. Cuối cùng các chấm đi theo đường chấm chấm.
:::

::: proof
Đặt $c = \frac{a+b}{2}$. Chọn $\theta \in (0, 1)$ với $2A \theta^a \le \theta^c$, và đặt $\varepsilon_0 = \theta^a$. Với $R \le R_0$, giả thiết với $r = \theta R$ cho
$$ \varphi(\theta R) \le 2A \theta^a \varphi(R) + B R^b \le \theta^c \varphi(R) + B R^b . $$
Dùng điều này cho $R$, $\theta R$, $\theta^2 R$ và cứ thế. Bằng quy nạp,
$$ \varphi(\theta^k R) \le \theta^{kc} \varphi(R) + B R^b \theta^{(k-1)b} \sum_{j=0}^{k-1} \theta^{j(c - b)} \le \theta^{kb} \varphi(R) + \frac{\theta^{-b}}{1 - \theta^{c-b}} \, B \, (\theta^k R)^b . $$
Với $0 < r \le R$ lấy $k \ge 0$ sao cho $\theta^{k+1} R < r \le \theta^k R$. Khi đó $\varphi(r) \le \varphi(\theta^k R)$ và $\theta^k R < r / \theta$. Điều này cho @eq:esc-iteration.
:::

::: example ex:esc-iteration-numbers (Một hệ thức truy hồi với các con số)
Giả sử $\varphi(r) \le \big( \frac rR \big)^2 \varphi(R) + R$, tức là $a = 2$, $b = 1$, $A = B = 1$ và $\varepsilon = 0$, trên $(0, 1]$. Với $\theta = \frac14$, các giá trị $y_k = 4^k \varphi(4^{-k})$ thỏa mãn
$$ y_{k+1} \le 4^{k+1} \Big( \frac{1}{16} \, \varphi(4^{-k}) + 4^{-k} \Big) = \frac14 \, y_k + 4 . $$
Điểm bất động là $\frac{16}{3}$. Vậy $\varphi(4^{-k}) \le \big( \frac{16}{3} + 4^{-k} \varphi(1) \big) 4^{-k}$. Giá trị xuất phát bị quên đi, và $\varphi$ không vượt quá một bội của $r$.

Nếu $b = a$, cũng phép tính đó cho $y_{k+1} \le y_k + C$. Khi đó $\varphi(r) \le C r^a (1 + |\log r|)$, và lôgarit trở lại. Bất đẳng thức ngặt $b < a$ là lý do của $\gamma < 1$ trong chương này: ta sẽ dùng $a = n + 2$ và $b = n + 2\gamma$.
:::

::: check chk:esc-decay
1. Hãy tìm $J(v, B_r)$ với $v = x_1$ và với $v = x_1^2 - x_2^2$ trong mặt phẳng. Hàm nào cho thấy số mũ $n + 2$ trong @eq:esc-decay là tốt nhất?
2. Trong chứng minh của @lem:esc-comparison, vì sao ta được phép trừ đi trung bình của $F$?
3. Giả sử @eq:esc-iteration-hypothesis đúng với $B = 0$ và $\varepsilon = \frac{1}{10 A}$. Có suy ra được $\varphi(r) \to 0$ với mỗi $A \ge 1$ không?
4. @lem:esc-decay có đúng không nếu $A_0$ không đối xứng?
:::
