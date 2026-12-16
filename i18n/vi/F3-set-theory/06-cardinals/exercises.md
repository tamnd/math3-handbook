---
title: Bài tập
source: content/F3-set-theory/06-cardinals/exercises.md
source_hash: "0cca03e8"
translator: agent
reviewed_by: ""
---

::: exercise exr:crd-compute {level=1}
Tính mỗi bản số.

1. $5 + 7$, $5 \cdot 7$, $2^5$ và $5^2$
2. $\aleph_0 + 5$, $\aleph_0 \cdot 5$, $5^{\aleph_0}$ và $\aleph_0^5$
3. $\aleph_1 + \aleph_3$, $\aleph_1 \cdot \aleph_3$ và $\aleph_\omega + \aleph_2$
4. $0^0$, $0^{\aleph_0}$ và $1^{\aleph_1}$
:::

::: exercise exr:crd-familiar-sizes {level=1}
Tìm bản số của mỗi tập: $\mathbb{Z}$; $\mathbb{Q} \times \mathbb{Q}$; tập các tập con hữu hạn của $\omega$; $\mathbb{R} \setminus \mathbb{Q}$; khoảng $[0, 1]$; tập ${}^{\omega}\omega$ các dãy số tự nhiên; $\mathcal{P}(\mathbb{Q})$.
:::

::: exercise exr:crd-which-cardinals {level=1}
Những số thứ tự nào sau đây là bản số? Với mỗi số không phải, hãy cho bản số của nó.

$0$, $1$, $100$, $\omega$, $\omega + 1$, $\omega \cdot \omega$, $\omega^\omega$, $\varepsilon_0$, $\omega_1$, $\omega_1 + \omega$, $\omega_1 \cdot 2$, $\omega_2$, $\omega_\omega$.
:::

::: exercise exr:crd-ordinal-or-cardinal {level=1}
Với mỗi cặp, tính số thứ tự của Chương 5 và bản số của chương này.

1. $\omega + \omega$ và $\aleph_0 + \aleph_0$
2. $1 + \omega$, $\omega + 1$, và $1 + \aleph_0$, $\aleph_0 + 1$
3. $\omega \cdot 2$, $2 \cdot \omega$, và $\aleph_0 \cdot 2$, $2 \cdot \aleph_0$
4. $2^\omega$ và $2^{\aleph_0}$
:::

::: exercise exr:crd-double {level=2}
Cho $\kappa$ là một bản số vô hạn. Dùng $\kappa \cdot \kappa = \kappa$, chứ không dùng @prop:crd-max, để chứng minh rằng $\kappa + \kappa = \kappa$. Sau đó chứng tỏ rằng mỗi tập có lực lượng $\kappa$ là hợp của hai tập rời nhau có lực lượng $\kappa$.
:::

::: exercise exr:crd-aleph-zero-n {level=2}
Chứng minh rằng $\aleph_0^n = \aleph_0$ với mỗi số tự nhiên $n \ge 1$, bằng quy nạp trên $n$, với hàm ghép cặp của Cantor và không dùng @thm:crd-hessenberg. Cho một song ánh tường minh từ $\omega \times \omega \times \omega$ lên $\omega$.
:::

::: exercise exr:crd-plane {level=2}
Chứng minh rằng $|\mathbb{R} \times \mathbb{R}| = |\mathbb{R}|$ theo hai cách.

1. Bằng @prop:crd-continuum và các luật của @prop:crd-power-laws.
2. Bằng một song ánh tường minh từ $\mathcal{P}(\omega) \times \mathcal{P}(\omega)$ lên $\mathcal{P}(\omega)$.
:::

::: exercise exr:crd-power-laws {level=2}
1. Viết ra song ánh của phần 3 của @prop:crd-power-laws, và chứng minh rằng nó là một song ánh.
2. Chứng tỏ rằng phần 4 sai với $\kappa = \lambda = \kappa' = 0$ và $\lambda' = 1$.
3. Chứng tỏ rằng $(\kappa^\lambda)^\mu$ và $\kappa^{(\lambda^\mu)}$ có thể khác nhau, với các bản số hữu hạn.
:::

::: exercise exr:crd-pairings {level=2 compute=true}
Dùng gói `examples/F3/pairing`, hoặc tính bằng tay.

1. Tìm vị trí của $(7, 3)$ và của $(3, 7)$ trong cách liệt kê của Cantor và trong thứ tự chính tắc.
2. Tìm các cặp ở vị trí $100$ và $1000$ trong mỗi thứ tự.
3. Những cặp $(x, y)$ nào với $x, y \le 4$ có cùng vị trí trong cả hai thứ tự?
:::

