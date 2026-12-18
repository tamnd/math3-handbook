---
title: Dạng chuẩn
source: content/N10-dynamical-systems/05-bifurcations/03-bif-normal-forms.md
source_hash: "daf7291d"
translator: agent
reviewed_by: ""
---

Phép thử của @thm:bif-saddle-node chỉ dùng $f_{xx}$ và $f_\mu$ tại một điểm. Các hệ số Taylor khác không làm thay đổi bức tranh: hai điểm bất động gặp nhau rồi biến mất. Mục này làm điều đó chính xác. Hai họ có cùng bức tranh được gọi là tương đương, và một họ đơn giản đại diện cho mọi họ có một rẽ nhánh cho trước là dạng chuẩn của rẽ nhánh đó. Công cụ chính là phương pháp của Poincaré: một phép đổi biến đa thức loại bỏ mọi số hạng không cộng hưởng của khai triển Taylor.

## Các họ tương đương

::: definition def:bif-normal-form (Các họ tương đương, dạng chuẩn)
Cho $f(x, \mu)$ và $g(y, \nu)$ là hai họ ánh xạ trên $\mathbb{R}^n$, gần $(0, 0)$. Chúng **tương đương tô pô địa phương** nếu có một phép đồng phôi $\nu = \varphi(\mu)$ giữa các lân cận của $0$ trong $\mathbb{R}$ với $\varphi(0) = 0$, và các phép đồng phôi $h_\mu$ giữa các lân cận của $0$ trong $\mathbb{R}^n$, liên tục theo $\mu$, với
$$ h_\mu \circ f_\mu = g_{\varphi(\mu)} \circ h_\mu $$
ở mọi nơi cả hai vế được xác định. Với các họ dòng, ta đòi hỏi $h_\mu$ ánh xạ các quỹ đạo của $f_\mu$ lên các quỹ đạo của $g_{\varphi(\mu)}$ và giữ hướng của thời gian. Một **dạng chuẩn của rẽ nhánh** là một họ đa thức mà mọi họ thỏa các điều kiện của rẽ nhánh đều tương đương tô pô địa phương với nó.
:::

Với các dòng, định nghĩa cho phép đổi tốc độ, như trong tương đương tô pô của các dòng (@sec:sst-peixoto). Điều này là cần thiết: gần một điểm gấp, thời gian để đi qua chỗ thắt phụ thuộc vào họ, nhưng các quỹ đạo thì không.

::: example ex:bif-straighten-fold (Làm thẳng một điểm gấp)
Họ $x' = \mu - x^2 + x^3$ có các điểm cân bằng nằm trên đường cong $\mu = x^2 - x^3$. Với $x < 1$, đặt $y = x\sqrt{1 - x}$, để $y^2 = x^2 - x^3$. Khi đó $x' = \mu - y^2$, và
$$ y' = \frac{dy}{dx} \, x' = k(y) \, (\mu - y^2) , \qquad \frac{dy}{dx} = \frac{2 - 3x}{2\sqrt{1 - x}} , $$
trong đó $k(y) > 0$ với $x < \frac23$. Thừa số $k$ thay đổi tốc độ nhưng không thay đổi các quỹ đạo hay hướng của chúng. Vậy với $x < \frac23$, họ này tương đương tô pô địa phương với $y' = \mu - y^2$, với $\varphi(\mu) = \mu$ và $h_\mu(x) = x\sqrt{1 - x}$ với mọi $\mu$. Đường cong các điểm cân bằng trở thành parabol $\mu = y^2$ (@fig:bif-normal-form).
:::

::: figure fig:bif-normal-form {fig=n10-bif-normal-form panels=2 width=1.0}
(a) Các điểm cân bằng của $x' = \mu - x^2 + x^3$ trên đường cong $\mu = x^2 - x^3$, hút (màu nhấn) và đẩy (nét đứt), với các đường nằm ngang tại các giá trị của $x$ mà ở đó $y = x\sqrt{1 - x}$ nhận các giá trị $-0.6, -0.4, \ldots, 0.2$. (b) Cùng bức tranh theo biến $y$: đường cong trở thành parabol $\mu = y^2$ của dạng chuẩn, và các đường cách đều nhau.
:::

Bảng dưới liệt kê các dạng chuẩn của các rẽ nhánh trong chương này. Với mỗi rẽ nhánh, mọi họ thỏa phép thử của rẽ nhánh đó đều tương đương tô pô địa phương với một trong hai dấu [@kuznetsov2004, Chapters 3 and 4]. Chương này chứng minh các phần liên quan tới các điểm bất động và các quỹ đạo tuần hoàn; sự tồn tại của các phép đồng phôi $h_\mu$ ta lấy từ Kuznetsov.

