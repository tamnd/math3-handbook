---
title: "Các dạng với trọng"
source: content/N15-several-complex-variables/05-l2-estimates/04-dbar-weights.md
source_hash: "7b1878ed"
translator: agent
reviewed_by: ""
---

Bây giờ ta chọn các không gian Hilbert và các toán tử cho một tập mở $\Omega \subseteq \mathbb{C}^n$. Ta dùng ba trọng, mỗi không gian một trọng. Nhờ sự tự do này, chứng minh thực hiện được trên một miền có biên.

## Các không gian và các toán tử

Một dạng kiểu $(0, q)$ trên $\Omega$ là một tổng $f = \sum_{\lvert J \rvert = q}' f_J \, d\bar z_J$. Dấu phẩy trên ký hiệu tổng có nghĩa là $J = (j_1, \ldots, j_q)$ chỉ chạy qua các đa chỉ số tăng. Tại mỗi điểm, đặt
$$ \lvert f \rvert^2 = {\sum_{\lvert J \rvert = q}}' \lvert f_J \rvert^2 , \qquad \text{nói riêng} \quad \lvert f \rvert^2 = \sum_{j=1}^n \lvert f_j \rvert^2 \ \text{ với } f = \sum_{j=1}^n f_j \, d\bar z_j . $$ {#eq:dbar-pointwise}

