---
title: "Định lý Poincaré-Bendixson"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/04-pbt-theorem.md
source_hash: "c70ef6c9"
translator: agent
reviewed_by: ""
---

Giờ ta có thể chứng minh định lý chính. Poincaré tìm ra nó cho các trường giải tích có hữu hạn điểm cân bằng vào năm 1881, và Bendixson đưa ra chứng minh tổng quát vào năm 1901.

::: theorem thm:pbt-poincare-bendixson (Định lý Poincaré-Bendixson)
Cho $\mathbf{f} \colon W \to \mathbb{R}^2$ thuộc lớp $C^1$ trên một tập mở $W \subseteq \mathbb{R}^2$. Cho nghiệm của $\boldsymbol{\xi}$ nằm trong một tập compact $K \subseteq W$ với mọi $t \ge 0$, và cho $\omega(\boldsymbol{\xi})$ không chứa điểm cân bằng nào. Khi đó $\omega(\boldsymbol{\xi})$ là một quỹ đạo tuần hoàn.
:::

::: proof
Theo @thm:pbt-limit-set tập $\Omega = \omega(\boldsymbol{\xi})$ khác rỗng, compact, liên thông và bất biến.

*$\Omega$ chứa một quỹ đạo tuần hoàn.* Lấy $\mathbf{y} \in \Omega$. Nghiệm của nó nằm trong $\Omega$ với mọi $t \in \mathbb{R}$, nên $\omega(\mathbf{y})$ khác rỗng, và $\omega(\mathbf{y}) \subseteq \Omega$ vì $\Omega$ đóng. Lấy $\mathbf{z} \in \omega(\mathbf{y})$. Nó không phải là điểm cân bằng, nên nó nằm trên một đoạn cắt ngang $L$. Theo @lem:pbt-flow-box nghiệm của $\mathbf{y}$ gặp $L$ ở những thời điểm muộn tùy ý, tại những điểm dần tới $\mathbf{z}$. Các điểm này nằm trên quỹ đạo của $\mathbf{y}$, nên nằm trong $\Omega$, và $\Omega \cap L$ có nhiều nhất một điểm theo @prop:pbt-one-crossing. Vậy nghiệm của $\mathbf{y}$ đi qua $\mathbf{z}$ tại hai thời điểm khác nhau. Nó không là hằng, nên nó tuần hoàn (@exr:exu-periodic). Cho $\Gamma$ là quỹ đạo của nó, một quỹ đạo tuần hoàn trong $\Omega$.

*$\Omega = \Gamma$.* Giả sử không phải vậy. Tập $\Gamma$ compact, nên nó đóng trong $\Omega$, và vì $\Omega$ liên thông nên nó không mở trong $\Omega$. Vậy có các điểm $\mathbf{w}_k \in \Omega \setminus \Gamma$ với $\mathbf{w}_k \to \mathbf{w} \in \Gamma$. Lấy một đoạn cắt ngang $L$ qua $\mathbf{w}$ và một hộp dòng $\Psi$ tại $\mathbf{w}$. Khi $k$ lớn, điểm $\mathbf{w}_k$ nằm trong hộp, nên $\varphi_{u}(\mathbf{w}_k) \in L$ với một $u$ nhỏ nào đó. Điểm này nằm trong $\Omega$, vì $\Omega$ bất biến, và nó không phải là $\mathbf{w}$, vì quỹ đạo của $\mathbf{w}_k$ không phải là $\Gamma$ và các quỹ đạo phân biệt thì rời nhau. Vậy $\Omega \cap L$ chứa hai điểm, trái với @prop:pbt-one-crossing.
:::

Theo @thm:pbt-limit-set, khoảng cách từ $\varphi_t(\boldsymbol{\xi})$ tới quỹ đạo tuần hoàn $\Gamma = \omega(\boldsymbol{\xi})$ dần tới $0$. Hoặc $\boldsymbol{\xi} \in \Gamma$, hoặc nghiệm xoắn về phía $\Gamma$: các điểm cắt của nó với một đoạn cắt ngang tại một điểm của $\Gamma$ tạo thành một dãy đơn điệu dần tới điểm đó. Trong trường hợp thứ hai không có quỹ đạo tuần hoàn nào khác đi qua giữa hai điểm cắt liên tiếp, vì nó sẽ phải cắt đoạn thẳng giữa hai điểm đó, và nghiệm không thể vượt qua nó. Vậy $\Gamma$ không có quỹ đạo tuần hoàn nào khác ở gần về phía của $\boldsymbol{\xi}$. @sec:pbt-poincare-map đo xem các nghiệm tiến tới nó nhanh đến đâu. @fig:pbt-proof cho thấy hai bước của chứng minh.

