---
title: "Hệ mới từ hệ cũ"
source: content/N16-ergodic-theory/01-measure-preserving/06-mps-constructions.md
source_hash: "2dc5ac70"
translator: agent
reviewed_by: ""
---

Hai hệ $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ có một hệ tích: ánh xạ $(x, y) \mapsto (Tx, Sy)$ trên $X \times Y$ với độ đo tích $\mu \times \nu$, mà N6 viết là $\mu \otimes \nu$. Ánh xạ này bảo toàn độ đo của mỗi hình chữ nhật $A \times B$, và các hình chữ nhật tạo thành một π-hệ. Bây giờ hãy để ánh xạ trên $Y$ phụ thuộc vào $x$.

::: definition def:mps-skew (Tích lệch)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $(Y, \mathcal{C}, \nu)$ là một không gian xác suất. Với mỗi $x \in X$ cho $S_x : Y \to Y$ là một ánh xạ bảo toàn $\nu$, sao cho $(x, y) \mapsto S_x y$ đo được. **Tích lệch** của $T$ với các ánh xạ $S_x$ là ánh xạ $F(x, y) = (Tx, S_x y)$ của $X \times Y$.
:::

::: proposition prop:mps-skew (Tích lệch bảo toàn độ đo tích)
Tích lệch $F$ bảo toàn $\mu \times \nu$.
:::

::: proof
Cho $f \ge 0$ đo được trên $X \times Y$. Theo @thm:fub-tonelli ta lấy tích phân theo $y$ trước. Ánh xạ $S_x$ bảo toàn $\nu$, nên
$$ \int_X \int_Y f(Tx, S_x y) \, d\nu(y) \, d\mu(x) = \int_X \int_Y f(Tx, y) \, d\nu(y) \, d\mu(x) = \int_X \int_Y f(x, y) \, d\nu(y) \, d\mu(x) . $$
Bước cuối dùng việc $T$ bảo toàn $\mu$. Bây giờ áp dụng @prop:mps-integral.
:::

::: example ex:mps-skew (Các số chính phương trong một quỹ đạo)
Ánh xạ $F(x, y) = (x + \alpha, y + x)$ trên $\mathbb{T}^2$ là một tích lệch của một phép quay với các phép quay, nên nó bảo toàn $m$. Tọa độ thứ hai của $F^n(x, y)$ là $y + n x + \frac{n(n-1)}{2} \alpha$ (@fig:mps-skew). Chương 5 dùng các ánh xạ như vậy để nghiên cứu các số $n^2 \alpha$ modulo $1$.
:::

::: figure fig:mps-skew {fig=n16-mps-skew width=0.95}
Tích lệch $(x, y) \mapsto (x + \alpha, y + x)$ với $\alpha = \sqrt 2 - 1$. Trái: $12$ điểm đầu tiên của quỹ đạo của $(0, 0)$ theo thứ tự của chúng. Phải: $1200$ điểm đầu tiên.
:::

