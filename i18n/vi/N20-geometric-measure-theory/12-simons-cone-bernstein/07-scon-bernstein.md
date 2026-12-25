---
title: "Các đồ thị cực tiểu toàn cục"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/07-scon-bernstein.md
source_hash: "02866cd2"
translator: agent
reviewed_by: ""
---

Một hàm affine trên $\mathbb{R}^m$ là nghiệm của phương trình mặt cực tiểu (@def:eql-minimal-surface)

$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + \lvert \nabla u \rvert^2}} = 0 . $$ {#eq:scon-mse}

Có nghiệm nào khác trên *toàn bộ* $\mathbb{R}^m$ không? Đồ thị của một nghiệm $u \in C^2(\mathbb{R}^m)$ được gọi là một **đồ thị cực tiểu toàn cục**. Với các hàm điều hòa, câu trả lời khác hẳn: $x_1 x_2$ là điều hòa trên $\mathbb{R}^2$ và không phải là hàm affine. Năm 1915, Bernstein chứng minh rằng với $m = 2$, mọi nghiệm của @eq:scon-mse trên toàn mặt phẳng là hàm affine [@bernstein1915]. Câu hỏi điều này đúng với những $m$ nào là **bài toán Bernstein**. Câu trả lời dùng con số $8$ của các mục trước.

## Nhìn từ rất xa

Cho $u$ là một nghiệm trên $\mathbb{R}^m$, đặt $n = m + 1$, và gọi

$$ E = \{ (x', x_n) \in \mathbb{R}^m \times \mathbb{R} : x_n < u(x') \} $$

là miền nằm dưới đồ thị của nó. Theo @thm:mnsr-graph-minimizes với $G = \mathbb{R}^m$, tập $E$ là một tập cực tiểu hóa chu vi trong $\mathbb{R}^n$. Ta nhìn nó từ càng lúc càng xa: $\frac1r E$ là miền nằm dưới đồ thị của $\frac1r u(r x')$, xem @fig:scon-blowdown. Với một dãy $r_j \to \infty$ thích hợp, có một giới hạn, và giới hạn đó là một nón $C$ (@thm:mnsr-cones). Nón có thể dốc hơn một đồ thị, nhưng nó giữ một tính chất. Gọi $e = e_n$ là hướng thẳng đứng. Nếu ta dời $E$ xuống dưới, nó vẫn nằm trong $E$, nên $C - te \subset C$ với $t > 0$.

::: figure fig:scon-blowdown {fig=n20-scon-blowdown width=0.95}
Hai đồ thị nhìn từ càng lúc càng xa: $\frac1r u(r x)$ với $r = 1, 3, 10$. (a) $u = \frac{x}{2} + \sin x$ tiến tới một đường thẳng. (b) $u = \sqrt{1 + x^2}$ tiến tới một nón có một điểm góc. Các hàm này chỉ minh họa phép đổi tỉ lệ và không phải là nghiệm của @eq:scon-mse.
:::

::: lemma lem:scon-degiorgi-step (Các nón có thể dời xuống dưới) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $n \ge 3$, và cho $C$ là một tập cực tiểu hóa chu vi trong $\mathbb{R}^n$ đồng thời là một nón có đỉnh $0$ và có $0$ trên biên của nó. Giả sử $\operatorname{sing} C \subset \{0\}$, và có một vectơ đơn vị $e$ sao cho $C - te$ nằm trong $C$, sai khác một tập có độ đo không, với mọi $t > 0$. Khi đó $C$ là một nửa không gian, sai khác một tập có độ đo không.
:::

::: proof
Gọi $M$ là biên của $C$ bỏ đi $0$, với pháp tuyến ngoài $\nu$. Nó là một siêu mặt cực tiểu, là nón trên một siêu mặt compact khác rỗng $\Sigma$ của $S^{n-1}$, như trong chứng minh của @prop:scon-no-cone. Đặt $w = \nu \cdot e$. Nếu $w(x) < 0$ tại một điểm nào đó, thì $-e$ sẽ chỉ ra ngoài $C$ tại $x$, và với $t$ nhỏ, các điểm của $C$ ở gần $x$ sẽ rời khỏi $C$ dưới phép tịnh tiến theo $-te$. Vậy $w \ge 0$.

*Hàm $w$ là hằng địa phương.* Theo @eq:scon-translation, $\Delta w + \lvert A \rvert^2 w = 0$. Hàm $w$ là hằng trên mỗi tia, nên $\nabla w$ trực giao với hướng bán kính. Cho $\psi \in C_c^1((0, \infty))$ với $\psi \ge 0$. Ta nhân với $\psi(r)$ và lấy tích phân từng phần. Gradient của $\psi(r)$ hướng theo bán kính, nên

$$ \int_M \psi(r) \, \lvert A \rvert^2 w = - \int_M \psi(r) \, \Delta w = \int_M \nabla \psi(r) \cdot \nabla w = 0 . $$

Cả hai thừa số đều không âm và $\psi$ là tùy ý, nên $\lvert A \rvert^2 w = 0$ và $\Delta w = 0$. Tương tự, $\int_M \psi(r) \lvert \nabla w \rvert^2 = - \int_M \psi(r) \, w \, \Delta w - \int_M w \, \nabla \psi(r) \cdot \nabla w = 0$. Vậy $w$ là hằng trên mỗi thành phần liên thông của $M$.

*Trường hợp 1: $w > 0$ trên một thành phần liên thông $M'$.* Khi đó $A = 0$ trên $M'$. Như trong chứng minh của @thm:scon-stable-cones, $M' = P \setminus \{0\}$ với một siêu phẳng $P = \{ x \cdot a = 0 \}$. Giả sử có một thành phần liên thông khác $M''$. Nó không gặp $P$, nên $x \cdot a$ có dấu cố định trên nó và không bao giờ bằng $0$. Trên một siêu mặt cực tiểu, $\Delta (x \cdot a) = \operatorname{div}_M (a - (a \cdot \nu) \nu) = - (a \cdot \nu) H = 0$. Đạo hàm theo bán kính của $x \cdot a$ là $\frac{x \cdot a}{r}$. Ta nhân với $\psi(r)$ và lấy tích phân từng phần trên $M''$, là nón trên một thành phần liên thông $\Sigma''$ của $\Sigma$:

$$ 0 = \int_{M''} \psi'(r) \, \frac{x \cdot a}{r} = \int_0^\infty \psi'(r) \, r^{n-2} \, dr \cdot \int_{\Sigma''} \sigma \cdot a \, d\sigma . $$

Thừa số thứ nhất là $-(n-2) \int \psi(r) \, r^{n-3} \, dr$, khác $0$ với $\psi \ne 0$. Thừa số thứ hai khác $0$ do dấu cố định. Đây là một mâu thuẫn. Vậy $M = P \setminus \{0\}$, và $C$ là một nửa không gian.

*Trường hợp 2: $w = 0$ trên $M$.* Khi đó $e$ là một vectơ tiếp xúc của $M$ tại mọi điểm. Vậy đường thẳng $t \mapsto x + te$ đi qua một điểm $x \in M$ vẫn nằm trong $M$ chừng nào nó chưa gặp $0$, vì $M$ là đóng trong $\mathbb{R}^n \setminus \{0\}$. Vì $\dim M = n - 1 \ge 2$, có các điểm $x \in M$ không nằm trên đường thẳng $\mathbb{R} e$. Với một $x$ như vậy và $t > 0$, điểm $\frac1t x + e = \frac1t (x + te)$ nằm trong $M$. Khi $t \to \infty$, nó hội tụ tới $e$, nên $e \in M$, và $e$ là một điểm chính quy. Vectơ $x$ bằng $t$ nhân với hiệu của điểm này và $e$. Vậy $x$ thuộc không gian tiếp xúc $T$ của $M$ tại $e$. Các điểm của $M$ trên đường thẳng $\mathbb{R} e$ cũng nằm trong $T$, vì $e \in T$. Vậy $M \subset T \setminus \{0\}$. Tập $M$ là mở trong $T$ và đóng trong $\mathbb{R}^n \setminus \{0\}$, do đó $M = T \setminus \{0\}$, và $C$ là một nửa không gian.
:::

::: theorem thm:scon-bernstein (Định lý Bernstein cho tới số chiều bảy) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $1 \le m \le 7$, và cho $u \in C^2(\mathbb{R}^m)$ là nghiệm của @eq:scon-mse trên $\mathbb{R}^m$. Khi đó $u$ là hàm affine.
:::

::: proof
Với $m = 1$, phương trình nói rằng $u' / \sqrt{1 + u'^2}$ là hằng. Vậy $u'$ là hằng.

Cho $2 \le m \le 7$ và đặt $n = m + 1$, nên $3 \le n \le 8$. Ta có thể trừ đi một hằng số và lấy $u(0) = 0$. Gọi $E$ là miền nằm dưới đồ thị, và gọi $C$ là một giới hạn của $\frac{1}{r_j} E$ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ với một dãy $r_j \to \infty$. Theo @thm:mnsr-cones, có một giới hạn như vậy, $C$ là một tập cực tiểu hóa chu vi và là một nón có đỉnh $0$, và $0$ nằm trên biên của nó. Bao hàm $E - te \subset E$ đúng với mọi $t > 0$, nên nó đúng với $\frac{1}{r_j} E$ và với $C$, sai khác một tập có độ đo không.

Theo @thm:scon-regularity, $\operatorname{sing} C$ là rỗng với $n \le 7$. Với $n = 8$, nó không có điểm giới hạn nào, và nó là một nón, nên nó nằm trong $\{0\}$. Bây giờ @lem:scon-degiorgi-step nói rằng $C$ là một nửa không gian. Theo @cor:mnsr-regular-cone, $E$ cũng là một nửa không gian. Nó là miền nằm dưới đồ thị của một hàm có giá trị hữu hạn, nên siêu phẳng biên của nó không thẳng đứng. Do đó $u$ là hàm affine.
:::

Chứng minh không làm mất số chiều nào: một đồ thị trên $\mathbb{R}^7$ nằm trong $\mathbb{R}^8$, nơi có một nón kỳ dị, nhưng không nón nào với đúng một điểm kỳ dị có thể dời xuống dưới. Bổ đề là một dạng của một bước của De Giorgi. Năm 1965, ông chứng minh rằng một nghiệm trên $\mathbb{R}^m$ không phải là hàm affine sẽ sinh ra một nón cực tiểu hóa kỳ dị trong $\mathbb{R}^m$. Số chiều này ít hơn một so với không gian của đồ thị [@degiorgi1965]. Ta chỉ cần bổ đề cho các nón có một điểm kỳ dị cô lập.

Moser tìm ra một chứng minh cho mọi số chiều dưới một giả thiết bổ sung.

::: theorem thm:scon-moser (Moser) {lean="none: needs the Harnack inequality for bounded measurable coefficients"}
Cho $m \ge 1$, và cho $u \in C^2(\mathbb{R}^m)$ là nghiệm của @eq:scon-mse trên $\mathbb{R}^m$. Nếu $\lvert \nabla u \rvert$ bị chặn, thì $u$ là hàm affine.
:::

::: proof
Trường hợp $m = 1$ đã xong. Cho $m \ge 2$ và $\lvert \nabla u \rvert \le K$. Đặt $g(p) = p / \sqrt{1 + \lvert p \rvert^2}$ với $p \in \mathbb{R}^m$. Đạo hàm của nó là ma trận đối xứng

$$ Dg(p) = \frac{1}{\sqrt{1 + \lvert p \rvert^2}} \Bigl( I - \frac{p \, p^{\mathsf T}}{1 + \lvert p \rvert^2} \Bigr) , $$

với các trị riêng $(1 + \lvert p \rvert^2)^{-3/2}$ theo hướng $p$ và $(1 + \lvert p \rvert^2)^{-1/2}$ theo các hướng trực giao với $p$. Với $\lvert p \rvert \le K$, chúng nằm giữa $(1 + K^2)^{-3/2}$ và $1$.

Cố định $h \in \mathbb{R}^m$ và đặt $v(x) = u(x + h) - u(x)$. Cả $u$ và $u(\cdot + h)$ đều là nghiệm của phương trình $\operatorname{div} g(\nabla u) = 0$. Hiệu của hai phương trình là

$$ \operatorname{div} (B \nabla v) = 0, \qquad B(x) = \int_0^1 Dg \bigl( \nabla u(x) + \tau \nabla v(x) \bigr) \, d\tau . $$

Các vectơ $\nabla u(x) + \tau \nabla v(x)$ nằm trên đoạn thẳng từ $\nabla u(x)$ tới $\nabla u(x + h)$, nên độ dài của chúng không quá $K$. Do đó $B$ là một ma trận đối xứng liên tục có mọi trị riêng nằm giữa $(1 + K^2)^{-3/2}$ và $1$, và nó thỏa mãn @eq:ewk-elliptic. Hàm $v$ thuộc lớp $C^2$ và $\lvert v \rvert \le K \lvert h \rvert$. Theo định lý Liouville cho các phương trình như vậy (@cor:edg-liouville), $v$ là hằng. Vậy $\nabla u(x + h) = \nabla u(x)$ với mọi $x$ và $h$, và $\nabla u$ là hằng.
:::

Đây là một trong những ứng dụng mà Moser đưa ra cho bất đẳng thức Harnack của ông [@moser1961]. Cận cho các hệ số là tất cả những gì chứng minh có trong tay, vì ta không biết gì về tính liên tục của chúng ở vô cực.

## Câu trả lời

::: remark rem:scon-nonaffine (Số chiều tám và lớn hơn)
Với $m = 8$, định lý là sai. Bombieri, De Giorgi và Giusti dựng một nghiệm của @eq:scon-mse trên $\mathbb{R}^8$ không phải là hàm affine [@bombieri1969]. Ta không chứng minh điều này. Cách dựng của họ xuất phát từ nón trên $S^3 \times S^3$. Với $m > 8$, cũng hàm đó, lấy là hằng theo các biến còn lại, là một nghiệm trên $\mathbb{R}^m$. Vậy mọi đồ thị cực tiểu toàn cục trên $\mathbb{R}^m$ đều là siêu phẳng khi và chỉ khi $m \le 7$. Theo @thm:scon-moser, gradient của nghiệm trên $\mathbb{R}^8$ không bị chặn.
:::

::: check chk:scon-bernstein
1. Vì sao một nón thu nhỏ của miền nằm dưới một đồ thị chứa các ảnh tịnh tiến xuống dưới của chính nó?
2. Cho $C$ là nửa không gian $\{ x_1 < 0 \}$ trong $\mathbb{R}^3$ và $e = e_3$. Đây là trường hợp nào trong chứng minh của @lem:scon-degiorgi-step?
3. Bước nào của chứng minh @thm:scon-moser không còn đúng nếu không có một cận cho $\nabla u$?
:::