| rẽ nhánh | dạng chuẩn | phép thử |
|:--|:--|:--|
| gấp của một dòng | $x' = \nu \pm x^2$ | @prop:foe-saddle-node |
| gấp của một ánh xạ | $x \mapsto x + \nu \pm x^2$ | @thm:bif-saddle-node |
| xuyên tới hạn | $x' = \nu x \pm x^2$ | @prop:bif-transcritical |
| chĩa | $x' = \nu x \pm x^3$ | @exr:bif-pitchfork-theorem |
| Hopf | $r' = \nu r \pm r^3$, $\theta' = 1$ | @thm:bif-hopf |
| lật | $x \mapsto -(1 + \nu)x \pm x^3$ | @thm:bif-flip |
| Neimark-Sacker | $r \mapsto (1 + \nu) r \pm r^3$, $\theta \mapsto \theta + \theta_0$ (tới bậc này) | @thm:bif-neimark-sacker |

## Loại bỏ các số hạng

Cho $f$ là một ánh xạ $C^{k+1}$ gần điểm bất động $0$ của nó trong $\mathbb{R}^n$ với $A = Df(0)$, và khai triển
$$ f(x) = Ax + f_2(x) + f_3(x) + \cdots + f_k(x) + O(\lVert x \rVert^{k+1}) , $$
trong đó $f_m$ là một ánh xạ đa thức thuần nhất bậc $m$. Thử phép đổi biến $x = h(y) = y + h_m(y)$, với $h_m$ thuần nhất bậc $m \ge 2$. Nó khả nghịch gần $0$, với $h^{-1}(z) = z - h_m(z) + O(\lVert z \rVert^{2m - 1})$. Theo biến mới, ánh xạ là $g = h^{-1} \circ f \circ h$. Ta tính nó tới bậc $m$. Trước hết, $f(h(y)) = Ay + A h_m(y) + f_2(y) + \cdots + f_m(y) + O(\lVert y \rVert^{m+1})$. Một số hạng $f_j(y + h_m(y))$ với $j \ge 2$ chỉ khác $f_j(y)$ ở các bậc $j - 1 + m \ge m + 1$. Sau đó, áp dụng $h^{-1}$ trừ đi $h_m(Ay) + O(\lVert y \rVert^{m+1})$. Vậy
$$ g(y) = Ay + f_2(y) + \cdots + f_{m-1}(y) + \big( f_m(y) + A h_m(y) - h_m(Ay) \big) + O(\lVert y \rVert^{m+1}) . $$ {#eq:bif-homological}
Các số hạng bậc nhỏ hơn $m$ không đổi, và số hạng bậc $m$ thay đổi một lượng $L_A h_m = A h_m - h_m \circ A$. Phương trình $L_A h_m = -f_m$ là **phương trình đồng điều**. Nếu nó có nghiệm thì số hạng bậc $m$ biến mất.

Khi $A$ là ma trận chéo, $L_A$ dễ tính trên các đơn thức. Cho $\lambda_1, \ldots, \lambda_n$ là các trị riêng, $e_i$ là các vectơ cơ sở, và $y^\alpha = y_1^{\alpha_1} \cdots y_n^{\alpha_n}$ với $|\alpha| = \alpha_1 + \cdots + \alpha_n$. Với $h_m(y) = y^\alpha e_i$,
$$ L_A (y^\alpha e_i) = \lambda_i y^\alpha e_i - (\lambda_1 y_1)^{\alpha_1} \cdots (\lambda_n y_n)^{\alpha_n} e_i = (\lambda_i - \lambda^\alpha) \, y^\alpha e_i , $$
với $\lambda^\alpha = \lambda_1^{\alpha_1} \cdots \lambda_n^{\alpha_n}$. Vậy $L_A$ là chéo trong cơ sở các đơn thức, và nó có thể loại bỏ đơn thức $y^\alpha e_i$ trừ khi $\lambda_i = \lambda^\alpha$. Đó chính là một cộng hưởng theo nghĩa của @def:hgr-resonance.

::: theorem thm:bif-normal-form (Dạng chuẩn Poincaré)
Cho $f$ là một ánh xạ $C^{k+1}$ gần điểm bất động $0$ của nó trong $\mathbb{R}^n$, và cho $A = Df(0)$ là chéo, có thể trên $\mathbb{C}$. Có một phép đổi biến đa thức $x = y + h_2(y) + \cdots + h_k(y)$ mà sau đó
$$ g(y) = Ay + g_2(y) + \cdots + g_k(y) + O(\lVert y \rVert^{k+1}) , $$
trong đó mỗi $g_m$ là một tổng các đơn thức cộng hưởng: các đơn thức $y^\alpha e_i$ với $|\alpha| = m$ và $\lambda_i = \lambda^\alpha$. Với một trường vectơ $x' = f(x)$, điều tương tự đúng với điều kiện cộng hưởng $\lambda_i = \alpha_1 \lambda_1 + \cdots + \alpha_n \lambda_n$.
:::

::: proof
Lần lượt lấy $m = 2, 3, \ldots, k$. Ở bước $m$, viết số hạng bậc $m$ hiện tại thành một tổng các đơn thức $c_{\alpha, i} y^\alpha e_i$. Với mỗi đơn thức không cộng hưởng, đưa $-c_{\alpha, i}/(\lambda_i - \lambda^\alpha)$ nhân $y^\alpha e_i$ vào $h_m$, và áp dụng phép đổi biến $y + h_m(y)$. Theo @eq:bif-homological, các đơn thức không cộng hưởng bậc $m$ biến mất, các đơn thức cộng hưởng ở lại, và các số hạng bậc thấp hơn không đổi. Các số hạng bậc cao hơn thay đổi, nhưng chúng được xử lý ở các bước sau. Với một trường vectơ, phép đổi biến $x = y + h_m(y)$ biến $x' = Ax + \cdots$ thành
$$ y' = \big( I + Dh_m(y) \big)^{-1} f(y + h_m(y)) = Ay + \cdots + \big( f_m(y) + A h_m(y) - Dh_m(y) \, Ay \big) + O(\lVert y \rVert^{m+1}) , $$
và $Dh_m(y) Ay = \langle \alpha, \lambda \rangle y^\alpha e_i$ với $h_m = y^\alpha e_i$. Phần còn lại giống như trên.
:::

Khi $A$ có một cặp trị riêng phức, ta chéo hóa trên $\mathbb{C}$ và làm việc với $z$ và $\bar z$ như hai biến. Khi đó có thể chọn phép đổi biến ánh xạ các điểm liên hợp thành các điểm liên hợp, nên nó đến từ một phép đổi biến thực. Với một họ $f(x, \mu)$, các bước tương tự vẫn dùng được với các hệ số phụ thuộc vào $\mu$, miễn là các đơn thức bị loại bỏ tránh xa cộng hưởng: khi đó $\lambda_i(\mu) - \lambda(\mu)^\alpha$ bị chặn khỏi $0$ với $\mu$ nhỏ.

## Ba ví dụ

*Một nhân tử $1$ trong một chiều.* Ở đây $\lambda = 1$ và $\lambda^m = 1$ với mọi $m$, nên mọi đơn thức đều cộng hưởng và không thể loại bỏ gì. Thật vậy, phép đổi biến $x = y + cy^2$ giữ nguyên $x \mapsto x + ax^2 + bx^3$ tới bậc $3$ (@exr:bif-normal-form-cubic). Điều còn làm được là đổi tỉ lệ $x$ và đổi tham số, điều này đưa một rẽ nhánh gấp về $x \mapsto x + \nu \pm x^2$.

*Một nhân tử $-1$.* Ở đây $\lambda^m = (-1)^m$, bằng $\lambda = -1$ chỉ khi $m$ lẻ. Vậy số hạng bậc hai có thể loại bỏ còn số hạng bậc ba thì không. Với $f(x) = -x + ax^2 + bx^3 + O(x^4)$, phương trình đồng điều bậc $2$ là $(\lambda - \lambda^2)c = -2c = -a$, nên $c = a/2$. Phép đổi biến $x = y + \frac a2 y^2$ cho
$$ g(y) = -y + (a^2 + b) \, y^3 + O(y^4) . $$ {#eq:bif-flip-normal}
Hệ số $a^2 + b$ trở lại trong định lý rẽ nhánh lật.

*Một cặp $\pm i\omega$ của một trường vectơ phẳng.* Theo biến phức $z = x + iy$, phần tuyến tính là $z' = i\omega z$, và biến thứ hai $\bar z$ có trị riêng $-i\omega$. Đơn thức $z^p \bar z^q$ trong phương trình của $z$ là cộng hưởng khi $i\omega = p \, i\omega - q \, i\omega$, tức là $p = q + 1$. Vậy các đơn thức cộng hưởng là $z|z|^2, z|z|^4, \ldots$, và mọi đơn thức bậc chẵn đều có thể loại bỏ. Với một họ có các trị riêng $\lambda(\mu) = \alpha(\mu) \pm i\omega(\mu)$ với $\alpha(0) = 0$, điều này cho
$$ z' = \lambda(\mu) z + c_1(\mu) \, z|z|^2 + O(|z|^5) . $$ {#eq:bif-hopf-normal}
Viết $z = re^{i\theta}$. Khi đó $r' + ir\theta' = e^{-i\theta} z'$, và phần thực và phần ảo cho
$$ r' = \alpha(\mu) r + a(\mu) r^3 + O(r^5) , \qquad \theta' = \omega(\mu) + b(\mu) r^2 + O(r^4) , $$ {#eq:bif-hopf-polar}
với $a = \operatorname{Re} c_1$ và $b = \operatorname{Im} c_1$. Đây là dạng cực của @thm:lzn-hopf, và $a(0)$ quyết định rẽ nhánh Hopf.

::: check chk:bif-normal-forms
1. Một ánh xạ của mặt phẳng có phần tuyến tính chéo với các trị riêng $\frac12$ và $\frac14$. Những đơn thức bậc $2$ và $3$ nào là cộng hưởng?
2. Tìm phép đổi biến $x = y + cy^2$ loại bỏ số hạng bậc hai của $x \mapsto -x + x^2$, và hệ số bậc ba của ánh xạ mới.
3. Với một trường vectơ phẳng có các trị riêng $\pm i\omega$, $z^2 \bar z$ có cộng hưởng trong phương trình của $z$ không? Còn $z^3$ thì sao?
:::
