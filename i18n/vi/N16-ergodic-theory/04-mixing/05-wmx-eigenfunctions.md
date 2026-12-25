---
title: "Hàm riêng"
source: content/N16-ergodic-theory/04-mixing/05-wmx-eigenfunctions.md
source_hash: "9aa77563"
translator: agent
reviewed_by: ""
---

Một phép quay không trộn yếu là do các sóng của nó: $e_1 \circ R_\alpha = e^{2 \pi i \alpha} e_1$. Những hàm như vậy là trở ngại duy nhất đối với tính trộn yếu.

::: definition def:wmx-eigenfunction (Hàm riêng)
Một **hàm riêng của hệ** là một hàm $f \in L^2(\mu)$ có $\lVert f \rVert_2 > 0$ sao cho $f \circ T = \lambda f$ hầu khắp nơi với một số $\lambda \in \mathbb{C}$ nào đó. Số $\lambda$ là một trị riêng của hệ.
:::

Các hằng số là các hàm riêng với $\lambda = 1$. Mỗi trị riêng có $\lvert \lambda \rvert = 1$, vì $\lVert f \circ T \rVert = \lVert f \rVert$. Các hàm riêng $f, g$ của các trị riêng khác nhau $\lambda, \kappa$ trực giao với nhau: $\langle f, g \rangle = \langle Uf, Ug \rangle = \lambda \overline{\kappa} \langle f, g \rangle$, và $\lambda \overline{\kappa} \ne 1$.

::: proposition prop:wmx-eigenvalue-group (Các trị riêng của một hệ ergodic)
Cho hệ là ergodic, khả nghịch hay không.

1. Mỗi hàm riêng có môđun là hằng số hầu khắp nơi.
2. Mỗi trị riêng là đơn: hai hàm riêng của $\lambda$ tỉ lệ với nhau.
3. Các trị riêng tạo thành một nhóm con của nhóm đường tròn $\{ \lambda \in \mathbb{C} : \lvert \lambda \rvert = 1 \}$.
:::

::: proof
Các phần 1 và 2 là @exr:wmx-simple. Với phần 3 cho $f \circ T = \lambda f$ và $g \circ T = \kappa g$. Theo phần 1 cả hai hàm đều bị chặn và khác $0$ hầu khắp nơi, nên $f \overline{g}$ là một hàm riêng, và trị riêng của nó là $\lambda \overline{\kappa} = \lambda \kappa^{-1}$.
:::

Với một phép quay vô tỉ, các sóng là một cơ sở trực chuẩn gồm các hàm riêng. Vậy theo tính trực giao các trị riêng của nó là các số $e^{2 \pi i n \alpha}$ với $n \in \mathbb{Z}$. Chương 7 cho thấy rằng một hệ ergodic trên một không gian chuẩn có một cơ sở như vậy được xác định bởi nhóm này.

::: theorem thm:wmx-eigenfunctions (Tính trộn yếu và các hàm riêng)
Một hệ, khả nghịch hay không và chuẩn hay không, trộn yếu khi và chỉ khi mỗi hàm riêng của nó là hằng số hầu khắp nơi.
:::

::: proof
Cho $T$ trộn yếu và $f \circ T = \lambda f$ với $f \ne 0$. Hàm $F(x, y) = f(x) \overline{f(y)}$ thuộc $L^2(\mu \times \mu)$, và $F \circ (T \times T) = \lvert \lambda \rvert^2 F = F$. Theo @thm:wmx-forms $T \times T$ là ergodic, nên $F$ là một hằng số $c$ hầu khắp nơi. Theo @thm:fub-fubini có một điểm $y$ với $f(y) \ne 0$ sao cho $f(x) = c / \overline{f(y)}$ với hầu mọi $x$.

Bây giờ cho $T$ không trộn yếu. Ta tìm một hàm riêng không phải là hằng số, qua bốn bước.

