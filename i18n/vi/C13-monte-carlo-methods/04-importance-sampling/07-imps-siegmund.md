---
title: "Thuật toán Siegmund"
source: content/C13-monte-carlo-methods/04-importance-sampling/07-imps-siegmund.md
source_hash: "331782bc"
translator: agent
reviewed_by: ""
---

Một công ty bảo hiểm bắt đầu với vốn $u$, và các khoản lỗ của nó tạo thành một bước ngẫu nhiên có độ trôi âm. Phá sản là biến cố mà bước ngẫu nhiên có lúc vượt lên trên $u$. Xác suất của nó giảm như $e^{-\gamma u}$, nên Monte Carlo thô thất bại khi $u$ lớn, và nó còn cần các quỹ đạo có độ dài không bị chặn. Ước lượng Siegmund giải quyết cả hai vấn đề, và sai số tương đối của nó luôn bị chặn với mọi $u$ [@siegmund1976].

## Bước ngẫu nhiên và phép nghiêng của nó

Cho $X, X_1, X_2, \ldots$ độc lập cùng phân phối với $\mathbb{E} X < 0$, $\mathbb{P}(X > 0) > 0$ và $X \le b$ với một hằng số $b > 0$. Đặt $S_0 = 0$, $S_n = X_1 + \cdots + X_n$, và với $u > 0$ đặt

$$ \tau = \inf\{ n \ge 1 : S_n > u \} , \qquad \psi(u) = \mathbb{P}(\tau < \infty) = \mathbb{P}\Big( \sup_n S_n > u \Big) . $$

Thời điểm $\tau$ là một [[stopping-time|thời điểm dừng]] (@def:mart-stopping-time), với giá trị $\infty$ khi bước ngẫu nhiên không bao giờ vượt qua $u$.

Vì $X \le b$, hàm sinh tích lũy $\Lambda(\theta) = \log \mathbb{E} e^{\theta X}$ hữu hạn với $\theta \ge 0$. Hàm này lồi, với $\Lambda(0) = 0$ và đạo hàm phải $\Lambda'(0) = \mathbb{E} X < 0$, và $\Lambda(\theta) \to \infty$ khi $\theta \to \infty$, vì $\mathbb{P}(X > 0) > 0$. Với $0 < \theta \le 1$, thương $(e^{\theta X} - 1)/\theta$ không quá biến khả tích $e^{X} - 1$, và nó giảm về $X$ khi $\theta \downarrow 0$, vì $\theta \mapsto e^{\theta x}$ lồi. Theo định lý hội tụ đơn điệu, $(\mathbb{E} e^{\theta X} - 1)/\theta \to \mathbb{E} X < 0$. Do đó $\Lambda(\theta_1) < 0$ với một $\theta_1 > 0$ nào đó. Theo định lý hội tụ bị trội, với cận $e^{\theta X} \le e^{Tb}$ cho $0 \le \theta \le T$, $\Lambda$ liên tục trên $[0, \infty)$, nên nó có một nghiệm trong $(\theta_1, \infty)$. Không thể có một nghiệm $\gamma'$ trong $(0, \theta_1)$: tính lồi trên $[0, \theta_1]$ sẽ cho $0 = \Lambda(\gamma') \le (\gamma'/\theta_1) \Lambda(\theta_1) < 0$. Cũng không thể có hai nghiệm $\gamma_1 < \gamma_2$ trong $(\theta_1, \infty)$: tính lồi trên $[\theta_1, \gamma_2]$ sẽ cho $\Lambda(\gamma_1) < 0$. Vậy có đúng một $\gamma > 0$ với

