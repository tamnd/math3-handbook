---
title: "Sau ε₀"
source: content/F13-proof-theory/11-predicativity/01-pdic-opening.md
source_hash: "66b590ef"
translator: agent
reviewed_by: ""
---

Trong Chương 4, số học Peano đạt tới mỗi số thứ tự dưới $\varepsilon_0$, và không đạt tới $\varepsilon_0$ (@thm:gent-lower, @thm:gent-ordinal). Nhưng các số thứ tự vẫn đi tiếp. Sau $\varepsilon_0$ là những gì, và ta viết chúng như thế nào?

## Chỗ dừng tiếp theo

Với chỉ một từ mới là $\varepsilon_0$, các phép toán cũ lại dùng được. Sau $\varepsilon_0$ là $\varepsilon_0 + 1$, $\varepsilon_0 + \omega$, $\varepsilon_0 \cdot 2$, rồi $\varepsilon_0 \cdot \omega = \omega^{\varepsilon_0 + 1}$, rồi $\varepsilon_0^2 = \omega^{\varepsilon_0 \cdot 2}$, và cứ thế tiếp tục. Việc này kết thúc ở đâu?

::: example ex:pdic-epsilon-one (Các tháp trên $\varepsilon_0 + 1$)
Hãy bắt đầu với $\alpha_0 = \varepsilon_0 + 1$ và lấy lũy thừa: $\alpha_{n + 1} = \omega^{\alpha_n}$. Vì $\omega^{\varepsilon_0} = \varepsilon_0$, các luật của lũy thừa (@prop:oar-exp-laws) cho ta

$$ \alpha_1 = \omega^{\varepsilon_0} \cdot \omega = \varepsilon_0 \cdot \omega , \qquad \alpha_2 = \omega^{\varepsilon_0 \cdot \omega} = \varepsilon_0^{\omega} , \qquad \alpha_3 = \omega^{\varepsilon_0^{\omega}} = \varepsilon_0^{\varepsilon_0^{\omega}} . $$

Đối với bước cuối cùng, $\varepsilon_0^{\omega} = \varepsilon_0^{1 + \omega} = \varepsilon_0 \cdot \varepsilon_0^{\omega}$, nên $\omega^{\varepsilon_0^{\omega}} = (\omega^{\varepsilon_0})^{\varepsilon_0^{\omega}}$. Dãy này tăng, vì $\alpha_0 < \alpha_1$ và số mũ lớn hơn cho lũy thừa lớn hơn. Theo @thm:tfr-fixed-point, giới hạn của dãy là số $\alpha \ge \varepsilon_0 + 1$ nhỏ nhất với $\omega^{\alpha} = \alpha$. Vậy giới hạn ấy là số thứ tự thứ hai mà phép lấy lũy thừa của $\omega$ giữ nguyên. Ta gọi nó là $\varepsilon_1$.
:::

Cũng theo cách ấy, $\varepsilon_{\alpha + 1}$ là giới hạn của các tháp trên $\varepsilon_{\alpha} + 1$. Tại một số giới hạn $\lambda$, ta lấy $\varepsilon_{\lambda} = \sup_{\alpha < \lambda} \varepsilon_{\alpha}$. Vậy các số thứ tự có $\omega^{\alpha} = \alpha$ được liệt kê, theo thứ tự của chúng, là $\varepsilon_0, \varepsilon_1, \dots, \varepsilon_{\omega}, \dots, \varepsilon_{\varepsilon_0}, \dots$

## Danh sách này cũng bị mắc kẹt

Hàm $\alpha \mapsto \varepsilon_{\alpha}$ tăng nhanh. Dù vậy, vẫn có những số thứ tự mà nó giữ nguyên. Hãy lấy $0$, $\varepsilon_0$, $\varepsilon_{\varepsilon_0}$, và cứ thế tiếp tục. Giới hạn $\kappa$ của dãy này có $\varepsilon_{\kappa} = \kappa$. Nếu bạn đặt tên cho các số thứ tự dưới $\kappa$ và chỉ dùng các tổng, các lũy thừa của $\omega$ và hàm $\varepsilon$ thì bạn vẫn ở lại dưới $\kappa$.

Vậy ta cần một hàm khác, liệt kê các số thứ tự $\alpha$ có $\varepsilon_{\alpha} = \alpha$. Hàm ấy cũng bị mắc kẹt. Bảng sau đây đánh số các hàm từ 0 trở đi, và ta sẽ làm như vậy trong cả chương.