*Một nhân bất biến.* Theo @thm:wmx-forms có một tập $E \subseteq X \times X$ có độ đo nằm thực sự giữa $0$ và $1$ với $(T \times T)^{-1}E = E$. Đặt $F = 1_E$, $k_1(x, y) = F(x, y) + F(y, x)$ và $k_2(x, y) = i ( F(x, y) - F(y, x) )$. Vì $F = \frac12 (k_1 - i k_2)$ không bằng một hằng số nào hầu khắp nơi, một trong hai hàm này cũng vậy, chẳng hạn $k_0$. Nó thỏa mãn $k_0(y, x) = \overline{k_0(x, y)}$, nên tích phân của nó là số thực. Đặt $k = k_0 - \int k_0 \, d(\mu \times \mu)$. Khi đó $k$ bị chặn với $\lVert k \rVert_2 > 0$, và với mọi $x, y$
$$ k(y, x) = \overline{k(x, y)} , \qquad k(Tx, Ty) = k(x, y) , \qquad \int k \, d(\mu \times \mu) = 0 . $$ {#eq:wmx-kernel}

*Một toán tử compact.* Đặt $Kf(x) = \int k(x, y) f(y) \, d\mu(y)$ với $f \in L^2(\mu)$. Bất đẳng thức Cauchy-Schwarz cho $\lVert Kf \rVert \le \lVert k \rVert \lVert f \rVert$, với chuẩn của $k$ trong $L^2(\mu \times \mu)$. Theo định lý Fubini và @eq:wmx-kernel $K$ tự liên hợp. Theo @lem:wmx-pi-dense có các tổ hợp tuyến tính $k^{(j)}$ của các hàm chỉ thị của các hình chữ nhật với $\lVert k - k^{(j)} \rVert \to 0$. Các toán tử của chúng có hạng hữu hạn và dần tới $K$ theo chuẩn, nên $K$ compact theo @prop:fred-ideal. Nó khác $0$: nếu không, $\int_{A \times B} k \, d(\mu \times \mu) = \langle K 1_B, 1_A \rangle = 0$ với mọi hình chữ nhật, và $k$ sẽ bằng $0$ hầu khắp nơi.

*Toán tử này giao hoán với $U$.* Bởi vì $T$ bảo toàn $\mu$ và $k$ bất biến,
$$ \begin{aligned} (UKf)(x) &= \int k(Tx, y) f(y) \, d\mu(y) = \int k(Tx, Ty) f(Ty) \, d\mu(y) \\ &= \int k(x, y) f(Ty) \, d\mu(y) = (KUf)(x) . \end{aligned} $$ {#eq:wmx-commute}

*Một hàm riêng.* Theo @thm:cst-spectral toán tử $K$ có một trị riêng $\kappa \ne 0$, và không gian riêng $V = \{ f : Kf = \kappa f \}$ của nó có số chiều hữu hạn. Nếu $f \in V$, thì $K(Uf) = U(Kf) = \kappa \, Uf$, nên $U$ ánh xạ $V$ vào $V$. Ở đó nó bảo toàn chuẩn. Một phép đẳng cự tuyến tính của một không gian có số chiều hữu hạn là toàn ánh, nên $U$ là unita trên $V$, dù nó có thể không unita trên $L^2$. Vậy $U$ có một vectơ riêng $f \in V$, và đó là một hàm riêng của hệ. Nếu $f$ là hằng số, thì $K1 = \kappa 1$, và $\int k \, d(\mu \times \mu) = \langle K1, 1 \rangle = \kappa \ne 0$, trái với @eq:wmx-kernel.
:::

Với $R_\alpha \times R_\alpha$ nhân $\cos(2 \pi (x - y))$ là bất biến. Toán tử của nó có trị riêng $\frac12$, và không gian riêng là bao tuyến tính của $e_1$ và $e_{-1}$.

::: check chk:wmx-eigenfunctions
1. Cho $f \circ T = \lambda f$ với ánh xạ nhân đôi $T$. Dùng các hệ số Fourier để chứng tỏ rằng $f$ là hằng số.
2. Cho $T$ trộn yếu và cho $f$ là hàm đo được có giá trị trong đường tròn và $f \circ T = \lambda f$. Số $\lambda$ bằng bao nhiêu?
3. Tìm mọi trị riêng của hệ tuần hoàn $x \mapsto x + 1$ trên $\{0, \dots, q - 1\}$ với các trọng số bằng nhau $\frac1q$.
:::
