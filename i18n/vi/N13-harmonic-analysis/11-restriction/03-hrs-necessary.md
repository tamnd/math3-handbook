---
title: "Các điều kiện cần"
source: content/N13-harmonic-analysis/11-restriction/03-hrs-necessary.md
source_hash: "22aca5a5"
translator: agent
reviewed_by: ""
---

## Một hàm hằng

Ta thử toán tử thác triển trên các hàm đơn giản nhất. Hàm đầu tiên là $g = 1$.

::: example ex:hrs-constant (Hằng số $1$ trên mặt cầu)
Với mặt cầu đơn vị trong $\mathbb{R}^3$, @eq:hos-sphere-three cho
$$ E1(x) = \hat\sigma(x) = \frac{2 \sin(2\pi |x|)}{|x|} . $$ {#eq:hrs-constant}
Trong tọa độ cực $\int |E1|^q \, dx$ là một bội của $\int_0^\infty r^{2-q} |{\sin(2\pi r)}|^q \, dr$. Tích phân này hữu hạn khi và chỉ khi $q > 3$. Vậy $E$ không ánh xạ $L^\infty(\sigma)$ vào $L^3(\mathbb{R}^3)$.
:::

Trong $\mathbb{R}^n$ công thức tiệm cận @eq:hos-sphere cho theo cùng cách đó rằng $E1 \in L^q$ khi và chỉ khi $q > \frac{2n}{n-1}$ (@exr:hrs-constant). Theo @eq:hrs-dual-bounds một cận cho phép hạn chế lên mặt cầu cần $E1 \in L^{p'}$. Đây là điều kiện $p' > \frac{2n}{n-1}$, tức là $p < \frac{2n}{n+1}$, với mỗi số mũ $q$ trên mặt cầu.

## Một chỏm nhỏ

Phép thử thứ hai là hàm chỉ thị của một chỏm nhỏ. Với $\delta > 0$ gọi $S_\delta$ là phần của mặt cầu đơn vị có khoảng cách không quá $\delta$ tới một điểm $\xi_0$. Đường kính của nó vào khoảng $2\delta$, nhưng bề dày của nó theo phương $\xi_0$ chỉ là $\frac{\delta^2}{2}$. Các sóng $e^{2\pi i x \cdot \xi}$ với $\xi \in S_\delta$ gần như cùng pha chừng nào $x$ còn nằm trong ống đối ngẫu (@fig:hrs-knapp). Sai khác các hằng số, ống này có độ dài $\delta^{-2}$ theo phương $\xi_0$ và bề rộng $\delta^{-1}$.

::: figure fig:hrs-knapp {fig=n13-hrs-knapp width=0.95}
Một chỏm bán kính $\delta$ trên đường tròn đơn vị (trái) và ống đối ngẫu của nó (phải), với $\delta = \frac12$. Bề dày của chỏm là $\frac{\delta^2}{2} = \frac18$. Các cạnh của ống có tỉ số $\delta^{-1} = 2$ trên $\delta^{-2} = 4$. Cạnh hẹp của chỏm có phương của cạnh dài của ống.
:::

Ta viết $x = x' + t \xi_0$ với $x' \perp \xi_0$, và giả sử $|x'| \le \frac{1}{12\delta}$ và $|t| \le \frac{1}{6\delta^2}$. Khi đó $|x \cdot (\xi - \xi_0)| \le |x'| \, \delta + |t| \, \frac{\delta^2}{2} \le \frac16$ với $\xi \in S_\delta$. Vậy phần thực của $e^{2\pi i x \cdot (\xi - \xi_0)}$ ít nhất là $\frac12$, và
$$ |E 1_{S_\delta}(x)| = \Big| \int_{S_\delta} e^{2\pi i x \cdot (\xi - \xi_0)} \, d\sigma(\xi) \Big| \ge \tfrac12 \, \sigma(S_\delta) \ge c \, \delta^{n-1} . $$ {#eq:hrs-knapp}
Thể tích của ống là $c \, \delta^{-(n-1)} \, \delta^{-2} = c \, \delta^{-(n+1)}$. Giả sử $\lVert Eg \rVert_{s} \le C \lVert g \rVert_{L^2(\sigma)}$ với một $s < \infty$ nào đó. Với $g = 1_{S_\delta}$ điều này cho $\delta^{n-1} \, \delta^{-(n+1)/s} \le C \delta^{(n-1)/2}$. Ta cho $\delta \to 0$ và được $\frac{n+1}{s} \le \frac{n-1}{2}$. Đây là **ví dụ Knapp**. Cũng phép thử đó dùng được cho toán tử hạn chế, với mỗi mặt và mỗi số mũ trên mặt.

::: proposition prop:hrs-knapp (Điều kiện Knapp) {lean="none: Mathlib has no restriction estimates"}
Cho $S$ là một siêu mặt trơn trong $\mathbb{R}^n$, $n \ge 2$, và cho $\mu = \psi\sigma$ với một hàm liên tục $\psi \ge 0$ trên $S$ có giá compact và khác hàm $0$. Nếu @eq:hrs-restriction đúng với $1 < p \le \infty$ và $1 \le q < \infty$, thì
$$ \frac{n+1}{p'} \le \frac{n-1}{q} . $$ {#eq:hrs-knapp-condition}
Với $q = 2$ đây là $p' \ge \frac{2(n+1)}{n-1}$, hay $p \le \frac{2(n+1)}{n+3}$.
:::

Chứng minh là @exr:hrs-knapp. Nó lấy một hàm $f$ có biến đổi bằng $1$ trên một hình hộp quanh chỏm. Phép thử chỉ dùng việc $S$ gần với mặt phẳng tiếp xúc của nó. Nếu $S$ dẹt, thì chỏm mỏng hơn và điều kiện mạnh hơn. Trong trường hợp giới hạn ta có siêu phẳng.

Ta vẽ hai điều kiện trong hình vuông các điểm $(\frac1p, \frac1q)$, xem @fig:hrs-diagram. Với mặt cầu không cận nào có thể đúng ở ngoài miền các điểm thỏa mãn cả hai điều kiện. Định lý của mục sau cho điểm có $\frac1q = \frac12$ trên đường thẳng Knapp.

::: figure fig:hrs-diagram {fig=n13-hrs-diagram width=0.95}
Các điểm $(\frac1p, \frac1q)$ cho mặt cầu đơn vị, $n = 2$ (trái) và $n = 3$ (phải). Đường nghiêng là trường hợp dấu bằng trong @eq:hrs-knapp-condition, và đường thẳng đứng nét đứt là $\frac1p = \frac{n+1}{2n}$. Miền đậm được chứng minh trong chương này. Dải nhạt với $n = 3$ được cả hai điều kiện cho phép nhưng không được chứng minh ở đây. Dấu chấm là số mũ của @thm:hrs-stein-tomas.
:::

Cận với $p = 1$ và $q = \infty$ là hiển nhiên. Vậy định lý Riesz-Thorin cho các điểm của đoạn thẳng nối $(1, 0)$ với dấu chấm. Nếu một cận đúng tại $(\frac1p, \frac1q)$, thì nó đúng với cùng $p$ đó và mọi $q$ nhỏ hơn, vì $\mu$ hữu hạn. Điều này cho mọi điểm ở phía trên đoạn thẳng.

::: check chk:hrs-necessary
1. Với những $n$ nào thì dấu chấm trong @fig:hrs-diagram nằm trên đường nét đứt?
2. Cho đường cong trong $\mathbb{R}^2$ là $\xi_2 = \xi_1^4$ ở gần $0$. Ống đối ngẫu của phần $|\xi_1| \le \delta$ có kích thước thế nào, và điều kiện nào thay cho $p' \ge 6$ khi $q = 2$?
3. Tập mà trên đó $|E1_{S_\delta}|$ lớn trong @eq:hrs-knapp là một ống quanh $0$. Làm thế nào để dời nó đến một tâm $x_0$ khác?
:::
