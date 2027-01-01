---
title: "Tách một xích"
source: content/C13-monte-carlo-methods/06-general-state-chains/04-gssc-splitting.md
source_hash: "959f189a"
translator: agent
reviewed_by: ""
---

Các chứng minh cho xích đếm được trong P4 cắt quỹ đạo tại các lần quay lại một trạng thái cố định $x$. Sau mỗi lần quay lại, xích bắt đầu lại từ $x$, nên các đoạn giữa các lần quay lại là i.i.d. (@prop:cmc-excursions-iid). Một tập nhỏ cho cùng một kiểu bắt đầu lại, nhưng chỉ với xác suất $\varepsilon$ ở mỗi lần thăm. Trong mục này ta thêm một đồng xu cho biết khi nào việc bắt đầu lại xảy ra. Ý tưởng này là của Nummelin [@nummelin1978] và của Athreya và Ney [@athreyaney1978].

Trong các Mục 6.4 đến 6.7, ta cố định một tập $C \in \mathcal{E}$, một số $\varepsilon \in (0, 1)$ và một xác suất $\nu$ với
$$ P(x, B) \ge \varepsilon \, \nu(B) \quad \text{với mọi } x \in C \text{ và } B \in \mathcal{E} . $$ {#eq:gssc-one-step}
Đây là điều kiện một bước của @def:gssc-minorization. Nếu nó đúng với $\varepsilon = 1$, thì nó cũng đúng với $\varepsilon = 1/2$.

## Đồng xu và hai nhánh

Ngoài $C$ không có gì để tách. Trên $C$, ta viết $P(x, \cdot)$ thành một hỗn hợp của $\nu$ và phần còn lại. *Hạch phần dư* là
$$ R(x, B) = \frac{P(x, B) - \varepsilon \nu(B)}{1 - \varepsilon} \quad \text{với } x \in C , \qquad R(x, B) = P(x, B) \quad \text{với } x \notin C . $$
Nó là một hạch Markov (@exr:gssc-residual-kernel), và $P(x, \cdot) = \varepsilon \nu + (1 - \varepsilon) R(x, \cdot)$ với $x \in C$. Vậy một bước từ $x \in C$ có thể được thực hiện trong hai giai đoạn. Trước hết, tung một đồng xu $Y$ với $\mathbb{P}(Y = 1) = \varepsilon$. Khi $Y = 1$, rút trạng thái kế tiếp từ $\nu$, và khi $Y = 0$, rút nó từ $R(x, \cdot)$. @fig:gssc-splitting cho thấy hai nhánh.

::: figure fig:gssc-splitting {fig=c13-gssc-splitting width=0.9}
Một bước của xích tách. Trong $C$, đồng xu $Y_n$ chọn giữa $\nu$, vốn không phụ thuộc vào $X_n$, và hạch phần dư $R(X_n, \cdot)$. Ngoài $C$, đồng xu là $0$ và bước đi dùng $P$. Sau bước đi, một đồng xu mới $Y_{n+1}$ được tung nếu $X_{n+1} \in C$.
:::

Để viết điều này thành một xích, cho $\check{E} = E \times \{0, 1\}$ với σ-đại số $\mathcal{E} \otimes 2^{\{0, 1\}}$. *Hàm đồng xu* là
$$ \beta(x, 1) = \varepsilon \mathbf{1}_C(x) , \qquad \beta(x, 0) = 1 - \varepsilon \mathbf{1}_C(x) . $$
Với $h$ trên $\check{E}$, ta viết $\beta h(x) = \beta(x, 0) h(x, 0) + \beta(x, 1) h(x, 1)$, tức là trung bình của $h(x, Y)$ theo đồng xu. Cho $Q$ là hạch từ $\check{E}$ đến $E$ với $Q((x, 1), \cdot) = \nu$ khi $x \in C$ và $Q((x, y), \cdot) = R(x, \cdot)$ trong mọi trường hợp khác. Lấy trung bình theo đồng xu, $Q$ trở lại thành $P$:
$$ \beta(x, 0) \, Q((x, 0), \cdot) + \beta(x, 1) \, Q((x, 1), \cdot) = P(x, \cdot) \quad \text{với mọi } x \in E . $$ {#eq:gssc-mixture}
Với $x \in C$, vế trái là $(1 - \varepsilon) R(x, \cdot) + \varepsilon \nu$. Với $x \notin C$, nó là $R(x, \cdot) = P(x, \cdot)$.

::: definition def:gssc-split-chain (Xích tách) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
*Hạch tách* $\check{P}$ trên $\check{E}$ rút trạng thái kế tiếp từ $Q$ rồi tung một đồng xu mới:
$$ \check{P}\bigl((x, y), \, B \times \{y'\}\bigr) = \int_B \beta(x', y') \, Q((x, y), dx') . $$
Với một phân phối $\mu$ trên $E$, cho $\check{\mu}(B \times \{y\}) = \int_B \beta(x, y) \, \mu(dx)$. **Xích tách** (split chain) xuất phát từ $\mu$ là xích chính tắc $\check{X}_n = (X_n, Y_n)$ trên $\check{E}^{\mathbb{N}}$ với hạch $\check{P}$ và phân phối ban đầu $\check{\mu}$. Phân phối của nó là $\check{\mathbb{P}}_{\check{\mu}}$, và $\check{\mathcal{F}}_n = \sigma(\check{X}_0, \ldots, \check{X}_n)$.
:::

Mỗi tính đo được đều suy ra từ $P$. Ánh xạ $x \mapsto R(x, B)$ đo được vì $x \mapsto P(x, B)$ và $\mathbf{1}_C$ đo được. Vậy $Q((x, y), B)$ đo được theo $(x, y)$. Một tập của $\check{E}$ có dạng $A_0 \times \{0\} \cup A_1 \times \{1\}$, và $\check{P}$ của nó là $Q$ áp dụng cho hàm đo được bị chặn $\beta(\cdot, 0)\mathbf{1}_{A_0} + \beta(\cdot, 1)\mathbf{1}_{A_1}$. Hàm này đo được theo @prop:mkv-kernel-compose. Vậy $\check{P}$ là một hạch Markov, và @thm:mkv-ionescu-tulcea cho $\check{\mathbb{P}}_{\check{\mu}}$. Không cần phân phối có điều kiện chính quy nào, vì $R$ được cho bằng một công thức tường minh.

::: definition def:gssc-atom (Nguyên tử) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $K$ là một hạch Markov trên một không gian đo được $F$. Một tập đo được $\alpha \subseteq F$ là một **nguyên tử** (atom) của $K$ nếu $K(z, \cdot) = K(z', \cdot)$ với mọi $z, z' \in \alpha$.
:::

Mỗi trạng thái của một xích đếm được là một nguyên tử. Xích AR(1) với $\rho \ne 0$ không có nguyên tử nào có hai điểm, vì $P(x, \cdot) \ne P(x', \cdot)$ với $x \ne x'$. Xích tách có nguyên tử $\alpha = C \times \{1\}$: với mọi $\check{x} \in \alpha$, $\check{P}(\check{x}, \cdot) = \check{\nu}$, tức là phân phối $\nu$ theo sau bởi một đồng xu.

::: theorem thm:gssc-nummelin-split (Phép tách Nummelin) {lean="none: the split kernel is not in Mathlib"}
Giả sử có @eq:gssc-one-step, cho $\mu$ là một phân phối trên $E$, và cho $\alpha = C \times \{1\}$. Dưới $\check{\mathbb{P}}_{\check{\mu}}$:

1. quá trình $(X_n)$ là một xích với hạch $P$ và phân phối ban đầu $\mu$, nên phân phối của nó là $\mathbb{P}_\mu$;
2. với $n \ge 0$, một $G$ bị chặn và $\check{\mathcal{F}}_{n-1}$-đo được (một hằng số nếu $n = 0$) và một $h$ đo được bị chặn trên $\check{E}$, ta có $\check{\mathbb{E}}[G \, h(\check{X}_n)] = \check{\mathbb{E}}[G \, \beta h(X_n)]$;
3. với $n \ge 0$, $A \in \check{\mathcal{F}}_n$ và một $F$ đo được bị chặn trên không gian quỹ đạo, $\check{\mathbb{E}}[F \circ \theta_{n+1} ; A \cap \{\check{X}_n \in \alpha\}] = \check{\mathbb{P}}(A \cap \{\check{X}_n \in \alpha\}) \, \check{\mathbb{E}}_{\check{\nu}}[F]$.
:::

Phần 2 nói rằng, khi biết quá khứ và $X_n$, đồng xu $Y_n$ bằng $1$ với xác suất $\varepsilon \mathbf{1}_C(X_n)$. Phần 3 nói rằng sau một thời điểm $n$ với $X_n \in C$ và $Y_n = 1$, xích bắt đầu lại từ $\check{\nu}$, độc lập với quá khứ.

::: proof
*Kế hoạch.* (i) Lấy trung bình theo đồng xu, $Q$ trở lại thành $P$ theo @eq:gssc-mixture. (ii) Phần 2 suy ra từ dạng của $\check{P}$, hạch này tung đồng xu mới sau bước di chuyển. (iii) Phần 1 suy ra bằng quy nạp theo $n$ từ Phần 2 và (i). (iv) Phần 3 suy ra từ tính Markov, vì $\check{P}(\check{x}, \cdot) = \check{\nu}$ trên $\alpha$.

*Phần 2.* Với một $k$ đo được bị chặn trên $E$, ta cũng viết $k$ cho hàm $(x, y) \mapsto k(x)$ trên $\check{E}$. Định nghĩa của $\check{P}$ cho $\check{P}h(\check{x}) = Q(\beta h)(\check{x}) = \check{P}(\beta h)(\check{x})$, vì $\beta(x', 0) + \beta(x', 1) = 1$. Với $n = 0$, khẳng định là $\int \beta h \, d\mu$ ở cả hai vế, theo dạng của $\check{\mu}$. Với $n \ge 1$, áp dụng tính Markov của xích tách (@prop:mkv-kernel-compose, phần 3) hai lần:
$$ \check{\mathbb{E}}[G \, h(\check{X}_n)] = \check{\mathbb{E}}[G \, \check{P}h(\check{X}_{n-1})] = \check{\mathbb{E}}[G \, \check{P}(\beta h)(\check{X}_{n-1})] = \check{\mathbb{E}}[G \, \beta h(X_n)] . $$

*Phần 1.* Ta chỉ ra bằng quy nạp theo $n$ rằng $\check{\mathbb{E}}[f_0(X_0) \cdots f_n(X_n)] = \mathbb{E}_\mu[f_0(X_0) \cdots f_n(X_n)]$ với mọi $f_0, \ldots, f_n$ đo được bị chặn trên $E$. Với $n = 0$, cả hai vế là $\int f_0 \, d\mu$. Giả sử khẳng định đúng với $n$, và cho $G = f_0(X_0) \cdots f_{n-1}(X_{n-1})$. Theo tính Markov, $\check{\mathbb{E}}[G f_n(X_n) f_{n+1}(X_{n+1})] = \check{\mathbb{E}}[G \, h(\check{X}_n)]$ với $h(x, y) = f_n(x) \, Q f_{n+1}(x, y)$. Theo @eq:gssc-mixture, $\beta h = f_n \cdot P f_{n+1}$. Phần 2 và khẳng định với $n$ cho
$$ \check{\mathbb{E}}[G \, h(\check{X}_n)] = \check{\mathbb{E}}[G \, f_n(X_n) P f_{n+1}(X_n)] = \mathbb{E}_\mu[G \, f_n(X_n) P f_{n+1}(X_n)] = \mathbb{E}_\mu[G \, f_n(X_n) f_{n+1}(X_{n+1})] , $$
trong đó bước cuối là tính Markov của $P$-xích. Với các hàm chỉ thị $f_k = \mathbf{1}_{B_k}$, điều này cho các phân phối @eq:mkv-fdd, và chúng xác định phân phối trên $E^{\mathbb{N}}$ theo @thm:mkv-ionescu-tulcea.

*Phần 3.* Ánh xạ $u(\check{x}) = \check{\mathbb{E}}_{\check{x}}[F]$ đo được (@def:mkv-canonical). Theo tính Markov đơn giản @eq:mkv-simple-markov tại thời điểm $n + 1$ rồi tính Markov tại thời điểm $n$,
$$ \check{\mathbb{E}}[F \circ \theta_{n+1} ; A \cap \{\check{X}_n \in \alpha\}] = \check{\mathbb{E}}[\check{P}u(\check{X}_n) ; A \cap \{\check{X}_n \in \alpha\}] . $$
Trên $\alpha$, $\check{P}u = \int u \, d\check{\nu} = \check{\mathbb{E}}_{\check{\nu}}[F]$.
:::

Quá trình $(X_n)$ là một $P$-xích đối với lọc của chính nó, nhưng không phải đối với $(\check{\mathcal{F}}_n)$: đồng xu $Y_n$ cho biết một điều gì đó về $X_{n+1}$. Ta cũng cần xích xuất phát từ một điểm cố định $\check{x} \in \check{E}$. Vì $\check{P}(\check{x}, \cdot)$ là phân phối $Q(\check{x}, \cdot)$ theo sau bởi một đồng xu, tính Markov tại thời điểm $1$ và Phần 1 cho:
$$ \text{dưới } \check{\mathbb{P}}_{\check{x}}, \ (X_{1+n})_{n \ge 0} \text{ có phân phối } \mathbb{P}_{Q(\check{x}, \cdot)} . $$ {#eq:gssc-restart}

Với xích AR(1) và $C = [-1, 1]$, chương trình rút từ $\nu$ bằng phương pháp loại bỏ: nó rút một biến chuẩn tắc $Z$ cho đến khi $|Z| > |\rho|/s$, và trả về $\operatorname{sign}(Z)(s|Z| - |\rho|)$. Nó rút từ $R(x, \cdot)$ bằng cách rút $y$ từ $P(x, \cdot)$ và giữ $y$ với xác suất $1 - g(y)/p(x, y)$, trong đó $p(x, \cdot)$ là mật độ của $P(x, \cdot)$. Bài kiểm thử `TestSplitMixtureIsP` kiểm tra @eq:gssc-mixture tại $x = 0.7$ bằng trung bình và phương sai của hỗn hợp.

::: check chk:gssc-splitting

1. Với $x \in C$, tính $\check{P}((x, 0), B \times \{0, 1\})$ và $\check{P}((x, 1), B \times \{0, 1\})$.
2. Vì sao định nghĩa của $Q$ cho phép $Q((x, 1), \cdot) = R(x, \cdot)$ với $x \notin C$, khi đồng xu ở đó không bao giờ bằng $1$?
3. Dưới $\check{\mathbb{P}}_{\check{\mu}}$, $\check{\mathbb{P}}(Y_0 = 1)$ bằng bao nhiêu?
:::
