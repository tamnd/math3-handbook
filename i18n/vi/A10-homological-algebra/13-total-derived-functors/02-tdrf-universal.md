---
title: "Tính chất phổ dụng"
source: content/A10-homological-algebra/13-total-derived-functors/02-tdrf-universal.md
source_hash: "b959d401"
translator: agent
reviewed_by: ""
---

## Hàm tử tốt nhất trên phạm trù dẫn xuất

Cho $\mathcal{A}$ là một phạm trù abel, và cho $\mathcal{K}$ là $\mathsf{K}(\mathcal{A})$, $\mathsf{K}^+(\mathcal{A})$ hoặc $\mathsf{K}^-(\mathcal{A})$. Cho $Q\colon \mathcal{K} \to \mathcal{D}$ là thương theo các phức acyclic, nên $\mathcal{D}$ là $\mathsf{D}(\mathcal{A})$, $\mathsf{D}^+(\mathcal{A})$ hoặc $\mathsf{D}^-(\mathcal{A})$. Cho $F\colon \mathcal{K} \to \mathcal{T}$ là một hàm tử tam giác. Nếu $F$ không gửi các phức acyclic đến $0$, thì không hàm tử $G$ nào thỏa $GQ = F$. Ta tìm hàm tử gần $F$ nhất ở một phía (@fig:tdrf-universal).

