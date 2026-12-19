---
title: "Độ đo Haar"
source: content/N6-measure/12-riesz-representation/07-rmk-haar.md
source_hash: "8cd92394"
translator: agent
reviewed_by: ""
---

Độ đo Lebesgue là độ đo bất biến qua phép tịnh tiến trên $\mathbb{R}^n$ (@thm:omeas-translation-unique). Nhiều nhóm có một độ đo như vậy. Một [[topological-group|nhóm tôpô]] là một nhóm $G$ với một tôpô mà trong đó các ánh xạ $(x, y) \mapsto xy$ và $x \mapsto x^{-1}$ liên tục. Với $g \in G$ và $E \subseteq G$ đặt $gE = \{gx : x \in E\}$. Ánh xạ $x \mapsto gx$ là một phép đồng phôi với nghịch đảo $x \mapsto g^{-1} x$, nên $gE$ là một tập Borel khi $E$ là tập Borel.

::: definition def:rmk-haar (Độ đo Haar)
Cho $G$ là một nhóm tôpô đồng thời là một không gian Hausdorff compact địa phương. Một **độ đo Haar** trái trên $G$ là một độ đo Radon $\mu \ne 0$ trên $G$ sao cho $\mu(gE) = \mu(E)$ với mọi $g \in G$ và mọi tập Borel $E$. Một độ đo Haar phải thì thay vào đó có $\mu(Eg) = \mu(E)$.
:::

::: theorem thm:rmk-haar (Sự tồn tại và tính duy nhất của độ đo Haar)
Mọi nhóm tôpô đồng thời là một không gian Hausdorff compact địa phương đều có một độ đo Haar trái. Hai độ đo Haar trái sai khác nhau một hằng số nhân $c > 0$.
:::

Ta không chứng minh định lý này. Alfred Haar đã dựng độ đo năm 1933 cho các nhóm có một cơ sở đếm được [@haar1933], và André Weil đã chứng minh định lý cho mọi nhóm như vậy [@weil1940]. Ý tưởng là đếm. Với một tập compact $K$ và một tập mở $V \ne \varnothing$, cho $(K : V)$ là số nhỏ nhất các tập $gV$ phủ $K$. Cố định một tập compact $K_0$ có phần trong khác rỗng. Khi $V$ co lại, theo một cách chọn thích hợp các tập $V$, các tỉ số $(K : V)/(K_0 : V)$ dần tới một nội dung bất biến trái. Đây là một hàm của các tập compact $K$, cộng tính trên các tập rời nhau, với giá trị $1$ tại $K_0$. Độ đo Haar được dựng từ nội dung này, và @exr:rmk-haar1933 tính nó trên $\mathbb{R}$.

::: proposition prop:rmk-haar-examples (Các độ đo Haar)
1. Độ đo Lebesgue $m_n$ là một độ đo Haar trên nhóm $\mathbb{R}^n$ với phép cộng.
2. Trên nhóm đường tròn $\mathbb{T} = \{z \in \mathbb{C} : |z| = 1\}$ với phép nhân, độ dài cung $\mu(E) = m(\{t \in [0, 2\pi) : e^{it} \in E\})$ là một độ đo Haar.
3. Trên nhóm $(0, \infty)$ với phép nhân, $\mu(E) = \int_E dx/x$ là một độ đo Haar.
4. Trên nhóm $\mathrm{GL}_n(\mathbb{R})$ các ma trận thực khả nghịch cỡ $n \times n$, $\mu(E) = \int_E |\det X|^{-n} \, dX$ vừa là một độ đo Haar trái vừa là một độ đo Haar phải. Ở đây $dX$ là độ đo Lebesgue trên không gian $\mathbb{R}^{n^2}$ của mọi ma trận cỡ $n \times n$.
:::

::: proof
Trong mỗi trường hợp, nhóm là một tập con mở hoặc đóng của một $\mathbb{R}^k$ nào đó, và độ đo hữu hạn trên các tập compact. Vậy nó là một độ đo Radon theo @thm:rmk-regular và nhận xét sau định lý đó. Ta kiểm tra tính bất biến.

