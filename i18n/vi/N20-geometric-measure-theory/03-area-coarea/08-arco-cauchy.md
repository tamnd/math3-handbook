---
title: "Công thức Cauchy"
source: content/N20-geometric-measure-theory/03-area-coarea/08-arco-cauchy.md
source_hash: "7c9c9a01"
translator: agent
reviewed_by: ""
---

Tính trung bình, bóng của một hình lập phương lớn bao nhiêu? Mặt trời ở một chỗ ngẫu nhiên trên bầu trời tạo ra các bóng lớn từ $1$ đến $\sqrt3$ lần diện tích của một mặt. Công thức Cauchy cho giá trị trung bình từ diện tích bề mặt, với mọi vật thể lồi.

Một *vật thể lồi* trong $\mathbb{R}^n$ là một tập lồi compact $K$ có điểm trong. Với một vectơ đơn vị $e$, gọi $\pi_e$ là phép chiếu trực giao lên $e^\perp$, không gian các vectơ trực giao với $e$. Tập $\pi_e(K)$ là *bóng* của $K$ theo hướng $e$. Nó là một tập con lồi compact của một không gian có số chiều $n - 1$. Ta đo các tập con của $e^\perp$ bằng $\mathcal{H}^{n-1}$.

## Bóng tính cả số bội

