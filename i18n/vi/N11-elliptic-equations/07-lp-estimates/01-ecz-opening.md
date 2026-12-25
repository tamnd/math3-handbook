---
title: "Mọi đạo hàm cấp hai từ một đại lượng"
source: content/N11-elliptic-equations/07-lp-estimates/01-ecz-opening.md
source_hash: "d3e70504"
translator: agent
reviewed_by: ""
---

## Trung bình bình phương thì chính xác

Với $u \in C_c^\infty(\mathbb{R}^n)$, hai lần tích phân từng phần biến $\int \partial_{ij} u \, \partial_{ij} u \, dx$ thành $\int \partial_{ii} u \, \partial_{jj} u \, dx$. Lấy tổng theo $i$ và $j$, như trong @lem:ewk-hessian, ta được
$$ \int |D^2 u|^2 \, dx = \int (\Delta u)^2 \, dx . $$ {#eq:ecz-l2}
Ta tìm một hằng số $C$ chỉ phụ thuộc vào $n$ và $p$ với
$$ \lVert D^2 u \rVert_p \le C \, \lVert \Delta u \rVert_p \qquad \text{với mọi } u \in C_c^\infty(\mathbb{R}^n) . $$ {#eq:ecz-question}
Phép đổi thang không loại trừ điều này. Với $v(x) = u(\lambda x)$, cả hai vế nhận thừa số $\lambda^{2 - n/p}$ (@exr:ecz-scaling). Vậy câu hỏi không phải là về các hàm nhỏ hay lớn. Nó là về hình dạng của $u$.

## Bất đẳng thức sai ở cả hai đầu mút

@fig:ecz-opening cho thấy hàm quyết định trường hợp $p = \infty$. Theo @eq:esc-product-laplacian với $g = \log r$,
$$ \Delta (xy \log r) = \frac{4xy}{r^2} , \qquad \partial_{12} (xy \log r) = \log r + 1 - \frac{2x^2y^2}{r^4} . $$ {#eq:ecz-log}
Biểu thức thứ nhất có giá trị tuyệt đối không vượt quá $2$. Biểu thức thứ hai tiến tới $-\infty$. Với $p = 1$, nghiệm cơ bản $\Phi$ làm điều tương tự với các tích phân. Laplacian của nó là một khối lượng điểm, được tính là $1$, còn các đạo hàm cấp hai của nó có độ lớn $|x|^{-n}$, không khả tích tại $0$.

::: proposition prop:ecz-endpoint (Không có bất đẳng thức ở các đầu mút)
Với $p = 1$ và với $p = \infty$, không có hằng số $C$ nào thỏa mãn @eq:ecz-question. Chính xác hơn, cả hai thương $\lVert \partial_{12} u \rVert_\infty / \lVert \Delta u \rVert_\infty$ và $\lVert \partial_{12} u \rVert_1 / \lVert \Delta u \rVert_1$ đều không bị chặn trên $C_c^\infty(\mathbb{R}^n)$.
:::

::: proof
Trước hết xét $n = 2$. Lấy $\zeta \in C_c^\infty(B_1)$ với $\zeta = 1$ trên $B_{1/2}$, và lấy $\rho_\varepsilon$ là một nhân làm trơn chỉ phụ thuộc vào $|x|$ và bằng $0$ ngoài $B_\varepsilon$, $\varepsilon < \frac14$.

*$p = \infty$.* Đặt $v = \zeta \, xy \log r$. Hàm này thuộc lớp $C^1$ và trơn ngoài $0$, và các đạo hàm cấp hai của nó khả tích. Như trong chứng minh của @prop:esc-counterexample, chúng cũng là các đạo hàm yếu cấp hai. Theo @eq:ecz-log, $|\Delta v| \le M$ hầu khắp nơi. Các hàm $v_\varepsilon = v * \rho_\varepsilon$ thuộc $C_c^\infty(\mathbb{R}^2)$ với $|\Delta v_\varepsilon| = |(\Delta v) * \rho_\varepsilon| \le M$. Nhưng $\partial_{12} v_\varepsilon(0)$ là một trung bình của $\partial_{12} v$ trên $B_\varepsilon$ với trọng số $\rho_\varepsilon$, nên nó không vượt quá $1 + \log \varepsilon$.

*$p = 1$.* Đặt $\Phi_\varepsilon = \Phi * \rho_\varepsilon$. Khi đó $-\Delta \Phi_\varepsilon = \rho_\varepsilon$, và theo tính chất giá trị trung bình, $\Phi_\varepsilon = \Phi$ ngoài $B_\varepsilon$. Đặt $v_\varepsilon = \zeta \Phi_\varepsilon$. Laplacian của hàm này là $-\rho_\varepsilon$ trên $B_{1/2}$, và ngoài $B_{1/2}$ nó không phụ thuộc vào $\varepsilon$. Vậy $\lVert \Delta v_\varepsilon \rVert_1 \le 1 + C$. Vì $\Phi = -\frac{1}{2\pi} \log r$, ta có $\partial_{12} \Phi = \frac{xy}{\pi r^4}$, và
$$ \int_{B_{1/2} \setminus B_\varepsilon} |\partial_{12} \Phi| \, dx = \frac1\pi \int_0^{2\pi} |\cos\theta \sin\theta| \, d\theta \int_\varepsilon^{1/2} \frac{dr}{r} = \frac2\pi \log \frac{1}{2\varepsilon} . $$ {#eq:ecz-log-integral}
Đại lượng này tiến tới vô cực khi $\varepsilon \to 0$.

Với $n \ge 3$, cố định $\eta \in C_c^\infty(\mathbb{R}^{n-2})$, $\eta \ne 0$, và nhân $v_\varepsilon$ với $\eta(x_3, \dots, x_n)$. Laplacian có thêm số hạng $v_\varepsilon \, \Delta \eta$, và số hạng này bị chặn trong chuẩn của trường hợp đang xét.
:::

Hai thất bại này chỉ là một. Nếu $T$ là ánh xạ $\Delta u \mapsto \partial_{12} u$, thì $\int (Tf) g \, dx = \int f \, (Tg) \, dx$, và một cận cho $T$ trong $L^1$ sẽ là một cận trong $L^\infty$. Trong cả hai trường hợp, lôgarit đếm các thang: mỗi vành $2^{-k-1} < r < 2^{-k}$ đóng góp cùng một lượng, và có vô hạn vành.

Với $1 < p < \infty$, các vành không thể cộng dồn với nhau. Nhưng không ước lượng trực tiếp nào cho thấy điều đó: hàm $|x|^{-n}$ không khả tích cả ở gần $0$ lẫn ở vô cực, nên nếu lấy giá trị tuyệt đối bên trong $\int \partial_{ij} \Phi(x - y) \, f(y) \, dy$ thì ta mất tất cả. Chứng minh phải dùng dấu của $\partial_{ij} \Phi$. Kế hoạch của nó có ba bước.

1. *Một cận yếu cho $p = 1$.* Tập mà trên đó $|D^2 u| > t$ có độ đo không vượt quá $C \lVert \Delta u \rVert_1 / t$. Đây là điều mà @prop:ecz-endpoint còn để ngỏ.
2. *Nội suy.* Từ một cận yếu cho $p = 1$ và cận cho $p = 2$ ta được mọi $p$ nằm giữa.
3. *Đối ngẫu.* Từ cận cho $p$ ta được cận cho $p'$.

::: check chk:ecz-opening
1. Hãy tính $\partial_{11} (xy \log r)$ và $\partial_{22} (xy \log r)$. Chúng có bị chặn không?
2. Hãy kiểm tra công thức thứ nhất trong @eq:ecz-log, và tìm các điểm mà tại đó $|\Delta (xy \log r)| = 2$.
3. Với $u \in C_c^\infty(\mathbb{R}^2)$, hãy chứng tỏ $\lVert \partial_{12} u \rVert_2 \le \frac12 \lVert \Delta u \rVert_2$ từ @eq:ecz-l2.
4. Cận yếu của bước 1 có mâu thuẫn với @eq:ecz-log-integral không? Hãy xét tập mà trên đó $|\partial_{12} \Phi| > t$.
:::
