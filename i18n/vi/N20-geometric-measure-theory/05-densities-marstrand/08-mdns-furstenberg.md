---
title: "Các tập hướng và các tập đường thẳng"
source: content/N20-geometric-measure-theory/05-densities-marstrand/08-mdns-furstenberg.md
source_hash: "13e0489a"
translator: agent
reviewed_by: ""
---

Mục này phát biểu ba định lý gần đây mà không chứng minh. Tình trạng công bố được ghi theo các nguồn vào ngày 24 tháng 12 năm 2026. Không chứng minh nào trong cuốn sách này dùng các định lý này.

## Cận tốt nhất cho các hướng ngoại lệ

::: theorem thm:mdns-sharp-exceptional (Cận tốt nhất cho tập ngoại lệ)
Cho $A \subset \mathbb{R}^2$ là một tập Borel và $0 \le u \le \min(\dim_H A, 1)$. Khi đó
$$ \dim_H \{ \theta \in [0, \pi) : \dim_H p_\theta(A) < u \} \le \max(2u - \dim_H A, \, 0) . $$ {#eq:mdns-sharp-exceptional}
:::

Đây là một định lý trong bản thảo của Ren và Wang [@renwang2023]. Nó dựa trên định lý của hai tác giả này về các tập Furstenberg ở dưới đây và trên các phương pháp của Orponen và Shmerkin [@orponenshmerkin2023; @orponenshmerkin2026]. Một cận cũ hơn cho $\dim_H A > 1$ là $\max(u + 1 - \dim_H A, 0)$, mà [@renwang2023] ghi là của Peres và Schlag. @fig:mdns-exceptional so sánh ba cận này.

::: figure fig:mdns-exceptional {fig=n20-mdns-exceptional width=0.8}
Ba cận trên cho số chiều của tập các hướng có $\dim_H p_\theta(A) < u$, với $\dim_H A = \log 4/\log 3 = 1.2619$. Cận tốt nhất là $0$ cho đến $u = \frac12 \dim_H A = 0.6309$.
:::

Lấy tập $C \times C$ của @ex:mdns-product. Với $u \le 0.6309$, tập các hướng có $\dim_H p_\theta < u$ có số chiều $0$. Với $u = 1$, cận là $2 - 1.2619 = 0.7381$, trong khi cận Kaufman là $1$.

## Các tập Furstenberg

Một đường thẳng trong mặt phẳng có hai tham số, chẳng hạn hệ số góc và độ cao tại $0$ nếu nó không thẳng đứng. Vậy một họ đường thẳng có số chiều Hausdorff nằm giữa $0$ và $2$.

::: definition def:mdns-furstenberg (Tập Furstenberg)
Cho $0 < s \le 1$ và $0 < t \le 2$. Một tập $E \subset \mathbb{R}^2$ là một **tập Furstenberg** loại $(s, t)$ nếu có một họ đường thẳng $\mathcal{L}$ với $\dim_H \mathcal{L} \ge t$ sao cho $\dim_H(E \cap \ell) \ge s$ với mọi $\ell \in \mathcal{L}$.
:::

::: theorem thm:mdns-furstenberg (Các tập Furstenberg trong mặt phẳng)
Mọi tập Furstenberg $E$ loại $(s, t)$ thỏa mãn
$$ \dim_H E \ge \min \Big( s + t, \ \frac{3s + t}{2}, \ s + 1 \Big) . $$ {#eq:mdns-furstenberg}
:::

Orponen và Shmerkin đã chứng minh $\dim_H E \ge 2s + \varepsilon$ với một $\varepsilon = \varepsilon(s, t) > 0$ nào đó, cho mọi $s \in (0, 1)$ và $t \in (s, 2]$ [@orponenshmerkin2023]. Sau đó hai ông chứng minh @eq:mdns-furstenberg cho các họ $\mathcal{L}$ có số chiều Hausdorff và số chiều đóng gói (packing) bằng nhau, trong một bài báo đăng năm 2026 [@orponenshmerkin2026]. Ren và Wang đã xử lý mọi họ [@renwang2023]. Bài của hai tác giả này là một bản thảo năm 2023, với bản thứ ba vào tháng 1 năm 2025.

Trường hợp có một đường thẳng theo mỗi hướng ứng với $t = 1$, và cận là $\frac{3s + 1}{2}$. Với $s = 1$, cận là $2$ với mọi $t \ge 1$. Vậy một tập phẳng chứa một đường thẳng theo mỗi hướng có số chiều $2$.

Một điểm $(a, b)$ của một tập $A$ cho đường thẳng $y = ax + b$. Tại hoành độ $x$, các độ cao $ax + b$ của những đường thẳng này là một hình chiếu của $A$, sai khác một nhân tử. Vậy các hướng ngoại lệ trở thành các đường thẳng đứng mà họ này gặp theo một tập nhỏ.

## Các tập Kakeya trong không gian

Một tập compact $K \subset \mathbb{R}^n$ là một tập Kakeya nếu nó chứa một đoạn thẳng độ dài $1$ theo mỗi hướng. Các tập như vậy có thể là các tập có độ đo không. Trong mặt phẳng chúng có số chiều $2$, theo một định lý của Davies [@davies1971].

::: theorem thm:mdns-kakeya (Các tập Kakeya trong không gian)
Mọi tập Kakeya trong $\mathbb{R}^3$ có số chiều Hausdorff $3$.
:::

Đây là định lý của Wang và Zahl [@wangzahl2025]. Bài này là một bản thảo tháng 2 năm 2025. Một chứng minh ngắn hơn của Guth, Wang và Zahl đăng năm 2026 [@guthwangzahl2026]. Định lý không nói gì về $\mathbb{R}^n$ với $n \ge 4$.

::: check chk:mdns-furstenberg
1. Với những $u$ nào, cận của @thm:mdns-sharp-exceptional bằng cận Kaufman?
2. Số hạng nào trong ba số hạng ở @eq:mdns-furstenberg nhỏ nhất với $s = \frac12$ và $t = 1$?
3. Với những $s$ và $t$ nào thì $E = \mathbb{R}^2$ là một tập Furstenberg loại $(s, t)$ (@def:mdns-furstenberg)? Một đường thẳng duy nhất $E$ có phải là một tập như vậy với $s$ và $t$ nào đó không?
:::
