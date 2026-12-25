---
title: "Bài tập"
source: content/G6-riemann-surfaces/08-algebraic-curves/exercises.md
source_hash: "6b08f7d8"
translator: agent
reviewed_by: ""
---

::: exercise exr:acrv-p1-field {level=1}
1. Cho $f = z^2 + z^{-2}$ trên $\mathbb{P}^1$. Tìm $[\mathbb{C}(z) : \mathbb{C}(f)]$ và một phương trình của $z$ trên $\mathbb{C}(f)$.
2. Tìm mọi tự đẳng cấu của trường $\mathbb{C}(z)$ trên $\mathbb{C}$.
:::

::: exercise exr:acrv-degree-two {level=1}
Cho $X$ là mặt compact $y^2 = x^5 - 1$.

1. Tìm một hàm bậc $2$ trên $X$ có cực điểm duy nhất là điểm $(1, 0)$.
2. Cho $p, q \in X$ khác nhau. Khi nào có một hàm bậc $2$ có các cực điểm tại $p$ và $q$?
3. Có hàm nào bậc $1$, hay hàm nào bậc $3$ không?
:::

::: exercise exr:acrv-quintic {level=1}
Cho $C$ là một đường cong phẳng xạ ảnh trơn bậc $5$, với ước $H$ của một đường thẳng.

1. Tìm giống của $C$ và $l(2H)$.
2. Chứng minh rằng mỗi ước chính tắc hữu hiệu trên $C$ được cắt ra bởi một đường cônic. Hãy dùng @prop:rroc-plane-differentials.
:::

::: exercise exr:acrv-genus-table {level=1}
Áp dụng @alg:acrv-genus cho bậc $d$ và danh sách các số $\delta$ sau: $(5; 4)$, $(4; 1, 1)$, $(6;)$, $(3; 1)$, $(4; 3, 1)$. Đầu ra cuối cùng có nghĩa là gì?
:::

::: exercise exr:acrv-two-functions {level=2}
Cho $f$ và $w$ là các hàm phân hình trên một mặt Riemann compact $X$. Không dùng @thm:acrv-finite-extension, hãy chứng minh rằng có một $R \in \mathbb{C}[x, y]$ khác không với $R(f, w) = 0$. Gợi ý: lấy một ước hữu hiệu $D$ bậc $d \geq 1$ với $f, w \in L(D)$, và đếm các đơn thức $f^i w^j$ với $0 \leq i, j \leq 2d - 1$.
:::

::: exercise exr:acrv-base-points {level=2}
Cho $X$ có giống $g$.

1. Chứng minh rằng $|D|$ không có điểm cơ sở nếu $\deg D \geq 2g$. Vậy một ước bậc $2g + 1$ không có điểm cơ sở.
2. Với $g \geq 1$, hãy đưa ra một ước bậc $2g - 1$ có một điểm cơ sở.
:::

::: exercise exr:acrv-not-plane {level=2}
1. Với những $g \leq 10$ nào thì có một đường cong phẳng xạ ảnh trơn giống $g$?
2. Cho $d \geq 4$. Chứng minh rằng một đường cong phẳng xạ ảnh trơn bậc $d$ không siêu eliptic.
:::

::: exercise exr:acrv-cusp {level=2}
Cho $C$ là đường cong $y^2 z^3 = x^5$ trong $\mathbb{P}^2$.

1. Chứng minh rằng $s \mapsto (s^2 : s^5 : 1)$ mở rộng thành một ánh xạ đơn ánh từ $\mathbb{P}^1$ lên $C$. Vậy $\mathbb{P}^1$ là phép chuẩn hóa.
2. Tìm các điểm kỳ dị và các số $\delta$ của chúng.
3. So sánh với @eq:acrv-delta-genus.
:::

::: exercise exr:acrv-two-branches {level=2}
Cho hai điểm của phép chuẩn hóa nằm trên $q$. Trong các tọa độ afin $a, b$ thích hợp có tâm tại $q$, giả sử ảnh của các lân cận của chúng là các đồ thị $b = \beta_1(a)$ và $b = \beta_2(a)$. Giả sử thêm rằng $\beta_1 - \beta_2$ có một không điểm cấp $m \geq 1$ tại $0$.

1. Chứng minh rằng $\delta_q = m$.
2. Tìm $\delta$ tại điểm $(0 : 1 : 0)$ của bao đóng của $y^2 = x^4 - 1$, và so sánh giống với @prop:brc-hyperelliptic-genus.
:::

::: exercise exr:acrv-origin {level=2}
Cho $C$ là một đường bậc ba phẳng trơn. Với $P, Q \in C$, gọi $P \ast Q$ là giao điểm thứ ba trên đường thẳng đi qua $P$ và $Q$ (tiếp tuyến nếu $P = Q$). Cho $O \in C$ là một điểm bất kỳ.

1. Chứng minh rằng $P + Q = O \ast (P \ast Q)$ là phép cộng mà $A$ chuyển từ $\mathbb{C}/\Lambda$ sang $C$, trong đó $A$ có điểm gốc $O$.
2. Chứng minh rằng đường thẳng đi qua hai điểm uốn khác nhau cắt $C$ tại một điểm uốn thứ ba, khác cả hai điểm kia.
:::

::: exercise exr:acrv-prove-extension {level=3}
Hãy chứng minh @thm:acrv-finite-extension từ @lem:acrv-symmetric và @lem:acrv-values theo một cách khác.

