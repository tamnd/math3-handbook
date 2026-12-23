---
title: Độ dài, diện tích và đường tròn
source: content/G2-classical-geometry/11-disc-half-plane/05-pdh-metric.md
source_hash: "ff3eab8e"
translator: agent
reviewed_by: ""
---

Khoảng cách của các mô hình đến từ hyperboloid. Bây giờ ta đo các đường cong và các miền ngay trong các mô hình, bằng một tích phân Euclid với một trọng số tăng lên gần biên.

## Độ dài

::: definition def:pdh-length (Độ dài hyperbolic)
Cho $\gamma \colon [a, b] \to \mathbb{U}$ là một đường cong có đạo hàm liên tục. Nó có **phần tử độ dài hyperbolic** là $|dz| / \operatorname{Im} z$, và độ dài của nó là
$$L(\gamma) = \int_a^b \frac{|\gamma'(t)|}{\operatorname{Im} \gamma(t)} \, dt.$$
Trong $\mathbb{D}$ phần tử độ dài là $2 |dz| / (1 - |z|^2)$.
:::

::: lean def:pdh-length
:::

Hai phần tử này khớp nhau qua ánh xạ Cayley. Theo @prop:pdh-cayley-map, $\psi'(z) = 2i/(1 - z)^2$, nên
$$\frac{|\psi'(z)|}{\operatorname{Im} \psi(z)} = \frac{2}{|1 - z|^2} \cdot \frac{|1 - z|^2}{1 - |z|^2} = \frac{2}{1 - |z|^2}.$$
Một phép đẳng cự $T$ loại thứ nhất có $|T'(z)| = (ad - bc)/|cz + d|^2 = \operatorname{Im} T(z) / \operatorname{Im} z$ theo chứng minh của @thm:pdh-half-plane-isometries, và phép phản xạ $z \mapsto -\overline{z}$ giữ nguyên $|dz|$ và $\operatorname{Im} z$. Vậy các phép đẳng cự giữ nguyên độ dài của mỗi đường cong.

::: theorem thm:pdh-geodesics-shortest (Đoạn thẳng là ngắn nhất) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi đường cong từ $z$ đến $w$ có độ dài ít nhất là $d(z, w)$. Đoạn của đường thẳng từ $z$ đến $w$ có độ dài $d(z, w)$, và nó là đường cong duy nhất có độ dài này, sai khác một phép đổi tham số.
:::

::: proof
Dùng một phép đẳng cự đưa đường thẳng qua $z$ và $w$ về trục ảo, sao cho $z = i y_1$ và $w = i y_2$ với $y_1 < y_2$. Viết $\gamma = x + i y$. Khi đó
$$L(\gamma) = \int_a^b \frac{\sqrt{x'^2 + y'^2}}{y} \, dt \ \ge\ \int_a^b \frac{|y'|}{y} \, dt \ \ge\ \int_a^b \frac{y'}{y} \, dt = \ln \frac{y_2}{y_1} = d(z, w).$$
Dấu bằng ở bước thứ nhất cần $x' = 0$, nên $\gamma$ nằm trên trục ảo, và ở bước thứ hai cần $y' \ge 0$, nên $\gamma$ chạy lên dọc đoạn thẳng đúng một lần.
:::

Vậy các đường thẳng của mặt phẳng hyperbolic là các đường trắc địa của nó, như các đường tròn lớn trên mặt cầu.

## Diện tích

::: definition def:pdh-area (Diện tích hyperbolic)
Một miền $R$ của $\mathbb{U}$ có **diện tích hyperbolic** là
$$\operatorname{area}(R) = \iint_R \frac{dx \, dy}{y^2}.$$
Trong $\mathbb{D}$ nó là $\iint 4 \, dx \, dy / (1 - |z|^2)^2$.
:::

::: lean def:pdh-area
:::

Một ánh xạ Möbius $T$ nhân các diện tích nhỏ với $|T'(z)|^2$, vì đạo hàm của nó là một phép quay kèm một phép co giãn hệ số $|T'(z)|$. Với $|T'(z)| = \operatorname{Im} T(z) / \operatorname{Im} z$, các phép đẳng cự giữ nguyên diện tích. Ánh xạ Cayley biến trọng số của $\mathbb{D}$ thành trọng số của $\mathbb{U}$ bằng cùng phép tính như với độ dài.

::: theorem thm:pdh-area-defect (Diện tích và độ hụt) {lean="none: chứng minh cần diện tích hyperbolic dưới dạng tích phân, và chứng minh này dài"}
Diện tích của một tam giác hyperbolic có các góc $\alpha$, $\beta$, $\gamma$ bằng độ hụt $\pi - \alpha - \beta - \gamma$ của nó (@def:hyb-defect). Điều này vẫn đúng khi một số đỉnh là điểm lý tưởng, với góc $0$ tại đó.
:::

::: proof
Trước hết cho một đỉnh là điểm lý tưởng $\infty$. Hai cạnh tại $\infty$ là các nửa đường thẳng thẳng đứng, và cạnh thứ ba nằm trên một nửa đường tròn. Sau một ánh xạ $z \mapsto kz + t$ với $k > 0$ và $t$ thực, là một phép đẳng cự, nửa đường tròn là đường tròn đơn vị, và các đỉnh hữu hạn là $e^{i(\pi - \alpha)}$ và $e^{i\beta}$, trong đó $\alpha$ và $\beta$ là các góc tại đó. Khi đó
$$\operatorname{area} = \int_{-\cos \alpha}^{\cos \beta} \int_{\sqrt{1 - x^2}}^{\infty} \frac{dy}{y^2} \, dx = \int_{-\cos \alpha}^{\cos \beta} \frac{dx}{\sqrt{1 - x^2}} = \int_{\beta}^{\pi - \alpha} d\theta = \pi - \alpha - \beta,$$
với $x = \cos \theta$.

Bây giờ cho $ABC$ là một tam giác có các góc $\alpha$, $\beta$, $\gamma$. Kéo dài cạnh $AC$ quá $C$ đến đầu mút $P$ của nó. Tam giác $ABP$ là hợp của $ABC$ và $CBP$, hai tam giác này chỉ chung nhau dọc theo $BC$. Gọi $\delta$ là góc của $CBP$ tại $B$. Góc của $CBP$ tại $C$ là $\pi - \gamma$. Theo trường hợp thứ nhất,
$$\operatorname{area}(ABC) = (\pi - \alpha - (\beta + \delta)) - (\pi - (\pi - \gamma) - \delta) = \pi - \alpha - \beta - \gamma.$$
Nếu $C$ là điểm lý tưởng, dùng ngay trường hợp thứ nhất. Nếu $A$ là điểm lý tưởng còn $B$ và $C$ thì không, hãy đặt lại tên các đỉnh.
:::

Trong trường hợp thứ nhất, góc tại $e^{i\beta}$ là $\beta$. Bán kính đến $e^{i\beta}$ vuông góc với đường tròn, và cạnh thẳng đứng vuông góc với trục thực. Vậy góc giữa cạnh và đường tròn bằng góc giữa bán kính và trục thực. Định lý trả lời câu hỏi của Chương 10: độ hụt của một tam giác là diện tích của nó, như số dư cầu của một tam giác cầu là diện tích của nó (@thm:sph-girard).

## Đường tròn

::: theorem thm:pdh-circles (Đường tròn hyperbolic) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trong $\mathbb{D}$ và trong $\mathbb{U}$, mỗi đường tròn hyperbolic là một đường tròn Euclid, và mỗi đường tròn Euclid nằm trong mô hình là một đường tròn hyperbolic. Đường tròn tâm $0$ bán kính $r$ trong $\mathbb{D}$ là $|z| = \tanh(r/2)$. Đường tròn tâm $x_0 + i y_0$ bán kính $r$ trong $\mathbb{U}$ có tâm Euclid $x_0 + i y_0 \cosh r$ và bán kính Euclid $y_0 \sinh r$.
:::

::: proof
Trong $\mathbb{D}$ đường tròn tâm $0$ là $|z| = \tanh(r/2)$, vì $d(0, z) = 2 \operatorname{artanh} |z|$. Có một phép đẳng cự đưa mỗi điểm về $0$, và nó là một ánh xạ Möbius hoặc phản Möbius, nên nó biến các đường tròn Euclid thành các đường tròn Euclid (@thm:pdh-inversion-circles). Vậy mỗi đường tròn hyperbolic trong $\mathbb{D}$ là một đường tròn Euclid, và ánh xạ Cayley cho kết quả tương tự trong $\mathbb{U}$. Trong $\mathbb{U}$ phép phản xạ $z \mapsto 2x_0 - \overline{z}$ giữ cố định tâm, nên đường tròn đối xứng qua đường thẳng $\operatorname{Re} z = x_0$. Nó cắt đường thẳng này tại $x_0 + i y_0 e^{-r}$ và $x_0 + i y_0 e^{r}$, theo $d(ia, ib) = \ln(b/a)$. Vậy tâm Euclid của nó là trung điểm $x_0 + i y_0 \cosh r$ và bán kính của nó là $y_0 \sinh r$. Ngược lại, một đường tròn Euclid trong $\mathbb{U}$ có tâm $x_0 + iY$ và bán kính $\rho < Y$ là đường tròn hyperbolic với $\tanh r = \rho / Y$ và $y_0 = \sqrt{Y^2 - \rho^2}$, và ánh xạ Cayley chuyển điều này sang $\mathbb{D}$.
:::

Vậy tâm hyperbolic không phải là tâm Euclid: trong $\mathbb{U}$ nó nằm bên dưới tâm Euclid, gần biên hơn, như @fig:pdh-circles cho thấy.

::: figure fig:pdh-circles {fig=g2-pdh-circles width=0.62}
Các đường tròn hyperbolic bán kính $1$ trong $\mathbb{U}$ với các tâm $i/2$, $i$ và $2i$ (các chấm). Chúng là các đường tròn Euclid, và mỗi tâm nằm bên dưới tâm Euclid. Ba đường tròn bằng nhau, vì $z \mapsto 2z$ là một phép đẳng cự.
:::

::: proposition prop:pdh-circumference (Chu vi và diện tích của một đường tròn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Một đường tròn hyperbolic bán kính $r$ có chu vi $2 \pi \sinh r$, và hình tròn mà nó bao có diện tích $4 \pi \sinh^2(r/2) = 2\pi (\cosh r - 1)$.
:::

::: proof
Đặt tâm tại $0$ trong $\mathbb{D}$, và cho $s = \tanh(r/2)$. Đường tròn $|z| = s$ có độ dài $2 \cdot 2 \pi s / (1 - s^2) = 2\pi \sinh r$, vì $2 \tanh(r/2)/(1 - \tanh^2(r/2)) = \sinh r$. Trong tọa độ cực diện tích là
$$\int_0^{2\pi} \int_0^s \frac{4 t \, dt}{(1 - t^2)^2} \, d\theta = 4 \pi \left( \frac{1}{1 - s^2} - 1 \right) = \frac{4 \pi s^2}{1 - s^2} = 4 \pi \sinh^2 (r/2).$$
:::

Với $r$ nhỏ các giá trị này gần $2 \pi r$ và $\pi r^2$, các giá trị Euclid. Với $r$ lớn cả hai tăng như $\pi e^r$: chu vi và diện tích của một hình tròn hyperbolic tăng theo hàm mũ, trong khi trên mặt cầu chúng bị chặn và trong mặt phẳng chúng tăng như $r$ và $r^2$.

::: check chk:pdh-metric
1. Tìm độ dài hyperbolic của đoạn nằm ngang từ $i$ đến $1 + i$ trong $\mathbb{U}$, và so sánh nó với $d(i, 1 + i)$.
2. Tìm diện tích của một tam giác có các góc $\pi/2$, $\pi/4$ và $\pi/8$.
3. Tìm tâm và bán kính Euclid của đường tròn hyperbolic trong $\mathbb{U}$ có tâm $i$ và bán kính $\ln 2$.
:::
