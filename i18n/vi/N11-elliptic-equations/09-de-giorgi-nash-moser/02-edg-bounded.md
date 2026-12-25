---
title: "Các nghiệm bị chặn"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/02-edg-bounded.md
source_hash: "fd01c504"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức Caccioppoli tại mọi độ cao

Cố định $q > n$. Vế phải là $f - \operatorname{div} F$ với $f \in L^{q/2}(U)$ và $F \in L^q(U; \mathbb{R}^n)$. Trên một tập bị chặn $U$, đây là một phần tử của $H^{-1}(U)$: dùng @prop:ewk-dual cho $F$, và @lem:edg-volume dưới đây cho $f$. Nhắc lại từ @sec:emx-weak-solutions rằng $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ theo nghĩa yếu có nghĩa là
$$ \int_U A \nabla u \cdot \nabla v \, dx \le \int_U ( f v + F \cdot \nabla v ) \, dx \qquad \text{với mọi } v \in H_0^1(U) , \ v \ge 0 . $$ {#eq:edg-subsolution}
Trên một hình cầu $B_R$, ta đo dữ liệu bằng số
$$ N_R = R^{\delta} \, \lVert F \rVert_{L^q(B_R)} + R^{2\delta} \, \lVert f \rVert_{L^{q/2}(B_R)} , \qquad \delta = 1 - \frac nq . $$ {#eq:edg-data}
Các lũy thừa của $R$ đến từ phép thay đổi tỉ lệ. Nếu $u$ là nghiệm của phương trình trong $B_R$, thì $\tilde u(x) = u(Rx)$ là nghiệm của một phương trình trong $B_1$ với $\tilde f(x) = R^2 f(Rx)$ và $\tilde F(x) = R F(Rx)$, và số đo dữ liệu của nó vẫn như cũ. Vậy ta luôn có thể lấy $R = 1$. Với các hình cầu nhỏ hơn có cùng tâm, $N_r \le (r/R)^\delta N_R$.

::: lemma lem:edg-volume (Bất đẳng thức Sobolev kèm thể tích)
Cho $1 \le s < \infty$ với $\frac1s \ge \frac12 - \frac1n$. Cho $U$ bị chặn, $v \in H_0^1(U)$ và $S = \{ v \ne 0 \}$. Khi đó
$$ \lVert v \rVert_{L^s(U)} \le C \, |S|^{\frac1s + \frac1n - \frac12} \, \lVert \nabla v \rVert , $$ {#eq:edg-volume}
trong đó $C$ chỉ phụ thuộc vào $n$ và $s$.
:::

::: proof
Trước hết xét $s \ge 2$, và đặt $\frac1p = \frac1s + \frac1n$. Khi đó $1 \le p \le 2$, $p < n$ và $p^* = s$. Theo @thm:esm-sobolev áp dụng cho thác triển của $v$ bằng $0$, $\lVert v \rVert_{L^s} \le C \lVert \nabla v \rVert_{L^p}$. Theo @lem:esb-truncation, $\nabla v = 0$ hầu khắp nơi ngoài $S$, nên bất đẳng thức Hölder cho $\lVert \nabla v \rVert_{L^p} \le |S|^{1/p - 1/2} \lVert \nabla v \rVert$. Với $s < 2$, dùng $\lVert v \rVert_{L^s} \le |S|^{1/s - 1/2} \lVert v \rVert$ và trường hợp $s = 2$.
:::

Trường hợp $s = 2$ là @lem:emx-volume. Một hàm chỉ khác $0$ trên một tập nhỏ thì nhỏ so với gradient của nó, và toàn bộ chứng minh dựa vào điều này.

::: lemma lem:edg-caccioppoli (Bất đẳng thức Caccioppoli phía trên một mức)
Cho $u \in H^1(B_R)$ thỏa mãn $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ trong $B_R$. Có một hằng số $C_0$ chỉ phụ thuộc vào $n$, $q$, $a_0$ và $a_1$ với tính chất sau. Cho $k \in \mathbb{R}$, $w = (u - k)_+$ và $\eta \in C_c^\infty(B_R)$ với $0 \le \eta \le 1$. Khi đó
$$ \int_{B_R} |\nabla (\eta w)|^2 \, dx \le C_0 \int_{B_R} w^2 |\nabla \eta|^2 \, dx + C_0 \, R^{-2\delta} N_R^2 \, |S|^{1 - 2/q} , \qquad S = \{ \eta > 0 , \, u > k \} . $$ {#eq:edg-caccioppoli}
:::

::: proof
Hàm $v = \eta^2 w \ge 0$ thuộc $H_0^1(B_R)$, và $\nabla u = \nabla w$ hầu khắp nơi trên $\{ u > k \}$. Ta thay $v$ vào @eq:edg-subsolution:
$$ a_0 \int \eta^2 |\nabla w|^2 \le 2 a_1 \int \eta w |\nabla w| |\nabla \eta| + \int_S |F| \big( \eta^2 |\nabla w| + 2 \eta w |\nabla \eta| \big) + \int |f| \, \eta w . $$
Ta ước lượng mỗi số hạng bằng một phần nhỏ của vế trái và bằng những số hạng được phép có mặt. Trước hết,
$$ 2 a_1 \eta w |\nabla w| |\nabla \eta| \le \frac{a_0}{8} \eta^2 |\nabla w|^2 + \frac{8 a_1^2}{a_0} w^2 |\nabla \eta|^2 , \qquad |F| \, \eta^2 |\nabla w| \le \frac{a_0}{8} \eta^2 |\nabla w|^2 + \frac{2}{a_0} |F|^2 , $$
và $2 |F| \eta w |\nabla \eta| \le |F|^2 + w^2 |\nabla \eta|^2$. Bất đẳng thức Hölder cho $\int_S |F|^2 \le \lVert F \rVert_{L^q}^2 |S|^{1 - 2/q}$. Với số hạng cuối cùng, ta dùng bất đẳng thức Hölder và @lem:edg-volume với $\frac1s = 1 - \frac2q$:
$$ \int |f| \, \eta w \le \lVert f \rVert_{L^{q/2}} \lVert \eta w \rVert_{L^s} \le C \lVert f \rVert_{L^{q/2}} |S|^{\frac12 + \frac1n - \frac2q} \lVert \nabla (\eta w) \rVert \le \frac{a_0}{8} \lVert \nabla (\eta w) \rVert^2 + C \lVert f \rVert_{L^{q/2}}^2 |S|^{1 + \frac2n - \frac4q} . $$
Ở đây $\lVert \nabla(\eta w) \rVert^2 \le 2 \int \eta^2 |\nabla w|^2 + 2 \int w^2 |\nabla \eta|^2$. Các phần nhỏ cộng lại thành $\frac{a_0}{2} \int \eta^2 |\nabla w|^2$, một số hữu hạn, và được chuyển sang vế trái. Lũy thừa của $|S|$ là $|S|^{1 - 2/q} \, |S|^{2\delta/n} \le C |S|^{1 - 2/q} R^{2\delta}$, vì $S \subset B_R$. Bây giờ cả hai số hạng chứa dữ liệu đều không vượt quá $C R^{-2\delta} N_R^2 |S|^{1 - 2/q}$.
:::

Từ đây trở đi ta quên phương trình. Ta nói rằng $w \in H^1(B_R)$ *thỏa mãn các bất đẳng thức mức* trong $B_R$ với số $N \ge 0$ nếu với mọi $k \ge 0$ và mọi $\eta$ như trên
$$ \int_{B_R} |\nabla (\eta (w - k)_+)|^2 \, dx \le C_0 \int_{B_R} (w - k)_+^2 |\nabla \eta|^2 \, dx + C_0 \, R^{-2\delta} N^2 \, |\{ \eta > 0 , \, w > k \}|^{1 - 2/q} . $$ {#eq:edg-levels}
Theo @lem:edg-caccioppoli, một nghiệm dưới $u$ có tính chất này với $N = N_R$, và $u - c$ cũng vậy với mỗi hằng số $c$. Ta đặt một tên riêng vì ở biên của miền, @sec:edg-boundary dùng cùng các bất đẳng thức này cho một hàm không là nghiệm của phương trình nào.

## Cuộc đua giữa hai lũy thừa

Mỗi bước của chứng minh sẽ chặn một số bằng một lũy thừa của số trước đó, với số mũ lớn hơn $1$, nhân với một thừa số tăng dần. Lũy thừa thắng, nếu số ban đầu đủ nhỏ.

::: lemma lem:edg-fast-convergence (Hội tụ nhanh)
Cho $K > 0$, $b > 1$, $\beta > 0$, và cho $y_j \ge 0$ với $y_{j+1} \le K b^j y_j^{1 + \beta}$ với mọi $j \ge 0$. Nếu
$$ y_0 \le K^{-1/\beta} \, b^{-1/\beta^2} , $$ {#eq:edg-threshold}
thì $y_j \le b^{-j/\beta} y_0$ với mọi $j$, và do đó $y_j \to 0$.
:::

Chứng minh là một phép quy nạp, và @exr:edg-sequence-proof yêu cầu bạn viết nó.

::: example ex:edg-sequence (Ngưỡng)
Đặt $y_{j+1} = 2 \cdot 2^j \, y_j^2$. Ở đây $K = b = 2$ và $\beta = 1$, nên ngưỡng là $\frac14$. Viết $y_j = \frac14 2^{-j} z_j$. Khi đó $z_{j+1} = z_j^2$. Với $y_0 = \frac14$, ta có $y_j = \frac14 2^{-j}$. Với $y_0 < \frac14$, dãy tiến tới $0$ nhanh hơn nhiều, và với $y_0 > \frac14$, nó tiến tới $\infty$ (@fig:edg-sequence). Vậy ở đây bổ đề là chặt.
:::

::: figure fig:edg-sequence {fig=n11-edg-sequence width=0.7}
Dãy của @ex:edg-sequence với $y_0 = 0.24$, $0.25$ và $0.26$. Trục đứng theo thang lôgarit.
:::

## Cận

Chứng minh cắt $u$ tại các độ cao tăng dần, trong các hình cầu nhỏ dần (@fig:edg-levels).

::: theorem thm:edg-bounded (Cận địa phương)
Cho $u \in H^1(B_R)$ thỏa mãn $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ trong $B_R$. Khi đó
$$ \sup_{B_{R/2}} u \le C \big( m_2(u_+, B_R) + N_R \big) , $$ {#eq:edg-bounded}
trong đó $C$ chỉ phụ thuộc vào $n$, $q$, $a_0$ và $a_1$. Nếu $u$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$, thì $|u|$ có cùng cận đó với $m_2(u, B_R)$. Chứng minh chỉ dùng @eq:edg-levels, nên cận này đúng với mỗi hàm $w$ thỏa mãn các bất đẳng thức mức, khi thay $N_R$ bằng $N$.
:::

::: figure fig:edg-levels {fig=n11-edg-levels width=0.8}
Các bước đầu tiên của phép lặp cho một hàm $u$ trên một khoảng. Các hình cầu $B_{r_j}$ co lại tới một nửa bán kính, và các độ cao $k_j$ tăng tới $k$. Tập tô màu nằm dưới đồ thị và phía trên $k_1$ trong $B_{r_1}$. Ở giới hạn không còn lại gì.
:::

::: proof
*Kế hoạch.* Ta cắt $u$ tại các độ cao $k_j$ tăng tới $k$, trong các hình cầu co lại từ $B_1$ tới $B_{1/2}$. Gọi $y_j$ là tích phân bình phương phía trên $k_j$. Bất đẳng thức Caccioppoli chặn năng lượng ở bước $j + 1$ bằng $y_j$, và @lem:edg-volume cho thêm một lũy thừa của thể tích, mà thể tích lại không vượt quá một hằng số nhân với một lũy thừa của $y_j$. Vậy $y_{j+1}$ bị chặn bởi một lũy thừa của $y_j$ với số mũ lớn hơn $1$.

Lấy $R = 1$. Với $k > 0$ và $j \ge 0$, đặt
$$ k_j = k (1 - 2^{-j}) , \qquad r_j = \tfrac12 + 2^{-j-1} , \qquad w_j = (u - k_j)_+ , \qquad y_j = \frac{1}{k^2} \int_{B_{r_j}} w_j^2 \, dx . $$
Lấy $\eta_j \in C_c^\infty(B_{r_j})$ với $0 \le \eta_j \le 1$, $\eta_j = 1$ trên $B_{r_{j+1}}$ và $|\nabla \eta_j| \le C 2^j$. Đặt $S_j = \{ x \in B_{r_j} : u > k_{j+1} \}$. Trên $S_j$ ta có $w_j > k_{j+1} - k_j = 2^{-j-1} k$, và do đó
$$ |S_j| \le \frac{4^{j+1}}{k^2} \int_{B_{r_j}} w_j^2 \, dx = 4^{j+1} y_j . $$ {#eq:edg-chebyshev}
Ta dùng @eq:edg-volume với $s = 2$ cho $\eta_j w_{j+1}$, rồi dùng @eq:edg-levels, và $w_{j+1} \le w_j$:
$$ k^2 y_{j+1} \le \lVert \eta_j w_{j+1} \rVert^2 \le C |S_j|^{2/n} \lVert \nabla (\eta_j w_{j+1}) \rVert^2 \le C |S_j|^{2/n} \big( 4^j k^2 y_j + N^2 |S_j|^{1 - 2/q} \big) . $$
Giả sử $k \ge N$ và $k \ge \lVert u_+ \rVert_{L^2(B_1)}$. Khi đó $y_j \le y_0 \le 1$. Ta chia cho $k^2$ và dùng @eq:edg-chebyshev. Với một số $b$ chỉ phụ thuộc vào $n$,
$$ y_{j+1} \le C b^j \big( y_j^{1 + 2/n} + y_j^{1 + 2/n - 2/q} \big) \le 2 C b^j \, y_j^{1 + \beta} , \qquad \beta = \frac2n - \frac2q > 0 . $$
Gọi $y_*$ là ngưỡng trong @eq:edg-threshold ứng với $2C$, $b$ và $\beta$, và đặt $k = \max(1, y_*^{-1/2}) \big( \lVert u_+ \rVert_{L^2(B_1)} + N \big)$. Nếu $k = 0$, thì $u \le 0$. Nếu không, $y_0 = k^{-2} \lVert u_+ \rVert_{L^2(B_1)}^2 \le y_*$, nên $y_j \to 0$. Vì $y_j \ge k^{-2} \int_{B_{1/2}} (u - k)_+^2$ với mọi $j$, ta có $u \le k$ hầu khắp nơi trong $B_{1/2}$. Với một nghiệm, áp dụng điều này cho $u$ và cho $-u$.
:::

Đây là **phép lặp De Giorgi**. Điều kiện $q > n$ được dùng ở chỗ $\beta > 0$. @exr:edg-loglog cho thấy điều kiện này là chặt: với $f \in L^{n/2}$, một nghiệm có thể không bị chặn.

::: check chk:edg-bounded
1. Cho $f = 0$ và $F = 0$ trong @thm:edg-bounded. Hai vế thay đổi thế nào nếu ta thay $u$ bằng $3u$, và nếu ta thay nó bằng $u(2x)$ trên $B_{R/2}$?
2. Vì sao dùng @prop:edq-caccioppoli một lần, cùng với bất đẳng thức Sobolev, là chưa đủ?
3. Giả sử $u$ là một nghiệm dưới với $u \le 1$ trong $B_R$. Giả sử $u \le 0$ ngoài một tập có độ đo $\varepsilon |B_R|$. Định lý cho biết gì trong $B_{R/2}$ nếu $N_R = 0$?
4. Cho $n = 3$, $f = |x|^{-s}$ và $F = 0$. Với những $s$ nào thì định lý áp dụng được?
:::
