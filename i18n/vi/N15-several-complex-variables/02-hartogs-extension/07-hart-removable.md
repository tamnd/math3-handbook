---
title: "Các tập bỏ được"
source: content/N15-several-complex-variables/02-hartogs-extension/07-hart-removable.md
source_hash: "d14ee425"
translator: agent
reviewed_by: ""
---

Tập không điểm của một hàm chỉnh hình là một lỗ chạm đến biên. Hàm $\frac1z$ cho thấy không phải lúc nào cũng bỏ được một tập như vậy. Nhưng một hàm bị chặn thì thác triển được qua tập đó, như trong trường hợp một biến.

## Tập không điểm

::: theorem thm:hart-riemann (Định lý Riemann về điểm kỳ dị bỏ được) {lean="none: thư viện chỉ có trường hợp một biến"}
Cho $n \ge 1$, cho $\Omega \subseteq \mathbb{C}^n$ là một miền, cho $g \in \mathcal{O}(\Omega)$ không đồng nhất bằng 0, và $Z = \{ z \in \Omega : g(z) = 0 \}$. Cho $f \in \mathcal{O}(\Omega \setminus Z)$, và giả sử mỗi điểm của $Z$ có một lân cận $W \subseteq \Omega$ sao cho $f$ bị chặn trên $W \setminus Z$. Khi đó $f$ có đúng một thác triển trong $\mathcal{O}(\Omega)$.
:::

Tập $Z$ có thể rỗng, và khi đó ta không phải làm gì.

::: proof
Theo @thm:hsev-identity, $Z$ không chứa tập mở nào ngoài tập rỗng. Vậy $\Omega \setminus Z$ trù mật trong $\Omega$, và có nhiều nhất một thác triển liên tục. Điều này cũng đúng với mỗi phần mở của $\Omega$. Vậy chỉ cần thác triển $f$ lên một lân cận của mỗi $a \in Z$: ở nơi hai lân cận như vậy cắt nhau, các thác triển trùng nhau.

*Các tọa độ.* Cho $a \in Z$. Trong một hình cầu quanh $a$ chứa trong $\Omega$, có một điểm $b$ với $g(b) \ne 0$. Chọn các tọa độ affine với $a = 0$ sao cho $b$ nằm trên trục cuối cùng, và viết $z = (z', w)$. Khi đó $g(0, w)$ là một hàm chỉnh hình của $w$ ở gần 0 và không đồng nhất bằng 0. Theo @prop:cif-zeros-isolated, có $c > 0$ sao cho
$$ g(0, w) \ne 0 \qquad \text{với } 0 < \lvert w \rvert \le c . $$

*Đường tròn.* Hàm $g$ liên tục và không có không điểm nào trên tập compact $z' = 0$, $\lvert w \rvert = c$. Vậy có $\delta > 0$ sao cho $g(z', w) \ne 0$ với $\lvert z' \rvert < \delta$ và $\lvert w \rvert = c$. Ta lấy $c$ và $\delta$ nhỏ đến mức tập $\lvert z' \rvert < \delta$, $\lvert w \rvert \le c$ là tập con của một lân cận $W$ của $a$ mà trên đó $f$ bị chặn ở ngoài $Z$. @fig:hart-riemann cho thấy tập này. Đặt
$$ F(z', w) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = c} \frac{f(z', \zeta)}{\zeta - w} \, d\zeta \qquad \text{với } \lvert z' \rvert < \delta , \ \lvert w \rvert < c . $$
Như trong chứng minh của @thm:hart-figure, $F$ chỉnh hình. Với $n = 1$, không có $z'$, và $F$ chỉ phụ thuộc vào $w$.

*Các giá trị.* Cố định $z'$ với $\lvert z' \rvert < \delta$. Hàm $g(z', \cdot)$ chỉnh hình ở gần đĩa đóng $\lvert w \rvert \le c$ và không có không điểm nào trên đường tròn. Vậy hàm này chỉ có hữu hạn không điểm trong đĩa. Ở ngoài các không điểm này, $f(z', \cdot)$ chỉnh hình và bị chặn. Theo định lý Riemann cho một biến, @thm:laur-riemann-removable, hàm $f(z', \cdot)$ thác triển được thành một hàm $h$ chỉnh hình ở gần đĩa đóng. Công thức Cauchy cho ta $F(z', w) = h(w)$. Vậy $F = f$ tại mọi điểm ở ngoài $Z$.
:::

::: figure fig:hart-riemann {fig=n15-hart-riemann width=0.7}
Lân cận của điểm $a$ trong chứng minh, được vẽ với các tọa độ thực. Đường cong là tập không điểm $Z$. Với mỗi $z'$ gần 0, đường tròn $\lvert w \rvert = c$, ở đây là hai điểm, không cắt $Z$. Hàm có thể có dáng điệu xấu trên $Z$ ở bên trong, nhưng tích phân chỉ dùng các giá trị của hàm trên đường tròn.
:::

::: corollary cor:hart-connected (Tập không điểm không chia cắt miền) {lean="none: thư viện không có hệ quả này"}
Cho $n \ge 1$, cho $\Omega \subseteq \mathbb{C}^n$ là một miền và cho $g \in \mathcal{O}(\Omega)$ không đồng nhất bằng 0, có tập không điểm $Z$. Khi đó $\Omega \setminus Z$ liên thông, nên là một miền.
:::

