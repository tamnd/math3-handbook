---
title: Tam giác trắc địa
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/04-lgb-triangles.md
source_hash: "8ee0a8bd"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng các góc của một tam giác cộng lại bằng $\pi$. Vẽ một tam giác trên một quả bóng bằng ba cung đường tròn lớn, và tổng lớn hơn. Chẳng hạn, tam giác có một đỉnh tại cực bắc và hai đỉnh trên xích đạo, cách nhau $90^\circ$ kinh độ, có ba góc vuông. Trên một mặt yên ngựa tổng nhỏ hơn. Định lý Gauss-Bonnet địa phương cho lượng chính xác, và @fig:lgb-triangles cho thấy ba trường hợp.

## Tổng các góc

::: definition def:lgb-geodesic-triangle (Tam giác trắc địa)
Một **đa giác trắc địa** là một miền đơn mà biên định hướng dương của nó là một đa giác cong có các cạnh là các cung đường trắc địa (@def:geo-geodesic). Một **tam giác trắc địa** là một đa giác trắc địa có ba đỉnh. Các góc trong của một đa giác trắc địa là các số $\pi - \theta_i$, trong đó $\theta_i$ là các góc ngoài của nó.
:::

Các góc trong nằm trong $(0, 2\pi)$, vì các góc ngoài nằm trong $(-\pi, \pi)$. Một đường trắc địa có tốc độ đơn vị có $\kappa_g = 0$ tại mọi điểm, nên dọc theo các cạnh của một đa giác trắc địa tổng thứ nhất của @eq:lgb-gauss-bonnet bằng $0$.

