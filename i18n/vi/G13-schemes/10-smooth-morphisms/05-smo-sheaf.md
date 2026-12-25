---
title: "Bó các vi phân"
source: content/G13-schemes/10-smooth-morphisms/05-smo-sheaf.md
source_hash: "07c17686"
translator: agent
reviewed_by: ""
---

## Bó đối pháp

Trên một lược đồ, ta dùng phép dựng thứ hai, bằng đường chéo. Cách này không cần dán. Trước hết ta đặt tên cho thương $J/J^2$.

::: definition def:smo-conormal (Bó đối pháp) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $i : Y \to X$ là một phép nhúng các lược đồ. Vậy $i$ là một phép nhúng đóng vào một lược đồ con mở $O$ của $X$. Gọi $\mathcal{I} \subseteq \mathcal{O}_O$ là bó iđêan tựa mạch lạc của nó (@thm:qcoh-closed). **Bó đối pháp** của $Y$ trong $X$ là bó tựa mạch lạc $i^\ast\mathcal{I}$ trên $Y$. Ta viết nó là $\mathcal{I}/\mathcal{I}^2$, vì nó là môđun $J/J^2$ trên $\operatorname{Spec} B/J \subseteq \operatorname{Spec} B$.
:::

Một tập mở nhỏ hơn $O'$ với $i(Y) \subseteq O'$ cho cùng một bó, vì phép kéo lùi chỉ dùng các thớ của bó tại các điểm của $Y$. Vậy với hai cách chọn $O$, ta so sánh trên phần giao của chúng. Với một cấu xạ $X \to S$, đường chéo $\Delta : X \to X \times_S X$ là một phép nhúng (@prop:vlc-diagonal).

::: definition def:smo-sheaf (Bó các vi phân) {lean="none: Mathlib không có bó vi phân của một cấu xạ lược đồ"}
Cho $X \to S$ là một cấu xạ của các lược đồ. **Bó các vi phân** $\Omega_{X/S}$ là bó đối pháp của đường chéo $\Delta : X \to X \times_S X$. Với một hàm $b \in \mathcal{O}_X(U)$, gọi $db \in \Omega_{X/S}(U)$ là lớp của $q^\flat(b) - p^\flat(b)$, trong đó $p$ và $q$ là hai phép chiếu của $X \times_S X$.
:::

Với $S = \operatorname{Spec} A$, ta viết $\Omega_{X/A}$. Mệnh đề tiếp theo nói rằng bó này được dán từ các môđun của Mục 10.2. Vậy một định nghĩa bằng cách dán cho cùng một bó.