::: exercise exr:crd-hartogs-bound {level=3}
Cho $A$ là một tập. Không dùng tiên đề chọn, hãy cho một đơn ánh từ $h(A)$ vào $\mathcal{P}(\mathcal{P}(A \times A))$. Gợi ý: gửi $\alpha$ tới tập các thứ tự tốt $R \subseteq A \times A$ có kiểu $\alpha$.
:::

::: exercise exr:crd-omega-one-square {level=3}
1. Chứng tỏ trực tiếp rằng thứ tự chính tắc trên $\omega_1 \times \omega_1$ có kiểu $\omega_1$: mỗi cặp có đếm được phần tử đứng trước.
2. Chứng tỏ rằng tích số thứ tự $\omega_1 \cdot \omega_1$ của Chương 5 lớn hơn $\omega_1$, và bản số của nó là $\aleph_1$.
:::

::: exercise exr:crd-monotone {level=3}
Chứng minh rằng tập các hàm không giảm từ $\mathbb{R}$ vào $\mathbb{R}$ có lực lượng $\mathfrak{c}$. Dùng sự kiện rằng một hàm như vậy có nhiều nhất đếm được điểm gián đoạn, và rằng nó được xác định bởi các giá trị của nó trên $\mathbb{Q}$ và tại các điểm đó.
:::

::: exercise exr:crd-countable-subsets {level=3}
1. Chứng minh rằng $\mathbb{R}$ có đúng $\mathfrak{c}$ tập con đếm được.
2. Chứng minh rằng $\omega_1$ có đúng $2^{\aleph_0}$ tập con đếm được.
:::

::: exercise exr:crd-aleph-omega-power {level=3}
Chứng minh rằng $\aleph_\omega^{\aleph_0} > \aleph_\omega$ bằng một lập luận đường chéo. Giả sử $(g_\xi)_{\xi < \omega_\omega}$ liệt kê các hàm từ $\omega$ vào $\omega_\omega$. Dựng một hàm $h$ từ $\omega$ vào $\omega_\omega$ sao cho $h(n)$ khác $g_\xi(n)$ với mỗi $\xi < \omega_n$.
:::

::: exercise exr:crd-aleph-fixed-point {level=3}
Đặt $\kappa_0 = \omega$, $\kappa_{n + 1} = \omega_{\kappa_n}$, và $\kappa = \sup_n \kappa_n$.

1. Chứng minh rằng $\aleph_\kappa = \kappa$.
2. Chứng minh rằng $\kappa$ là bản số nhỏ nhất với $\aleph_\kappa = \kappa$.
3. Chứng tỏ rằng một tập có lực lượng $\kappa$ là hợp của đếm được tập có lực lượng nhỏ hơn.
:::

::: exercise exr:crd-hessenberg-paper {level=4 source=hessenberg1906}
Đọc phần trong *Grundbegriffe der Mengenlehre* của Hessenberg [@hessenberg1906] bàn về tích của một aleph với chính nó. Hessenberg chứng minh $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$ như thế nào? Ông dùng thứ tự nào trên các cặp, và nó so với thứ tự chính tắc của @def:crd-canonical-order và chứng minh của @thm:crd-hessenberg ra sao?
:::

::: exercise exr:crd-hartogs-paper {level=4 source=hartogs1915}
Đọc bài báo năm 1915 của Hartogs [@hartogs1915]. Hartogs không có các số thứ tự von Neumann lẫn tiên đề thay thế. Ông dựng một tập được sắp thứ tự tốt không đơn ánh vào một tập cho trước như thế nào? Sau đó chứng minh kết quả thứ hai của ông: nếu hai tập bất kỳ so sánh được theo $\preceq$, thì mỗi tập có một thứ tự tốt. Dùng @thm:crd-hartogs.
:::

::: exercise exr:crd-cantor-1878 {level=4 source=cantor1878}
Đọc bài báo năm 1878 của Cantor [@cantor1878]. Bài báo chứng tỏ rằng một hình vuông và một đoạn thẳng có cùng lực lượng như thế nào? Một chứng minh xen kẽ các chữ số của hai số thực phải xử lý các số thực có hai khai triển. Bài báo xử lý điều này như thế nào? So sánh kết quả của nó với @prop:crd-continuum và @exr:crd-plane.
:::