::: definition def:mps-factor (Nhân tử)
Cho $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ là các hệ. Một ánh xạ nhân tử từ hệ thứ nhất tới hệ thứ hai là một ánh xạ đo được $\varphi : X' \to Y$ trên một tập $X' \in \mathcal{B}$ với $\mu(X') = 1$ và $TX' \subseteq X'$, sao cho $\varphi_* \mu = \nu$ và
$$ \varphi(Tx) = S \varphi(x) \qquad \text{với } x \in X' . $$ {#eq:mps-factor}
Đích của một ánh xạ nhân tử là một **nhân tử của một hệ**: ta nói rằng $Y$ là một nhân tử của $X$, và rằng $X$ là một mở rộng của $Y$.
:::

Nếu $Y$ là chuẩn và $\varphi$ đo được trên $X$ với $\varphi_*\mu = \nu$, chỉ cần @eq:mps-factor đúng hầu khắp nơi. Khi đó tập $D = \{ x : \varphi(Tx) = S\varphi(x) \}$ đo được, và ta lấy $X' = \bigcap_{n \ge 0} T^{-n} D$. Tọa độ thứ nhất là một ánh xạ nhân tử của mỗi hệ tích và của mỗi tích lệch. Ánh xạ chữ số của @prop:mps-digits là một ánh xạ nhân tử từ phép dịch của đồng xu tới ánh xạ nhân đôi.

## Làm cho một hệ khả nghịch

Sau một bước của ánh xạ nhân đôi, chữ số đầu tiên của $x$ bị mất. Ta có thể giữ lại quá khứ nếu thay điểm $x$ bởi cả một lịch sử gồm các điểm.

::: theorem thm:mps-natural-extension (Mở rộng tự nhiên)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ chuẩn. Gọi $\widehat{X}$ là tập các lịch sử $\widehat{x} = (x_0, x_1, x_2, \dots) \in X^{\mathbb{N}}$ thỏa mãn $T x_{i+1} = x_i$ với mọi $i \ge 0$. Đặt $\widehat{T}(x_0, x_1, \dots) = (T x_0, x_0, x_1, \dots)$ và $\varphi(\widehat{x}) = x_0$.

1. Có đúng một độ đo xác suất $\widehat{\mu}$ trên các tập Borel của $\widehat{X}$ sao cho $\widehat{\mu} \{ \widehat{x} : x_n \in B \} = \mu(B)$ với mọi $n \ge 0$ và mọi $B \in \mathcal{B}$.
2. Hệ $(\widehat{X}, \widehat{\mu}, \widehat{T})$ là chuẩn và khả nghịch, và $\varphi$ là một ánh xạ nhân tử tới $X$.
3. Các tập $\widehat{T}^n \varphi^{-1}(B)$ với $n \ge 0$ và $B \in \mathcal{B}$ tạo thành một π-hệ sinh ra các tập Borel của $\widehat{X}$.
4. Cho $\psi$ là một ánh xạ nhân tử từ một hệ khả nghịch $(Z, \lambda, S)$ tới $X$. Khi đó có một ánh xạ nhân tử $\Psi$ từ $Z$ tới $\widehat{X}$ với $\varphi \circ \Psi = \psi$ hầu khắp nơi.
:::

Hệ $\widehat{X}$ là **mở rộng tự nhiên** của $X$. Theo phần 4 nó là hệ khả nghịch nhỏ nhất nằm trên $X$.

::: proof
Cho $X$ là một tập Borel của không gian mêtric compact $K$. Tích $K^{\mathbb{N}}$ là compact và mêtric hóa được.

*Tính duy nhất và phần 3.* Với $n \le l$ ta có $x_n = T^{l-n} x_l$ trên $\widehat{X}$. Vậy $\{ x_n \in B \} \cap \{ x_l \in C \} = \{ x_l \in T^{-(l-n)}B \cap C \}$, và các tập $\{ x_n \in B \}$ tạo thành một π-hệ. Nó sinh ra các tập Borel của $\widehat{X}$, vì các tập Borel này đến từ các tọa độ. Theo @thm:salg-uniqueness có nhiều nhất một $\widehat{\mu}$. Ánh xạ ngược của $\widehat{T}$ xóa tọa độ thứ nhất, nên $\widehat{T}^n \varphi^{-1}(B) = \{ x_n \in B \}$.

*Sự tồn tại.* Cho $F$ là một hàm liên tục trên $K^{\mathbb{N}}$ chỉ phụ thuộc vào các tọa độ $x_0, \dots, x_n$. Đặt
$$ \Lambda F = \int_X F(T^n x, T^{n-1} x, \dots, Tx, x) \, d\mu(x) . $$ {#eq:mps-lambda}
Nếu ta coi $F$ là một hàm của $x_0, \dots, x_{n+1}$, hàm dưới dấu tích phân được hợp với $T$, và tích phân vẫn như cũ vì $T$ bảo toàn $\mu$. Vậy $\Lambda F$ được xác định tốt. Các hàm $F$ thuộc loại này, với mọi $n$, tạo thành một đại số chứa các hằng số và tách các điểm. Theo @thm:sw-stone-weierstrass nó trù mật trong $C(K^{\mathbb{N}})$. Phiếm hàm $\Lambda$ tuyến tính và dương với $\Lambda 1 = 1$ và $\lvert \Lambda F \rvert \le \lVert F \rVert_\infty$, nên nó mở rộng thành một phiếm hàm dương trên $C(K^{\mathbb{N}})$. Theo @thm:rmk-riesz đó là tích phân theo một độ đo xác suất $\widehat{\mu}$ trên $K^{\mathbb{N}}$.

Với mỗi $n$, các tọa độ $(x_0, \dots, x_n)$ dưới $\widehat{\mu}$ có cùng phân phối với $(T^n x, \dots, Tx, x)$ dưới $\mu$, vì cả hai phân phối trên $K^{n+1}$ cho cùng tích phân của các hàm liên tục. Vậy hầu chắc chắn $x_i \in X$ với mọi $i$. Tập $\{ (u, v) \in X \times X : u = Tv \}$ là một tập Borel, vì khoảng cách giữa $u$ và $Tv$ là một hàm Borel. Vậy hầu chắc chắn $x_i = T x_{i+1}$ với mọi $i$. Điều này nghĩa là $\widehat{X}$ là một tập Borel có độ đo $1$. Phân phối của $x_n$ là $\mu$, và phần 1 được chứng minh.

*Phần 2.* Ánh xạ $\widehat{T}$ và ánh xạ ngược của nó đo được. Với $n \ge 1$ nghịch ảnh của $\{ x_n \in B \}$ qua $\widehat{T}$ là $\{ x_{n-1} \in B \}$, và với $n = 0$ nó là $\{ x_0 \in T^{-1}B \}$. Cả hai có độ đo $\mu(B)$. Theo @prop:mps-pi-system $\widehat{T}$ bảo toàn $\widehat{\mu}$. Các hệ thức $\varphi \circ \widehat{T} = T \circ \varphi$ và $\varphi_*\widehat{\mu} = \mu$ đúng theo định nghĩa.

*Phần 4.* Giả sử $\psi$ được xác định trên $Z'$, và giả sử $S$ là một song ánh của tập $Z_1$ có độ đo $1$. Tập $Z'' = \bigcap_{n \in \mathbb{Z}} S^n(Z' \cap Z_1)$ có độ đo $1$ và $SZ'' = Z''$. Với $z \in Z''$ đặt $\Psi(z) = (\psi(z), \psi(S^{-1}z), \psi(S^{-2}z), \dots)$. Từ $T \psi(S^{-i-1}z) = \psi(S^{-i}z)$ ta thấy $\Psi(z) \in \widehat{X}$ và $\Psi(Sz) = \widehat{T}\Psi(z)$. Độ đo $\Psi_*\lambda$ cho $\{ x_n \in B \}$ giá trị $\lambda \{ \psi(S^{-n}z) \in B \} = \mu(B)$. Theo phần 1 nó là $\widehat{\mu}$.
:::

Hãy lấy một điểm $\widehat{x}$ của mở rộng tự nhiên của ánh xạ nhân đôi. Nó là một điểm $x_0$ cùng với một chữ số nhị phân cho mỗi bước về quá khứ, vì $x_{i+1}$ là $\frac{x_i}{2}$ hoặc $\frac{x_i + 1}{2}$. Hãy đặt các chữ số này vào một tọa độ thứ hai $y$. Điều này cho *ánh xạ thợ làm bánh* $B$ của $[0, 1)^2$ (ở đây $B$ là một ánh xạ, không phải một tập),
$$ B(x, y) = \left( 2x \bmod 1 , \ \frac{y + \lfloor 2x \rfloor}{2} \right) . $$ {#eq:mps-baker}
Nó kéo hình vuông cho rộng gấp đôi và chỉ còn một nửa chiều cao, cắt ra, rồi đặt nửa phải lên trên nửa trái (@fig:mps-baker).

::: figure fig:mps-baker {fig=n16-mps-baker width=0.95}
Hai bước của ánh xạ thợ làm bánh. Nửa trái của hình vuông được tô bóng. Diện tích của nó luôn là $\frac12$.
:::

::: proposition prop:mps-baker (Ánh xạ thợ làm bánh)
Ánh xạ thợ làm bánh là một song ánh của $[0, 1)^2$ và bảo toàn $m$. Với $z \in [0, 1)^2$ gọi $\Phi(z)_n$ là tọa độ thứ nhất của $B^{-n}z$. Khi đó $\Phi$ là một đơn ánh từ $[0, 1)^2$ vào mở rộng tự nhiên của ánh xạ nhân đôi, nó là một ánh xạ nhân tử, và ảnh của nó có độ đo toàn phần. Vậy ánh xạ thợ làm bánh là mở rộng tự nhiên này, sai khác các tập không.
:::

@exr:mps-baker yêu cầu chứng minh.

::: check chk:mps-constructions
1. Chứng minh rằng một nhân tử của một nhân tử của một hệ là một nhân tử của hệ đó.
2. Mô tả mở rộng tự nhiên của một hệ vốn đã khả nghịch.
3. Hệ nào là mở rộng tự nhiên của phép dịch Bernoulli một phía của $p$?
:::
