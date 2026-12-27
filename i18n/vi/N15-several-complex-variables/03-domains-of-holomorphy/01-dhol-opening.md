---
title: "Một hàm dừng lại ở đâu?"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/01-dhol-opening.md
source_hash: "3176a3e8"
translator: agent
reviewed_by: ""
---

Hàm $h$ ở @eq:dhol-gap dừng lại ở đường tròn đơn vị. Ta có thể dựng một hàm như vậy cho mỗi tập mở không? Trước hết ta thử với từng điểm biên một.

## Từng điểm một

Cho $\Omega \subset \mathbb{C}$ là tập mở và $p$ là một điểm biên của tập này. Khi đó $\frac{1}{z - p}$ chỉnh hình trên $\Omega$ và không bị chặn gần $p$. Vậy hàm này không thác triển được đến $p$. Một hàm dùng cho một điểm. Hàm $h$ thì dùng được cho mọi điểm của đường tròn cùng một lúc.

Trong $\mathbb{C}^n$, hình cầu $B_n$ là phép thử đầu tiên phù hợp. Viết $\langle z, p \rangle = \sum_j z_j \bar p_j$, và cho $\lvert p \rvert = 1$. Theo bất đẳng thức Cauchy-Schwarz, $\lvert \langle z, p \rangle \rvert < 1$ với $z \in B_n$, nên
$$ f_p(z) = \frac{1}{1 - \langle z, p \rangle} $$ {#eq:dhol-pole}
chỉnh hình trên hình cầu. Tại $z = tp$ với $t < 1$, giá trị của hàm là $\frac{1}{1 - t}$. Vậy $f_p$ không thác triển được đến $p$. Các cực điểm của $f_p$ lấp đầy siêu phẳng phức $\langle z, p \rangle = 1$. Siêu phẳng này chỉ chạm hình cầu tại $p$: với $\lvert z \rvert \le 1$, từ $\langle z, p \rangle = 1$ ta có dấu bằng trong bất đẳng thức Cauchy-Schwarz, nên $z = p$.

Còn hai câu hỏi để ngỏ. Trên hình cầu có một hàm nào dừng lại ở mọi điểm của mặt cầu không? Và với những tập nào khác thì mỗi điểm biên có một hàm giống như $f_p$?

## Những tập không có hàm như vậy

Siêu phẳng phức trong @eq:dhol-pole phải nằm ngoài $\Omega$, vì các cực điểm phải nằm ngoài. Với một tập có lỗ ở bên trong, đòi hỏi này khó đạt được hơn. Lấy vỏ cầu $\frac12 < \lvert z \rvert < 1$ trong $\mathbb{C}^2$ và một điểm $p$ của mặt cầu trong. Mỗi đường thẳng phức qua $p$ đều cắt vỏ cầu. Vậy không có hàm nào dạng $\frac{1}{1 - \langle z, q \rangle}$ vừa có cực điểm tại $p$ vừa chỉnh hình trên vỏ cầu. Ta còn biết nhiều hơn nhờ @cor:hart-isolated: mỗi hàm trên vỏ cầu thác triển được lên hình cầu. Không công thức nào giúp được gì tại $p$.

Hình Hartogs
$$ H = \{ (z, w) \in \Delta^2 : \lvert z \rvert < a \text{ hoặc } \lvert w \rvert > b \} , \qquad 0 < a, b < 1 , $$ {#eq:dhol-figure}
là ví dụ thứ hai. Theo @thm:hart-figure, mọi hàm trên hình này thác triển được lên $\Delta^2$.

Hai tập này không đạt yêu cầu vì cùng một lý do. Mọi hàm thác triển được cùng nhau, và lên cùng một tập lớn hơn. Ta có thể hình dung một loại tập thứ ba: từng hàm riêng lẻ đều thác triển được qua một chỗ nào đó, nhưng chỗ ấy phụ thuộc vào hàm. Định lý chính của chương này nói rằng trường hợp đó không xảy ra. Hoặc có một hàm dừng lại ở toàn bộ biên, hoặc mọi hàm thác triển được cùng nhau ở gần một điểm biên nào đó.

## Cần tìm gì

Một phép kiểm tra cho $\Omega$ không nên cần đến mọi hàm trên $\Omega$, và cũng không nên cần đến mọi điểm biên. Chứng minh của @cor:hart-isolated cho ta một gợi ý. Trong chứng minh đó, các giá trị của $f$ trên một đường tròn xác định các giá trị ở bên trong. Nói riêng, theo nguyên lý cực đại,
$$ \lvert f(z, w) \rvert \le \max_{\lvert \zeta \rvert = c} \lvert f(z, \zeta) \rvert , \qquad \lvert w \rvert < c , $$
đối với hàm $f$ đã thác triển. Đường tròn là tập con của $\Omega$ và ở xa biên. Các điểm $(z, w)$ bên trong đường tròn có thể đến gần biên, hoặc ra khỏi $\Omega$. Một tập compact kiểm soát các hàm trên một tập không compact. Ta gọi tập lớn hơn này là bao. Mục 3.3 định nghĩa bao, Mục 3.4 thác triển các hàm từ bao, và Mục 3.5 chứng minh rằng không còn trở ngại nào khác.

::: check chk:dhol-opening
1. Nêu một hàm trên song đĩa $\Delta^2$ không bị chặn gần điểm biên $(1, \frac12)$, và một hàm như vậy cho điểm biên $(i, -1)$.
2. Với những đường thẳng phức nào qua điểm $p = (1, 0)$ thì giao với hình cầu mở $B_2$ là tập rỗng?
3. Hàm $h(z) + h(w)$, với $h$ lấy từ @eq:dhol-gap, chỉnh hình trên $\Delta^2$. Hàm này có bị chặn gần $(1, 0)$ không?
:::
