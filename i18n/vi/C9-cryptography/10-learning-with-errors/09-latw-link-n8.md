---
title: "Công thức Poisson"
source: content/C9-cryptography/10-learning-with-errors/09-latw-link-n8.md
source_hash: "6656cf7a"
translator: agent
reviewed_by: ""
---

## Công thức Poisson của N8 {#sec:latw-link-poisson link=N8}

Mục này nối chương với N8, và phần còn lại của sách không phụ thuộc vào mục này. Mục 10.7 đã phát biểu @eq:latw-poisson mà không chứng minh. N8 chứng minh công thức tổng Poisson, trước hết trên đường thẳng và sau đó cho một dàn trong $\mathbb{R}^n$ (@thm:psum-lattice). Ở đây ta suy ra @eq:latw-poisson từ công thức đó.

N8 viết một dàn dưới dạng $A\mathbb{Z}^n$, tập các tổ hợp nguyên của các cột của một ma trận $A$, và viết thể tích của dàn là $\operatorname{vol}(L) = \lvert \det A \rvert$. Chương này dùng các hàng của $B$, nên $A = B^{\mathsf T}$ và $\operatorname{vol}(L) = \det L$. [[dual-lattice|Dàn đối ngẫu]] của @def:psum-lattice-dual là cùng một tập với $L^*$ của @def:latw-dual, và cơ sở $A^{-\mathsf T}$ của nó trong N8 có các cột $d_1, \ldots, d_n$, chính là các hàng của $D = (B^{-1})^{\mathsf T}$. N8 dùng biến đổi Fourier $\hat f(\xi) = \int f(x)\, e^{-2\pi i \langle x, \xi \rangle}\, dx$.

::: proof (Chứng minh của @prop:latw-poisson)
Cho $f = \rho_s$, tức là $f(y) = e^{-\pi \delta \lvert y \rvert^2}$ với $\delta = 1/s^2$. Theo phần 2 của @thm:ftr-gaussian,
$$ \hat f(\xi) = \delta^{-n/2} e^{-\pi \lvert \xi \rvert^2/\delta} = s^n e^{-\pi s^2 \lvert \xi \rvert^2} = s^n \rho_{1/s}(\xi) . $$
Hàm Gauss thuộc không gian Schwartz, nên @thm:psum-lattice áp dụng được cho nó. Tại điểm $x$, định lý cho
$$ \rho_s(L + x) = \sum_{v \in L} f(x + v) = \frac{1}{\det L} \sum_{w \in L^*} s^n \rho_{1/s}(w)\, e^{2\pi i \langle w, x \rangle} , $$
và đó là @eq:latw-poisson.
:::

Với $n = 1$, $L = \mathbb{Z}$ và $x = 0$, công thức là luật biến đổi của hàm theta (@thm:psum-theta), mà Mục 10.7 đã dùng để kiểm tra. Trường hợp tổng quát thêm vào hai điều: một dàn thay cho $\mathbb{Z}$, kéo theo dàn đối ngẫu và thừa số $1/\det L$, và một phép dịch $x$, kéo theo các sóng $e^{2\pi i \langle w, x \rangle}$.

Công thức cho một sự kiện mà Mục 10.7 không cần, nhưng các công trình về phân phối Gauss rời rạc thường dùng: một lớp kề không bao giờ có khối lượng Gauss lớn hơn chính dàn. Tại $x = 0$, mọi số hạng ở vế phải của @eq:latw-poisson đều dương. Tại mọi $x$ khác, các số hạng đó được nhân với các số có giá trị tuyệt đối không vượt quá $1$. Vậy
$$ \rho_s(L + x) \le \rho_s(L) \qquad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:latw-coset-max}

::: example ex:latw-poisson-running (Hai vế với dàn xuyên suốt)
Lấy dàn xuyên suốt $L$, với $\det L = 11$, và cơ sở đối ngẫu $(1, 0)$, $\frac{1}{11}(-3, 1)$. Ta tính tổng hai vế của @eq:latw-poisson trên các điểm có các hệ số với giá trị tuyệt đối không vượt quá $60$.

| $s$ | $x$ | $\rho_s(L + x)$ | $s^2/11$ |
| --- | --- | --- | --- |
| $3$ | $(0, 0)$ | $1.087733$ | $0.818182$ |
| $3$ | $(\frac12, \frac12)$ | $0.981937$ | $0.818182$ |
| $7.5$ | $(0, 0)$ | $5.113641$ | $5.113636$ |
| $7.5$ | $(\frac12, \frac12)$ | $5.113640$ | $5.113636$ |

Hai vế trùng nhau đến $15$ chữ số ở mỗi hàng. Với $s = 3$, tổng đối ngẫu cách xa số hạng $w = 0$ của nó, và hai lớp kề có khối lượng khác nhau. Với $s = 7.5$, hơi lớn hơn $\eta_{2^{-20}}(L) = 7.4908$ của @ex:latw-smoothing, cả hai khối lượng sai khác $s^2/11$ không quá một thừa số $1 \pm 2^{-20}$, như @lem:latw-smoothing (a) khẳng định. Ở mỗi hàng, lớp kề $(\frac12, \frac12) + L$ có khối lượng nhỏ hơn $L$, như @eq:latw-coset-max khẳng định.
:::

Bước lượng tử của Mục 10.8 dùng cùng cặp hàm Gauss này. Theo @eq:latw-poisson với vai trò của $L$ và $L^*$ đổi cho nhau, một hàm Gauss tuần hoàn trên $L^*$ có độ rộng $d$ có các hệ số Fourier tạo thành một hàm Gauss trên $L$ có độ rộng $1/d$. Biến đổi Fourier lượng tử tính các hệ số này thay cho một tổng cổ điển.

::: check chk:latw-link-n8
1. Viết @eq:latw-poisson với $L = 2\mathbb{Z}$, $s = 1$ và $x = 0$. Tổng nào trên $\frac12 \mathbb{Z}$ xuất hiện ở vế phải?
2. Vì sao @eq:latw-coset-max cần hàm Gauss, chứ không đúng với mọi hàm $f$ mà @thm:psum-lattice áp dụng được?
3. Trong @ex:latw-poisson-running, tìm $\rho_3(L)$ từ vế đối ngẫu: tổng $\sum_{w \in L^*} \rho_{1/3}(w)$ bằng bao nhiêu?
:::