::: proof
Giả sử $\Omega \setminus Z = A \cup B$ với $A$ và $B$ là hai tập mở không giao nhau. Đặt $f = 1$ trên $A$ và $f = 0$ trên $B$. Hàm này chỉnh hình và bị chặn trên $\Omega \setminus Z$, nên theo @thm:hart-riemann có một thác triển $F \in \mathcal{O}(\Omega)$. Hàm $F(F - 1)$ bằng 0 trên tập trù mật $\Omega \setminus Z$, và do đó bằng 0 trên $\Omega$. Vậy hàm liên tục $F$ chỉ nhận các giá trị 0 và 1 trên tập liên thông $\Omega$. Hàm $F$ là hàm hằng, và $A$ hoặc $B$ là tập rỗng.
:::

Một đường thẳng thực cắt mặt phẳng thành hai phần. Tập không điểm của một hàm chỉnh hình có số chiều thực kém số chiều của không gian hai đơn vị, và ta có thể đi vòng để tránh tập này.

::: example ex:hart-bounds (Hàm được phép tăng nhanh đến đâu)
Cho $f$ là một hàm chỉnh hình trên $\Delta^2$ bỏ đi đường thẳng $z = 0$. Nếu $f$ bị chặn, thì $f$ thác triển được. Nếu $\lvert z f \rvert$ bị chặn, thì $zf$ thác triển được thành một hàm $h$, và $f = \frac hz$ với $h \in \mathcal{O}(\Delta^2)$. Vậy $f$ thác triển được khi và chỉ khi $h(0, w) = 0$ với mọi $w$. Điều này xảy ra nếu $\lvert f \rvert \le \lvert z \rvert^{-1/2}$, xem @exr:hart-root-bound. Cận $\lvert f \rvert \le \lvert z \rvert^{-1}$ thì không đủ: hàm $\frac1z$ có cận này.
:::

## Hai phương trình

Một tập được cho bởi hai phương trình thì nhỏ hơn, và ta không cần cận nào.

::: proposition prop:hart-codim2 (Các tập có đối chiều hai) {lean="none: thư viện không có mệnh đề này"}
Cho $n \ge 2$ và $\Omega \subseteq \mathbb{C}^n$ là một tập mở.

1. Đặt $E = \{ z \in \Omega : z_1 = z_2 = 0 \}$. Mỗi $f \in \mathcal{O}(\Omega \setminus E)$ có đúng một thác triển trong $\mathcal{O}(\Omega)$.
2. Giả sử $M \subset \Omega$ đóng trong $\Omega$ và là một đa tạp con phức có số chiều không vượt quá $n - 2$. Mỗi $f \in \mathcal{O}(\Omega \setminus M)$ có đúng một thác triển trong $\mathcal{O}(\Omega)$.
:::

::: proof
Các tập $\Omega \setminus E$ và $\Omega \setminus M$ trù mật trong $\Omega$. Như trong chứng minh của @thm:hart-riemann, chỉ cần thác triển $f$ ở gần mỗi điểm $a$ của tập bị bỏ đi.

*Phần 1.* Cho $a \in E$ và $P(a, (\delta, \ldots, \delta)) \subseteq \Omega$. Dùng $w = z_2$ làm biến đặc biệt và $z' = (z_1, z_3, \ldots, z_n)$ làm các biến còn lại. Gọi $D$ là đa đĩa gồm mọi $z'$ có $\lvert z_1 \rvert < \delta$ và $\lvert z_j - a_j \rvert < \delta$ với $j \ge 3$, và gọi $D_0$ là phần của $D$ có $z_1 \ne 0$. Tập $H$ của @thm:hart-figure với $b = 0$ và $R = \delta$ gồm các điểm có $z_1 \ne 0$ hoặc $w \ne 0$. Đó là đa đĩa bỏ đi $E$. Vậy $f$ thác triển được lên đa đĩa.

*Phần 2.* Theo @def:hsev-submanifold, ở gần $a \in M$ có các tọa độ chỉnh hình mà trong đó $M$ được cho bởi $\zeta_{k+1} = \cdots = \zeta_n = 0$ với $k \le n - 2$. Sau khi đánh số lại, $M$ là tập con của tập $\zeta_1 = \zeta_2 = 0$. Theo phần 1, hạn chế của $f$ trên phần bù của tập lớn hơn này thác triển được lên một lân cận của $a$. Thác triển này trùng với $f$ trên một tập trù mật, và cả hai liên tục ở ngoài $M$. Vậy hai hàm trùng nhau ở ngoài $M$.
:::

Một điểm là trường hợp $k = 0$, nên mệnh đề này bao hàm phần 2 của @cor:hart-isolated. Với một phương trình, mệnh đề sai, như hàm $\frac1z$ cho thấy.

::: check chk:hart-removable
1. Tập $\{ (z, w) \in B_2 : z w \ne 0 \}$ có liên thông không?
2. Cho $f$ liên tục trên $\Omega$ và chỉnh hình ở ngoài $\{ g = 0 \}$, trong đó $g$ như trong @thm:hart-riemann. Hàm $f$ có chỉnh hình trên $\Omega$ không?
3. Tập mọi $(z, w)$ có $z$ thực có số chiều thực bằng 3 trong $\mathbb{C}^2$. Nêu một hàm chỉnh hình bị chặn trên phần bù mà không thác triển được. Bước nào trong chứng minh của @thm:hart-riemann không còn đúng?
:::
