---
title: "Phạm trù các tập hợp như một topos"
source: content/F10-topos-theory/05-elementary-toposes/09-etop-etcs.md
source_hash: "6d4a9e8f"
translator: agent
reviewed_by: ""
---

Những topos nào giống phạm trù các tập hợp? Trong $\mathsf{Set}$, một tập được xác định bởi các phần tử của nó, và một phần tử là một ánh xạ từ $1$. Một topos có tính chất này được gọi là có đủ phần tử toàn cục. Lý thuyết sơ cấp của phạm trù các tập hợp của Lawvere thêm vào đó các số tự nhiên và tiên đề chọn. Mục này phát biểu các tiên đề ấy thành một danh sách các điều kiện mà ta có thể kiểm tra từng điều kiện một. Mục này chứng minh các hệ quả đầu tiên của chúng và chỉ ra một điều mà chúng không cho. Chương 9 kiểm tra cùng danh sách ấy cho một topos được dựng từ một bộ lọc.

## Các tiên đề

::: definition def:etop-etcs (Lý thuyết sơ cấp của phạm trù các tập hợp) {lean="none: Mathlib không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Xét bốn điều kiện sau trên một topos $\mathcal{E}$.

1. *Không suy biến:* $0$ và $1$ không đẳng cấu với nhau.
2. *Vật $1$ là vật sinh:* với mọi cặp ánh xạ $f \neq g \colon X \to Y$, có một ánh xạ $x \colon 1 \to X$ với $f x \neq g x$.
3. *Các số tự nhiên:* $\mathcal{E}$ có một vật số tự nhiên (@def:etop-nno).
4. *Tiên đề chọn:* mỗi toàn cấu $e \colon X \to Y$ có một nghịch đảo phải, tức là một ánh xạ $t \colon Y \to X$ với $e t = 1_Y$.

Một topos có các điều kiện 1 và 2 là một **topos có đủ phần tử toàn cục**. Lý thuyết của một topos có cả bốn điều kiện là lý thuyết sơ cấp của phạm trù các tập hợp, gọi tắt là **ETCS**.
:::

Mỗi điều kiện là một mệnh đề về các vật và các ánh xạ của $\mathcal{E}$, trong ngôn ngữ bậc nhất của các phạm trù. Vậy ETCS là một lý thuyết bậc nhất, như các tiên đề của Zermelo và Fraenkel. Phạm trù $\mathsf{Set}$ thỏa mãn cả bốn điều kiện khi tiên đề chọn đúng. Leinster phát biểu cùng lý thuyết ấy thành mười tiên đề về các tập hợp và các hàm [@leinster2014b], và lý thuyết này bắt nguồn từ Lawvere [@lawvere1964].

## Các topos có đủ phần tử toàn cục

::: proposition prop:etop-well-pointed (Các hệ quả của việc có đủ phần tử toàn cục) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos có đủ phần tử toàn cục.

1. Mỗi vật không phải là vật đầu có một phần tử toàn cục.
2. $\operatorname{Sub}(1) = \{0, 1\}$ với $0 \neq 1$. Vậy $\top$ và $\bot$ là hai phần tử toàn cục duy nhất của $\Omega$, và $\top \neq \bot$.
3. Một ánh xạ $e \colon X \to Y$ là một toàn cấu khi và chỉ khi mỗi $y \colon 1 \to Y$ phân tích qua $e$. Một ánh xạ $f$ là một đơn cấu khi và chỉ khi, với mọi phần tử toàn cục $x, x'$, từ $f x = f x'$ suy ra $x = x'$.
4. $\mathcal{E}$ là một topos Boole.
:::

::: proof
*1.* Cho $X$ là một vật không có phần tử toàn cục nào. Hai ánh xạ $\iota_1 !_X, \iota_2 !_X \colon X \to 1 + 1$ trùng nhau trên mọi phần tử toàn cục của $X$, vì $X$ không có phần tử toàn cục nào. Theo điều kiện 2, chúng bằng nhau. Khi đó $(!_X, !_X)$ là một ánh xạ từ $X$ vào tích thớ của $\iota_1$ và $\iota_2$, và tích thớ ấy là $0$ (@prop:etop-exactness). Vậy $X$ là vật đầu, vì $0$ là vật đầu ngặt.

*2.* Cho $U \rightarrowtail 1$ là một vật con khác $0$. Khi đó $U$ không phải là vật đầu, vì nếu không thì $U$ sẽ là vật con $0$. Theo phần 1 có một ánh xạ $u \colon 1 \to U$. Hợp $1 \to U \to 1$ là $1_1$, nên đơn cấu $U \to 1$ có một nghịch đảo phải và là một đẳng cấu. Vậy $U = 1$, và $0 \neq 1$ theo điều kiện 1. Song ánh $\operatorname{Sub}(1) \cong \mathcal{E}(1, \Omega)$ gửi $1$ đến $\top$ và $0$ đến $\bot$.

*3.* Cho $e$ là một toàn cấu và $y \colon 1 \to Y$. Tích thớ $P \to 1$ của $e$ kéo lùi theo $y$ là một toàn cấu theo @lem:etop-epi-stable. Nếu $P$ là vật đầu, thì ánh xạ $0 \to 1$ sẽ là một toàn cấu. Ánh xạ ấy là một đơn cấu theo @prop:etop-exactness, và $\mathcal{E}$ là cân bằng (@prop:etop-balanced), nên nó sẽ là một đẳng cấu. Điều kiện 1 loại trừ điều này. Vậy theo phần 1, $P$ có một phần tử toàn cục $p$, và ảnh của $p$ trong $X$ là một phần tử toàn cục $x$ với $e x = y$. Ngược lại, giả sử mỗi $y$ phân tích qua $e$, và cho $a e = b e$. Khi đó $a y = a e x = b e x = b y$ với mỗi $y$, nên $a = b$ theo điều kiện 2. Với các đơn cấu, cho $f a = f b$ với $a, b \colon T \to X$. Với mỗi $t \colon 1 \to T$, từ $f a t = f b t$ suy ra $a t = b t$. Theo điều kiện 2, $a = b$. Chiều ngược lại là rõ ràng.

*4.* Ta kiểm tra phần 4 của @thm:etop-boolean-forms. Cho $p \colon 1 \to 1 + 1$. Theo phần 2 của @prop:etop-exactness, $1$ là tổng của $p^{-1}(\iota_1)$ và $p^{-1}(\iota_2)$, hai vật con rời nhau của $1$. Theo phần 2, mỗi vật con ấy là $0$ hoặc $1$. Chúng không cùng là $0$, vì $0 + 0 = 0 \neq 1$. Chúng không cùng là $1$, vì giao của chúng là $0$. Vậy $p$ phân tích qua $\iota_1$ hoặc qua $\iota_2$, và $p = \iota_1$ hoặc $p = \iota_2$. Hai ánh xạ này khác nhau, vì tích thớ của chúng là $0$ và $0 \neq 1$. Vậy $1 + 1$ có đúng hai phần tử toàn cục $\iota_1, \iota_2$, và $[\top, \bot]$ gửi chúng đến $\top \neq \bot$. Theo các phần 2 và 3, $[\top, \bot]$ là một toàn cấu và một đơn cấu, nên nó là một đẳng cấu.
:::

Topos suy biến thỏa mãn điều kiện 2, vì trong nó hai ánh xạ song song bất kỳ đều bằng nhau. Điều kiện 1 loại trừ nó. Topos các đồ thị hữu hạn không có đủ phần tử toàn cục. Đồ thị cạnh $\mathsf{y}(E)$ không có khuyên, nên nó không có ánh xạ nào từ đồ thị cuối, và nó không phải là vật đầu.

## Tiên đề chọn nói gì

Cho $p \colon X \to I$ là một ánh xạ. Theo phép liên hợp $!_I^* \dashv \Pi_I$ của @thm:etop-pullback-functor, một phần tử toàn cục của tích $\Pi_I(X, p)$ là một ánh xạ $(I, 1_I) \to (X, p)$ trên $I$, tức là một nghịch đảo phải của $p$. Giả sử topos có đủ phần tử toàn cục. Theo phần 3 của @prop:etop-well-pointed, $p$ là một toàn cấu khi và chỉ khi tích thớ của $p$ kéo lùi theo mỗi $y \colon 1 \to I$ có một phần tử toàn cục. Vậy điều kiện 4 nói rằng: nếu mỗi thành viên của một họ có một phần tử, thì tích của họ có một phần tử. Đây là tiên đề chọn ở dạng thông thường của nó.

Diaconescu đã chứng minh rằng một topos trong đó mỗi toàn cấu có một nghịch đảo phải là một topos Boole [@diaconescu1975]. Trong một topos có đủ phần tử toàn cục, điều này không thêm gì, theo phần 4. Không có kết quả nào của chương này dùng điều kiện 4. ETCS cần điều kiện ấy ở những chỗ lý thuyết tập hợp cần tiên đề chọn, chẳng hạn để so sánh hai tập bất kỳ theo kích thước.

## Các hàm tử logic

::: definition def:etop-logical (Hàm tử logic) {lean="none: chương này không có liên kết với Lean"}
Một hàm tử $F \colon \mathcal{E} \to \mathcal{F}$ giữa các topos là một **hàm tử logic** nếu nó bảo toàn các giới hạn hữu hạn và các vật tập lũy thừa. Tức là, với mỗi $X$, vật $F(PX)$ cùng đơn cấu $F(\in_X)$ là một vật tập lũy thừa của $FX$. Ở đây $F(\in_X)$ được đọc trong $F(PX) \times FX \cong F(PX \times X)$.
:::

Một hàm tử logic bảo toàn các đơn cấu, vì đơn cấu là các ánh xạ có cặp hạt nhân với hai phép chiếu bằng nhau. Nó bảo toàn các tên: $F(\rho)$ là tên của $F(R)$, theo tính duy nhất trong vật tập lũy thừa của $FX$. Nó bảo toàn $\Omega = P1$ và $\top$. Theo @thm:etop-ccc và chứng minh của định lý ấy, nó bảo toàn các vật lũy thừa $B^A$, vì các vật này được dựng từ các vật tập lũy thừa và các giới hạn hữu hạn. Ánh xạ tập một phần tử $\{\}_B$ là tên của đường chéo của $B$, và $F$ bảo toàn đường chéo ấy.

::: proposition prop:etop-logical-pullback (Phép kéo lùi là logic) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon A \to B$ là một ánh xạ trong một topos $\mathcal{E}$. Khi đó $f^* \colon \mathcal{E}/B \to \mathcal{E}/A$ là một hàm tử logic.
:::

::: proof
Hàm tử $f^*$ là một liên hợp phải theo @thm:etop-pullback-functor, nên nó bảo toàn mọi giới hạn (@thm:adj-preserves-limits). Theo @lem:etop-power-exponential, vật tập lũy thừa của $X$ trong $\mathcal{E}/B$ là $\Omega_B^X$, với $\in_X$ được phân loại bởi $\operatorname{ev} \colon \Omega_B^X \times X \to \Omega_B$, trong đó $\Omega_B = \Omega \times B$. Theo phần 4 của @thm:etop-pullback-functor, $f^*(\Omega_B^X) \cong (f^*\Omega_B)^{f^*X}$ qua ánh xạ $\varphi$, và qua đẳng cấu ấy $f^*(\operatorname{ev})$ trở thành phép lấy giá trị. Theo phần 3, $\theta \colon f^*\Omega_B \cong \Omega_A$ mang $f^*(\top_B)$ đến $\top_A$. Vì $f^*$ bảo toàn các tích thớ, $f^*(\in_X)$ là tích thớ của $f^*(\top_B)$ kéo lùi theo $f^*(\operatorname{ev})$. Vậy, sau hai đẳng cấu, $f^*(\in_X)$ là vật con của $\Omega_A^{f^*X} \times f^*X$ được phân loại bởi phép lấy giá trị. Theo @lem:etop-ccc-power, đây là vật tập lũy thừa của $f^*X$.
:::

## ETCS không cho điều gì

Trong lý thuyết tập hợp của Zermelo và Fraenkel, tiên đề thay thế dựng tập $\mathbb{N} \sqcup P\mathbb{N} \sqcup PP\mathbb{N} \sqcup \cdots$. ETCS không chứng minh được rằng có một vật như vậy. Sau đây là một mô hình của ETCS không có vật ấy, được dựng trong lý thuyết tập hợp thông thường có tiên đề chọn.

Cho $\beth_\omega = \sup_n \beth_n$ (@def:crd-beth). Đây là một bản số giới hạn mạnh. Thật vậy, cho $\lambda < \beth_\omega$. Khi đó $\lambda \leq \beth_n$ với một $n$ nào đó, nên $2^\lambda \leq 2^{\beth_n} = \beth_{n+1} < \beth_{n+2} \leq \beth_\omega$. Theo @prop:etop-examples, $\mathsf{Set}_{<\beth_\omega}$ là một topos. Các giới hạn hữu hạn và các đơn cấu của nó là các giới hạn hữu hạn và các đơn cấu của $\mathsf{Set}$. Một toàn cấu $e \colon X \to Y$ trong nó là một toàn ánh. Nếu không, các ánh xạ phân loại trong $\mathsf{Set}$ của $Y$ và của ảnh của $e$ là hai ánh xạ khác nhau $Y \to \{0, 1\}$ trùng nhau sau $e$. Các ánh xạ với $f \neq g$ khác nhau tại một điểm, và $\{0\}$ khác rỗng, nên topos này có đủ phần tử toàn cục. Vì $\beth_\omega > \aleph_0$, nó có vật số tự nhiên $\mathbb{N}$ theo @sec:etop-numbers. Theo tiên đề chọn, mỗi toàn ánh trong nó có một nghịch đảo phải, và nghịch đảo phải ấy là một ánh xạ của phạm trù con. Vậy nó thỏa mãn bốn điều kiện.

Phạm trù này là một lớp thực sự, còn một mô hình của một lý thuyết là một tập. Vậy ta lấy phạm trù con đầy đủ trên các tập thuộc $V_{\omega + \omega}$. Theo @prop:cum-stage-sizes, $|V_{\omega + n}| = \beth_n$ với mỗi $n$. Vậy mỗi tập thuộc $V_{\omega + \omega}$ có ít hơn $\beth_\omega$ phần tử. Ngược lại, một tập có nhiều nhất $\beth_n$ phần tử có một song ánh với một tập con của $V_{\omega + n}$, và tập con này là một phần tử của $V_{\omega + n + 1}$. Vậy phạm trù con tương đương với $\mathsf{Set}_{<\beth_\omega}$. Bốn điều kiện không thay đổi qua một phép tương đương, nên phạm trù con là một mô hình của ETCS.

Các vật tập lũy thừa lặp của $\mathbb{N}$ trong $\mathsf{Set}_{<\beth_\omega}$ là các $P^n \mathbb{N}$, với $|P^n \mathbb{N}| = \beth_n$. Cho $Z$ là một vật bất kỳ. Khi đó $|Z| < \beth_\omega$, nên $|Z| < \beth_n$ với một $n$ nào đó, và $P^n \mathbb{N}$ không có đơn cấu nào vào $Z$. Vậy không có vật nào chứa một bản sao của mọi $P^n \mathbb{N}$, và điều đó cũng đúng trong mô hình. Leinster thêm tiên đề thay thế vào ETCS như tiên đề thứ mười một, và ông ghi chú rằng ETCS không có tiên đề ấy thì yếu hơn ZFC [@leinster2014b]. Theo trình bày của ông, ETCS tương ứng với lý thuyết tập hợp của Zermelo với tiên đề tách bị chặn và tiên đề chọn. Các chi tiết nằm ở Mục VI.10 của Mac Lane và Moerdijk [@maclanemoerdijk1992].

::: check chk:etop-etcs
1. Cho $G$ là một nhóm hữu hạn có nhiều hơn một phần tử. Topos các $G$-tập hữu hạn có đủ phần tử toàn cục không? Dùng $G$-tập $G$.
2. Trong một topos có đủ phần tử toàn cục, cho $f \colon X \to Y$ là một ánh xạ mà $x \mapsto f x$ là một song ánh từ các phần tử toàn cục của $X$ đến các phần tử toàn cục của $Y$. Chỉ ra rằng $f$ là một đẳng cấu.
3. Vì sao topos $\mathsf{Set}_{<\beth_\omega}$ cần $\beth_\omega > \aleph_0$, và điều kiện nào của @def:etop-etcs sẽ không đúng cho $\mathsf{Set}_{<\aleph_0}$?
:::
