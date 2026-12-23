---
title: Giống
source: content/G6-riemann-surfaces/01-riemann-surfaces/08-rsurf-genus.md
source_hash: "558ae052"
translator: agent
reviewed_by: ""
---

Trước hết, một mặt Riemann compact là một mặt compact. G5 đã phân loại các mặt compact sai khác phép đồng phôi. Mục này tìm xem mặt nào trong số đó mang một cấu trúc phức, và gọi tên con số duy nhất phân biệt chúng.

Cho $X$ là một mặt Riemann compact. Nó liên thông và Hausdorff, và các bản đồ của nó biến nó thành một đa tạp tôpô chiều $2$. Vậy nó là một mặt đóng theo nghĩa của G5. Theo định lý Radó về phép tam giác phân (@thm:cw-rado), nó đồng phôi với mặt $X_W$ của một họ $W$ các tam giác, và theo @lem:cw-one-polygon, với mặt $X_w$ của một từ $w$. Có một con đường thứ hai tới một phép tam giác phân, tránh được định lý này. Cấu trúc trơn của $X$ từ Mục 1.2 có một phép tam giác phân trơn theo @thm:pou-triangulation, và @exr:rsurf-triangulable thực hiện điều này. Khi đó theo @thm:cw-classification, $X$ đồng phôi với đúng một trong các mặt $S^2$, các mặt $M_g$ với $g \ge 1$, và các mặt $N_h$ với $h \ge 1$.

Các mặt $N_h$ không xuất hiện. Theo @prop:rsurf-orientable, $X$ có một tập bản đồ định hướng. Trên một đa tạp trơn, một tập bản đồ định hướng cho một định hướng đồng điều, như G5, Mục 11.7 chứng tỏ, nên $X$ định hướng được theo nghĩa của G5, Chương 11. Theo @thm:pdual-top-homology, $H_2(X) \cong \mathbb{Z}$. Cùng định lý đó cho $H_2(N_h) = 0$, vì $N_h$ không định hướng được. Đồng điều là một bất biến tôpô, nên $X$ không đồng phôi với bất kỳ $N_h$ nào. Điều này chứng minh nửa đầu của định nghĩa sau.

::: definition def:rsurf-genus (Giống) {lean="none: định nghĩa cần sự phân loại các mặt compact, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact. Khi đó $X$ đồng phôi với $S^2$ hoặc với đúng một mặt $M_g$ với $g \ge 1$. **Giống của mặt Riemann compact** $X$ là $g(X) = 0$ trong trường hợp thứ nhất và $g(X) = g$ trong trường hợp thứ hai.
:::

Nhắc lại rằng $M_g$ là mặt của từ $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$. Cấu trúc tế bào của nó có một đỉnh, $2 g$ cạnh và một mặt. Vậy đặc trưng Euler của nó là $\chi(M_g) = 1 - 2g + 1$. Theo @prop:shom-euler áp dụng cho phức xích tế bào, số này cũng là tổng đan dấu của hạng các nhóm đồng điều. Vậy nó là một bất biến tôpô, và với mỗi mặt Riemann compact
$$ \chi(X) = \sum_{n=0}^{2} (-1)^n \operatorname{rank} H_n(X) = 2 - 2 g(X) . $$ {#eq:rsurf-euler-genus}
Ở đây $H_0(X) \cong H_2(X) \cong \mathbb{Z}$, nên $H_1(X)$ có hạng $2g$. Mọi phép tam giác phân của $X$, với $V$ đỉnh, $E$ cạnh và $F$ tam giác, đều cho $V - E + F = 2 - 2g$. Chương 2 tính giống theo cách này: nó nâng một phép tam giác phân của $\mathbb{P}^1$ qua một ánh xạ chỉnh hình.

Hai mặt xuyên suốt đầu tiên đã có giống ngay bây giờ. Mặt cầu $\mathbb{P}^1$ đồng phôi với $S^2$ qua phép chiếu nổi, nên $g(\mathbb{P}^1) = 0$. Với một lưới $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$, ánh xạ tuyến tính thực gửi $1$ tới $\omega_1$ và $i$ tới $\omega_2$ biến $\mathbb{Z}^2$ lên $\Lambda$. Nó cảm sinh một phép đồng phôi $\mathbb{R}^2/\mathbb{Z}^2 \to \mathbb{C}/\Lambda$. Hình vuông đơn vị với các cạnh được dán bằng phép tịnh tiến là từ $a b a^{-1} b^{-1}$, nên $\mathbb{C}/\Lambda \cong M_1$ và $g(\mathbb{C}/\Lambda) = 1$.

Với mặt $y^2 = x^5 - 1$, một phép đếm theo lá đã gợi ý câu trả lời. Phía trên $\mathbb{P}^1$ nó có hai lá, gặp nhau phía trên năm nghiệm của $x^5 - 1$ và phía trên $\infty$, theo Mục 1.7. Tam giác phân $\mathbb{P}^1$ sao cho sáu điểm này nằm trong số các đỉnh, để $V - E + F = 2$. Nâng phép tam giác phân lên mặt. Mỗi cạnh và mỗi mặt có hai phép nâng, và mỗi đỉnh có hai, trừ sáu điểm rẽ nhánh, mỗi điểm chỉ có một. Vậy $\chi = 2 \cdot 2 - 6 = -2$, và giống bằng $2$. Chương 2 biến phép đếm này thành công thức Riemann-Hurwitz. Chương đó cũng chứng minh rằng đường bậc bốn Klein có giống $3$ và đường cong Fermat bậc $d$ có giống $(d - 1)(d - 2)/2$ (@fig:rsurf-genus).

::: figure fig:rsurf-genus {fig=g6-rsurf-genus width=0.95}
Các mặt đóng định hướng được có giống $0$, $1$, $2$ và $3$. Mỗi mặt đi kèm một mặt xuyên suốt có giống đó: mặt cầu $\mathbb{P}^1$, hình xuyến $\mathbb{C}/\Lambda$, mặt $y^2 = x^5 - 1$ và đường bậc bốn Klein. Đường bậc bốn Fermat cũng có giống $3$.
:::

Giống là một bất biến tôpô, nhưng nó không xác định cấu trúc phức. Mọi hình xuyến $\mathbb{C}/\Lambda$ đều đồng phôi với $M_1$. Hai hình xuyến như vậy song chỉnh hình chỉ khi các lưới đồng dạng, tức $\Lambda' = a \Lambda$ với một $a \ne 0$ nào đó, và Chương 7 chứng minh điều này bằng bất biến $j$. Vậy các cấu trúc phức trên $M_1$ tạo thành một họ với một tham số phức. Giống $0$ thì khác: Chương 6 chứng tỏ rằng mỗi mặt Riemann compact giống $0$ đều song chỉnh hình với $\mathbb{P}^1$.

::: check chk:rsurf-genus
1. Tìm giống của các mặt Riemann compact $\mathbb{P}^1$ và $\mathbb{C}/(\mathbb{Z} + \mathbb{Z} i)$, và hạng của $H_1$ của mỗi mặt.
2. Đếm số đỉnh, cạnh và mặt của hình bát diện, và kiểm tra rằng mặt cầu có giống $0$.
3. Mặt $y^2 = h(x)$, với $\deg h = 3$ và các nghiệm phân biệt, có bốn điểm rẽ nhánh phía trên $\mathbb{P}^1$. Lặp lại phép đếm theo lá và tìm giống của nó.
:::
