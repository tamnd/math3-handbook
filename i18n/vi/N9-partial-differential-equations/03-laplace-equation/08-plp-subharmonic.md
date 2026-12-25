---
title: "Hàm điều hòa dưới"
source: content/N9-partial-differential-equations/03-laplace-equation/08-plp-subharmonic.md
source_hash: "c44e7a5f"
translator: agent
reviewed_by: ""
---

## Dưới trung bình

Nguyên lý cực đại chỉ dùng một nửa của tính chất giá trị trung bình, tức là bất đẳng thức $u(x) \le M_u(x, r)$. Các hàm thỏa mãn bất đẳng thức này linh hoạt hơn các hàm điều hòa. Ta có thể lấy hàm lớn hơn trong hai hàm, hoặc thay đổi một hàm bên trong một hình cầu.

::: definition def:plp-subharmonic (Hàm điều hòa dưới)
Một hàm liên tục $v \colon U \to \mathbb{R}$ là một **hàm điều hòa dưới** nếu mỗi $x \in U$ có một bán kính $r_x > 0$ với $\bar B(x, r_x) \subseteq U$ và
$$ v(x) \le M_v(x, r) \qquad \text{với } 0 < r \le r_x . $$ {#eq:plp-subharmonic}
Hàm $v$ là điều hòa trên nếu $-v$ là điều hòa dưới.
:::

::: lean def:plp-subharmonic
:::

Một hàm điều hòa vừa là điều hòa dưới vừa là điều hòa trên. Trong một chiều, bất đẳng thức này mô tả các hàm lồi, tức là các hàm nằm dưới các dây cung của chúng. Trong $\mathbb{R}^n$, một hàm điều hòa dưới nằm dưới các hàm điều hòa, như ta sẽ chứng tỏ ngay sau đây.

::: proposition prop:plp-subharmonic-rules (Các quy tắc cho hàm điều hòa dưới) {lean="none: needs the spherical mean of a subharmonic function in R^n and the maximum principle, which Mathlib does not have"}
Cho $v$ và $w$ điều hòa dưới trên $U$.

1. Các hàm $\max(v, w)$ và $av + bw$ với $a, b \ge 0$ là điều hòa dưới trên $U$.
2. Một hàm $v$ lớp $C^2$ là điều hòa dưới trên $U$ khi và chỉ khi $\Delta v \ge 0$ trên $U$.
3. Nếu $U$ liên thông và $v$ đạt cực đại tại một điểm của $U$ thì $v$ là hằng.
4. (So sánh) Cho $U$ bị chặn và khác rỗng. Cho $v$ và $h$ liên tục trên $\bar U$, với $h$ điều hòa trên $U$ và $v \le h$ trên $\partial U$. Khi đó $v \le h$ trên $U$.
:::

::: proof
*Phần 1.* Cho $r$ không vượt quá bán kính nhỏ hơn trong hai bán kính tại $x$. Khi đó $v(x) \le M_v(x, r) \le M_{\max(v, w)}(x, r)$, và điều tương tự đúng cho $w$. Vậy số lớn hơn trong hai số $v(x)$ và $w(x)$ không vượt quá trung bình này. Với $av + bw$, ta cộng hai bất đẳng thức.

*Phần 2.* Nếu $\Delta v \ge 0$ thì $M_v(x, r)$ không giảm theo $r$, theo @lem:plp-mean-derivative. Giới hạn của nó khi $r \to 0$ là $v(x)$, nên $v(x) \le M_v(x, r)$. Nếu $\Delta v(x) < 0$ tại một điểm $x$ nào đó thì $\Delta v < 0$ trên một hình cầu quanh $x$. Vậy trung bình giảm ngặt khi $r$ nhỏ, và $M_v(x, r) < v(x)$. Khi đó $v$ không là điều hòa dưới.

*Phần 3.* Gọi $M$ là giá trị cực đại, và đặt $W = \{ v = M \}$, một tập đóng trong $U$. Với $x \in W$ và $0 < r \le r_x$, trung bình của $M - v \ge 0$ trên $\partial B(x, r)$ không vượt quá $M - v(x) = 0$. Vì $M - v$ liên tục, $v = M$ trên mỗi mặt cầu này, và do đó trên $\bar B(x, r_x)$. Vậy $W$ mở, và $W = U$.

*Phần 4.* Hàm $v - h$ là điều hòa dưới, theo phần 1, vì $-h$ điều hòa. Chứng minh phần 2 của @thm:plp-strong-maximum chỉ dùng phát biểu của phần 3. Vậy giá trị lớn nhất của $v - h$ trên $\bar U$ đạt được trên $\partial U$, nơi nó không vượt quá $0$.
:::

Phần 4 giải thích tên gọi: một hàm điều hòa dưới nằm dưới hàm điều hòa có cùng giá trị biên.

::: example ex:plp-subharmonic (Các hàm điều hòa dưới)
- Hàm $|x|^2$ là điều hòa dưới, vì toán tử Laplace của nó bằng $2n$.
- Nếu $u$ điều hòa thì $|u| = \max(u, -u)$ là điều hòa dưới. Hàm $u^2$ cũng vậy, vì $\Delta (u^2) = 2|\nabla u|^2 + 2u \Delta u = 2|\nabla u|^2$.
- Hàm $\max(-1, -1/|x|)$ trên $\mathbb{R}^3 \setminus \{0\}$ là điều hòa dưới. Nó bằng $-1$ khi $|x| \le 1$, nên với giá trị $-1$ tại $0$, nó là điều hòa dưới trên $\mathbb{R}^3$. Theo @eq:plp-newton, nó bằng thế của một vỏ cầu bán kính $1$, đổi dấu.
- Hàm nhỏ hơn trong hai hàm điều hòa không nhất thiết là điều hòa dưới. Với $-|x_1| = \min(x_1, -x_1)$, trung bình trên một mặt cầu quanh $0$ là âm, còn giá trị tại $0$ bằng $0$.
:::

## Nâng trên một hình cầu

Cho $v$ điều hòa dưới, và thay $v$ bên trong một hình cầu bằng hàm điều hòa có cùng các giá trị trên mặt cầu. Hàm mới lớn hơn hay bằng hàm cũ, nó vẫn là điều hòa dưới, và nó điều hòa trong hình cầu.

::: proposition prop:plp-lift (Nâng điều hòa) {lean="none: needs the Poisson integral for a ball in R^n, which Mathlib does not have"}
Cho $v$ điều hòa dưới trên $U$ và cho $B$ là một hình cầu mở với $\bar B \subset U$. Giả sử có một hàm $h$, liên tục trên $\bar B$ và điều hòa trên $B$, với $h = v$ trên $\partial B$. Đặt
$$ V = h \ \text{ trên } B , \qquad V = v \ \text{ trên } U \setminus B . $$ {#eq:plp-lift}

1. Hàm $V$ liên tục và điều hòa dưới trên $U$, nó điều hòa trên $B$, và $v \le V$.
2. Nếu $w$ điều hòa dưới trên $U$ với $v \le w$, và $w$ có nâng $W$ trên $B$, thì $V \le W$.
3. Với tâm $x$ và bán kính $r$ của $B$, ta có $v(x) \le M_v(x, r)$.
:::

::: proof
*Phần 1.* Hai định nghĩa trùng nhau trên $\partial B$, nên $V$ liên tục. Theo phần 4 của @prop:plp-subharmonic-rules trên $B$, ta có $v \le h$ trên $B$. Vậy $v \le V$ trên $U$. Nếu $x \in B$ thì $V$ điều hòa ở gần $x$, và @eq:plp-subharmonic đúng cho $V$ với một bán kính nhỏ. Nếu $x \in U \setminus B$ thì với $r \le r_x$
$$ V(x) = v(x) \le M_v(x, r) \le M_V(x, r) . $$

*Phần 2.* Trên $U \setminus B$ ta có $V = v \le w = W$. Trên $\partial B$ điều này cho $V \le W$. Cả hai hàm đều điều hòa trên $B$, và phần 4 của @prop:plp-subharmonic-rules cho $V \le W$ trên $B$.

*Phần 3.* Ta có $v(x) \le h(x)$. Theo khẳng định cuối của @thm:plp-mean-value, $h(x) = M_h(x, r) = M_v(x, r)$.
:::

Hàm $V$ là **nâng điều hòa** của $v$ trên $B$. Giả thiết đòi hỏi một nghiệm của bài toán Dirichlet trong một hình cầu với dữ kiện liên tục. Trong mặt phẳng, N5 chứng minh rằng nghiệm đó tồn tại (@thm:harm-dirichlet-disc). Trong $\mathbb{R}^n$, Chương 4 chứng minh điều đó bằng công thức Poisson cho hình cầu. Chứng minh đó dùng tính chất giá trị trung bình và nguyên lý cực đại của chương này. Nó không dùng gì từ mục này, nên không có lập luận vòng quanh.

Khi đã biết điều này, phần 3 đúng cho mỗi hình cầu đóng trong $U$. Vậy các bán kính nhỏ trong @def:plp-subharmonic có thể thay bằng mọi bán kính với $\bar B(x, r) \subset U$. Định nghĩa dùng các bán kính nhỏ vì với chúng, chứng minh phần 1 ngắn gọn.

::: example ex:plp-lift (Một nâng trong mặt phẳng)
Cho $v(x) = |x_1|$ trên $\mathbb{R}^2$ và cho $B$ là hình tròn đơn vị. Các giá trị biên là $|\cos \theta|$, với chuỗi Fourier $\frac{2}{\pi} + \frac{4}{\pi} \sum_{k \ge 1} \frac{(-1)^{k+1}}{4k^2 - 1} \cos 2k\theta$. Vậy nâng trong $B$ là
$$ h(r \cos\theta, r \sin\theta) = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k=1}^\infty \frac{(-1)^{k+1}}{4k^2 - 1} \, r^{2k} \cos 2k\theta . $$ {#eq:plp-lift-example}
Chuỗi hội tụ đều trên $\bar B$, và mỗi số hạng đều điều hòa. Tại tâm, giá trị tăng từ $0$ lên $\frac{2}{\pi} = 0.637$, tức là trung bình của $|\cos \theta|$. @fig:plp-lift cho thấy $v$ và $V$ trên một đường thẳng.
:::

::: figure fig:plp-lift {fig=n9-plp-lift width=0.8}
Hàm điều hòa dưới $v = |x_1|$ (nét đứt) và nâng điều hòa $V$ của nó trên hình tròn đơn vị (nét liền), trên đường thẳng $x_2 = 0$. Ở ngoài hình tròn, hai hàm trùng nhau. Phép nâng xóa chỗ gãy tại $0$ và tạo ra các chỗ gãy mới, nhỏ hơn, tại $x_1 = \pm 1$.
:::

## Phép nâng dùng để làm gì

Cho $g$ liên tục trên biên của một tập bị chặn $U$. Xét mọi hàm $v$ liên tục trên $\bar U$ và điều hòa dưới trên $U$, với $v \le g$ trên $\partial U$. Theo phép so sánh, mỗi hàm như vậy nằm dưới nghiệm của bài toán Dirichlet, nếu nghiệm đó tồn tại. Ý tưởng của Perron là lấy tại mỗi điểm cận trên đúng của tất cả các hàm $v$ này [@perron1923]. Cực đại của hai hàm và phép nâng không đưa ra khỏi họ này, và nguyên lý Harnack cho thấy cận trên đúng là một hàm điều hòa. Chương 4 thực hiện kế hoạch này.

::: check chk:plp-subharmonic
1. Với số thực $a$ nào thì $x_1^2 + a x_2^2$ là điều hòa dưới trên $\mathbb{R}^2$?
2. Cho $v$ điều hòa dưới trên một tập liên thông và cho $v = 0$ trên một hình cầu nhỏ. Hàm $v$ có nhất thiết bằng $0$ ở mọi nơi không?
3. Tìm nâng điều hòa của $|x|^2$ trên hình cầu đơn vị.
:::
