---
title: "Bài toán tồn tại"
source: content/G6-riemann-surfaces/04-hodge-decomposition/01-hodg-examples.md
source_hash: "e16a7508"
translator: agent
reviewed_by: ""
---

Trên một số mặt, có một công thức cho ta một hàm phân hình. Trên những mặt khác thì không có công thức nào, và ta phải chứng minh rằng một hàm như vậy tồn tại. Mục này mô tả cả hai trường hợp và ý tưởng của Riemann cho trường hợp thứ hai.

## Mặt có công thức và mặt không có công thức

Trên $\mathbb{P}^1$, hàm $z$ là phân hình, với một cực điểm đơn tại $\infty$. Trên một xuyến $\mathbb{C}/\Lambda$, hàm $\wp$ là phân hình, với một cực điểm kép (@def:ell-wp, @thm:ell-wp-elliptic). Trên mặt của $y^2 = x^5 - 1$, các tọa độ $x$ và $y$ là phân hình. Trong mỗi trường hợp, ta biết mặt đó thông qua các hàm của nó.

::: example ex:hodg-l-shape (Một mặt dán từ hình chữ L)
Cho $a, b > 0$, và cho $P$ là đa giác hình chữ L gồm hình vuông đơn vị $[0, 1]^2$, hình chữ nhật $[1, 1 + a] \times [0, 1]$ ở bên phải nó và hình chữ nhật $[0, 1] \times [1, 1 + b]$ ở phía trên. Ta dán các cạnh đối diện bằng các phép tịnh tiến: cạnh trái $\{ 0 \} \times [0, 1]$ với $\{ 1 + a \} \times [0, 1]$, cạnh $\{ 0 \} \times [1, 1 + b]$ với $\{ 1 \} \times [1, 1 + b]$, cạnh đáy $[0, 1] \times \{ 0 \}$ với $[0, 1] \times \{ 1 + b \}$, và $[1, 1 + a] \times \{ 0 \}$ với $[1, 1 + a] \times \{ 1 \}$. Gọi mặt thương là $X_{a, b}$.

Tại một điểm nằm trong $P$, tọa độ $z = x + iy$ là một bản đồ. Tại một điểm nằm trong một cạnh, hai nửa đĩa, mỗi nửa lấy từ một trong hai cạnh được dán, ghép lại thành một đĩa, và $z$ lại là một bản đồ, sai khác một phép tịnh tiến. Mọi đỉnh góc trở thành một điểm $q$. Ở đó, góc trong bằng $\pi/2$ tại năm góc, bằng $3\pi/2$ tại góc $(1, 1)$, và bằng $\pi$ tại mỗi góc $(1, 0)$ và $(0, 1)$, nơi hai cạnh được dán gặp nhau trên một đường thẳng. Tổng các góc là $6 \pi$. Vậy một lân cận nhỏ của $q$ là một mặt nón có góc toàn phần $6 \pi$, tức là đi ba vòng, và một bản đồ tại $q$ là một hàm $w$ với $w^3 = z$, trong đó $z$ được đo từ đỉnh góc. Mọi ánh xạ chuyển đều chỉnh hình, và $X_{a, b}$ là một mặt Riemann compact.

Phép dán có một đỉnh, bốn cạnh và một mặt, nên $\chi = 1 - 4 + 1 = -2$ và giống bằng $2$. Dạng $dz$ bất biến dưới các phép tịnh tiến, nên nó là một vi phân chỉnh hình trên $X_{a, b}$. Tại $q$, dạng này bằng $d(w^3) = 3 w^2 \, dw$, với một không điểm cấp $2$.
:::

Với $a$ và $b$ tổng quát, cách dựng này không cho công thức nào của một vi phân chỉnh hình thứ hai hay của một hàm phân hình khác hằng. Không có lưới nào, nên không có tổng tuần hoàn nào giống như tổng cho $\wp$. Điều tương tự cũng đúng với một mặt nhận được bằng cách cắt các đĩa khỏi một mặt cho trước rồi dán chúng lại theo một cách khác. Chương này chứng minh rằng với mỗi mặt Riemann compact $X$ giống $g$ ta có $\dim \Omega(X) = g$ và $X$ có những hàm phân hình khác hằng.

## Ý tưởng của Riemann

Phần thực của một hàm chỉnh hình là điều hòa, và một hàm điều hòa có một hàm chỉnh hình đi cặp ở gần mỗi điểm. Vì vậy ta có thể tìm trước các hàm điều hòa có dáng điệu cho trước. Với một hàm thực $u$ trên một miền $D$, tích phân Dirichlet

