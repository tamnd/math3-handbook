---
title: "Tính tối giản và tập nhỏ"
source: content/C13-monte-carlo-methods/06-general-state-chains/03-gssc-irreducible.md
source_hash: "4609ef91"
translator: agent
reviewed_by: ""
---

Trên một không gian đếm được, một xích tối giản có thể đi từ mọi trạng thái đến mọi trạng thái. Trên $\mathbb{R}$ không có điểm đơn lẻ nào được chạm tới, nên thay vào đó ta đòi hỏi rằng mọi tập có cỡ dương đều được chạm tới. Cỡ được đo bằng một độ đo $\varphi$ do ta chọn.

::: definition def:gssc-phi-irreducible (Hạch φ-tối giản) {lean="none: the counterpart is ProbabilityTheory.Kernel.IsIrreducible, which allows n = 0; the two forms agree, see the text; no tie yet"}
Cho $\varphi \ne 0$ là một độ đo σ-hữu hạn trên $\mathcal{E}$. Một hạch $P$ là **φ-tối giản** nếu với mọi $A \in \mathcal{E}$ có $\varphi(A) > 0$ và mọi $x \in E$, tồn tại một $n \ge 1$ với $P^n(x, A) > 0$.
:::

Mathlib đòi hỏi cùng điều đó với $n \ge 0$. Hai dạng này tương đương. Nếu điều kiện với $n \ge 0$ đúng và $\varphi(A) > 0$, thì $h(y) = \sum_{n \ge 0} 2^{-n} P^n(y, A)$ dương tại mọi $y$. Vậy $Ph(x) > 0$, và một $P^{n+1}(x, A)$ nào đó dương.

Xích AR(1) là tối giản đối với độ đo Lebesgue $\varphi$. Mật độ của $P(x, \cdot)$ dương ở mọi nơi, nên $P(x, A) > 0$ mỗi khi $\varphi(A) > 0$.

Tính tối giản nói rằng xích có thể đi đến mọi nơi. Để so sánh hai điểm xuất phát, ta cần nhiều hơn: một tập mà từ đó bước kế tiếp có một phần không phụ thuộc vào điểm xuất phát.

