---
title: "Một tập mở bị chặn bất kỳ"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/05-psv-general.md
source_hash: "db79d1a7"
translator: agent
reviewed_by: ""
---

Với một tấm hình chữ L, hay một tấm có viền gồ ghề, không có công thức nào cho các hàm riêng. Bây giờ ta chứng minh rằng chúng tồn tại với mỗi tập mở bị chặn $U \subset \mathbb{R}^n$, $U \ne \varnothing$, mà không cần điều kiện nào về biên. Có hai câu hỏi phải trả lời trước. Ta tìm trong không gian nào, và “$u = 0$ trên $\partial U$” có nghĩa là gì khi biên gồ ghề?

## Không gian năng lượng

::: definition def:psv-energy (Không gian năng lượng)
**Không gian năng lượng** $V(U)$ là tập mọi $u \in L^2(U)$ sao cho có các hàm $v_j \in C_c^\infty(U)$ với $v_j \to u$ trong $L^2(U)$ và mỗi dãy $\partial_i v_j$, $1 \le i \le n$, hội tụ trong $L^2(U)$. Các giới hạn lập thành vectơ $\nabla u$. Với $u, v \in V(U)$, đặt $D(u, v) = \int_U \nabla u \cdot \nabla v \, dx$.
:::

::: lean def:psv-energy
:::