::: theorem thm:lgb-angle-sum (Tổng các góc của một đa giác trắc địa) {lean="none: thư viện này chỉ có bước suy ra từ công thức Gauss-Bonnet địa phương, công thức này là giả thiết ở đây"}
Cho $P$ là một đa giác trắc địa có $n$ đỉnh và các góc trong $\alpha_1, \dots, \alpha_n$. Khi đó
$$ \alpha_1 + \dots + \alpha_n = (n - 2)\pi + \iint_P K\,dA . $$ {#eq:lgb-angle-sum}
Đặc biệt, một tam giác trắc địa $T$ với các góc trong $\alpha$, $\beta$, $\gamma$ có $\alpha + \beta + \gamma = \pi + \iint_T K\,dA$.
:::

::: proof
Các cạnh có $\kappa_g = 0$, nên @thm:lgb-gauss-bonnet cho $\iint_P K\,dA + \sum_{i=1}^{n} (\pi - \alpha_i) = 2\pi$. Giải ra tổng các $\alpha_i$.
:::

Vậy dấu của $K$ quyết định dấu của hiệu. Nơi $K > 0$ các góc của một tam giác trắc địa cộng lại lớn hơn $\pi$, nơi $K < 0$ thì nhỏ hơn, và trên một mặt với $K = 0$ thì đúng bằng $\pi$. Các góc và độ cong là nội tại, nên một người đo đạc đo các góc của những tam giác lớn trên mặt đất có thể tìm ra độ cong toàn phần của vùng đất bên trong chúng mà không cần rời khỏi nó.

::: figure fig:lgb-triangles {fig=g3-lgb-triangles width=1.0}
Ba tam giác trắc địa. (a) Trên mặt cầu đơn vị, với các đỉnh tại cực bắc và tại các kinh độ $0^\circ$ và $70^\circ$ của xích đạo. Các góc là $70^\circ$, $90^\circ$ và $90^\circ$, và tổng vượt $180^\circ$ một lượng $70^\circ$, chính là diện tích $7\pi/18$. (b) Trên một mặt trụ: các cạnh là hai đường xoắn ốc và một đường tròn, và tổng bằng $180^\circ$. (c) Trên mặt giả cầu, tam giác của @ex:lgb-pseudosphere-triangle: tổng là $164.9^\circ$, thiếu so với $180^\circ$ đúng bằng diện tích $0.264$.
:::

::: example ex:lgb-cylinder-triangle (Một tam giác trên mặt trụ)
Trên mặt trụ $\mathbf{x}(u, v) = (\cos u, \sin u, v)$ các hệ số là $E = G = 1$ và $F = 0$, nên bản đồ là một phép đẳng cự địa phương từ mặt phẳng, và $K = 0$. Các đường trắc địa là ảnh của các đường thẳng của mặt phẳng: các đường tròn $v = \text{const}$, các đường thẳng đứng và các đường xoắn ốc. Lấy tam giác của mặt phẳng với các đỉnh $(0, 0)$, $(2, 0)$ và $(1, 1.5)$. Ảnh của nó là một tam giác trắc địa có các cạnh là một cung của đường tròn $v = 0$ và hai cung đường xoắn ốc. Bản đồ giữ nguyên góc, nên các góc trong là các góc của tam giác phẳng, và chúng cộng lại bằng $\pi$, như @thm:lgb-angle-sum nói khi $K = 0$.
:::

## Định lý Girard

Trên một mặt cầu bán kính $r$ độ cong là hằng số $1/r^2$, và các đường trắc địa là các đường tròn lớn. Khi đó @thm:lgb-angle-sum trở thành một công thức cho diện tích.

::: theorem thm:lgb-girard (Định lý Girard) {lean="none: thư viện này chỉ có bước suy ra từ tổng các góc của một tam giác trắc địa, tổng này là giả thiết ở đây"}
Một tam giác trắc địa $T$ trên một mặt cầu bán kính $r$ với các góc trong $\alpha$, $\beta$, $\gamma$ có diện tích
$$ A(T) = r^2\,(\alpha + \beta + \gamma - \pi) . $$ {#eq:lgb-girard}
:::

::: proof
Theo @thm:lgb-angle-sum, $\alpha + \beta + \gamma - \pi = \iint_T r^{-2}\,dA = A(T)/r^2$.
:::

Số $\alpha + \beta + \gamma - \pi$ là [số dư cầu]{.idx} của tam giác. Định lý có một chứng minh thứ hai hoàn toàn không dùng độ cong, và @fig:lgb-girard minh họa nó. Hai nửa đường tròn lớn đi từ một điểm $\mathbf{p}$ đến điểm đối diện $-\mathbf{p}$ cắt mặt cầu thành hai [múi cầu]{.idx}. Một múi cầu có góc $\alpha$ tại các góc của nó có diện tích $2\alpha r^2$. Thật vậy, một phép quay quanh trục đi qua $\mathbf{p}$ biến các múi cầu thành các múi cầu có cùng góc, nên diện tích của một múi cầu tỉ lệ với $\alpha$. Với $\alpha = \pi$ múi cầu là một bán cầu, có diện tích $2\pi r^2$.

Bây giờ kéo dài ba cạnh của $T$ thành các đường tròn lớn. Mỗi cặp đường tròn này cắt mặt cầu thành bốn múi cầu. Tại đỉnh có góc $\alpha$ lấy múi cầu chứa $T$ và múi cầu đối diện, múi chứa tam giác xuyên tâm đối $-T$. Điều này cho hai múi cầu có góc $\alpha$, và tương tự hai múi có góc $\beta$ và hai múi có góc $\gamma$. Sáu múi cầu này phủ mặt cầu. Chúng phủ mỗi điểm của $T$ và của $-T$ ba lần, và mỗi điểm khác một lần, trừ các cung của ba đường tròn, vốn không có diện tích. Vậy
$$ 2(2\alpha r^2 + 2\beta r^2 + 2\gamma r^2) = 4\pi r^2 + 2A(T) + 2A(-T) = 4\pi r^2 + 4A(T) , $$
và đây là @eq:lgb-girard. Hai chứng minh khớp nhau, như chúng phải thế: với mặt cầu, định lý Gauss-Bonnet địa phương và cách cắt thành múi cầu đo cùng một thứ.

::: figure fig:lgb-girard {fig=g3-lgb-girard width=1.0}
Chứng minh định lý Girard bằng múi cầu. (a) Một tam giác trắc địa $T$ và ba đường tròn lớn chứa các cạnh của nó. (b) Hai múi cầu có góc $\alpha$: múi chứa $T$ và múi đối diện, chứa $-T$. (c) Cả sáu múi cầu cùng nhau: chúng phủ $T$ và $-T$ mỗi tam giác ba lần, và phần còn lại của mặt cầu một lần.
:::

::: example ex:lgb-icosahedron (Khối hai mươi mặt cầu)
Chiếu hai mươi mặt của một khối hai mươi mặt đều từ tâm của nó lên mặt cầu ngoại tiếp bán kính $r$. Điều này cho hai mươi tam giác trắc địa bằng nhau phủ mặt cầu, năm tam giác tại mỗi đỉnh trong mười hai đỉnh. Vậy mỗi góc bằng $2\pi/5$, và theo @eq:lgb-girard mỗi tam giác có diện tích $r^2(6\pi/5 - \pi) = \pi r^2/5$. Hai mươi tam giác có diện tích $4\pi r^2$, diện tích của mặt cầu, như chúng phải thế.
:::

## Tam giác có độ cong âm

Chương 12 chứng minh rằng mặt giả cầu có $K = -1$, và rằng miền $v > 1$ của nửa mặt phẳng trên với mêtric $(du^2 + dv^2)/v^2$ được biến lên nó bởi một phép đẳng cự địa phương (@ex:ccs-pseudosphere-map). Trong bản đồ này các đường trắc địa là các đường thẳng đứng và các nửa đường tròn có tâm trên trục $u$ (@thm:ccs-hyperbolic-geodesics). Các góc là các góc của mặt phẳng, vì mêtric là một bội của tích vô hướng.

::: example ex:lgb-pseudosphere-triangle (Một tam giác trên mặt giả cầu)
Lấy các điểm $A = (0, 1.5)$, $B = (0, 4)$ và $C = (1.5, 2.5)$ trong nửa mặt phẳng. Cạnh $AB$ nằm trên đường thẳng $u = 0$. Cạnh $AC$ nằm trên nửa đường tròn qua $A$ và $C$ có tâm trên trục $u$, tâm đó là điểm $(25/12, 0)$, và cạnh $BC$ nằm trên nửa đường tròn tâm $(-5/2, 0)$. Ba cung nằm trong $v > 1$, nên ảnh của chúng bao một tam giác trắc địa trên mặt giả cầu. Các góc giữa các tiếp tuyến của các cung tại các đỉnh xấp xỉ $35.75^\circ$, $57.99^\circ$ và $71.13^\circ$, với tổng $164.88^\circ$. Diện tích của tam giác là
$$ \int_0^{1.5} \int_{v_1(u)}^{v_2(u)} \frac{dv\,du}{v^2} \approx 0.26394 , $$
trong đó $v_1$ và $v_2$ mô tả hai nửa đường tròn. Vì $K = -1$, @thm:lgb-angle-sum nói rằng tổng các góc là $\pi - 0.26394$, tức là $164.88^\circ$. @exr:lgb-pseudosphere-triangle yêu cầu các chi tiết.
:::

Trên mặt giả cầu mọi tam giác trắc địa có tổng các góc nhỏ hơn $\pi$, và diện tích của nó bằng $\pi$ trừ tổng đó, nên nó nhỏ hơn $\pi$ dù các cạnh dài đến đâu (@prop:ccs-hyperbolic-area).

## Tam giác nhỏ

Tổng các góc cũng cho biết một tam giác trắc địa nhỏ cách một tam giác của mặt phẳng bao xa. Trên mặt cầu câu trả lời là một quy tắc cổ điển của những người đo đạc.

::: theorem thm:lgb-legendre (Định lý Legendre)
Cho $T$ là một tam giác trắc địa trên một mặt cầu bán kính $r$, với các cạnh $a$, $b$, $c$, các góc $\alpha$, $\beta$, $\gamma$ và số dư cầu $\varepsilon = \alpha + \beta + \gamma - \pi$. Cho $\alpha'$, $\beta'$, $\gamma'$ là các góc của tam giác của mặt phẳng có cùng các cạnh $a$, $b$, $c$. Nếu cả ba cạnh đều không quá $\ell$, thì
$$ \alpha' = \alpha - \frac{\varepsilon}{3} + O\Big( \frac{\ell^4}{r^4} \Big) , $$
và điều tương tự đúng cho $\beta'$ và $\gamma'$.
:::

Ta không chứng minh định lý ở đây. Thông điệp của nó là, đến cấp $\ell^2/r^2$, mặt cầu lấy số dư $\varepsilon$ đều từ ba góc. Theo @eq:lgb-girard số dư là diện tích chia cho $r^2$, và diện tích gần với diện tích của tam giác phẳng. Vậy một người đo đạc có thể giải một tam giác cầu như một tam giác phẳng: trừ một phần ba số dư khỏi mỗi góc đo được và dùng các công thức phẳng. Một tam giác trên Trái Đất ($r \approx 6371$ km) với ba cạnh dài $50$ km có diện tích khoảng $1083$ km$^2$, và số dư của nó khoảng $2.67 \times 10^{-5}$, tức $5.5$ giây cung. Con số này nhỏ, nhưng lớn hơn sai số của các dụng cụ tốt ở thế kỷ mười tám.

::: check chk:lgb-triangles
1. Một tam giác trắc địa trên mặt cầu đơn vị có các góc $\frac{\pi}{2}$, $\frac{\pi}{3}$ và $\frac{\pi}{3}$. Tìm diện tích của nó.
2. Một tam giác trắc địa trên một mặt với $K < 0$ có thể có hai góc vuông không?
3. Một tứ giác trắc địa trên một mặt có bốn góc vuông. Độ cong toàn phần của nó là bao nhiêu?
:::