Nếu các hệ số khả tích trên các tập compact thì chúng là các phân bố. Khi đó $\bar\partial f$ là dạng kiểu $(0, q + 1)$ có hệ số là phân bố, có được từ công thức thông thường với đạo hàm của các phân bố. Vậy đối với một hàm $u$, phương trình $\bar\partial u = f$ có nghĩa là với mọi $j$
$$ - \int_\Omega u \, \bar\partial_j \beta \, d\lambda = \int_\Omega f_j \, \beta \, d\lambda \qquad \text{với mọi } \beta \in C^\infty_c(\Omega) . $$ {#eq:dbar-weak}
Đối với một dạng $f$ kiểu $(0, 1)$, hệ số của $d\bar z_j \wedge d\bar z_k$ trong $\bar\partial f$, với $j < k$, là $\bar\partial_j f_k - \bar\partial_k f_j$. Các đạo hàm của phân bố giao hoán với nhau, nên $\bar\partial \bar\partial = 0$ như trong @prop:hsev-dbar.

::: definition def:dbar-weighted (Các không gian có trọng và các toán tử T và S) {lean="none: thư viện không có dạng vi phân với hệ số thuộc không gian có trọng"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $\varphi \colon \Omega \to [-\infty, \infty)$ là một hàm đo được, hữu hạn hầu khắp nơi và, trên mỗi tập con compact của $\Omega$, bị chặn trên. **Không gian $L^2$ có trọng của các dạng**, ký hiệu $L^2_{(0,q)}(\Omega, \varphi)$, gồm các dạng $f$ kiểu $(0, q)$ có hệ số đo được và thỏa mãn
$$ \lVert f \rVert_\varphi^2 = \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty . $$
Tích trong của không gian này là $(g, f)_\varphi = \int_\Omega \sum_J' \bar g_J f_J \, e^{-\varphi} \, d\lambda$. Với $q = 0$ ta viết $L^2(\Omega, \varphi)$.

Cho $\varphi_1, \varphi_2, \varphi_3 \in C^\infty(\Omega)$ là các hàm thực và $q \ge 1$. Các toán tử
$$ L^2_{(0,q-1)}(\Omega, \varphi_1) \xrightarrow{\ T \ } L^2_{(0,q)}(\Omega, \varphi_2) \xrightarrow{\ S \ } L^2_{(0,q+1)}(\Omega, \varphi_3) $$ {#eq:dbar-complex}
đều là $\bar\partial$ theo nghĩa phân bố. Ở đây $\operatorname{dom} T$ là tập tất cả các $u$ trong không gian thứ nhất sao cho $\bar\partial u$ thuộc không gian thứ hai, và $\operatorname{dom} S$ được định nghĩa theo cùng cách đó.
:::

Không gian này là một tổng hữu hạn của các không gian $L^2$ đối với độ đo $e^{-\varphi} \lambda$. Vậy đó là một không gian Hilbert theo @thm:lsp-riesz-fischer. Trên một tập compact, $e^{-\varphi}$ không nhỏ hơn một hằng số dương. Vì vậy mỗi $f \in L^2_{(0,q)}(\Omega, \varphi)$ có các hệ số thuộc $L^2_{\mathrm{loc}}(\Omega)$, tức là thuộc $L^2(K)$ với mỗi tập compact $K \subset \Omega$.

::: proposition prop:dbar-closed (Các toán tử T và S là toán tử đóng) {lean="none: thư viện không có mệnh đề này"}
Các toán tử $T$ và $S$ đóng và xác định trù mật, và $\operatorname{ran} T \subseteq \ker S$.
:::

::: proof
Giả sử $u_k \to u$ và $T u_k \to g$ trong các không gian có trọng. Khi đó các hệ số hội tụ trong $L^2(K)$ với mỗi tập compact $K$, và ta có thể chuyển qua giới hạn trong @eq:dbar-weak với $u_k$ và $T u_k$, hoặc trong phương trình tương tự cho các hệ số của một dạng. Vậy $\bar\partial u = g$, và $T$ đóng. Chứng minh cho $S$ cũng như vậy.

Mỗi dạng có hệ số trong $C^\infty_c(\Omega)$ thuộc miền xác định. Các dạng này trù mật: nếu $g$ trực giao với tất cả các dạng đó trong $L^2_{(0,q-1)}(\Omega, \varphi_1)$, thì $\int \bar g_J \beta \, e^{-\varphi_1} d\lambda = 0$ với mọi $\beta \in C^\infty_c(\Omega)$, và $g_J = 0$ hầu khắp nơi theo @prop:lcvx-function-determined. Khẳng định cuối cùng là $\bar\partial \bar\partial = 0$.
:::

::: definition def:dbar-minimal (Nghiệm có chuẩn nhỏ nhất) {lean="none: thư viện không có định nghĩa này"}
Cho $f$ là một dạng kiểu $(0, q)$ có hệ số trong $L^2_{\mathrm{loc}}(\Omega)$, và giả sử $\bar\partial u = f$ có một nghiệm trong $L^2_{(0,q-1)}(\Omega, \varphi)$. **Nghiệm có chuẩn nhỏ nhất của phương trình $\bar\partial$** đối với trọng $\varphi$ là nghiệm $u$ trong không gian này trực giao với mọi $h \in L^2_{(0,q-1)}(\Omega, \varphi)$ thỏa mãn $\bar\partial h = 0$.
:::

Nghiệm này tồn tại và duy nhất. Các dạng $h$ thỏa mãn $\bar\partial h = 0$ lập thành một không gian con đóng $Z$, theo lập luận của chứng minh vừa rồi. Nếu $v$ là một nghiệm bất kỳ và $P$ là phép chiếu lên $Z$, thì $u = v - P v$ là một nghiệm trực giao với $Z$. Mọi nghiệm đều có dạng $u + h$ với $h \in Z$, và $\lVert u + h \rVert^2 = \lVert u \rVert^2 + \lVert h \rVert^2$. Vậy $u$ là nghiệm duy nhất trực giao với $Z$, và $u$ có chuẩn nhỏ nhất trong các nghiệm. Chuẩn này là khoảng cách từ $v$ đến $Z$. Với $q = 1$, không gian $Z$ gồm các hàm chỉnh hình trong $L^2(\Omega, \varphi)$, theo @lem:dbar-weyl. Trên $\mathbb{C}$ với $\varphi = \lvert z \rvert^2$, hàm $\bar z$ là nghiệm có chuẩn nhỏ nhất ứng với $f = d\bar z$.

## Toán tử liên hợp của T

::: proposition prop:dbar-adjoint-formula (Công thức của toán tử liên hợp) {lean="none: thư viện không có mệnh đề này"}
Cho $q = 1$ và $f \in L^2_{(0,1)}(\Omega, \varphi_2)$.

1. Nếu $f \in \operatorname{dom} T^*$ thì theo nghĩa phân bố
$$ T^* f = - e^{\varphi_1} \sum_{j=1}^n \partial_j \big( e^{-\varphi_2} f_j \big) . $$ {#eq:dbar-adjoint-formula}
2. Nếu các $f_j$ thuộc lớp $C^1$ và có giá compact trong $\Omega$ thì $f \in \operatorname{dom} T^*$.
3. Nếu $f \in \operatorname{dom} T^*$ và $\eta \in C^\infty_c(\Omega)$ là hàm thực, thì $\eta f \in \operatorname{dom} T^*$ và
$$ T^*(\eta f) = \eta \, T^* f - e^{\varphi_1 - \varphi_2} \sum_{j=1}^n (\partial_j \eta) \, f_j . $$ {#eq:dbar-adjoint-cutoff}
:::

::: proof
Phần 1. Cho $\beta \in C^\infty_c(\Omega)$ và $u = \bar\beta$. Liên hợp phức của $(T^* f, u)_{\varphi_1} = (f, T u)_{\varphi_2}$ là
$$ \int_\Omega (T^* f) \, \beta \, e^{-\varphi_1} \, d\lambda = \sum_{j=1}^n \int_\Omega f_j \, (\partial_j \beta) \, e^{-\varphi_2} \, d\lambda , $$
vì $\bar\partial_j \bar\beta$ là liên hợp phức của $\partial_j \beta$. Vế phải là giá trị của phân bố $- \sum \partial_j(e^{-\varphi_2} f_j)$ tại $\beta$. Đây là khẳng định cần chứng minh.

Phần 2. Cho $u \in \operatorname{dom} T$. Các hàm $\beta_j = \bar f_j \, e^{-\varphi_2}$ thuộc lớp $C^1$ và có giá compact. Các hàm đã làm trơn $\beta_j * \kappa_\varepsilon$ hội tụ đều đến $\beta_j$ cùng với các đạo hàm cấp một (@thm:lcvx-mollifier-density). Vậy @eq:dbar-weak đúng cho $\beta_j$, và
$$ (f, T u)_{\varphi_2} = \sum_{j=1}^n \int_\Omega \beta_j \, \bar\partial_j u \, d\lambda = - \int_\Omega u \sum_{j=1}^n \bar\partial_j \beta_j \, d\lambda . $$
Tổng trong tích phân cuối cùng bị chặn và có giá compact, nên tích phân này có giá trị tuyệt đối không vượt quá $C \, \lVert u \rVert_{\varphi_1}$.

Phần 3. Cho $u \in \operatorname{dom} T$. Khi đó $\eta u \in \operatorname{dom} T$, vì $\bar\partial(\eta u) = \eta \, \bar\partial u + u \, \bar\partial \eta$ và $\eta$ có giá compact. Vậy
$$ (\eta f, T u)_{\varphi_2} = (f, T(\eta u))_{\varphi_2} - (f, u \, \bar\partial \eta)_{\varphi_2} = (\eta \, T^* f, u)_{\varphi_1} - \int_\Omega \sum_{j=1}^n \bar f_j \, (\bar\partial_j \eta) \, u \, e^{-\varphi_2} \, d\lambda . $$
Hàm $\bar\partial_j \eta$ là liên hợp phức của $\partial_j \eta$. Vậy tích phân cuối cùng là tích trong của $e^{\varphi_1 - \varphi_2} \sum (\partial_j \eta) f_j$ và $u$ trong $L^2(\Omega, \varphi_1)$. Hàm thứ nhất có chuẩn hữu hạn, vì $\eta$ có giá compact.
:::

Công thức là một điều kiện cần, và không phải là điều kiện đủ. Một dạng mà vế phải của @eq:dbar-adjoint-formula thuộc $L^2(\Omega, \varphi_1)$ không nhất thiết thuộc $\operatorname{dom} T^*$.

::: example ex:dbar-boundary-condition (Một điều kiện biên)
Cho $\Omega = \Delta$ trong $\mathbb{C}$, lấy mọi trọng bằng 0, và cho $f = d\bar z$. Công thức cho ta $- \partial 1 = 0$. Nếu $f$ thuộc $\operatorname{dom} T^*$ thì $(f, T u) = (0, u) = 0$ với mọi $u \in \operatorname{dom} T$. Nhưng với $u = \bar z$ ta có $(f, T u) = \int_\Delta 1 \, d\lambda = \pi$. Vậy $f \notin \operatorname{dom} T^*$.
:::

Vậy $\operatorname{dom} T^*$ chứa đựng một điều kiện ở biên của $\Omega$ mà công thức không cho thấy. Ta sẽ chọn các trọng làm cho những khó khăn này biến mất.

::: check chk:dbar-weights
1. Cho $n = 2$ và $f = \bar z_2 \, d\bar z_1$. Tính $\lvert f \rvert^2$, $\bar\partial f$ và $\lvert \bar\partial f \rvert^2$.
2. Cho $\varphi_1 = \varphi_2 = \lvert z \rvert^2$. Viết vế phải của @eq:dbar-adjoint-formula cho một dạng $f$ có hệ số thuộc $C^1$.
3. Trong @ex:dbar-boundary-condition, lấy $f = (1 - \lvert z \rvert^2) \, d\bar z$. Công thức cho ta kết quả gì, và $(f, T \bar z)$ bằng bao nhiêu?
:::
