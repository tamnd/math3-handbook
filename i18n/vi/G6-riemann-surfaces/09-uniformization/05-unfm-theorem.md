---
title: "Định lý"
source: content/G6-riemann-surfaces/09-uniformization/05-unfm-theorem.md
source_hash: "d8f6f75b"
translator: agent
reviewed_by: ""
---

::: theorem thm:unfm-uniformization (Định lý đơn trị hóa) {lean="none: Mathlib không có định lý đơn trị hóa và không xem mặt cầu Riemann là một đa tạp phức"}
Mỗi mặt Riemann đơn liên $X$ song chỉnh hình với đúng một trong ba mặt $\mathbb{P}^1$, $\mathbb{C}$ và $\mathbb{D}$. Nó song chỉnh hình với $\mathbb{P}^1$ khi và chỉ khi nó compact, và với $\mathbb{D}$ khi và chỉ khi nó có hàm Green.
:::

Ta gọi @thm:unfm-uniformization là **định lý đơn trị hóa**. Phần còn lại của mục này là chứng minh của nó. Theo @thm:unfm-green, có hai trường hợp: $X$ có các hàm Green, hoặc $X$ có các hàm cắt nhỏ.

## Các mặt có hàm Green

Cho $X$ là một mặt đơn liên có các hàm Green $G_p$ với mọi $p \in X$. Chứng minh của trường hợp này gồm các Bước 1 đến 3.