::: figure fig:pbt-proof {fig=n4-pbt-proof panels=2 width=1.0}
Chứng minh của @thm:pbt-poincare-bendixson cho hệ van der Pol với $\mu = 0.3$. (a) Nghiệm từ $(0.1, 0)$ cắt đoạn cắt ngang $L$ trên nửa dương của trục $x$ tại những điểm tăng dần tới điểm cắt của chu trình (màu nhấn). (b) Nghiệm từ $(4, 0)$ cắt nó tại những điểm giảm dần tới cùng điểm đó. Trong mỗi hình, tập giới hạn gặp $L$ một lần.
:::

## Tập giới hạn có điểm cân bằng

Khi $\omega(\boldsymbol{\xi})$ chứa điểm cân bằng, nó không nhất thiết là một quỹ đạo tuần hoàn. @fig:pbt-omega cho thấy hai trường hợp khác, một điểm và một chu trình các điểm yên ngựa. Khi có hữu hạn điểm cân bằng, đó là tất cả các trường hợp.

::: corollary cor:pbt-general (Tập giới hạn trong mặt phẳng)
Cho nghiệm của $\boldsymbol{\xi}$ nằm trong một tập compact $K \subseteq W$ với mọi $t \ge 0$, và cho $K$ chứa hữu hạn điểm cân bằng. Khi đó một trong các điều sau xảy ra.

1. $\omega(\boldsymbol{\xi})$ là một điểm cân bằng.
2. $\omega(\boldsymbol{\xi})$ là một quỹ đạo tuần hoàn.
3. $\omega(\boldsymbol{\xi})$ gồm hữu hạn điểm cân bằng cùng với các quỹ đạo $\Gamma$ mà tập giới hạn $\alpha$ và tập giới hạn $\omega$ của mỗi quỹ đạo đều là một trong các điểm cân bằng đó.
:::

::: proof
Cho $\Omega = \omega(\boldsymbol{\xi})$. Nếu $\Omega$ không chứa điểm cân bằng nào thì nó là một quỹ đạo tuần hoàn theo @thm:pbt-poincare-bendixson. Nếu nó chỉ chứa các điểm cân bằng thì nó là một tập hữu hạn liên thông, nên nó là một điểm. Ngược lại, $\Omega$ chứa các điểm cân bằng và một điểm $\mathbf{y}$ không phải điểm cân bằng.

Ta chứng tỏ rằng $\omega(\mathbf{y})$ là một điểm cân bằng. Nó là một tập con khác rỗng, compact và liên thông của $\Omega$. Giả sử nó chứa một điểm $\mathbf{z}$ không phải điểm cân bằng. Như ở bước đầu của chứng minh trước, $\mathbf{y}$ nằm trên một quỹ đạo tuần hoàn $\Gamma \subseteq \Omega$. Các điểm cân bằng trong $K$ là hữu hạn và không điểm nào nằm trên tập compact $\Gamma$, nên chúng cách $\Gamma$ một khoảng dương. Ở bước thứ hai của chứng minh trước, các điểm $\mathbf{w}_k$ gần $\Gamma$ khi đó không phải là điểm cân bằng, và quỹ đạo của chúng gặp một đoạn cắt ngang qua $\mathbf{w}$, nên bước đó cho $\Omega = \Gamma$. Điều này mâu thuẫn với việc $\Omega$ có một điểm cân bằng. Vậy $\omega(\mathbf{y})$ gồm các điểm cân bằng, và vì liên thông và hữu hạn nên nó là một điểm cân bằng. Cùng lập luận cho trường $-\mathbf{f}$ chứng tỏ rằng $\alpha(\mathbf{y})$ là một điểm cân bằng.
:::

Trường hợp thứ ba là chu trình các điểm yên ngựa của @eq:pbt-saddle-cycle. Nó cũng xảy ra với một điểm yên ngựa duy nhất có một quỹ đạo homoclinic, một quỹ đạo rời điểm yên ngựa rồi quay lại nó; các nghiệm bên trong vòng có thể cuộn về phía vòng và điểm yên ngựa.

Định lý này là riêng của mặt phẳng. Chứng minh của nó đã dùng định lý đường cong Jordan, định lý không có tương tự cho các đường cong trong $\mathbb{R}^3$: một đường cong đóng không chia cắt không gian, và một quỹ đạo có thể đi vòng qua một đoạn thẳng mà nó đã cắt trước đó. @sec:pbt-next cho thấy điều xảy ra thay vào đó.

::: check chk:pbt-theorem
1. Giả thiết nào của @thm:pbt-poincare-bendixson không thỏa với nghiệm từ $(\pi/2, 1.2)$ trong @fig:pbt-omega (c)?
2. Một nghiệm bị chặn của một hệ phẳng hoàn toàn không có điểm cân bằng: tập giới hạn $\omega$ của nó có thể là gì?
3. Vì sao @thm:pbt-poincare-bendixson không áp dụng được cho nghiệm từ $(1, 0)$ của $x' = 1$, $y' = 0$?
:::