$$ \Lambda(\gamma) = 0 , \quad \text{tức là} \quad \mathbb{E} e^{\gamma X} = 1 . $$ {#eq:imps-cramer-root}

Ta gọi $\gamma$ là *nghiệm Cramér*. Nó đóng vai trò của $R$ trong @prop:ldev-lundberg, với các bước $Z_i = Y_i - cT_i$ của mô hình đó. Cho $\tilde{\mathbb{P}}$ là một xác suất mà dưới nó các $X_i$ độc lập cùng phân phối với phân phối nghiêng $e^{\gamma x} \mathbb{P}(X \in dx)$ của @def:ldev-tilted. Vì $\Lambda(\gamma) = 0$, đây là một xác suất. Kỳ vọng $\Lambda'(\gamma)$ của nó dương: $\Lambda'$ tăng ngặt trên $(0, \infty)$ theo phần 4 của @prop:ldev-tilted-mean, và giá trị trung bình của nó trên $[0, \gamma]$ là $(\Lambda(\gamma) - \Lambda(0))/\gamma = 0$.

::: definition def:imps-siegmund-estimator (Ước lượng Siegmund) {lean="none: Mathlib has no name for this estimator"}
Chạy bước ngẫu nhiên dưới $\tilde{\mathbb{P}}$ cho đến thời điểm $\tau$, và trả về $R = e^{-\gamma S_\tau}$. Trung bình của $N$ bản sao độc lập của $R$ là **ước lượng Siegmund** của $\psi(u)$.
:::

```go file=examples/C13/impsamp/impsamp.go region=siegmund
s := 0.0
for s <= u {
    s += tilted()
}
return math.Exp(-gamma * s)
```

Dưới $\tilde{\mathbb{P}}$, bước ngẫu nhiên trôi lên, nên vòng lặp kết thúc. Dưới phân phối ban đầu, vòng lặp sẽ chạy mãi mãi với xác suất $1 - \psi(u)$.

::: theorem thm:imps-siegmund (Ước lượng Siegmund có sai số tương đối bị chặn) {lean="none: the change of law is MeasureTheory.integral_toReal_rnDeriv_mul; the theorem is not in Mathlib"}
Với các giả thiết trên, với mọi $u > 0$:

1. $\tau < \infty$ $\tilde{\mathbb{P}}$-hầu chắc chắn, và $\tilde{\mathbb{E}} R = \psi(u)$.
2. $\tilde{\mathbb{E}} R^2 \le e^{-2\gamma u}$, và $e^{-\gamma(u + b)} \le \psi(u) \le e^{-\gamma u}$.
3. $\operatorname{Var}_{\tilde{\mathbb{P}}}(R)/\psi(u)^2 \le e^{2\gamma b} - 1$.

Vậy họ $R = R_u$, $u > 0$, có sai số tương đối bị chặn.
:::

::: proof
*Kế hoạch.* Trên mỗi biến cố $\{\tau = n\}$, phép đổi phân phối là phép nghiêng của @prop:ldev-tilted-mean với $n$ bước. Phần vượt quá $S_\tau - u$ nằm trong $(0, b]$, và điều này cho mọi cận.

*Phần 1.* Dưới $\tilde{\mathbb{P}}$, các $X_i$ có kỳ vọng hữu hạn dương $\Lambda'(\gamma)$. Theo luật mạnh số lớn, $S_n/n \to \Lambda'(\gamma) > 0$ hầu chắc chắn, nên $S_n \to \infty$ và $\tau < \infty$ hầu chắc chắn. Biến cố $\{\tau = n\}$ chỉ phụ thuộc vào $X_1, \ldots, X_n$. Phân phối đồng thời của $X_1, \ldots, X_n$ dưới $\tilde{\mathbb{P}}$ là phân phối của phần 2 của @prop:ldev-tilted-mean với $\theta = \gamma$ và $\Lambda(\gamma) = 0$. Vậy phần 3 cho

$$ \mathbb{P}(\tau = n) = \tilde{\mathbb{E}}\big[ e^{-\gamma S_n} \mathbf{1}\{\tau = n\} \big] = \tilde{\mathbb{E}}\big[ R \, \mathbf{1}\{\tau = n\} \big] . $$

Cộng lại theo $n \ge 1$. Theo định lý hội tụ đơn điệu, $\psi(u) = \tilde{\mathbb{E}}[R \, \mathbf{1}\{\tau < \infty\}] = \tilde{\mathbb{E}} R$.

*Phần 2.* Tại thời điểm $\tau$, $S_\tau > u$. Ngoài ra $S_{\tau - 1} \le u$, hoặc vì $\tau - 1 \ge 1$ nằm trước lần vượt đầu tiên, hoặc vì $S_0 = 0 < u$. Vậy $u < S_\tau \le u + X_\tau \le u + b$, và

$$ e^{-\gamma(u + b)} \le R < e^{-\gamma u} . $$

Lấy kỳ vọng dưới $\tilde{\mathbb{P}}$, và dùng phần 1: $e^{-\gamma(u + b)} \le \psi(u) \le e^{-\gamma u}$. Bình phương rồi lấy kỳ vọng: $\tilde{\mathbb{E}} R^2 \le e^{-2\gamma u}$.

*Phần 3.* $\operatorname{Var}(R)/\psi(u)^2 = \tilde{\mathbb{E}} R^2/\psi(u)^2 - 1 \le e^{-2\gamma u}/e^{-2\gamma(u + b)} - 1 = e^{2\gamma b} - 1$.
:::

Cận trên $\psi(u) \le e^{-\gamma u}$ lại là bất đẳng thức Lundberg, ở đây là một kết quả phụ. @exr:imps-lundberg chứng minh nó theo một cách thứ ba, với [[martingale|martingale]] $e^{\gamma S_n}$ và @thm:mart-optional-stopping, tức [[optional-stopping-theorem|định lý dừng tùy chọn]].

## Một ví dụ có lời giải

Cho $X$ có phân phối đều trên $[-1.2, 1]$, nên $\mathbb{E} X = -0.1$ và $b = 1$. Khi đó @eq:imps-cramer-root trở thành $(e^{\gamma} - e^{-1.2\gamma})/(2.2\gamma) = 1$, và phương pháp chia đôi cho $\gamma = 0.500839$. Phân phối nghiêng có mật độ tỉ lệ với $e^{\gamma x}$ trên $[-1.2, 1]$ và kỳ vọng $0.098032$, và chương trình rút từ phân phối này bằng phương pháp nghịch đảo. Cận của phần 3 là $e^{2\gamma} - 1 = 1.7228$. Với $N = 10^5$ lần chạy và hạt giống $(2026, 9)$:

| $u$ | giá trị ước lượng | sai số chuẩn | độ lệch chuẩn tương đối của $R$ | $e^{-\gamma(u+1)}$ | $e^{-\gamma u}$ | trung bình của $\tau$ |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $7.013698 \cdot 10^{-2}$ | $2.47 \cdot 10^{-5}$ | $0.1115$ | $4.9537 \cdot 10^{-2}$ | $8.1741 \cdot 10^{-2}$ | $54.5$ |
| 10 | $5.733892 \cdot 10^{-3}$ | $2.02 \cdot 10^{-6}$ | $0.1112$ | $4.0492 \cdot 10^{-3}$ | $6.6816 \cdot 10^{-3}$ | $105.5$ |
| 20 | $3.831709 \cdot 10^{-5}$ | $1.35 \cdot 10^{-8}$ | $0.1115$ | $2.7055 \cdot 10^{-5}$ | $4.4644 \cdot 10^{-5}$ | $207.5$ |
| 50 | $1.142357 \cdot 10^{-11}$ | $4.02 \cdot 10^{-15}$ | $0.1114$ | $8.0705 \cdot 10^{-12}$ | $1.3317 \cdot 10^{-11}$ | $513.6$ |

Độ lệch chuẩn tương đối của một bản sao của $R$ là $0.111$ với mọi $u$, nhỏ hơn rất nhiều so với cận $\sqrt{1.7228} = 1.31$. Các giá trị ước lượng nằm giữa hai cận của phần 2. Trung bình của $\tau$ lớn hơn $u/0.098$ một chút; đó là thời gian để độ trôi nghiêng đi hết quãng $u$. Vậy chi phí của một lần chạy chỉ tăng tuyến tính theo $u$.

Để so sánh, Monte Carlo thô đã chạy $10^5$ bước ngẫu nhiên dài $1500$ bước với hạt giống $(2026, 10)$ tại $u = 5$. Nó cho $6.962 \cdot 10^{-2}$ với sai số chuẩn $8.05 \cdot 10^{-4}$, gấp 33 lần sai số của ước lượng Siegmund. Ngoài ra, 93 phần trăm số bước ngẫu nhiên của nó chạy hết cả 1500 bước, so với trung bình 54.5 bước cho một bước ngẫu nhiên nghiêng. Nó cũng có độ chệch, vì một bước ngẫu nhiên có thể vượt qua $u$ sau bước thứ $1500$. Tại $u = 50$, nó sẽ cần khoảng $9 \cdot 10^{10}$ bước ngẫu nhiên cho một lần trúng. @fig:imps-siegmund cho thấy các quỹ đạo của cả hai loại với $u = 10$.

::: figure fig:imps-siegmund {fig=c13-imps-siegmund width=0.85}
Các quỹ đạo của bước ngẫu nhiên có gia số phân phối đều trên $[-1.2, 1]$, với $u = 10$ (đường nét đứt). Các đường mảnh màu xám: năm quỹ đạo dưới phân phối ban đầu, trôi xuống với tốc độ $0.1$ và không đạt tới $u$. Các đường đậm: năm quỹ đạo dưới phân phối nghiêng, trôi lên với tốc độ $0.098$ và dừng khi chúng vượt qua $u$.
:::

::: check chk:imps-siegmund

1. Với một bước $X$ có $\mathbb{P}(X = 1) = 1/3$ và $\mathbb{P}(X = -1) = 2/3$, hãy tìm $\gamma$ và $\psi(u)$ với một số nguyên $u \ge 0$.
2. Vì sao ước lượng Siegmund không cần cắt độ dài quỹ đạo, còn Monte Carlo thô thì cần?
3. Phần 3 của @thm:imps-siegmund cho điều gì khi $X \le b$ với $b$ nhỏ?
:::