::: proposition prop:smo-affine-sheaf (Vi phân trên các tập afin) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $f : X \to S$ là một cấu xạ, và cho $U = \operatorname{Spec} B \subseteq X$ và $V = \operatorname{Spec} A \subseteq S$ là các tập mở afin với $f(U) \subseteq V$. Khi đó $\Omega_{X/S}|_U$ là bó của $B$-môđun $\Omega_{B/A}$, và $d$ là phép suy dẫn phổ dụng. Với các tập afin nhỏ hơn $U' \subseteq U$ và $V' \subseteq V$ có $f(U') \subseteq V'$, phép thu hẹp $\Omega_{B/A} \to \Omega_{B'/A'}$ gửi $db$ đến $d(b|_{U'})$.
:::

::: proof
Tích thớ $U \times_V U = \operatorname{Spec}(B \otimes_A B)$ là một lược đồ con mở của $X \times_S X$ (@lem:fpr-open), và $\Delta^{-1}(U \times_V U) = U$ (@prop:vlc-diagonal). Trên nó, $\Delta$ là phép nhúng đóng của phép nhân $B \otimes_A B \to B$. Vậy $\Omega_{X/S}|_U$ là bó của $I/I^2$. Bây giờ dùng @prop:smo-diagonal. Lớp của $q^\flat(b) - p^\flat(b)$ là lớp của $1 \otimes b - b \otimes 1$. Cách mô tả này của $db$ không phụ thuộc vào $U$ và $V$, và điều đó cho khẳng định cuối.
:::

::: proposition prop:smo-sheaf-rules (Các quy tắc cho bó các vi phân) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $f : X \to Y$ là một cấu xạ của các lược đồ trên $S$.

1. Dãy $f^\ast\Omega_{Y/S} \to \Omega_{X/S} \to \Omega_{X/Y} \to 0$ là khớp, trong đó $db \mapsto d(f^\flat(b))$ ở ánh xạ thứ nhất.
2. Cho $f$ là một phép nhúng đóng với iđêan $\mathcal{I}$. Khi đó dãy $\mathcal{I}/\mathcal{I}^2 \to f^\ast\Omega_{Y/S} \to \Omega_{X/S} \to 0$ là khớp, trong đó $b \mapsto db$ ở ánh xạ thứ nhất.
3. Cho $S' \to S$ là một cấu xạ và $g : X \times_S S' \to X$ là phép chiếu. Khi đó $g^\ast\Omega_{X/S} \cong \Omega_{X \times_S S'/S'}$.
4. Nếu $X \to S$ có kiểu hữu hạn địa phương thì $\Omega_{X/S}$ có kiểu hữu hạn. Nếu $X \to S$ trình bày hữu hạn địa phương thì về mặt địa phương $\Omega_{X/S}$ là đối hạt nhân của một ánh xạ $\mathcal{O}^m \to \mathcal{O}^n$.
:::

::: proof
Với phần 1, phủ $X$ bằng các tập mở afin $U$ nằm trên các tập mở afin của $Y$ và của $S$. Với phần 2, lấy $U = f^{-1}(V)$ với $V$ afin và mở trong $Y$, trên một tập mở afin của $S$. Với phần 3, cho $U$ nằm trên $V$ trong $S$, và lấy các tích $U \times_V V'$ với $V'$ afin và mở trong $S'$ trên $V$. Trên các tập này, các ánh xạ là các ánh xạ của @thm:smo-sequences và @prop:smo-base-change. Chúng được cho bởi các công thức trên các phần tử $db$. Vậy các ánh xạ trên hai tập như thế trùng nhau trên mỗi tập như thế trong phần giao, và chúng dán lại thành các cấu xạ của các bó (@lem:lrs-glue-maps). Tính khớp và tính chất “là đẳng cấu” có tính địa phương. Phần 4 là @prop:smo-jacobian.
:::

## Không gian xạ ảnh

Cho $A$ là một vành và $P = \mathbb{P}^1_A$, với $t = x_1/x_0$ trên $U_0$ và $s = 1/t$ trên $U_1$. Bó $\Omega_{P/A}$ là tự do trên $U_0$ với cơ sở $dt$, và trên $U_1$ với cơ sở $ds$. Trên phần giao, $ds = -t^{-2}dt$. Bó $\mathcal{O}(-2)$ có các cơ sở $x_0^{-2}$ và $x_1^{-2} = t^{-2}x_0^{-2}$ (@eq:qcoh-twist-basis). Vậy $dt \mapsto x_0^{-2}$ và $ds \mapsto -x_1^{-2}$ cho một đẳng cấu $\Omega_{P/A} \cong \mathcal{O}(-2)$. Một vi phân không có cực điểm trên đường thẳng xạ ảnh là $0$.

Trong số chiều cao hơn, không có một lũy thừa duy nhất của một tọa độ như vậy. Hãy nâng một hàm từ $\mathbb{P}^n$ lên không gian của các tọa độ $x_0, \dots, x_n$. Ở đó vi phân của nó là $\sum_j (\partial g/\partial x_j)\,dx_j$. Vi phân này cho $0$ dọc theo mỗi đường thẳng qua gốc tọa độ, vì $g$ là hằng trên một đường thẳng như vậy (@fig:smo-euler).

::: figure fig:smo-euler {fig=g13-smo-euler width=0.8}
Mặt phẳng bỏ đi gốc tọa độ, nằm trên đường thẳng xạ ảnh. Các đường thẳng qua gốc tọa độ là các thớ. Vectơ $(x_0, x_1)$ tại một điểm là hướng dọc theo thớ, và một vi phân đến từ $\mathbb{P}^1$ bằng $0$ trên nó.
:::

::: theorem thm:smo-euler (Dãy Euler) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $A$ là một vành, $n \ge 0$ và $P = \mathbb{P}^n_A$. Có một dãy khớp các $\mathcal{O}_P$-môđun
$$ 0 \to \Omega_{P/A} \xrightarrow{\ \theta\ } \mathcal{O}(-1)^{n + 1} \xrightarrow{\ \varphi\ } \mathcal{O} \to 0, \qquad \varphi(g_0, \dots, g_n) = \sum_j x_jg_j, \qquad \theta(dg) = \Bigl(\frac{\partial g}{\partial x_0}, \dots, \frac{\partial g}{\partial x_n}\Bigr) , $$ {#eq:smo-euler}
gọi là **dãy Euler**. Trên mỗi $U_i = D_+(x_i)$, cả ba số hạng đều tự do, và dãy chẻ ra.
:::

::: proof
Cho $U_i = \operatorname{Spec} A_i$ với $A_i = A[x_0/x_i, \dots, x_n/x_i]$. Các lát cắt của $\mathcal{O}(-1)$ trên $U_i$ là $x_i^{-1}A_i$, tức là các phần tử bậc $-1$ của $A[x_0, \dots, x_n]_{x_i}$. Gọi $e_0, \dots, e_n$ là cơ sở chính tắc.

*Hạt nhân của $\varphi$.* Lát cắt $x_i^{-1}e_i$ có ảnh là $1$. Vậy $\varphi$ là toàn ánh trên $U_i$, và nó chẻ ra. Nếu $\sum_j x_jg_j = 0$ thì $g_i = -\sum_{j \neq i} (x_j/x_i)g_j$. Vậy $(g_j) = \sum_{j \neq i} (x_ig_j)v_j$ với
$$ v_j = \frac{1}{x_i}\,e_j - \frac{x_j}{x_i^2}\,e_i . $$ {#eq:smo-euler-basis}
Ngược lại, $\varphi(v_j) = 0$. Do đó các $v_j$ với $j \neq i$ là một cơ sở của $(\ker\varphi)(U_i)$ trên $A_i$.

*Ánh xạ $\theta$.* Với $g \in A_i$, các đạo hàm $\partial g/\partial x_j$ trong $A[x_0, \dots, x_n]_{x_i}$ có bậc $-1$. Một đơn thức $x_0^{m_0} \cdots x_n^{m_n}$ với các số mũ nguyên thỏa mãn $\sum_j x_j\,\partial/\partial x_j(x_0^{m_0} \cdots x_n^{m_n}) = (m_0 + \dots + m_n)\,x_0^{m_0} \cdots x_n^{m_n}$. Đây là công thức Euler. Với $g \in A_i$, nó cho $\sum_j x_j\,\partial g/\partial x_j = 0$. Vậy $g \mapsto (\partial g/\partial x_j)_j$ là một $A$-phép suy dẫn $A_i \to (\ker\varphi)(U_i)$. Nó cho một ánh xạ tuyến tính $\theta_i$ trên $\Omega_{A_i/A}$ với $\theta_i(d(x_j/x_i)) = v_j$. Các $d(x_j/x_i)$ với $j \neq i$ là một cơ sở của $\Omega_{A_i/A}$, nên $\theta_i$ là một đẳng cấu lên $(\ker\varphi)(U_i)$.

*Dán.* Trên $U_i \cap U_l$, cả $\theta_i$ và $\theta_l$ đều gửi $dg$ đến vectơ các đạo hàm của $g$. Vậy chúng trùng nhau, và chúng dán lại thành $\theta$.
:::

Với $n = 0$, ta có $P = \operatorname{Spec} A$, $\Omega_{P/A} = 0$, và $\varphi$ là đẳng cấu $g \mapsto x_0g$. Với $n \ge 1$, bó $\mathcal{O}(-1)$ không có lát cắt nào ngoài $0$ (@thm:qcoh-sections). Vậy $\Gamma(\mathbb{P}^n_A, \Omega_{P/A}) = 0$ với mọi $n$: trên cả không gian xạ ảnh, không tồn tại vi phân nào ngoài $0$.

::: check chk:smo-sheaf
1. Cho $X \to S$ là một phép nhúng mở, hoặc một phép nhúng đóng. Bó $\Omega_{X/S}$ là gì?
2. Viết $\theta$ với $n = 1$ trên $U_0$, và so sánh nó với $\Omega_{P/A} \cong \mathcal{O}(-2)$.
3. Cho $X = Y \times_S Z$ với các phép chiếu $p$ và $q$. Bạn có ánh xạ $p^\ast\Omega_{Y/S} \to \Omega_{X/S}$ nào? Tính đối hạt nhân của nó.
4. Tìm bó đối pháp của điểm đóng $(0, 0)$ trong $\mathbb{A}^2_k$, và số chiều của nó.
:::
