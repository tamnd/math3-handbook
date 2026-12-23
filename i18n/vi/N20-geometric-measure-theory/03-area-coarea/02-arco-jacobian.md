---
title: "Jacobi"
source: content/N20-geometric-measure-theory/03-area-coarea/02-arco-jacobian.md
source_hash: "43645119"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính $L$ từ $\mathbb{R}^n$ vào chính nó nhân độ đo của mỗi tập đo được với $|\det L|$ (@thm:cvar-linear). Nếu miền xác định và không gian đích có số chiều khác nhau thì $L$ không có định thức. Nhưng một trong hai tích $L^{\mathsf T} L$ và $L L^{\mathsf T}$ có cấp thích hợp.

::: definition def:arco-jacobian (Jacobi)
Cho $L \colon \mathbb{R}^m \to \mathbb{R}^N$ tuyến tính. *Jacobi* của nó là
$$ J_L = \sqrt{\det L^{\mathsf T} L} \quad \text{nếu } m \le N , \qquad J_L = \sqrt{\det L L^{\mathsf T}} \quad \text{nếu } m \ge N . $$ {#eq:arco-jacobian}
Cho $f$ là một ánh xạ Lipschitz từ một tập con mở của $\mathbb{R}^m$ vào $\mathbb{R}^N$. **Jacobi của một ánh xạ Lipschitz** là hàm $Jf(x) = J_{Df(x)}$ tại các điểm mà ở đó $f$ khả vi. Tại các điểm khác, ta đặt $Jf(x) = 0$.
:::

Cả hai ma trận đều đối xứng với các trị riêng $\ge 0$, nên các căn tồn tại. Với $m = N$, cả hai công thức cho $|\det L|$, tức là giá trị tuyệt đối của [[jacobian-determinant|định thức Jacobi]] nếu $L = Df(x)$. Theo định lý Rademacher (@thm:lipf-rademacher), các điểm có giá trị tùy tiện $0$ tạo thành một tập có độ đo $0$. Không tích phân nào trên một tập con của miền xác định nhìn thấy lựa chọn này. Hàm $Jf$ là một hàm Borel theo @lem:lipf-borel.

Đặt $p = \min(m, N)$. Nếu $f$ có hằng số $L$ thì các trị riêng của ma trận trong @eq:arco-jacobian cho $Df(x)$ không quá $|Df(x)|^2 \le L^2$. Vậy
$$ 0 \le Jf \le L^p . $$ {#eq:arco-jacobian-bound}
Ngoài ra, $J_L > 0$ khi và chỉ khi ánh xạ tuyến tính $L$ có hạng lớn nhất có thể là $p$.

## Bình phương của các định thức con

Cho $m \le N$. Công thức Cauchy-Binet (@cor:wedge-cauchy-binet) với $L^{\mathsf T}$ và $L$ cho
$$ J_L^2 = \sum_S (\det L_S)^2 , $$ {#eq:arco-minors}
trong đó $S$ chạy qua các tập con có $m$ phần tử của tập gồm $N$ hàng, và $L_S$ là ma trận vuông gồm các hàng này. Với $m \ge N$, điều tương tự đúng với các tập con có $N$ phần tử của tập các cột, vì $J_L = J_{L^{\mathsf T}}$.

::: example ex:arco-parallelogram (Ba bóng của một hình bình hành)
Cho $L(s, t) = s(1, 0, 1) + t(0, 2, 1)$. Ảnh của hình vuông đơn vị là hình bình hành có các cạnh $(1, 0, 1)$ và $(0, 2, 1)$ trong @fig:arco-jacobian. [[jacobian-matrix|Ma trận]] của $L$ và ma trận Gram của nó là
$$ L = \begin{pmatrix} 1 & 0 \\ 0 & 2 \\ 1 & 1 \end{pmatrix} , \qquad L^{\mathsf T} L = \begin{pmatrix} 2 & 1 \\ 1 & 5 \end{pmatrix} , \qquad J_L = \sqrt{10 - 1} = 3 . $$
Các định thức con ứng với các hàng $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$ là $2$, $1$ và $-2$, và $4 + 1 + 4 = 9$. Sai khác dấu, một định thức con là diện tích của hình chiếu của hình bình hành lên một mặt phẳng tọa độ. Vậy @eq:arco-minors là một định lý Pythagoras cho diện tích.
:::

::: figure fig:arco-jacobian {fig=n20-arco-jacobian width=0.95}
(a) Hình vuông đơn vị. (b) Ảnh của nó qua ánh xạ $L$ của @ex:arco-parallelogram, một hình bình hành có diện tích $J_L = 3$. Hình bình hành màu xám trên sàn là hình chiếu lên mặt phẳng của hai tọa độ đầu. Nó có diện tích $2$, một trong ba định thức con.
:::

Bốn trường hợp sau xuất hiện nhiều lần.

- *Đường cong*, $m = 1$: $Jf = |f'|$, tức là tốc độ.
- *Hàm số*, $N = 1$: $Jf = |Df|$, độ dài của gradient.
- *Đồ thị*: với $f(x) = (x, u(x))$ và $u \colon \mathbb{R}^m \to \mathbb{R}$, các định thức con là $1$ và, sai khác dấu, các đạo hàm riêng $\partial_i u$. Vậy $Jf = \sqrt{1 + |Du|^2}$.
- *Mặt trong không gian*, $m = 2$ và $N = 3$: $Jf = \sqrt{|a|^2 |b|^2 - (a \cdot b)^2}$ với $a = \partial_s f$ và $b = \partial_t f$. Đây là độ dài của $a \times b$.

::: example ex:arco-plane-maps (Hai ánh xạ của mặt phẳng)
Với $f(r, \theta) = (r \cos \theta, r \sin \theta)$ và $r > 0$, các cột của $Df$ trực giao, có độ dài $1$ và $r$. Vậy $Jf = r$.

Với $f(z) = z^2$, đạo hàm tại $z$ là phép nhân với $2z$, tức là một phép quay và một phép giãn với nhân tử $2|z|$. Vậy $Jf(z) = 4|z|^2$. Trên hình tròn đơn vị, ta có
$$ \int_D Jf = \int_0^{2\pi} \! \int_0^1 4 r^2 \cdot r \, dr \, d\theta = 2 \pi . $$
Đây là hai lần diện tích của ảnh, như ta đã thấy trong @sec:arco-opening.
:::

## Jacobi đo ảnh

::: proposition prop:arco-linear (Ảnh qua một ánh xạ tuyến tính)
Cho $1 \le m \le N$ và cho $L \colon \mathbb{R}^m \to \mathbb{R}^N$ tuyến tính. Gọi $S$ là căn bậc hai dương của $L^{\mathsf T} L$. Khi đó $|Lv| = |Sv|$ với mọi $v$, và $J_L = \det S$. Với mọi tập $A \subset \mathbb{R}^m$, ta có
$$ \mathcal{H}^m(L(A)) = J_L \, |A| . $$ {#eq:arco-linear}
:::

::: proof
Căn bậc hai tồn tại theo @thm:spec-square-root, và $|Sv|^2 = \langle v, L^{\mathsf T} L v \rangle = |Lv|^2$. Vì $\det S \ge 0$ và $(\det S)^2 = \det L^{\mathsf T} L$, ta được $J_L = \det S$.

*Ánh xạ $L$ là đơn ánh.* Khi đó $S$ khả nghịch, và $|L S^{-1} w| = |w|$ với mọi $w \in \mathbb{R}^m$. Vậy $L S^{-1}$ là một phép đẳng cự tuyến tính từ $\mathbb{R}^m$ lên ảnh của $L$. Nó đưa $S(A)$ lên $L(A)$. Một phép đẳng cự không làm thay đổi độ đo Hausdorff (@prop:haus-lipschitz), nên $\mathcal{H}^m(L(A)) = \mathcal{H}^m(S(A)) = |S(A)|$ theo @thm:hcov-lebesgue. Với $A$ đo được, số này bằng $\det S \, |A|$ theo @thm:cvar-linear. Với một tập khác bất kỳ, độ đo ngoài là cận dưới đúng của $|U|$ trên các tập mở $U \supset A$. Các tập mở chứa $S(A)$ chính là các tập $S(U)$. Vậy công thức đúng với mọi $A$.

*Ánh xạ $L$ không là đơn ánh.* Khi đó $J_L = 0$, và $L(A)$ nằm trong một không gian con tuyến tính có số chiều $m - 1$. Không gian này là một bản sao đẳng cự của $\mathbb{R}^{m-1}$, là hợp của một số đếm được các tập có độ đo $\mathcal{H}^{m-1}$ hữu hạn. Theo @thm:haus-jump, độ đo $\mathcal{H}^m$ của nó bằng $0$.
:::

Căn bậc hai $S$ giải thích tên của $J_L$. Ảnh của hình cầu đơn vị qua $L$ là một ellipsoid, và độ dài các nửa trục của nó là các trị riêng của căn này. Các trị riêng đó là các [[singular-value|giá trị kỳ dị]] của $L$, và $J_L$ là tích của chúng.

Với $m \ge N$, Jacobi so sánh các đại lượng khác. Gọi $\ker L$ là hạt nhân của một ánh xạ tuyến tính $L$ từ $\mathbb{R}^n$ lên $\mathbb{R}^k$. Trên phần bù trực giao của $\ker L$, ánh xạ $L$ là một song ánh lên $\mathbb{R}^k$, và $J_L$ là nhân tử mà nó nhân vào thể tích theo số chiều $k$. Ta chứng minh điều này trong @lem:arco-split.

::: check chk:arco-jacobian
1. Với một ánh xạ tuyến tính $L \colon \mathbb{R}^2 \to \mathbb{R}^3$ có hạng $1$, $J_L$ bằng bao nhiêu? Còn $\mathcal{H}^2(L(\mathbb{R}^2))$ bằng bao nhiêu?
2. Cho $L \colon \mathbb{R}^3 \to \mathbb{R}$, $L(x) = a \cdot x$. Tính $J_L$ từ @eq:arco-jacobian và từ các định thức con.
3. Số $J_L$ thay đổi thế nào nếu bạn nhân $L \colon \mathbb{R}^m \to \mathbb{R}^N$ với một số $c > 0$?
:::