Vectơ $\nabla u$ không phụ thuộc vào dãy. Cho $F_i$ là giới hạn của $\partial_i v_j$, và cho $\psi \in C_c^\infty(U)$. Tích phân từng phần cho $v_j$ và chuyển qua giới hạn $j \to \infty$, điều được phép nhờ bất đẳng thức Cauchy-Schwarz, cho
$$ \int_U F_i \, \psi \, dx = -\int_U u \, \partial_i \psi \, dx . $$ {#eq:psv-gradient}
Vế phải chỉ chứa $u$, và các hàm thử trù mật trong $L^2(U)$ (@thm:lcvx-mollifier-density). Vậy $u$ xác định $F_i$.

Các hàm của $V(U)$ là giới hạn của những hàm triệt tiêu gần $\partial U$. Đó là nghĩa mà ta gán cho giá trị $0$ trên biên. Nghĩa này không cần giá trị tại bất kỳ điểm biên riêng lẻ nào. N11 nghiên cứu không gian này dưới tên $H_0^1(U)$.

::: proposition prop:psv-poincare (Bất đẳng thức Poincaré với giá trị biên bằng không) {lean="none: Mathlib has no Poincare inequality for functions with zero boundary values"}
Cho $U$ nằm giữa hai mặt phẳng song song cách nhau một khoảng $d$. Khi đó
$$ \int_U u^2 \, dx \le \Big( \frac d\pi \Big)^2 D(u, u) \qquad \text{với mọi } u \in V(U) , $$ {#eq:psv-poincare}
và $V(U)$ với tích trong $D$ là một không gian Hilbert.
:::

Đây là **bất đẳng thức Poincaré với giá trị biên bằng không**, và @exr:psv-poincare yêu cầu chứng minh nó. Một hàm bằng $0$ trên biên không thể lớn nếu gradient của nó không lớn.

::: definition def:psv-eigenvalue (Trị riêng Dirichlet)
Một số $\lambda$ là một **trị riêng Dirichlet** của $U$ nếu có một $u \in V(U)$, $u \ne 0$, với
$$ D(u, v) = \lambda \int_U u v \, dx \qquad \text{với mọi } v \in V(U) . $$ {#eq:psv-weak-eigen}
Một $u$ như vậy là một hàm riêng ứng với $\lambda$.
:::

::: lean def:psv-eigenvalue
:::

Chọn $v = u$ ta được $\lambda > 0$. Nếu $u$ và $v$ là các hàm riêng ứng với $\lambda \ne \mu$ thì $\lambda \langle u, v \rangle = D(u, v) = \mu \langle u, v \rangle$, nên chúng trực giao trong $L^2(U)$.

::: proposition prop:psv-classical (Các hàm riêng cổ điển) {lean="none: needs the Green identity on a bounded domain and elliptic regularity, which Mathlib does not have"}
Cho $u$ liên tục trên $\overline U$ và thuộc lớp $C^2$ trong $U$, với $u = 0$ trên $\partial U$ và $\int_U |\nabla u|^2 \, dx < \infty$. Khi đó $u \in V(U)$, với gradient thông thường. Nếu thêm nữa $-\Delta u = \lambda u$ trong $U$ và $u \ne 0$ thì $u$ là một hàm riêng ứng với trị riêng Dirichlet $\lambda$.
:::

::: proof
Lấy $\eta \in C^\infty(\mathbb{R})$ với $\eta(s) = 0$ khi $|s| \le 1$ và $\eta(s) = s$ khi $|s| \ge 2$, và đặt $u_\varepsilon = \varepsilon \eta(u/\varepsilon)$. Hàm này bằng $0$ ngoài tập compact $\{ |u| \ge \varepsilon \} \subset U$, và $u_\varepsilon \to u$ đều. Gradient $\eta'(u/\varepsilon) \nabla u$ của nó không vượt quá $C |\nabla u|$ và tiến tới $\nabla u$ tại những nơi $u \ne 0$. Gần một điểm có $u = 0$ và $\nabla u \ne 0$, tập $\{ u = 0 \}$ là một đồ thị, do đó là một tập có độ đo không. Vậy $\nabla u_\varepsilon \to \nabla u$ hầu khắp nơi, và theo định lý hội tụ bị trội thì cũng hội tụ trong $L^2(U)$. Các bản làm trơn của $u_\varepsilon$ là các hàm thử, và chúng hội tụ đều về $u_\varepsilon$ cùng với các gradient của chúng. Do đó $u \in V(U)$.

Với $v \in C_c^\infty(U)$, tích phân từng phần cho $D(u, v) = -\int_U \Delta u \, v \, dx = \lambda \langle u, v \rangle$. Cả hai đầu của đẳng thức đều liên tục theo $v$ đối với chuẩn của $V(U)$, nên đẳng thức đúng với mọi $v \in V(U)$.
:::

Vậy các tích của sin trong @prop:psv-rectangle và các tích trong @thm:psv-disc là hàm riêng theo nghĩa mới. Mỗi hệ trong hai hệ này đều đầy đủ, và một hàm riêng ứng với một $\lambda$ khác sẽ trực giao với toàn bộ hệ đó. Vậy các danh sách cho hộp và cho hình tròn là các danh sách đầy đủ.

## Sự tồn tại

::: theorem thm:psv-eigenfunctions (Các hàm riêng của một tập mở bị chặn) {lean="none: Mathlib has no Sobolev space H^1_0 of a bounded open set and no Rellich compactness theorem"}
Cho $U \subset \mathbb{R}^n$ bị chặn, mở và khác rỗng.

1. Các trị riêng Dirichlet lập thành một dãy $0 < \lambda_1 \le \lambda_2 \le \cdots$ với $\lambda_k \to \infty$, trong đó mỗi trị riêng xuất hiện số lần bằng số chiều hữu hạn của không gian riêng của nó. Có các hàm riêng $\varphi_k$ ứng với $\lambda_k$ lập thành một hệ trực chuẩn đầy đủ của $L^2(U)$.
2. Sau khi sửa trên một tập có độ đo không, mỗi $\varphi_k$ thuộc lớp $C^\infty$ trong $U$, và $-\Delta \varphi_k = \lambda_k \varphi_k$ ở đó.
3. Cho $u = \sum c_k \varphi_k \in L^2(U)$. Khi đó $u \in V(U)$ khi và chỉ khi $\sum \lambda_k c_k^2 < \infty$. Trong trường hợp này $D(u, u) = \sum \lambda_k c_k^2$, và chuỗi cũng hội tụ về $u$ trong $V(U)$.
:::

Kế hoạch gồm bốn bước.

1. Giải $-\Delta u = f$ trong $V(U)$ bằng định lý Riesz-Fréchet. Điều này cho một toán tử $G$ với $u = Gf$.
2. Các tập bị chặn của $V(U)$ có bao đóng compact trong $L^2(U)$. Vậy $G$ compact, và định lý phổ cho phần 1.
3. Theo bổ đề Weyl, hàm $e^{\sqrt\lambda s} u(x)$ điều hòa trong $U \times \mathbb{R}$. Điều này cho phần 2.
4. So sánh hai tích trong để có phần 3.

::: proof
*Bước 1.* Cho $f \in L^2(U)$. Theo @eq:psv-poincare, ánh xạ $v \mapsto \langle f, v \rangle$ là một phiếm hàm bị chặn trên không gian Hilbert $V(U)$. Vậy theo @thm:hilb-riesz-frechet có đúng một $Gf \in V(U)$ với
$$ D(Gf, v) = \langle f, v \rangle \qquad \text{với mọi } v \in V(U) . $$ {#eq:psv-green-operator}
Với $v = Gf$ ta được $D(Gf, Gf) \le \lVert f \rVert \lVert Gf \rVert \le \frac d\pi \lVert f \rVert D(Gf, Gf)^{1/2}$. Vậy $G$ bị chặn từ $L^2(U)$ vào $V(U)$. Vì $\langle f, Gh \rangle = D(Gf, Gh)$ nên $G$ tự liên hợp trên $L^2(U)$. Nếu $Gf = 0$ thì $f$ trực giao với mọi hàm thử, nên $f = 0$.

*Bước 2.* Ta chứng minh rằng $\mathcal{F} = \{ v \in V(U) : D(v, v) \le 1 \}$ có bao đóng compact trong $L^2(U)$. Thác triển các phần tử của nó bằng $0$ lên $\mathbb{R}^n$. Ta kiểm tra ba điều kiện của @thm:lsp-kolmogorov-riesz với $p = 2$.

- Họ $\mathcal{F}$ bị chặn trong $L^2(\mathbb{R}^n)$, theo @eq:psv-poincare.
- Với một hàm thử $v$ và $h \in \mathbb{R}^n$, ta có $v(x + h) - v(x) = \int_0^1 h \cdot \nabla v(x + th) \, dt$. Bất đẳng thức Cauchy-Schwarz và định lý Fubini cho $\int |v(x + h) - v(x)|^2 dx \le |h|^2 D(v, v)$. Qua giới hạn, điều này đúng với mọi $v \in V(U)$. Vậy các phép tịnh tiến gần nhau một cách đều.
- Các phần đuôi bằng $0$ ngoài một hình cầu chứa $U$.

Vậy $G$ là một toán tử compact trên $L^2(U)$. Nó là đơn ánh, và theo @thm:cst-spectral nó có một hệ trực chuẩn đầy đủ gồm các vectơ riêng $\varphi_k$ với $G\varphi_k = \mu_k \varphi_k$. Không gian $L^2(U)$ có số chiều vô hạn, nên dãy này vô hạn, và $\mu_k \to 0$. Theo @eq:psv-green-operator, $Gu = \mu u$ với $\mu \ne 0$ có nghĩa là $D(u, v) = \frac1\mu \langle u, v \rangle$ với mọi $v$. Vậy các trị riêng Dirichlet là các số $\lambda_k = \frac{1}{\mu_k} > 0$, với cùng các không gian riêng.

*Bước 3.* Cho $u$ là một hàm riêng ứng với $\lambda$, và đặt $W(x, s) = e^{\sqrt\lambda s} u(x)$ trên $U \times \mathbb{R}$. Ta kiểm tra điều kiện của bổ đề Weyl (@thm:plp-weyl). Cho $\psi \in C_c^\infty(U \times \mathbb{R})$. Với mỗi $s$, hàm $\psi(\cdot, s)$ là một hàm thử trên $U$. Theo @eq:psv-gradient, với $\partial_i \psi$ thay cho $\psi$, và theo @eq:psv-weak-eigen,
$$ \int_U u \, \Delta_x \psi \, dx = -D(u, \psi(\cdot, s)) = -\lambda \int_U u \, \psi \, dx . $$
Lấy tích phân từng phần hai lần theo $s$ ta được $\int_{\mathbb{R}} e^{\sqrt\lambda s} \psi_{ss} \, ds = \lambda \int_{\mathbb{R}} e^{\sqrt\lambda s} \psi \, ds$. Nhân đồng nhất thức thứ nhất với $e^{\sqrt\lambda s}$ rồi lấy tích phân theo $s$. Nhân đồng nhất thức thứ hai với $u(x)$ rồi lấy tích phân theo $x$. Theo định lý Fubini, tổng của chúng là
$$ \int_{U \times \mathbb{R}} W \, ( \Delta_x \psi + \psi_{ss} ) \, dx \, ds = 0 . $$
Vậy $W$ bằng hầu khắp nơi một hàm điều hòa $w$ trên $U \times \mathbb{R}$. Theo định lý Fubini, có một $s_0$ với $w(x, s_0) = e^{\sqrt\lambda s_0} u(x)$ với hầu hết $x$. Do đó $u$ bằng hầu khắp nơi hàm $\varphi(x) = e^{-\sqrt\lambda s_0} w(x, s_0)$, một hàm thuộc lớp $C^\infty$. Với mỗi hàm thử $\psi$ trên $U$ ta được $\int_U (\Delta\varphi + \lambda\varphi) \psi \, dx = 0$, nên $-\Delta\varphi = \lambda\varphi$.

*Bước 4.* Theo @eq:psv-weak-eigen, $D(\varphi_j, \varphi_k) = \lambda_j \langle \varphi_j, \varphi_k \rangle$. Vậy các hàm $e_k = \lambda_k^{-1/2} \varphi_k$ trực chuẩn trong $V(U)$. Nếu $D(u, \varphi_k) = 0$ với mọi $k$ thì $\langle u, \varphi_k \rangle = 0$ với mọi $k$ và $u = 0$. Vậy chúng đầy đủ trong $V(U)$. Với $u \in V(U)$ ta có $D(u, e_k) = \sqrt{\lambda_k} \, c_k$, và đẳng thức Parseval (@thm:hilb-parseval) cho $D(u, u) = \sum \lambda_k c_k^2$, với sự hội tụ trong $V(U)$. Ngược lại, cho $\sum \lambda_k c_k^2 < \infty$. Khi đó các tổng riêng của $\sum c_k \varphi_k$ lập thành một dãy Cauchy trong $V(U)$. Giới hạn trong không gian đó cũng là giới hạn trong $L^2(U)$, nên nó là $u$.
:::

Từ đây trở đi, $\varphi_k$ là hàm trơn của phần 2. Ta không khẳng định rằng $\varphi_k$ liên tục đến tận $\partial U$. Với một tập có một góc lõm, như trong @fig:psv-general, người ta có thể chứng minh rằng điều đó đúng, nhưng gradient của $\varphi_1$ không bị chặn ở đó. Nếu một hình tròn bị bỏ đi tâm, các $\varphi_k$ không thay đổi, và tại điểm biên mới này $\varphi_1$ không tiến tới $0$.

## Trị riêng thứ nhất

Theo phần 3, $D(u, u) = \sum \lambda_k c_k^2 \ge \lambda_1 \sum c_k^2 = \lambda_1 \lVert u \rVert^2$ với $u \in V(U)$. Dấu bằng chỉ xảy ra với các hàm riêng ứng với $\lambda_1$ và với $u = 0$. Vậy $\frac{1}{\lambda_1}$ là hằng số tốt nhất trong bất đẳng thức Poincaré.

::: proposition prop:psv-first (Hàm riêng thứ nhất) {lean="none: needs the Dirichlet eigenfunctions and the Harnack inequality, which Mathlib does not have"}
Cho $U$ thêm nữa là liên thông. Khi đó trị riêng $\lambda_1$ là đơn, tức là $\lambda_1 < \lambda_2$, và $\varphi_1$ không có không điểm nào trong $U$. Mỗi hàm riêng ứng với một trị riêng khác đều nhận cả hai dấu.
:::

::: proof
*Giá trị tuyệt đối.* Cho $u \in V(U)$. Ta chứng minh rằng $|u| \in V(U)$ và $D(|u|, |u|) \le D(u, u)$. Lấy các hàm thử $v_j \to u$ như trong @def:psv-energy, và đặt $w_j = \sqrt{v_j^2 + j^{-2}} - \frac1j$. Đây là các hàm thử, với $\big| w_j - |v_j| \big| \le \frac1j$ và $|\nabla w_j| \le |\nabla v_j|$. Vậy $w_j \to |u|$ trong $L^2(U)$. Với mỗi $K$, phần 3 của @thm:psv-eigenfunctions cho
$$ \sum_{k \le K} \lambda_k \langle |u|, \varphi_k \rangle^2 = \lim_{j \to \infty} \sum_{k \le K} \lambda_k \langle w_j, \varphi_k \rangle^2 \le \lim_{j \to \infty} D(v_j, v_j) = D(u, u) . $$
Cho $K \to \infty$ và dùng phần 3 một lần nữa.

*Dấu.* Cho $u$ là một hàm riêng ứng với $\lambda_1$. Khi đó $D(|u|, |u|) \le \lambda_1 \lVert u \rVert^2$, nên dấu bằng xảy ra và $|u|$ cũng là một hàm riêng ứng với $\lambda_1$. Theo Bước 3 ở trên, $e^{\sqrt{\lambda_1} s} |u(x)|$ điều hòa trong $U \times \mathbb{R}$. Tập này liên thông, và hàm này $\ge 0$. Nếu nó bằng $0$ tại một điểm thì nó đạt cực tiểu tại đó và theo @thm:plp-strong-maximum nó là hằng, nên $u = 0$, mâu thuẫn. Vậy $u$ không có không điểm, và nó có một dấu vì $U$ liên thông.

*Phần còn lại.* Hai hàm cùng một dấu thì không trực giao. Vậy không gian riêng của $\lambda_1$ có số chiều $1$. Một hàm riêng ứng với $\lambda \ne \lambda_1$ trực giao với $\varphi_1$ và khác $0$, nên nó nhận cả hai dấu.
:::

::: figure fig:psv-general {fig=n9-psv-general width=0.8}
Hàm riêng thứ nhất của miền hình chữ L, tức hình vuông $(0, 2)^2$ bỏ đi phần tư phía trên bên phải, tính bằng phương pháp của @sec:psv-computing với bước lưới $\frac{1}{40}$. Các đường cho thấy các mức $0.1, 0.2, \dots, 0.9$ của giá trị lớn nhất. Hàm này không có không điểm nào ở bên trong, đúng như @prop:psv-first khẳng định.
:::

::: check chk:psv-general
1. Hằng số $1$ thuộc $L^2(U)$. Nó có thuộc $V(U)$ không?
2. Điều kiện nào trong ba điều kiện ở Bước 2 vẫn còn đúng cho $\{ v \in C_c^\infty(\mathbb{R}^n) : D(v, v) \le 1 \}$?
3. Cho $U$ là hợp của hai hình tròn rời nhau bán kính $1$. Khi đó $\lambda_1$ và $\lambda_2$ bằng bao nhiêu?
4. Tính chất nào của $e^{\sqrt\lambda s} u$ làm cho $U \times \mathbb{R}$ hữu ích hơn $U$?
:::
