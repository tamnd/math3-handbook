---
title: "Định lý giá trị trung bình Siegel"
source: content/G12-lie-groups/12-lattices/06-mahl-mean-value.md
source_hash: "19174cd9"
translator: agent
reviewed_by: ""
---

Ta trở lại câu hỏi của phần mở đầu. Phân phối $\lambda_1$ trên $X_n$ tồn tại theo @thm:mahl-finite-volume, và ta có thể tính với nó bằng cách trải ra.

::: theorem thm:mahl-siegel-formula (Định lý giá trị trung bình Siegel) {lean="none: not in Mathlib"}
Cho $n \ge 2$ và cho $f \ge 0$ là một hàm Borel trên $\mathbb{R}^n$. Khi đó
$$ \int_{X_n} \sum_{v \in \Lambda, \, v \ne 0} f(v) \, d\lambda_1(\Lambda) = \int_{\mathbb{R}^n} f(x) \, dx . $$ {#eq:mahl-siegel-formula}
Nếu tổng chỉ lấy trên các vectơ nguyên thủy của $\Lambda$ thì vế phải là $\frac{1}{\zeta(n)}\int f(x) \, dx$, trong đó $\zeta(n) = \sum_{m \ge 1} m^{-n}$.
:::

::: proof
Ta chứng minh định lý với $n = 2$. Chứng minh của Siegel cho mọi $n$ nằm trong [@siegel1945b]; xem thêm [@macbeathrogers1958].

Cho $G = SL(2, \mathbb{R})$, cho $\Gamma = SL(2, \mathbb{Z})$, và cho $U \subset \Gamma$ là nhóm các ma trận $u_m = \begin{pmatrix} 1 & m \\ 0 & 1 \end{pmatrix}$ với $m \in \mathbb{Z}$. Mọi vectơ nguyên thủy của $\mathbb{Z}^2$ là cột thứ nhất $\gamma e_1$ của một $\gamma \in \Gamma$ nào đó, và $\gamma e_1 = \gamma'e_1$ khi và chỉ khi $\gamma' \in \gamma U$.

Trong các tọa độ $g = kan$ với $x = n_{12}$, cho $\varphi(g) = f(ge_1)$ nếu $0 \le x < 1$, và $\varphi(g) = 0$ trong trường hợp còn lại. Ma trận $gu_m$ có cùng $k$ và $a$ như $g$, và có $x + m$ thay cho $x$. Vậy với mỗi $g$, đúng một trong các $gu_m$ có $0 \le x + m < 1$. Ta gom các phần tử của $\Gamma$ thành các lớp $\gamma U$ và được
$$ \sum_{\gamma \in \Gamma} \varphi(g\gamma) = \sum_{\gamma U \in \Gamma/U} \sum_{m \in \mathbb{Z}} \varphi(g\gamma u_m) = \sum_{\gamma U \in \Gamma/U} f(g\gamma e_1) = \sum_{v \in g\mathbb{Z}^2 \text{ nguyên thủy}} f(v) . $$ {#eq:mahl-primitive-sum}
Bây giờ áp dụng @eq:mahl-unfold cho $\varphi$ với độ đo @eq:mahl-hyperbolic. Ta có $ge_1 = a_1k_1$ với $a_1 = r$, $y = r^{-2}$ và $dy/y^2 = 2r \, dr$ sai khác hướng. Do đó
$$ \int_{G/\Gamma} \sum_{v \text{ nguyên thủy}} f(v) \, d\lambda = \int_K \int_0^\infty \int_0^1 f(rk_1) \, dx \, 2r \, dr \, dk = \frac1\pi \int_{\mathbb{R}^2} f(x) \, dx . $$ {#eq:mahl-polar}
Bước cuối là tích phân trong tọa độ cực, trong đó $dk = d\theta/2\pi$. Khối lượng toàn phần của $\lambda$ là $\frac\pi6$ theo @thm:mahl-modular. Ta chia cho nó và được thừa số $6/\pi^2$, tức là $1/\zeta(2)$ theo @prop:hilb-basel.

Mỗi $v \in \Lambda$ khác không là $mw$ với đúng một $m \ge 1$ và một $w$ nguyên thủy. Ta áp dụng kết quả cho $x \mapsto f(mx)$, có tích phân là $m^{-2}\int f$. Tổng theo $m$ cho $\frac{1}{\zeta(2)}\sum_m m^{-2}\int f = \int f$. Mọi số hạng đều $\ge 0$, nên theo @thm:fub-tonelli thứ tự của các tổng và các tích phân không quan trọng.
:::

Với $f = \mathbf{1}_B$, định lý nói đúng điều mà phần mở đầu đã hứa. Số trung bình các điểm khác không của dàn trong một tập Borel $B$ là thể tích của nó, với mọi hình dạng của $B$.

::: example ex:mahl-count-five (Diện tích năm)
Cho $B$ có diện tích $5$. Số trung bình các điểm khác không trong $B$ là $5$, và số trung bình các điểm nguyên thủy là $30/\pi^2 \approx 3.0396$. Một chương trình với phương pháp của Mục 12.9 lấy $20000$ dàn ngẫu nhiên và đếm trong ba miền có diện tích $5$ (@fig:mahl-count). Các trung bình thu được khớp với các giá trị này. Ba biểu đồ tần suất khác nhau, nên phân phối của số này phụ thuộc vào hình dạng của $B$. Với một miền có $B = -B$, các số này là chẵn.
:::

::: figure fig:mahl-count {fig=g12-mahl-count width=1.0}
Số điểm nguyên thủy của một dàn ngẫu nhiên trong ba miền có diện tích $5$, từ $20000$ dàn cho mỗi miền. Các phân phối khác nhau, nhưng trung bình là $30/\pi^2 \approx 3.04$ với cả ba (đường nét đứt).
:::

Định lý cũng cho độ đo của điểm nhọn, và ở đây ta biết chính xác phân phối.

::: example ex:mahl-short-probability (Vectơ ngắn xuất hiện thường xuyên đến mức nào?)
Cho $n = 2$ và $0 < r \le 1$, và cho $B$ là hình tròn mở bán kính $r$. Hai vectơ độc lập tuyến tính $v, w$ của một dàn có đối thể tích $1$ thỏa mãn $|v||w| \ge |\det(v, w)| \ge 1$. Vậy các vectơ nguyên thủy của $\Lambda$ trong $B$ là một cặp $\pm v$ hoặc không có vectơ nào. Số trung bình của chúng là $2\lambda_1(\ell < r)$, và
$$ \lambda_1(\ell < r) = \frac12 \cdot \frac{6}{\pi^2} \cdot \pi r^2 = \frac{3r^2}{\pi} \qquad (0 < r \le 1) . $$ {#eq:mahl-short}
Với $r = \frac12$, số này là $0.2387$, và với $r = 1$, nó là $0.9549$. Vậy chỉ $4.5\%$ của mọi dàn phẳng có $\ell \ge 1$. Với $r > 1$, công thức này sai, vì một dàn có thể có vài cặp trong $B$.
:::

::: pitfall pit:mahl-variance
Trung bình hữu hạn không kéo theo phương sai hữu hạn. Một dàn trong mặt phẳng với $\ell(\Lambda) = s$ có, khi $s$ nhỏ, khoảng $2/s$ điểm khác không trong hình tròn đơn vị, và tất cả đều là bội của một vectơ. Theo @eq:mahl-short, mật độ của $s$ là $6s/\pi$, và $\int_0 s^{-2} \cdot s \, ds$ phân kỳ. Vậy với $n = 2$, đối với số tất cả các điểm khác không, trung bình trên một mẫu hội tụ chậm. Số các điểm nguyên thủy trong một hình tròn không có vấn đề này.
:::

Định lý là một nguồn của các chứng minh tồn tại. Nếu $B$ có thể tích nhỏ hơn $1$ thì số trung bình các điểm khác không trong $B$ nhỏ hơn $1$, nên có một dàn không có điểm khác không nào trong $B$. @exr:mahl-density biến điều này thành một cận dưới cho mật độ của cách xếp cầu theo dàn tốt nhất trong $\mathbb{R}^n$.

::: check chk:mahl-mean-value
1. Tại sao @eq:mahl-siegel-formula loại trừ $v = 0$?
2. Chứng minh rằng định lý sai với $n = 1$. Bước nào của chứng minh không có bước tương tự?
3. Một miền có diện tích $1$ và $B = -B$. Chứng minh rằng có một dàn có đối thể tích $1$ không có điểm khác không nào trong $B$.
:::
