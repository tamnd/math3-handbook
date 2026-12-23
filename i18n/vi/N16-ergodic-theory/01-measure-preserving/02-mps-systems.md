---
title: "Các ánh xạ bảo toàn một độ đo"
source: content/N16-ergodic-theory/01-measure-preserving/02-mps-systems.md
source_hash: "d2dc70c8"
translator: agent
reviewed_by: ""
---

::: definition def:mps-system (Ánh xạ và hệ bảo toàn độ đo)
Cho $(X, \mathcal{B}, \mu)$ và $(Y, \mathcal{C}, \nu)$ là các không gian độ đo. Một ánh xạ đo được $T : X \to Y$ là một **ánh xạ bảo toàn độ đo** nếu
$$ \mu(T^{-1}C) = \nu(C) \qquad \text{với mọi } C \in \mathcal{C} , $$ {#eq:mps-keep}
tức là nếu $T_*\mu = \nu$. Một **hệ bảo toàn độ đo**, gọi tắt là một hệ, là $(X, \mathcal{B}, \mu, T)$ với $\mu(X) = 1$ và một ánh xạ bảo toàn độ đo $T : X \to X$.
:::

Ta cũng nói rằng $T$ *bảo toàn* $\mu$ và rằng $\mu$ *bất biến* dưới $T$. Ta viết $T$ cho một ánh xạ và $f, g$ cho các hàm trên $X$, còn N10 viết $f$ và $\varphi$. Ánh xạ không nhất thiết là toàn ánh hay đơn ánh. Theo quy nạp, $T^n$ bảo toàn $\mu$ với mọi $n \ge 0$, và $T^{-n}A$ là tập các $x$ với $T^n x \in A$. Hai tập bằng nhau sai khác một tập không nếu hiệu đối xứng $A \mathbin{\triangle} B$ của chúng là một tập không.

Không ai có thể kiểm tra @eq:mps-keep cho mọi tập đo được. Một [[pi-system|π-hệ]] là đủ.

::: proposition prop:mps-pi-system (Kiểm tra một vài tập)
Cho $\mu(X) = \nu(Y) < \infty$, và cho $\mathcal{P}$ là một π-hệ trên $Y$ sinh ra $\mathcal{C}$. Cho $T : X \to Y$ là một ánh xạ sao cho $T^{-1}C \in \mathcal{B}$ và $\mu(T^{-1}C) = \nu(C)$ với mọi $C \in \mathcal{P}$. Khi đó $T$ là một ánh xạ bảo toàn độ đo.
:::

::: proof
Các tập $C$ với $T^{-1}C \in \mathcal{B}$ tạo thành một σ-đại số chứa $\mathcal{P}$, nên $T$ đo được. Các độ đo hữu hạn $T_*\mu$ và $\nu$ trùng nhau trên $\mathcal{P}$ và tại $Y$. Theo @thm:salg-uniqueness chúng bằng nhau.
:::

Các khoảng $[a, b) \subseteq [0, 1)$ cùng với tập rỗng tạo thành một π-hệ sinh ra các tập Borel. Vậy @eq:mps-preimage chứng minh rằng ánh xạ nhân đôi bảo toàn $m$.

::: proposition prop:mps-integral (Kiểm tra bằng hàm)
Cho $T : X \to X$ đo được. Khi đó $T$ bảo toàn $\mu$ khi và chỉ khi
$$ \int f \circ T \, d\mu = \int f \, d\mu $$ {#eq:mps-integral}
với mọi hàm đo được $f : X \to [0, \infty]$, và khi đó @eq:mps-integral đúng với mọi $f$ khả tích. Nếu $X$ là một không gian mêtric compact với các tập Borel của nó và $\mu$ hữu hạn, chỉ cần kiểm tra các hàm liên tục $f : X \to \mathbb{R}$.
:::

::: proof
Theo @prop:lint-translation vế trái là $\int f \, d(T_*\mu)$. Nếu $T_*\mu = \mu$, điều này cho @eq:mps-integral. Ngược lại, $f = 1_A$ cho $\mu(T^{-1}A) = \mu(A)$. Bây giờ cho $X$ là không gian mêtric compact. Mỗi tập mở là một hợp đếm được các tập compact, nên các độ đo hữu hạn $\mu$ và $T_*\mu$ là các độ đo Radon (@thm:rmk-regular). Nếu chúng cho cùng tích phân của các hàm liên tục, chúng bằng nhau theo @thm:rmk-riesz.
:::

Vậy $\lVert f \circ T \rVert_p = \lVert f \rVert_p$ với $1 \le p \le \infty$. Nếu $f = g$ hầu khắp nơi, thì $f \circ T = g \circ T$ hầu khắp nơi, vì $T^{-1}$ của một tập không là một tập không.

## Các không gian chuẩn

Hầu hết các định lý của cuốn sách này đúng với mọi không gian xác suất. Một số định lý cần thêm cấu trúc.

::: definition def:mps-standard (Không gian chuẩn)
Một **không gian xác suất chuẩn** là $(X, \mathcal{B}, \mu)$ với ba tính chất sau. Tập $X$ là một tập con Borel của một không gian mêtric compact $K$, $\mathcal{B}$ là họ các tập Borel của $X$, và $\mu$ là một độ đo xác suất trên $\mathcal{B}$. Nếu một song ánh đo được theo cả hai chiều biến một không gian thành một không gian như vậy, thì không gian ban đầu cũng là chuẩn. Một hệ trên một không gian xác suất chuẩn là một hệ chuẩn.
:::

Khoảng $[0, 1)$ và xuyến là chuẩn. Đường thẳng $\mathbb{R}$ với một độ đo xác suất trên các tập Borel của nó cũng vậy, vì nó đồng phôi với $(0, 1)$. Một tích đếm được các không gian chuẩn là chuẩn, vì một tích đếm được các không gian mêtric compact là compact và mêtric hóa được (@thm:metz-countable-product, @thm:tych-tychonoff). Ta dùng hai tính chất.

- Có một họ đếm được các hình cầu mở sinh ra $\mathcal{B}$, và họ này tách các điểm: với $x \ne y$ có một hình cầu của họ chứa đúng một trong hai điểm đó. Hãy lấy các bán kính hữu tỉ và các tâm trong một tập trù mật đếm được.
- Độ đo $E \mapsto \mu(E \cap X)$ trên $K$ là một độ đo Radon. Vậy mỗi $B \in \mathcal{B}$ chứa các tập compact có độ đo gần $\mu(B)$ bao nhiêu tùy ý (@thm:rmk-regular).

σ-đại số của ta không được làm đầy đủ. Có những tập con của một tập không mà không thuộc $\mathcal{B}$.

## Các hệ khả nghịch

::: definition def:mps-invertible (Hệ khả nghịch)
Một hệ $(X, \mathcal{B}, \mu, T)$ là khả nghịch sai khác một tập không, gọi tắt là *khả nghịch*, nếu có một $X' \in \mathcal{B}$ với $\mu(X') = 1$ như sau. Ánh xạ $T$ là một song ánh từ $X'$ lên $X'$, và ánh xạ ngược $X' \to X'$ đo được.
:::

Khi đó ta có thể bỏ đi tập không $X \setminus X'$ và coi $T$ là một song ánh. Ánh xạ ngược cũng bảo toàn $\mu$: với $A \subseteq X'$ đo được, tập $TA$ đo được, và $\mu(TA) = \mu(T^{-1}(TA) \cap X') = \mu(A)$.

Ánh xạ nhân đôi không khả nghịch. Cho $\mu(X') = 1$. Khi đó với hầu mọi $x \in [0, \frac12)$, cả $x$ lẫn $x + \frac12$ đều thuộc $X'$, và hai điểm này có cùng một ảnh.

::: check chk:mps-systems
1. Cho $X = \{1, \dots, n\}$ với độ đo $\frac1n$ cho mỗi điểm. Những ánh xạ $T : X \to X$ nào bảo toàn độ đo này?
2. Vì sao @prop:mps-pi-system cần $\mu(X) = \nu(Y)$? Hãy cho một ví dụ với $\mathcal{P} = \{\emptyset\}$.
3. Cho $T$ bảo toàn $\mu$ và cho $\mu(A) = 0$. Chứng minh rằng hầu như không có quỹ đạo nào từng ghé thăm $A$.
:::