| Hàm | Nó liệt kê | Nó bị mắc kẹt lần đầu tại |
| --- | --- | --- |
| $\varphi_0(\alpha) = \omega^{\alpha}$ | các lũy thừa của $\omega$ | $\varphi_1(0) = \varepsilon_0$ |
| $\varphi_1(\alpha) = \varepsilon_{\alpha}$ | các $\alpha$ có $\varphi_0(\alpha) = \alpha$ | $\varphi_2(0) = \kappa$ |
| $\varphi_2(\alpha)$ | các $\alpha$ có $\varphi_1(\alpha) = \alpha$ | $\varphi_3(0)$ |
| $\varphi_3(\alpha)$ | các $\alpha$ có $\varphi_2(\alpha) = \alpha$ | $\varphi_4(0)$ |

Khi hết từ, ta lấy số tiếp theo. Nhưng ta có thể làm nhiều hơn thế: sau mọi $\varphi_n$ với $n$ hữu hạn, có những số thứ tự mà *tất cả* các hàm này đều giữ nguyên, và $\varphi_{\omega}$ liệt kê chúng. Tiếp theo là $\varphi_{\omega + 1}$. Các hàm được đánh số bằng các số thứ tự, và ta có tên cho nhiều số thứ tự: $\varphi_{\varepsilon_0}(0)$ là một tên tốt, và $\varphi_{\varphi_2(0)}(0)$ cũng vậy.

Theo cách này, ta không bị mắc kẹt khi một hàm đi đến chỗ hết. Ta chỉ bị mắc kẹt khi chính *việc đánh số* đi đến chỗ hết. Điều này xảy ra ở một số thứ tự $\alpha$ có $\varphi_{\alpha}(0) = \alpha$. Muốn viết ra một số thứ tự như vậy bằng một hàm $\varphi_{\alpha}$, ta sẽ cần $\alpha$ làm số của hàm, tức là ta sẽ cần chính cái tên mà ta đang tìm. Số thứ tự đầu tiên thuộc loại này là $\Gamma_0$.

Ta có thể cho $\Gamma_0$ một tên mới rồi đi tiếp, và Chương 12 cần những tên như vậy. Nhưng chỗ hết ở $\Gamma_0$ thuộc một loại khác với chỗ hết ở $\varepsilon_0$ hay ở $\varepsilon_1$. Nó là chỗ hết của một quy tắc nói cách vượt qua *mọi* chỗ hết trước đó.

## Nơi số thứ tự này trở lại

Nếu $\Gamma_0$ chỉ là chỗ hết của một trò chơi với các tên thì nó không cần đến một chương sách. Ta sẽ gặp nó ở ba nơi khác.

1. *Các tập hợp xếp theo tầng.* Có người chỉ chấp nhận một định nghĩa của một tập hợp nếu định nghĩa ấy nói về các tập hợp ở các tầng thấp hơn, và chỉ chấp nhận một tầng khi đã chứng minh được rằng các tầng trước nó được sắp thứ tự tốt. Trong @sec:pdic-gamma, các bước này dẫn đến các số thứ tự dưới $\Gamma_0$ và không dẫn đến số thứ tự nào khác.
2. *Một lý thuyết của Chương 10.* Số thứ tự chứng minh của $\mathsf{ATR}_0$, theo nghĩa của @def:gent-proof-theoretic-ordinal, là $\Gamma_0$ (@thm:pdic-atr).
3. *Các cây hữu hạn.* J. B. Kruskal chứng minh năm 1960 rằng trong vô hạn cây hữu hạn luôn có một cây nhúng được vào một cây đứng sau nó [@kruskal1960]. Trong @sec:pdic-kruskal, mỗi số thứ tự dưới $\Gamma_0$ trở thành một cây như vậy.

Ở cả ba nơi, các hàm $\varphi_{\alpha}$ biến một phép suy dẫn, hoặc một cây, thành một số thứ tự. Vì vậy ta bắt đầu với các hàm này.

::: check chk:pdic-opening

1. Viết $\omega^{\varepsilon_0 \cdot 2 + 1}$ thành một tích của $\varepsilon_0$ và $\omega$.
2. Vì sao dãy $\varepsilon_0, \omega^{\varepsilon_0}, \omega^{\omega^{\varepsilon_0}}, \dots$ không dẫn đến $\varepsilon_1$?
3. Chỉ ra rằng $\varepsilon_0 \cdot 2$ không phải là một trong các số thứ tự $\varepsilon_{\alpha}$.
:::