$$ E(u) = \int_D (u_x^2 + u_y^2) \, dx \, dy $$ {#eq:hodg-dirichlet-integral}

đo năng lượng của $u$. Giả sử $u$ có năng lượng nhỏ nhất trong mọi hàm có cùng giá trị biên. Khi đó với mỗi hàm trơn $v$ có giá compact trong $D$, hàm $t \mapsto E(u + t v)$ đạt giá trị nhỏ nhất tại $t = 0$. Đạo hàm của nó tại đó bằng $0$, và tích phân từng phần cho

$$ 0 = 2 \int_D (u_x v_x + u_y v_y) \, dx \, dy = - 2 \int_D (u_{xx} + u_{yy}) \, v \, dx \, dy . $$

Vì $v$ tùy ý nên $u$ là điều hòa. Riemann dùng lập luận này để tìm các hàm điều hòa trên các mặt của ông, và ông gọi nó là nguyên lý Dirichlet [@riemann1851; @riemann1857]. Ông coi như hiển nhiên rằng năng lượng nhỏ nhất được đạt tới: các năng lượng là những số $\ge 0$, nên chúng có một cận dưới đúng.

Một cận dưới đúng không nhất thiết là một giá trị nhỏ nhất. Weierstrass đưa ra một ví dụ vào năm 1870 [@weierstrass1870].

::: example ex:hodg-weierstrass (Năng lượng không có giá trị nhỏ nhất)
Với các hàm $\varphi$ thuộc lớp $C^1$ trên $[-1, 1]$ thỏa $\varphi(-1) = 0$ và $\varphi(1) = 1$, đặt $J(\varphi) = \int_{-1}^{1} x^2 \varphi'(x)^2 \, dx$. Với $\varepsilon > 0$, đặt

$$ \varphi_\varepsilon(x) = \frac{1}{2} + \frac{\arctan(x/\varepsilon)}{2 \arctan(1/\varepsilon)} , \qquad \varphi_\varepsilon'(x) = \frac{1}{2 \arctan(1/\varepsilon)} \cdot \frac{\varepsilon}{x^2 + \varepsilon^2} . $$

Vì $x^2 \le x^2 + \varepsilon^2$ nên

$$ J(\varphi_\varepsilon) \le \frac{1}{4 \arctan(1/\varepsilon)^2} \int_{-1}^{1} \frac{\varepsilon^2 \, dx}{x^2 + \varepsilon^2} = \frac{2 \varepsilon \arctan(1/\varepsilon)}{4 \arctan(1/\varepsilon)^2} = \frac{\varepsilon}{2 \arctan(1/\varepsilon)} \to 0 . $$

Vậy cận dưới đúng của $J$ bằng $0$. Nó không được đạt tới: đẳng thức $J(\varphi) = 0$ sẽ cho $\varphi' = 0$ với $x \ne 0$, và khi đó $\varphi$ là hằng.
:::

Các kết quả của Riemann là đúng, nhưng chứng minh có một lỗ hổng. Schwarz chứng minh sự tồn tại của các hàm điều hòa bằng một phương pháp khác [@schwarz1870]. Hilbert quay lại với năng lượng nhỏ nhất vào năm 1900 và chứng minh rằng giá trị nhỏ nhất tồn tại trong những trường hợp như của Riemann [@hilbert1900]. Năm 1940, Weyl làm cho phương pháp này trở nên ngắn gọn bằng các phép chiếu trực giao [@weyl1940]. Chúng tôi đi theo con đường sau cùng này.

Kế hoạch gồm ba bước.

1. Bổ sung đầy đủ không gian tích trong của các $1$-dạng trơn. Trong một không gian đầy đủ, một dãy cực tiểu hóa thì hội tụ, nên tồn tại một điểm của một không gian con đóng có khoảng cách nhỏ nhất.
2. Chứng minh rằng giới hạn, vốn là một phần tử của một không gian trừu tượng, là một dạng trơn.
3. Dùng các dạng điều hòa tìm được theo cách này để dựng các vi phân phân hình, và đếm tham số để tìm một vi phân có dạng $df$.

::: check chk:hodg-examples
1. Trong @ex:hodg-l-shape, cho $a = b = 1$. Hãy cắt $P$ thành ba hình vuông đơn vị, rồi đếm các đỉnh, cạnh và hình vuông của mặt sau khi dán. Hãy tìm lại giống.
2. Theo @thm:sdf-degree, khi mặt có một hàm phân hình khác hằng, một vi phân chỉnh hình khác không trên một mặt compact giống $g$ có $2g - 2$ không điểm, tính cả cấp. Hãy kiểm tra điều này cho $dz$ trên $X_{a, b}$.
3. Hãy tính $J(\varphi)$ của @ex:hodg-weierstrass với $\varphi(x) = (1 + x)/2$, và tìm một $\varepsilon$ sao cho $\varphi_\varepsilon$ cho kết quả tốt hơn.
:::