*Bước 1: Một ánh xạ từ thế vị.* Ta tìm một hàm chỉnh hình $f_p \colon X \to \mathbb{D}$ với
$$ |f_p| = e^{- G_p} \ \text{ trên } X \setminus \{ p \} , \qquad f_p(p) = 0 . $$ {#eq:unfm-green-map}
Công thức tự nhiên là $e^{- (G_p + i G_p^*)}$ với một hàm điều hòa liên hợp $G_p^*$. Nhưng $X \setminus \{ p \}$ không đơn liên, và $G_p^*$ chỉ tồn tại sai khác các bội của $2 \pi$. Vậy ta giải bài toán trên các đĩa nhỏ rồi ghép các nghiệm lại.

Cho $U \subset X$ là một đĩa tọa độ. Nếu $p \notin U$ thì $G_p$ có một liên hợp $G_p^*$ trên $U$ (@thm:harm-conjugate-exists), và $F = e^{- (G_p + i G_p^*)}$ chỉnh hình trên $U$ với $|F| = e^{- G_p}$. Nếu $p$ là tâm của $U$ trong bản đồ $z$ thì $k = G_p + \log |z|$ điều hòa trên $U$ với một liên hợp $k^*$, và $F = z \, e^{- (k + i k^*)}$ có môđun $|z| e^{-k} = e^{- G_p}$ và một không điểm đơn tại $p$. Thương của hai nghiệm $F_1$ và $F_2$ trên một tập mở liên thông có môđun $1$, nên là hằng theo định lý ánh xạ mở. Vậy mọi nghiệm trên $U$ là các hàm $c F$ với $|c| = 1$.

Cho $E$ là tập mọi cặp $(x, [F])$, trong đó $x \in X$ và $[F]$ là mầm tại $x$ của một nghiệm $F$ gần $x$. Với một nghiệm $F$ trên một tập mở $V$, tập các cặp $(x, [F])$ với $x \in V$ được lấy làm một tập mở của $E$. Trên một đĩa tọa độ $U$ như trên, $E$ là hợp rời của các lá cho bởi các hàm $c F$ với $|c| = 1$. Vậy $E \to X$ là một ánh xạ phủ (@def:covr-covering). Vì $X$ đơn liên nên ánh xạ đồng nhất $X \to X$ có một phép nâng $X \to E$ (@cor:covr-simply-connected-lift). Phép nâng chọn tại mỗi $x$ một mầm, và gần mỗi điểm, các mầm này thuộc về một nghiệm. Cho $f_p(x)$ là giá trị của mầm tại $x$. Khi đó $f_p$ chỉnh hình và thỏa mãn @eq:unfm-green-map. Vì $G_p > 0$ nên các giá trị của nó nằm trong $\mathbb{D}$. Không điểm duy nhất của nó là $p$, và không điểm này là đơn.

@fig:unfm-green-map vẽ ánh xạ này với một miền phẳng.

::: figure fig:unfm-green-map {fig=g6-unfm-green-map width=0.95}
Ánh xạ $f_p = e^{- (G_p + i G_p^*)}$. (a) Một miền đơn liên với cực điểm $p = 0$. Các đường cong đóng liền nét là các đường mức của $G_p$, các đường cong nét đứt là các đường mức của $G_p^*$. (b) Ảnh của chúng trong $\mathbb{D}$ là các đường tròn quanh $0$ và các bán kính.
:::

*Bước 2: Ánh xạ là đơn ánh.* Cho $q \neq p$ và $a = f_p(q)$. Khi đó $a \neq 0$. Đặt
$$ \varphi(w) = \frac{w - a}{1 - \bar{a} w} , \qquad F = \varphi \circ f_p \colon X \to \mathbb{D} , \qquad h = - \log |F| . $$
Cho $Z$ là tập các không điểm của $F$. Tập này chứa $q$, các điểm của nó cô lập, và $h$ dương và điều hòa trên $X \setminus Z$. Ta phải chứng minh $Z = \{ q \}$. Ta chưa biết điều này, và cũng chưa biết không điểm tại $q$ có đơn hay không.

Trước hết ta chứng minh $G_q \leq h$. Cho $v \in \mathcal{F}_q$, theo ký hiệu của @thm:unfm-green, và $\varepsilon > 0$. Nếu $F$ có một không điểm cấp $m \geq 1$ tại $q$ và $z$ là một bản đồ với $z(q) = 0$ thì $h = - m \log |z| + O(1)$, và $v \leq - \log |z| + O(1)$ gần $q$. Vậy $v - (1 + \varepsilon) h \to - \infty$ tại $q$. Tại các điểm khác của $Z$, hàm $v$ liên tục và $h \to \infty$. Bên ngoài một tập compact, $v = 0$ và $h > 0$. Vậy theo nguyên lý so sánh trên $\Omega \setminus Z$, với một tập $\Omega$ đủ lớn của một dãy vét cạn, ta có $v \leq (1 + \varepsilon) h$. Cho $\varepsilon \to 0$ và lấy cận trên đúng theo $v$. Ta được $G_q \leq h$ trên $X \setminus Z$.

Tại $p$ ta có $F(p) = \varphi(0) = - a$. Vậy $p \notin Z$, và
$$ G_q(p) \leq h(p) = - \log |a| = - \log |f_p(q)| = G_p(q) . $$ {#eq:unfm-green-symmetry}
Ở đây $p$ và $q$ là hai điểm bất kỳ. Đổi chỗ chúng cho nhau, ta được $G_p(q) \leq G_q(p)$. Vậy dấu bằng xảy ra trong @eq:unfm-green-symmetry. Hàm $h - G_q \geq 0$ điều hòa trên tập liên thông $X \setminus Z$ và có giá trị $0$ tại $p$. Theo @prop:unfm-maximum, hàm này bằng $0$, nên $h = G_q$ trên $X \setminus Z$. Nhưng $h$ dần tới $\infty$ tại mỗi điểm của $Z$, còn $G_q$ hữu hạn và liên tục trên $X \setminus \{ q \}$. Vậy $Z = \{ q \}$.

Tức là $f_p(x) = f_p(q)$ chỉ khi $x = q$. Điều này đúng với mỗi $q \neq p$, và $f_p(x) = 0$ chỉ khi $x = p$. Vậy $f_p$ là đơn ánh.

*Bước 3: Ảnh.* Ánh xạ $f_p$ mở (@thm:rsurf-open-mapping) và đơn ánh. Theo @thm:rsurf-local-normal-form, ánh xạ ngược của nó chỉnh hình, nên $X$ song chỉnh hình với miền $f_p(X) \subseteq \mathbb{D}$. Miền này đơn liên và khác $\mathbb{C}$. Theo @thm:rmt-riemann-mapping, nó song chỉnh hình với $\mathbb{D}$.

## Các mặt không có hàm Green

Bây giờ lưỡng cực thay cho điện tích điểm.

::: proposition prop:unfm-dipole (Hàm lưỡng cực) {lean="none: chứng minh dùng phương pháp Perron và các vi phân có kỳ dị cho trước, mà Mathlib không có"}
Cho $X$ là một mặt Riemann đơn liên, $p \in X$, và $z$ là một bản đồ với $z(p) = 0$.

1. Có một hàm phân hình $f_p$ trên $X$ có cực điểm duy nhất là $p$, sao cho $f_p - \frac{1}{z}$ chỉnh hình gần $p$ và $df_p$ có chuẩn hữu hạn bên ngoài mỗi lân cận của $p$.
2. Nếu $X$ có các hàm cắt nhỏ thì $f_p$ bị chặn bên ngoài mỗi lân cận của $p$.
:::

::: proof
1. Theo @thm:hodg-singularities với $n = 1$, có một vi phân chỉnh hình $\sigma$ trên $X \setminus \{ p \}$ sao cho $\sigma - d(\frac{1}{z})$ chỉnh hình gần $p$. Vi phân này là $\sigma = \frac{1}{2} (\tau + i \star \tau)$, trong đó $\tau$ có chuẩn hữu hạn bên ngoài mỗi lân cận của $p$, và $\star$ bảo toàn chuẩn. Vậy $\sigma$ cũng có chuẩn hữu hạn ở đó. Cho $\chi$ là một hàm trơn có giá compact trong bản đồ và $\chi = 1$ gần $p$. Khi đó $\sigma - d(\frac{\chi}{z})$ thác triển thành một dạng đóng trơn trên $X$. Vì $X$ đơn liên nên dạng này là $dS$ với một hàm trơn $S$ (@thm:sdf-period-map). Đặt $f_p = S + \frac{\chi}{z}$. Khi đó $df_p = \sigma$, nên $f_p$ chỉnh hình bên ngoài $p$. Gần $p$, hàm $f_p - \frac{1}{z} = S$ có vi phân chỉnh hình $dS$, nên nó chỉnh hình.
2. Cho $D = \{ |z| \leq r \}$ là một đĩa tọa độ đóng, và cho $u$ là một trong các hàm $\pm \operatorname{Re} f_p$, $\pm \operatorname{Im} f_p$. Cho $M$ là giá trị cực đại của $u$ trên $\partial D$ và $\delta > 0$. Ta chứng minh $u \leq M + \delta$ trên $X \setminus D$. Lấy một hàm trơn bị chặn $\gamma \colon \mathbb{R} \to \mathbb{R}$ với $\gamma(t) = 0$ khi $t \leq M + \delta$ và $\gamma'(t) > 0$ khi $t > M + \delta$. Cho $K$ là một tập compact, cho $\varepsilon > 0$, và cho $\chi$ là một hàm cắt nhỏ: nó có giá compact và giá trị trong $[0, 1]$, nó bằng $1$ trên $K \cup D$, và $\| d\chi \| < \varepsilon$. Gần $\partial D$ ta có $\gamma(u) = 0$. Vậy dạng $\chi \, \gamma(u) \star du$ trên $X \setminus D$, được kéo dài bởi $0$, trơn trên $X$ và có giá compact. Theo định lý Stokes và $d \star du = 0$,
$$ \int_{X \setminus D} \chi \, \gamma'(u) \, du \wedge \star du = - \int_{X \setminus D} \gamma(u) \, d\chi \wedge \star du \leq \varepsilon \, \sup \gamma \cdot \| du \|_{X \setminus D} . $$ {#eq:unfm-dipole-bound}
Theo phần 1, chuẩn cuối cùng hữu hạn. Cho $\varepsilon \to 0$. Tích phân của $\gamma'(u) \, du \wedge \star du$ trên $K \setminus D$ bằng $0$ với mỗi tập compact $K$. Vậy $du = 0$ trên tập mở $\{ u > M + \delta \} \setminus D$. Nếu tập này khác rỗng thì $f_p$ là hằng gần một điểm của nó, và do đó là hằng theo @prop:rsurf-identity. Nhưng $f_p$ có một cực điểm. Vậy $u \leq M + \delta$ trên $X \setminus D$ với mỗi $\delta > 0$. Bốn cách chọn $u$ cho ta khẳng định.
:::

Một năng lượng bị chặn và các hàm cắt nhỏ thay cho biên, nơi $f_p$ có thể lớn. Bây giờ cho $X$ là một mặt đơn liên có các hàm cắt nhỏ. Các Bước 4 và 5 xét trường hợp này, và Bước 6 kết thúc chứng minh định lý.

*Bước 4: Hàm lưỡng cực là đơn ánh.* Cho $p \neq q$ là các điểm của $X$, và lấy các hàm $f_p$ và $f_q$ như trong @prop:unfm-dipole. Đặt $a = f_p(q)$ và $b = f_q(p)$, và
$$ P = (f_p - a)(f_q - b) . $$ {#eq:unfm-dipole-product}
Tại $p$, thừa số thứ nhất có một cực điểm đơn và thừa số thứ hai có một không điểm. Tại $q$ thì ngược lại. Vậy $P$ chỉnh hình trên $X$. Bên ngoài một lân cận của $\{ p, q \}$, cả hai thừa số đều bị chặn, và trên một lân cận compact của $\{ p, q \}$, hàm liên tục $P$ bị chặn. Vậy $P$ là một hàm chỉnh hình bị chặn, và theo @lem:unfm-liouville nó là một hằng số $C$. Không thừa số nào đồng nhất bằng $0$, nên $C \neq 0$. Với $x \neq p, q$, số $f_q(x) - b$ hữu hạn, nên $f_p(x) - a$ khác $0$. Ngoài ra $f_p(p) = \infty$. Vậy $f_p$ chỉ nhận giá trị $f_p(q)$ tại $q$. Điều này đúng với mỗi $q \neq p$, nên $f_p \colon X \to \mathbb{P}^1$ là đơn ánh.

*Bước 5: Ảnh.* Như trong Bước 3, $X$ song chỉnh hình với tập mở liên thông $U = f_p(X) \subseteq \mathbb{P}^1$, và tập này đơn liên. Giả sử $\mathbb{P}^1 \setminus U$ có ít nhất hai điểm. Một tự đẳng cấu của $\mathbb{P}^1$ đưa một trong hai điểm đó tới $\infty$, và khi đó $U$ là một miền đơn liên trong $\mathbb{C}$ và khác $\mathbb{C}$. Theo @thm:rmt-riemann-mapping, có một ánh xạ song chỉnh hình $U \to \mathbb{D}$. Điều này cho một hàm chỉnh hình bị chặn trên $X$ khác hằng, trái với @lem:unfm-liouville. Vậy $\mathbb{P}^1 \setminus U$ có nhiều nhất một điểm. Nếu nó rỗng thì $X \cong \mathbb{P}^1$. Nếu nó có một điểm thì ta đưa điểm đó tới $\infty$, và $X \cong \mathbb{C}$.

*Bước 6: Đúng một mô hình.* Theo @prop:unfm-models, không có hai mô hình nào song chỉnh hình với nhau, và chỉ $\mathbb{P}^1$ là compact. Đĩa có hàm Green theo @prop:unfm-green-disc, còn $\mathbb{P}^1$ và $\mathbb{C}$ không có theo @prop:unfm-compact-no-green. Điều này chứng minh @thm:unfm-uniformization.

::: example ex:unfm-dipole-plane (Các lưỡng cực của mặt phẳng)
Trên $\mathbb{C}$, đặt $f_p(x) = \frac{1}{x - p}$. Khi đó $a = \frac{1}{q - p}$ và $b = \frac{1}{p - q}$, và
$$ f_p(x) - a = \frac{q - x}{(x - p)(q - p)} , \qquad f_q(x) - b = \frac{p - x}{(x - q)(p - q)} , \qquad P = - \frac{1}{(p - q)^2} . $$
Vậy @eq:unfm-dipole-product là hằng, đúng như Bước 4 khẳng định.
:::

Chứng minh dùng giả thiết $X$ đơn liên ở Bước 1 và trong @prop:unfm-dipole, để ghép các nghiệm địa phương. Một xuyến có các hàm cắt nhỏ, nhưng không có hàm nào chỉ có một cực điểm đơn. Trên xuyến, $\sigma$ có các chu kỳ khác $0$. Với $X$ compact, định lý nói rằng một mặt đồng phôi với mặt cầu thì song chỉnh hình với $\mathbb{P}^1$. Định lý Riemann-Roch cho một chứng minh thứ hai của trường hợp này (@thm:rroc-genus-zero).

::: check chk:unfm-theorem
1. Vì sao chứng minh của Bước 2 không giả thiết $F$ có không điểm đơn tại $q$?
2. Cho $X \subset \mathbb{C}$ là một miền đơn liên, và cho $f \colon X \to \mathbb{D}$ là một ánh xạ Riemann với $f(p) = 0$. Hàm $G_p$ là gì?
3. Trên xuyến $\mathbb{C}/\Lambda$, bước nào của chứng minh cho các mặt có hàm cắt nhỏ thất bại đầu tiên?
:::