::: definition def:gssc-minorization (Điều kiện chặn dưới) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Một tập $C \in \mathcal{E}$ thỏa mãn **điều kiện chặn dưới** với một số nguyên $m \ge 1$, một số $\varepsilon > 0$ và một xác suất $\nu$ trên $\mathcal{E}$ nếu
$$ P^m(x, B) \ge \varepsilon \, \nu(B) \quad \text{với mọi } x \in C \text{ và } B \in \mathcal{E} . $$ {#eq:gssc-minorization}
Điều kiện là *một bước* nếu $m = 1$.
:::

::: definition def:gssc-small-set (Tập nhỏ) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Một tập $C \in \mathcal{E}$ là một **tập nhỏ** nếu nó thỏa mãn điều kiện chặn dưới với một bộ $m$, $\varepsilon$ và $\nu$ nào đó. Khi đó ta gọi $C$ là một tập $(m, \varepsilon, \nu)$-nhỏ.
:::

Lấy $B = E$ trong @eq:gssc-minorization: khi đó $\varepsilon \le 1$. Trên một không gian đếm được, mỗi trạng thái đơn lẻ $x$ là tập nhỏ, với $m = 1$, $\varepsilon = 1$ và $\nu = P(x, \cdot)$. Một tập con của một tập nhỏ là tập nhỏ. Trên một không gian tổng quát, các điểm quá nhỏ để có ích, và một tập nhỏ đóng vai trò của một trạng thái. Từ mọi $x \in C$, một phần khối lượng $\varepsilon$ của phân phối của $X_m$ là cùng một độ đo $\varepsilon \nu$. @fig:gssc-kernel cho thấy phần này đối với xích AR(1).

::: figure fig:gssc-kernel {fig=c13-gssc-kernel width=0.85}
Các mật độ của $P(x, \cdot) = \mathcal{N}(0.9x, 0.19)$ với $x = -1, 0, 1$, và hàm $g$ của @prop:gssc-ar1-small với $C = [-1, 1]$, được tô bóng. Mỗi mật độ nằm trên $g$. Diện tích phần tô bóng là $\varepsilon = 0.03895$, và $g/\varepsilon$ là phân phối $\nu$.
:::

::: proposition prop:gssc-ar1-small (Các tập compact là tập nhỏ đối với AR(1)) {lean="none: the AR(1) kernel is not in Mathlib"}
Với xích AR(1) có $\rho \ne 0$, cho $c > 0$ và $C = [-c, c]$, và cho $g$ là mật độ của $\mathcal{N}(0, s^2)$ được đẩy ra xa thêm $|\rho| c$:
$$ g(y) = \frac{1}{s\sqrt{2\pi}} \exp\Bigl(-\frac{(|y| + |\rho| c)^2}{2s^2}\Bigr) . $$
Khi đó $P(x, dy) \ge g(y) \, dy$ với mọi $x \in C$. Vậy $C$ là $(1, \varepsilon, \nu)$-nhỏ với $\varepsilon = 2\Phi(-|\rho| c/s)$ và $\nu(dy) = g(y) \, dy/\varepsilon$, trong đó $\Phi$ là hàm phân phối chuẩn tắc. Mọi tập Borel bị chặn đều là tập nhỏ.
:::

::: proof
Với $|x| \le c$ và $y$ thực, $|y - \rho x| \le |y| + |\rho| c$, nên mật độ của $P(x, \cdot)$ tại $y$ không nhỏ hơn $g(y)$. Hàm $g$ chẵn, nên
$$ \int g = 2 \int_0^\infty \frac{1}{s\sqrt{2\pi}} e^{-(y + |\rho| c)^2/(2s^2)} \, dy = 2\Bigl(1 - \Phi\bigl(|\rho| c/s\bigr)\Bigr) = 2\Phi(-|\rho| c/s) . $$
Đây là $\varepsilon$, và $\nu = g/\varepsilon$ là một mật độ xác suất. Một tập Borel bị chặn nằm trong một $[-c, c]$ nào đó, và một tập con của một tập nhỏ là tập nhỏ.
:::

Với $\rho = 0.9$ và $c = 1$ ta có $s = 0.43589$, $|\rho| c/s = 2.0647$ và $\varepsilon = 0.03895$. Với $c = 1/2$ hằng số là $\varepsilon = 0.3019$, và với $c = 2$ nó là $3.636 \cdot 10^{-5}$. Một tập nhỏ là một sự dung hòa: một $C$ lớn hơn được thăm thường xuyên hơn, nhưng mỗi lần thăm cho một $\varepsilon$ nhỏ hơn.

Với $\rho = 0$ các bước là i.i.d., và toàn bộ đường thẳng là tập nhỏ với $\varepsilon = 1$ và $\nu = \mathcal{N}(0, 1)$.

## Tập nhỏ có tồn tại không?

Với xích AR(1), ta đã tìm các tập nhỏ bằng tay. Nói chung, một xích φ-tối giản luôn có tập nhỏ, dưới một điều kiện nhẹ trên $\mathcal{E}$. Ta phát biểu định lý và không chứng minh nó ở đây. @exr:gssc-small-sets-exist đi theo chứng minh của Meyn và Tweedie.

::: theorem thm:gssc-small-sets-exist (Tập nhỏ tồn tại) {lean="none: small sets are not in Mathlib"}
Cho $\mathcal{E}$ là sinh đếm được, và cho $P$ là φ-tối giản. Khi đó mọi $A \in \mathcal{E}$ có $\varphi(A) > 0$ đều chứa một tập nhỏ $C$ có $\varphi(C) > 0$.
:::

Đây là [@robertsrosenthal2004, Theorem 19], nơi kết quả được ghi công cho Jain và Jamison [@jainjamison1967]. Một chứng minh có trong [@meyntweedie1993, Theorems 5.2.1 and 5.2.2]. σ-đại số Borel của $\mathbb{R}^d$ là sinh đếm được, bởi các hình cầu có tâm hữu tỉ và bán kính hữu tỉ. Số $m$ mà định lý cho có thể lớn hơn $1$.

Phép tách của mục sau cần một điều kiện một bước. Khi chỉ $P^m$ có một điều kiện chặn dưới, ta áp dụng phép tách cho *khung $m$ bước*, tức là xích $X_0, X_m, X_{2m}, \ldots$ với hạch $P^m$. Một phân phối $\pi$ bất biến đối với $P$ thì bất biến đối với $P^m$. Một giới hạn của các trung bình dọc theo khung cho một giới hạn dọc theo xích khi ta kết hợp $m$ khung xuất phát tại $X_0, \ldots, X_{m-1}$. Trong chương này ta phát biểu các định lý với $m = 1$.

Tập nhỏ có độ đo dương không nhất thiết tồn tại. Phép quay đường tròn một góc vô tỉ là một xích tất định, nên mỗi tập nhỏ khác rỗng của nó chỉ có một điểm, và không tập nhỏ nào có độ dài dương (@exr:gssc-rotation).

::: check chk:gssc-irreducible

1. Xích AR(1) với $\rho = 0.9$ có tối giản đối với $\mathcal{N}(0, 1)$ không? Đối với $\delta_0$ thì sao?
2. Cho $C$ là $(1, \varepsilon, \nu)$-nhỏ, và cho $P(x, C) \ge \delta > 0$ với mọi $x$ trong một tập $D$. Chỉ ra rằng $D$ là $(2, \delta\varepsilon, \nu)$-nhỏ.
3. Vì sao không tập nào có điều kiện chặn dưới một bước lại có thể có $\varepsilon > 1$?
:::