1. Giả sử $w$ có $n$ giá trị hữu hạn khác nhau trên một thớ nằm trên $t_1 \in \mathbb{C}$. Chứng minh rằng phương trình @eq:acrv-characteristic của $w$ bất khả quy trên $\mathbb{C}(f)$, và $\mathbb{C}(f, w)$ có bậc $n$ trên $\mathbb{C}(f)$.
2. Cho $h \in \mathcal{M}(X)$. Chứng minh rằng có một thớ trên đó $w + c h$ có $n$ giá trị hữu hạn khác nhau với mọi $c \in \mathbb{C}$ trừ hữu hạn giá trị, và $\mathbb{C}(f, w, h)$ là một mở rộng hữu hạn của $\mathbb{C}(f)$.
3. Kết luận bằng phần tử nguyên thủy của mở rộng này: bạn có thể dùng sự kiện rằng mở rộng được sinh bởi $w + c h$ với mọi $c \in \mathbb{C}$ trừ hữu hạn giá trị.
:::

::: exercise exr:acrv-prove-embedding {level=3}
Hãy chứng minh trực tiếp @thm:acrv-very-ample. Cho $\deg D \geq 2g + 1$.

1. Tính $l(D - p)$ và $l(D - p - q)$ từ @thm:rroc-riemann-roch.
2. Chứng minh rằng $\varphi_D$ đơn ánh và đạo hàm của nó khác $0$ tại mọi điểm.
:::

::: exercise exr:acrv-prove-canonical {level=3}
Cho $X$ có giống $g \geq 2$. Hãy chứng minh @thm:acrv-canonical bằng các vi phân. Giả sử mọi $\omega \in \Omega(X)$ có một không điểm tại $p$ cũng có một không điểm tại $q$ (một không điểm kép tại $p$ nếu $p = q$), và hãy tìm một hàm bậc $2$. Sau đó chứng minh chiều ngược lại.
:::

::: exercise exr:acrv-genus-three-quartic {level=3}
Cho $X$ có giống $3$, và giả sử nó không siêu eliptic. Cho $\omega_1, \omega_2, \omega_3$ là một cơ sở của $\Omega(X)$, với $x = \omega_1/\omega_3$ và $y = \omega_2/\omega_3$. Bài tập này là một chứng minh của @prop:acrv-genus-three bằng cách đếm.

1. Chứng minh rằng $15$ đơn thức bậc $4$ theo $x, y, 1$ nằm trong $L(4K)$ với $K = \operatorname{div} \omega_3$, và chúng thỏa một hệ thức tuyến tính $F(x, y, 1) = 0$ với $F$ có bậc $4$.
2. Chứng minh rằng không có đa thức thuần nhất khác không nào bậc nhỏ hơn $4$ triệt tiêu tại $(x, y, 1)$. Hãy dùng sự kiện rằng một đường thẳng tổng quát cắt đường cong chính tắc tại $4$ điểm khác nhau.
3. Suy ra rằng $F$ bất khả quy, và đường cong chính tắc là $F = 0$.
:::

::: exercise exr:acrv-noether {level=4 source=noether1880}
Cho $X$ là một mặt giống $g \geq 3$ không siêu eliptic. Định lý Noether nói rằng với mỗi $k \geq 1$, các tích của $k$ vi phân chỉnh hình sinh ra không gian $L(kK) \, \omega^k$ gồm các vi phân chỉnh hình cấp $k$, trong đó $K = \operatorname{div} \omega$.

1. Kiểm tra trường hợp $g = 3$, $k = 2$.
2. Cho $g = 4$. Chứng minh rằng đường cong chính tắc $C \subset \mathbb{P}^3$ có bậc $6$ và nằm trên một mặt bậc hai bất khả quy $Q = 0$. Chứng minh thêm rằng có một dạng bậc ba triệt tiêu trên $C$ mà không phải là một bội của $Q$.
3. Dùng định lý Noether để tìm số các mặt bậc hai độc lập đi qua đường cong chính tắc với mỗi $g \geq 3$.
:::

::: exercise exr:acrv-chow {level=4 source=chow1949}
Ta gọi một tập đóng $A \subseteq \mathbb{P}^n$ là giải tích nếu mỗi điểm của $A$ có một lân cận trong đó $A$ là tập các không điểm chung của hữu hạn hàm chỉnh hình.

1. Chứng minh định lý Chow cho $n = 1$: $A$ là một tập hữu hạn (có thể rỗng) hoặc là $\mathbb{P}^1$.
2. Cho $A \subset \mathbb{P}^n$ là ảnh của một phép nhúng của một mặt Riemann compact. Kết quả nào của chương này là định lý Chow cho $A$?
3. Chứng minh rằng không có đa thức khác không nào triệt tiêu trên đồ thị $w = e^z$ trong $\mathbb{C}^2$. Tập các điểm $(z : e^z : 1)$ trong $\mathbb{P}^2$ vi phạm điều kiện nào của định lý Chow?
:::

::: exercise exr:acrv-compute {level=2 compute=true}
Hãy dùng hàm `Relations` của gói `curves`.

1. Với $\wp$ và $\wp'$, trong đó $G_4 = \frac{1}{15}$ và $G_6 = 0$, lấy $N = 6$. Với $x$ và $y$ trên $y^2 = x^5 - 1$, lấy $N = 10$. So sánh với phần văn bản.
2. Với $x$ và $y$, lấy $N = 12$. Có bao nhiêu đơn thức và bao nhiêu hệ thức độc lập? Hãy giải thích con số thứ hai.
3. Tìm hệ thức giữa $\wp$ và $\wp''$ với các số của phần 1.
:::

::: exercise exr:acrv-lean {level=2 lean=true}
Hãy chứng minh trong Lean các phép tính giống cho một đường bậc bốn phẳng trơn và cho bao đóng của $y^2 = x^5 - 1$.

```lean
import Mathlib.Tactic.NormNum

example : (4 - 1) * (4 - 2) / 2 = 3 ∧ (5 - 1) * (5 - 2) / 2 - 4 = 2 := by
  sorry
```
:::