::: lemma lem:arco-shadow (Diện tích nhìn từ một hướng)
Cho $K \subset \mathbb{R}^n$ là một vật thể lồi, $n \ge 2$. Khi đó $\mathcal{H}^{n-1}(\partial K) < \infty$. Ngoài ra, có một ánh xạ Borel $\nu$ trên $\partial K$ với $|\nu| = 1$, là pháp tuyến của $\partial K$ tại $\mathcal{H}^{n-1}$-hầu hết mọi điểm, thỏa mãn
$$ \int_{\partial K} |\nu(x) \cdot e| \, d\mathcal{H}^{n-1}(x) = 2 \, \mathcal{H}^{n-1}(\pi_e(K)) \qquad \text{với mọi vectơ đơn vị } e . $$ {#eq:arco-shadow}
:::

::: proof
*Các điểm của $\partial K$ trên một điểm của bóng.* Cho $q$ là một điểm của phần trong tương đối của $\pi_e(K)$. Ảnh của phần trong của $K$ là một tập con mở và lồi của $e^\perp$, và nó trù mật trong $\pi_e(K)$. Vậy nó là phần trong tương đối, và đường thẳng $q + \mathbb{R} e$ chứa một điểm trong $x$ của $K$. Đường thẳng này cắt $K$ theo một đoạn thẳng có hai đầu mút $a \ne b$, nằm trong $\partial K$. Một điểm nằm giữa $a$ và $x$ hoặc giữa $x$ và $b$ là một điểm trong của $K$. Lý do là một hình cầu nhỏ quanh $x$ và một đầu mút sinh ra một tập lồi trong $K$. Vậy có đúng hai điểm của $\partial K$ nằm trên $q$.

Các điểm khác của bóng tạo thành biên tương đối của nó, và biên này có độ đo $0$. Thật vậy, cho $C$ là một tập lồi compact có số chiều $n - 1$ với điểm trong $0$. Khi đó $\lambda C$ nằm trong phần trong của $C$ với mọi số dương $\lambda < 1$. Vậy $\partial C \subset C \setminus \lambda C$, và hiệu này có độ đo $(1 - \lambda^{n-1}) \, \mathcal{H}^{n-1}(C)$. Cho $\lambda \to 1$. Vậy ta có
$$ \int_{e^\perp} \mathcal{H}^0 \big( \partial K \cap \pi_e^{-1}(q) \big) \, d\mathcal{H}^{n-1}(q) = 2 \, \mathcal{H}^{n-1}(\pi_e(K)) . $$ {#eq:arco-two-points}

*Pháp tuyến.* Phần trong của $K$ là một tập mở lồi bị chặn, nên nó là một miền Lipschitz (@ex:esb-domains). Do đó $\partial K$ là hợp hữu hạn của các tập Borel rời nhau, mà mỗi tập, sau một phép quay, là một phần của đồ thị của một hàm Lipschitz. Cho $\Phi(p) = (p, u(p))$, $p \in P$, là một phần như vậy, và đặt
$$ \nu(\Phi(p)) = \frac{(-Du(p), 1)}{\sqrt{1 + |Du(p)|^2}} $$ {#eq:arco-normal}
ở nơi $u$ khả vi. Tại các điểm khác, tạo thành một tập có độ đo $0$, cho $\nu$ là một vectơ đơn vị cố định bất kỳ. Vectơ @eq:arco-normal trực giao với các vectơ $\partial_i \Phi(p)$. Tập $P$ bị chặn và $J\Phi$ bị chặn, nên $\mathcal{H}^{n-1}(\partial K) < \infty$.

*Hai công thức diện tích.* Cho $M = D\Phi(p)$, một ma trận cỡ $n \times (n-1)$, và cho $\nu = \nu(\Phi(p))$. Ma trận $(M, e)$ có thêm cột $e$ có định thức $\pm J_M \, (\nu \cdot e)$. Để thấy điều này, thay $e$ bằng $(\nu \cdot e) \, \nu$, sai khác với $e$ một tổ hợp của các cột của $M$, và chú ý rằng $\det (M, \nu)^2 = \det M^{\mathsf T} M$. Nếu ta trừ các bội của $e$ khỏi các cột khác, ta được $(\pi_e M, e)$ với cùng định thức. Giá trị tuyệt đối của định thức này là $J_{\pi_e M}$. Vậy
$$ J(\pi_e \circ \Phi) = |\nu \cdot e| \, J\Phi \qquad \text{hầu khắp nơi trên } P . $$ {#eq:arco-tilt}
Công thức diện tích cho $\pi_e \circ \Phi$ trên $P$ nói rằng tích phân của vế trái là tích phân của $\mathcal{H}^0(\Phi(P) \cap \pi_e^{-1}(q))$ trên $q \in e^\perp$. Theo @eq:arco-change-injective cho $\Phi$, tích phân của vế phải là tích phân của $|\nu \cdot e|$ trên $\Phi(P)$. Cộng theo các phần của $\partial K$ và dùng @eq:arco-two-points.
:::

Nhân tử $|\nu \cdot e|$ là giá trị tuyệt đối của cosin của góc giữa pháp tuyến và hướng của ánh sáng. Một mảnh nghiêng của một mặt có bóng nhỏ đi theo nhân tử này.

## Trung bình trên mọi hướng

::: theorem thm:arco-cauchy (Công thức diện tích mặt của Cauchy)
Cho $K \subset \mathbb{R}^n$ là một vật thể lồi, $n \ge 2$, và cho $\sigma$ là độ đo mặt của $S^{n-1}$. Khi đó
$$ \mathcal{H}^{n-1}(\partial K) = \frac{1}{\omega_{n-1}} \int_{S^{n-1}} \mathcal{H}^{n-1}(\pi_e(K)) \, d\sigma(e) . $$ {#eq:arco-cauchy}
:::

Đây là **công thức diện tích mặt của Cauchy**. Trung bình của các bóng là tích phân này chia cho $\sigma(S^{n-1}) = n \omega_n$. Vậy diện tích bằng $\frac{n \omega_n}{\omega_{n-1}}$ lần bóng trung bình. Nhân tử này là $\pi$ trong mặt phẳng và $4$ trong không gian.

::: proof
Với một vectơ đơn vị $\nu$, đặt $c(\nu) = \int_{S^{n-1}} |\nu \cdot e| \, d\sigma(e)$. Vì $\sigma$ bất biến qua các phép quay (@thm:cvar-polar), $c(\nu) = c$ không phụ thuộc vào $\nu$. Ta tìm $c$ từ hình cầu đơn vị. Với $K = \overline{B}(0, 1)$, pháp tuyến của @lem:arco-shadow tại $x \in S^{n-1}$ là $\pm x$, và các bóng là các hình cầu đơn vị có số chiều $n - 1$. Với $\sigma = \mathcal{H}^{n-1}$ trên mặt cầu (@prop:arco-surfaces), bổ đề cho
$$ c = \int_{S^{n-1}} |x \cdot e| \, d\sigma(x) = 2 \omega_{n-1} . $$ {#eq:arco-cosine}
Bây giờ cho $K$ là một vật thể lồi bất kỳ. Lấy tích phân @eq:arco-shadow trên $e \in S^{n-1}$ và đổi thứ tự các tích phân, vốn được lấy theo các độ đo hữu hạn (@thm:fub-tonelli). Ta được
$$ 2 \int_{S^{n-1}} \mathcal{H}^{n-1}(\pi_e(K)) \, d\sigma(e) = \int_{\partial K} c \, d\mathcal{H}^{n-1} = 2 \omega_{n-1} \, \mathcal{H}^{n-1}(\partial K) . $$
:::

Với $n = 1$, một vật thể lồi là một đoạn thẳng, biên của nó có hai điểm, và hai bóng của nó là hai tập một điểm. Khi đó công thức trở thành $2 = 1 + 1$.

::: example ex:arco-cube (Bóng trung bình của một hình lập phương)
Cho $K = [0, 1]^3$. Trên hai mặt trực giao với $e_i$, ta có $|\nu \cdot e| = |e_i|$, trong đó bây giờ $e = (e_1, e_2, e_3)$. Vậy @eq:arco-shadow cho bóng $|e_1| + |e_2| + |e_3|$. Nó bằng $1$ dọc theo một cạnh, $\sqrt2$ dọc theo đường chéo của một mặt và $\sqrt3$ dọc theo đường chéo của hình lập phương (@fig:arco-shadow). Trung bình của $|e_i|$ trên mặt cầu là $\frac{2 \omega_2}{4\pi} = \frac12$. Vậy bóng trung bình là $\frac32$. Số này là $\frac64$, một phần tư diện tích của hình lập phương.
:::

::: figure fig:arco-shadow {fig=n20-arco-shadow width=0.95}
Ba bóng của hình lập phương đơn vị trên một mặt sàn, với ánh sáng từ trên xuống. Ánh sáng chiếu dọc theo (a) một cạnh, (b) đường chéo của một mặt, (c) đường chéo của hình lập phương. Các bóng có diện tích $1$, $\sqrt2$ và $\sqrt3$.
:::

::: corollary cor:arco-monotone (Một vật thể lồi nằm trong một vật thể lồi khác)
Cho $K \subset K'$ là các vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$. Khi đó $\mathcal{H}^{n-1}(\partial K) \le \mathcal{H}^{n-1}(\partial K')$.
:::

::: proof
Với mọi $e$, ta có $\pi_e(K) \subset \pi_e(K')$. Lấy tích phân theo $e$ và dùng @eq:arco-cauchy.
:::

Vật thể bên trong phải lồi. Một ngôi sao có nhiều gai mảnh trong hình tròn đơn vị có thể có biên dài tùy ý. Chứng minh thất bại ở @eq:arco-two-points: một đường thẳng có thể cắt biên tại hơn hai điểm.

Tập bên ngoài không cần lồi. Cho $K'$ là một tập compact bất kỳ chứa vật thể lồi $K$. Gọi $\pi$ là ánh xạ đưa mỗi điểm tới điểm gần nhất của $K$. Dùng phần 2 của @thm:lsp-projection cho hai điểm $x$ và $x'$ rồi cộng lại, ta được $|\pi x - \pi x'|^2 \le (x - x') \cdot (\pi x - \pi x')$. Vậy $\pi$ có hằng số $1$. Với $x \in \partial K$, lấy một siêu phẳng qua $x$ sao cho $K$ nằm về một phía của nó, và lấy tia từ $x$ trực giao với siêu phẳng này về phía kia. Mọi điểm của tia này có điểm gần nhất là $x$. Tia rời khỏi $K'$ tại một điểm của $\partial K'$. Vậy $\pi$ đưa $\partial K'$ lên $\partial K$, và @prop:haus-lipschitz cho bất đẳng thức.

::: check chk:arco-cauchy
1. Trong mặt phẳng, công thức Cauchy nói gì cho một hình tròn bán kính $r$, và cho độ dài các bóng của một đa giác lồi?
2. Xét các vật thể lồi trong $\mathbb{R}^3$ có diện tích $4\pi$. Những vật thể nào có bóng trung bình là $\pi$?
3. Chứng minh của @thm:arco-cauchy dùng hình cầu đơn vị ở đâu?
:::