1. Đây là tính bất biến qua phép tịnh tiến của $m_n$, đã chứng minh trong Chương 3.
2. Phép nhân với $g = e^{is}$ dời tập các góc $t$ đi $s$, theo môđun $2 \pi$. Cắt $[0, 2\pi)$ tại $2\pi - s$ thành hai khoảng, và tịnh tiến mỗi mảnh. Độ đo Lebesgue không thay đổi. @fig:rmk-haar-circle cho thấy một cung $A$ và ảnh $gA$ của nó.
3. Với $c > 0$, các độ đo $E \mapsto \mu(cE)$ và $\mu$ bằng nhau trên các khoảng $[a, b)$ với $0 < a < b$, vì $\int_{ca}^{cb} dx/x = \log(b/a) = \int_a^b dx/x$. Các khoảng này, cùng với tập rỗng, lập thành một $\pi$-hệ sinh ra các tập Borel của $(0, \infty)$, và $(0, \infty)$ là hợp của các khoảng $[1/k, k)$ có độ đo hữu hạn. Theo @prop:salg-sigma-finite-uniqueness hai độ đo bằng nhau. @fig:rmk-haar-multiplicative cho thấy các diện tích bằng nhau.
4. Phép nhân ma trận và phép lấy nghịch đảo cho bởi quy tắc Cramer là liên tục, và $\mathrm{GL}_n(\mathbb{R})$ là tập mở $\{\det X \ne 0\}$. Cho $A \in \mathrm{GL}_n(\mathbb{R})$. Ánh xạ tuyến tính $T(X) = AX$ của $\mathbb{R}^{n^2}$ biến mỗi cột $x_j$ của $X$ thành $A x_j$. Khi các phần tử của $X$ được xếp theo từng cột, ma trận của nó có $n$ khối $A$ trên đường chéo, nên $\det T = (\det A)^n$. Chương 11 chứng minh $m(T(E)) = |\det T| \, m(E)$ với các ánh xạ tuyến tính $T$. Với các hàm đơn giản và sự hội tụ đơn điệu, điều này cho $\int_{T(E)} h(X) \, dX = |\det T| \int_E h(AY) \, dY$ với $h \ge 0$ Borel. Với $h(X) = |\det X|^{-n}$,
$$ \mu(AE) = |\det A|^n \int_E |\det A|^{-n} |\det Y|^{-n} \, dY = \mu(E) . $$
Ánh xạ $X \mapsto XA$ biến mỗi hàng $r$ của $X$ thành $rA$, đây là tác động của ma trận $A^{\mathsf T}$ lên $r$, xem như một cột. Định thức của nó là $(\det A^{\mathsf T})^n = (\det A)^n$, và cùng phép tính đó cho $\mu(EA) = \mu(E)$.
:::

::: figure fig:rmk-haar-circle {fig=n6-rmk-haar-circle width=0.45}
Nhóm đường tròn $\mathbb{T}$ với cung $A$ từ góc $20^\circ$ đến $70^\circ$ và ảnh $gA$ của nó qua $g = e^{i \cdot 110^\circ}$. Cả hai cung có độ dài $5\pi/18 \approx 0.873$.
:::

::: figure fig:rmk-haar-multiplicative {fig=n6-rmk-haar-multiplicative width=0.95}
Đồ thị của $1/x$ và các miền dưới nó trên $[a, 2a]$ với $a = \frac14, \frac12, 1, 2$. Mỗi miền có diện tích $\int_a^{2a} dx/x = \log 2 \approx 0.693$, nên các khoảng $[a, 2a]$ có cùng độ đo Haar.
:::

Các độ đo Haar trái và phải có thể khác nhau. Trên nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$, cùng phép tính định thức Jacobi cho độ đo Haar trái $da \, db/a^2$ và độ đo Haar phải $da \, db/a$. Giải tích điều hòa trên các nhóm bắt đầu từ độ đo Haar.

::: check chk:rmk-haar
1. Tìm độ đo Haar $\int_E dx/x$ của $E = [1, e]$ và của $3E$.
2. Độ đo đếm có phải là một độ đo Haar trên nhóm $\mathbb{Z}$ với phép cộng không?
3. Viết độ đo Haar của phần 4 của @prop:rmk-haar-examples với $n = 1$.
:::