::: definition def:tdrf-right (Hàm tử dẫn xuất toàn phần)
Một **hàm tử dẫn xuất toàn phần** phải của $F$ là một hàm tử $\mathbf{R}F\colon \mathcal{D} \to \mathcal{T}$ cùng với một phép biến đổi tự nhiên $\eta\colon F \to \mathbf{R}F \circ Q$ thuộc loại sau. Với mỗi hàm tử $G\colon \mathcal{D} \to \mathcal{T}$ và mỗi phép biến đổi tự nhiên $\theta\colon F \to G \circ Q$, có đúng một phép biến đổi tự nhiên $\bar\theta\colon \mathbf{R}F \to G$ với
$$ \theta_A = \bar\theta_A \circ \eta_A \quad \text{với mọi } A . $$ {#eq:tdrf-universal}
Một hàm tử dẫn xuất toàn phần trái là một hàm tử $\mathbf{L}F$ với $\varepsilon\colon \mathbf{L}F \circ Q \to F$, sao cho mỗi $G \circ Q \to F$ phân tích qua $\varepsilon$ theo đúng một cách.
:::

::: lean def:tdrf-right
:::

::: figure fig:tdrf-universal {fig=a10-tdrf-universal width=0.9}
Tính chất phổ dụng. Tam giác không giao hoán, nhưng $\eta$ đi từ $F$ đến đường vòng qua $\mathcal{D}$. Mọi đường vòng $G$ khác với một phép biến đổi $\theta$ đều nhận được nó từ $\mathbf{R}F$.
:::

Vậy $\mathbf{R}F$ là duy nhất sai khác một đẳng cấu duy nhất. Trong ngôn ngữ của F6, nó là mở rộng Kan trái của $F$ dọc theo $Q$ (@def:kan-left), và $\mathbf{L}F$ là mở rộng Kan phải. Với một hàm tử cộng tính $F\colon \mathcal{A} \to \mathcal{B}$, ta viết $\mathbf{R}F\colon \mathsf{D}^+(\mathcal{A}) \to \mathsf{D}(\mathcal{B})$ cho hàm tử dẫn xuất của $\mathsf{K}^+(\mathcal{A}) \to \mathsf{K}(\mathcal{B}) \to \mathsf{D}(\mathcal{B})$. Tương tự, $\mathbf{L}F$ bắt đầu từ $\mathsf{D}^-(\mathcal{A})$.

## Sự tồn tại

::: definition def:tdrf-adapted (Lớp tương thích) {lean="none: Mathlib không có các lớp tương thích cho một hàm tử tam giác"}
Cho $\mathcal{L}$ là một lớp các vật của $\mathcal{K}$ đóng dưới các đẳng cấu, các phép dịch chuyển và các vật thứ ba của tam giác. Nó là một **lớp tương thích với một hàm tử** $F$ ở bên phải nếu

1. với mỗi vật $A$ của $\mathcal{K}$ có một tựa đẳng cấu $A \to L$ với $L \in \mathcal{L}$;
2. $F(L) = 0$ với mỗi phức acyclic $L \in \mathcal{L}$.

Ở bên trái, các tựa đẳng cấu là $L \to A$.
:::

::: theorem thm:tdrf-existence (Sự tồn tại của các hàm tử dẫn xuất) {lean="none: thư viện này chỉ có phát biểu cho các vật nội xạ, không có cho một lớp thích nghi"}
Cho $\mathcal{L}$ là một lớp tương thích với $F$ ở bên phải.

1. $\mathbf{R}F$ tồn tại, nó là một hàm tử tam giác, và $\eta_L$ là một đẳng cấu với $L \in \mathcal{L}$.
2. Nếu $s\colon A \to L$ là một tựa đẳng cấu với $L \in \mathcal{L}$, thì $\mathbf{R}F(A) \cong F(L)$, và $\eta_A$ trở thành $F(s)$.

Điều tương tự đúng ở bên trái với các tựa đẳng cấu $L \to A$.
:::

::: proof
Ta dùng hai nhận xét. (a) Nếu $Q(g) = 0$ với $g\colon A \to B$, thì có một tựa đẳng cấu $r\colon B \to N$ với $N \in \mathcal{L}$ và $rg = 0$ trong $\mathcal{K}$. Theo @thm:tria-fractions, $gt = 0$ với một tựa đẳng cấu $t$ nào đó. Vậy $g$ phân tích qua vật thứ ba $C$ của $t$, thành $A \to C \xrightarrow{h} B$. Vì $C$ là acyclic, cấu xạ từ $B$ đến vật thứ ba của $h$ là một tựa đẳng cấu, và hợp thành của nó với $g$ là $0$. Bây giờ đi tiếp đến một vật của $\mathcal{L}$. (b) $F(s)$ là một đẳng cấu với mỗi tựa đẳng cấu $s$ giữa các vật của $\mathcal{L}$, vì vật thứ ba của $s$ là acyclic và nằm trong $\mathcal{L}$.

*Thương của $\mathcal{L}$.* Cho $\mathcal{L}_0$ là lớp các vật acyclic trong $\mathcal{L}$. Theo @thm:tria-verdier-quotient, hạn chế của $F$ lên $\mathcal{L}$ là $\bar{F}Q_{\mathcal{L}}$ với một hàm tử tam giác $\bar{F}\colon \mathcal{L}/\mathcal{L}_0 \to \mathcal{T}$. Phép nhúng cho một hàm tử tam giác $J\colon \mathcal{L}/\mathcal{L}_0 \to \mathcal{D}$.

*$J$ là một tương đương.* Mọi vật của $\mathcal{D}$ đẳng cấu với một $L$ nào đó theo điều kiện 1. Một cấu xạ $L \to M$ trong $\mathcal{D}$ là một mái $L \xrightarrow{g} Y \xleftarrow{t} M$ với một tựa đẳng cấu $t$ (@prop:dcat-roofs). Lấy một tựa đẳng cấu $r\colon Y \to N$ với $N \in \mathcal{L}$. Khi đó $L \xrightarrow{rg} N \xleftarrow{rt} M$ là cùng cấu xạ đó, và nó đến từ $\mathcal{L}/\mathcal{L}_0$. Vậy $J$ là đầy. Một cấu xạ của $\mathcal{L}/\mathcal{L}_0$ là $g$ nhân với nghịch đảo của một tựa đẳng cấu. Nếu nó là $0$ trong $\mathcal{D}$, thì $Q(g) = 0$, và $rg = 0$ như trong (a). Vì $r$ khả nghịch trong $\mathcal{L}/\mathcal{L}_0$, ở đó cũng có $g = 0$, và $J$ là trung thành.

*Hàm tử.* Với mỗi $A$ chọn một tựa đẳng cấu $s_A\colon A \to L_A$ với $L_A \in \mathcal{L}$, và $s_L = 1$ với $L \in \mathcal{L}$. Có đúng một hàm tử $P\colon \mathcal{D} \to \mathcal{L}/\mathcal{L}_0$ với $P(A) = L_A$ sao cho các $Q(s_A)$ là một đẳng cấu tự nhiên $1 \to JP$. Nó là một hàm tử liên hợp của $J$, nên nó là hàm tử tam giác theo @thm:tria-adjoint. Đặt
$$ \mathbf{R}F = \bar{F}P, \qquad \eta_A = F(s_A)\colon F(A) \to F(L_A) . $$ {#eq:tdrf-formula}

*$\eta$ là tự nhiên.* Cho $f\colon A \to B$ là một cấu xạ của $\mathcal{K}$. Viết $P(f)$ như một mái $L_A \xrightarrow{g} M \xleftarrow{t} L_B$ trong $\mathcal{L}$. Khi đó $gs_A$ và $ts_Bf$ bằng nhau trong $\mathcal{D}$. Theo (a), chúng bằng nhau trong $\mathcal{K}$ sau khi ta mở rộng $M$. Vậy $F(g)F(s_A) = F(t)F(s_B)F(f)$, và $F(t)$ khả nghịch theo (b). Điều này nói rằng $\mathbf{R}F(f)\eta_A = \eta_BF(f)$.

*Tính chất phổ dụng.* Cho $\theta\colon F \to GQ$ là tự nhiên. Trên $\mathcal{L}$ ta phải lấy $\bar\theta_L = \theta_L$, vì $\eta_L = 1$. Khi đó đẳng cấu $Q(s_A)$ cố định $\bar\theta_A$, vì $P(s_A) = 1$:
$$ \bar\theta_A = G(s_A)^{-1} \circ \theta_{L_A} . $$ {#eq:tdrf-theta}
Vậy có nhiều nhất một $\bar\theta$. Trên $\mathcal{L}$, phép biến đổi $\theta$ là tự nhiên đối với các cấu xạ của $\mathcal{L}$ và đối với nghịch đảo của các tựa đẳng cấu, nên nó là một phép biến đổi tự nhiên $\bar{F} \to GJ$. Vậy @eq:tdrf-theta là hợp thành tự nhiên $\bar{F}P \to GJP \cong G$. Cuối cùng $\bar\theta_A\eta_A = G(s_A)^{-1}\theta_{L_A}F(s_A) = \theta_A$.

Phần 2 đúng vì ta có thể chọn $s_A = s$. Phía trái là cùng phát biểu đó cho $\mathcal{A}^{\mathrm{op}}$.
:::

@fig:tdrf-recipe là quy tắc tính toán.

::: figure fig:tdrf-recipe {fig=a10-tdrf-recipe width=0.95}
Cách làm. Thay $A$ bằng một vật $L$ của lớp tương thích, rồi áp dụng $F$. Nếu một vật $L'$ khác được chọn, hai tựa đẳng cấu $L \to N \leftarrow L'$ nối nó với $L$ bên trong lớp, và $F$ biến chúng thành các đẳng cấu.
:::

Các ví dụ mà ta cần là như sau.

::: proposition prop:tdrf-classes (Bốn lớp tương thích) {lean="none: phát biểu dùng các lớp tương thích cho một hàm tử tam giác, mà Mathlib không có"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là một hàm tử cộng tính.

1. Nếu $\mathcal{A}$ có đủ vật nội xạ, thì các phức vật nội xạ bị chặn dưới là một lớp tương thích với $F$ trên $\mathsf{K}^+(\mathcal{A})$.
2. Nếu ngoài ra $F$ là khớp trái, thì các phức vật $F$-acyclic bị chặn dưới cũng là một lớp như vậy.
3. Các phức môđun K-nội xạ là một lớp tương thích với mọi hàm tử tam giác trên $\mathsf{K}(R)$.
4. Ở bên trái, các phức môđun K-xạ ảnh là một lớp tương thích. Nếu $\mathcal{A}$ có đủ vật xạ ảnh, thì các phức vật xạ ảnh bị chặn trên cũng vậy, và các phức vật $F$-acyclic bị chặn trên cũng vậy nếu $F$ là khớp phải.

Trong các phần 1 và 2, vật $\mathbf{R}F(A)$ của một vật $A$ của $\mathcal{A}$ có đối đồng điều $H^i(\mathbf{R}F(A)) = R^iF(A)$. Với một phức, đây là các hàm tử siêu dẫn xuất của @def:grss-hyperderived.
:::

::: proof
Các lớp này (sai khác đẳng cấu trong $\mathcal{K}$) đóng dưới các phép dịch chuyển và các nón. Các giải thức tồn tại theo @thm:resl-complex-injective và @thm:dcat-unbounded. Một phức acyclic $L$ trong phần 1 hoặc phần 3 có $\operatorname{Hom}_{\mathcal{K}}(L, L) = 0$, nên $L \cong 0$ và $F(L) \cong 0$. Trong phần 2, dùng @lem:drvf-acyclic-complex. Phần 4 là đối ngẫu. Phát biểu cuối cùng là công thức $\mathbf{R}F(A) = F(I)$.
:::

Một hàm tử $\mathbf{R}F$ giữ nhiều hơn các nhóm $R^iF(A)$. Một dãy khớp ngắn cho một tam giác, $\mathbf{R}F$ gửi nó đến một tam giác, và dãy đối đồng điều của tam giác này là dãy của @thm:drvf-long-exact. Nếu $F$ là khớp, thì mọi phức lập thành một lớp tương thích, và $\mathbf{R}F = F$ (@exr:tdrf-exact).

::: example ex:tdrf-hom-two (Một vật không acyclic)
Cho $F = \operatorname{Hom}(\mathbb{Z}/2, -)$ trên các nhóm abel. Khi đó $F(\mathbb{Z}) = 0$. Giải thức nội xạ $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ cho $F(\mathbb{Q}) = 0$ và $F(\mathbb{Q}/\mathbb{Z}) = \mathbb{Z}/2$ ở bậc $1$. Vậy $\mathbf{R}F(\mathbb{Z}) = \mathbb{Z}/2[-1]$, và $\eta_{\mathbb{Z}} = 0$ còn xa mới là một đẳng cấu.
:::

::: check chk:tdrf-universal
1. Cho $F\colon \mathcal{K} \to \mathcal{T}$ gửi mọi phức acyclic đến $0$. Tìm $\mathbf{R}F$ và $\eta$ từ định nghĩa.
2. Tính $\mathbf{R}F(\mathbb{Z}/4)$ với $F = \operatorname{Hom}(\mathbb{Z}/2, -)$ từ một giải thức nội xạ.
3. Vì sao điều kiện 2 của @def:tdrf-adapted không đúng với lớp mọi phức nhóm abel và $F = \operatorname{Hom}(\mathbb{Z}/2, -)$?
:::
