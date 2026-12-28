---
title: "Các hàm Veblen"
source: content/F13-proof-theory/11-predicativity/02-pdic-veblen.md
source_hash: "d95322b4"
translator: agent
reviewed_by: ""
---

Bảng của @sec:pdic-opening có một hàm cho mỗi số tự nhiên: mỗi hàm liệt kê các số thứ tự mà hàm đứng trước nó giữ nguyên. Bây giờ ta muốn có một hàm $\varphi_{\alpha}$ cho mỗi *số thứ tự* $\alpha$. Hàm $\varphi_{\omega}$ phải liệt kê những gì, khi không có hàm nào đứng ngay trước nó?

## Mọi hàm cùng một lúc

Nhắc lại rằng một hàm $f$ trên các số thứ tự là *chuẩn tắc* nếu nó tăng ngặt và liên tục (@def:tfr-normal), và một số thứ tự $\xi$ có $f(\xi) = \xi$ là một *điểm bất động* của $f$. Câu trả lời là đòi hỏi các điểm bất động chung của mọi hàm đứng trước.

::: definition def:pdic-veblen (Các hàm $\varphi_{\alpha}$) {lean="none: dự kiến nối với các hàm Veblen của Mathlib"}
Đặt $\varphi_0(\beta) = \omega^{\beta}$. Với $\alpha > 0$, gọi $C_{\alpha}$ là lớp mọi $\xi$ có $\varphi_{\gamma}(\xi) = \xi$ với *mọi* $\gamma < \alpha$. Khi đó $\varphi_{\alpha}(\beta)$ là phần tử nhỏ nhất của $C_{\alpha}$ lớn hơn $\varphi_{\alpha}(\beta')$ với mọi $\beta' < \beta$. Mỗi $\varphi_{\alpha}$ là một **hàm Veblen**.
:::

Vậy $\varphi_{\alpha}(0), \varphi_{\alpha}(1), \dots$ là danh sách các phần tử của $C_{\alpha}$ theo thứ tự của chúng. Lớp $C_1$ gồm các điểm bất động của phép lấy lũy thừa của $\omega$, nên $\varphi_1(\beta) = \varepsilon_{\beta}$. Lớp $C_2$ gồm các điểm bất động chung của $\varphi_0$ và $\varphi_1$. Chỉ cần xét $\varphi_1$ là đủ, vì một điểm bất động của $\varphi_1$ là một giá trị của $\varphi_1$, và $\varphi_0$ giữ nguyên các giá trị này. Với $C_{\omega}$ thì không một hàm riêng lẻ nào là đủ.

Định nghĩa này cần một chứng minh rằng danh sách không bao giờ hết. Ta cần có phần tử của $C_{\alpha}$ ở trên mỗi số thứ tự.

::: theorem thm:pdic-veblen-normal (Các hàm này tồn tại và chuẩn tắc) {lean="none: dự kiến nối với định lý của Mathlib rằng các hàm Veblen chuẩn tắc"}
Với mỗi $\alpha$, hàm $\varphi_{\alpha}$ được định nghĩa với mọi số thứ tự và là hàm chuẩn tắc. Với $\alpha > 0$, các giá trị của nó chính là các phần tử của $C_{\alpha}$.
:::

::: proof
Bằng quy nạp theo $\alpha$. Với $\alpha = 0$, đây là @prop:oar-exp-laws. Cho $\alpha > 0$, và giả sử định lý đúng với mọi $\gamma < \alpha$.

1. *Ở trên mỗi $\xi$ có một phần tử của $C_{\alpha}$.* Đặt
$$ \delta_0 = \xi + 1 , \qquad \delta_{n + 1} = \sup_{\gamma < \alpha} \varphi_{\gamma}(\delta_n) , \qquad \delta = \sup_n \delta_n . $$
Một hàm chuẩn tắc có $\zeta \le \varphi_{\gamma}(\zeta)$ (@ex:tfr-increasing), nên $\delta_0 \le \delta_1 \le \dots$ Cho $\gamma < \alpha$. Ta chỉ ra $\varphi_{\gamma}(\delta) = \delta$. Nếu $\delta_{n + 1} = \delta_n$ với một $n$ nào đó thì dãy đứng yên ở đó, và $\delta = \delta_n \le \varphi_{\gamma}(\delta_n) \le \delta_{n + 1} = \delta$. Nếu không, dãy tăng ngặt, nên $\delta$ là một số giới hạn. Vì $\varphi_{\gamma}$ liên tục,
$$ \delta \le \varphi_{\gamma}(\delta) = \sup_n \varphi_{\gamma}(\delta_n) \le \sup_n \delta_{n + 1} = \delta . $$

2. *Cận trên nhỏ nhất của một tập khác rỗng các phần tử của $C_{\alpha}$ là một phần tử của lớp này.* Với từng hàm $\varphi_{\gamma}$ riêng lẻ, đây là phần 2 của @thm:tfr-fixed-point.
3. *Hàm $\varphi_{\alpha}$ được định nghĩa và chuẩn tắc.* Theo 1, phần tử nhỏ nhất mà định nghĩa đòi hỏi là tồn tại, và $\varphi_{\alpha}$ tăng ngặt. Cho $\lambda$ là một số giới hạn. Theo 2, $\sigma = \sup_{\beta < \lambda} \varphi_{\alpha}(\beta)$ thuộc $C_{\alpha}$. Số này lớn hơn mỗi $\varphi_{\alpha}(\beta)$ với $\beta < \lambda$, và không số thứ tự nào nhỏ hơn nó có tính chất này. Vậy $\varphi_{\alpha}(\lambda) = \sigma$.
4. *Mỗi $\xi$ thuộc $C_{\alpha}$ là một giá trị.* Vì $\xi \le \varphi_{\alpha}(\xi)$, có một $\beta$ nhỏ nhất với $\xi \le \varphi_{\alpha}(\beta)$. Khi đó $\xi$ lớn hơn $\varphi_{\alpha}(\beta')$ với mọi $\beta' < \beta$, nên định nghĩa cho ta $\varphi_{\alpha}(\beta) \le \xi$.
:::

Bước 1 là chứng minh của @thm:tfr-fixed-point, làm cho nhiều hàm cùng một lúc. Nó không hỏi $\alpha$ có phải là một số giới hạn hay không. @fig:pdic-veblen cho thấy ba hàm đầu tiên.

::: figure fig:pdic-veblen {fig=f13-pdic-veblen width=0.98}
Ba đường thẳng với các giá trị của $\varphi_0$, $\varphi_1$ và $\varphi_2$, không theo tỉ lệ. Mỗi đường chỉ giữ lại một số điểm của đường ở trên nó: những điểm mà hàm ở trên giữ nguyên. Một đường đứt nét nối cùng một số thứ tự ở hai hàng. Ở dưới mỗi điểm là đối số của nó, viết bằng màu xám.
:::

Ta sẽ luôn luôn dùng ba tính chất sau đây.

$$ \varphi_{\gamma}(\varphi_{\alpha}(\beta)) = \varphi_{\alpha}(\beta) \quad \text{với } \gamma < \alpha , \qquad \alpha \le \varphi_{\alpha}(0) , \quad \beta \le \varphi_{\alpha}(\beta) . $$ {#eq:pdic-two-facts}

Tính chất đầu tiên là định nghĩa, và tính chất cuối cùng đúng với mỗi hàm chuẩn tắc. Đối với tính chất ở giữa, cho $\gamma < \alpha$. Theo giả thiết quy nạp, $\gamma \le \varphi_{\gamma}(0)$, và $0 < \varphi_{\alpha}(0)$, nên $\gamma \le \varphi_{\gamma}(0) < \varphi_{\gamma}(\varphi_{\alpha}(0)) = \varphi_{\alpha}(0)$. Mọi số thứ tự dưới $\alpha$ đều ở dưới $\varphi_{\alpha}(0)$, và điều này cho ta $\alpha \le \varphi_{\alpha}(0)$.

Nói riêng, mỗi giá trị $\varphi_{\alpha}(\beta)$ là một lũy thừa của $\omega$, vì $\varphi_0$ giữ nguyên nó nếu $\alpha > 0$. Vậy một tổng hữu hạn các số thứ tự dưới $\varphi_{\alpha}(\beta)$ vẫn ở dưới $\varphi_{\alpha}(\beta)$. Bảng sau đây có các giá trị đầu tiên. Các mục sau sẽ quay lại bảng này.

| | tại $0$ | tại $1$ | tại $2$ | tại $\omega$ |
| --- | --- | --- | --- | --- |
| $\varphi_0$ | $1$ | $\omega$ | $\omega^2$ | $\omega^{\omega}$ |
| $\varphi_1$ | $\varepsilon_0$ | $\varepsilon_1$ | $\varepsilon_2$ | $\varepsilon_{\omega} = \sup_n \varepsilon_n$ |
| $\varphi_2$ | giới hạn của $\varepsilon_0, \varepsilon_{\varepsilon_0}, \dots$ | giới hạn của $\xi, \varepsilon_{\xi}, \varepsilon_{\varepsilon_{\xi}}, \dots$ với $\xi = \varphi_2(0) + 1$ | cũng như vậy với $\xi = \varphi_2(1) + 1$ | $\sup_n \varphi_2(n)$ |

## So sánh hai giá trị

Số nào lớn hơn, $\varphi_{\alpha}(\beta)$ hay $\varphi_{\gamma}(\delta)$? Nếu các chỉ số khác nhau thì hàm có chỉ số nhỏ hơn giữ nguyên giá trị kia. Vì vậy ta có thể bỏ hàm ấy đi ở cả hai vế.

::: proposition prop:pdic-compare (Ba trường hợp) {lean="none: dự kiến nối với phép so sánh các giá trị của hàm Veblen trong Mathlib"}
Với mọi số thứ tự, $\varphi_{\alpha}(\beta) < \varphi_{\gamma}(\delta)$ đúng khi và chỉ khi

1. ta có $\alpha = \gamma$ và $\beta < \delta$, hoặc
2. ta có $\alpha < \gamma$ và $\beta < \varphi_{\gamma}(\delta)$, hoặc
3. ta có $\alpha > \gamma$ và $\varphi_{\alpha}(\beta) < \delta$.

Điều này cũng đúng nếu ta thay $<$ bằng $=$ ở bốn chỗ mà dấu ấy so sánh các giá trị và các đối số.
:::

::: proof

1. Hàm $\varphi_{\alpha}$ tăng ngặt.
2. Cho $\alpha < \gamma$. Theo @eq:pdic-two-facts, $\varphi_{\gamma}(\delta) = \varphi_{\alpha}(\varphi_{\gamma}(\delta))$. Vậy ta so sánh $\varphi_{\alpha}(\beta)$ với $\varphi_{\alpha}(\varphi_{\gamma}(\delta))$, và đây là trường hợp 1 cho các đối số $\beta$ và $\varphi_{\gamma}(\delta)$.
3. Cho $\alpha > \gamma$. Khi đó $\varphi_{\alpha}(\beta) = \varphi_{\gamma}(\varphi_{\alpha}(\beta))$, và ta so sánh $\varphi_{\alpha}(\beta)$ với $\delta$.
:::

@fig:pdic-compare đặt ba trường hợp cạnh nhau.

::: figure fig:pdic-compare {fig=f13-pdic-compare width=0.95}
Nếu các chỉ số bằng nhau thì các đối số quyết định. Nếu chúng khác nhau thì giá trị có chỉ số lớn hơn giữ nguyên như cũ, và nó được so sánh với đối số của giá trị kia. Ở dưới mỗi trường hợp là một ví dụ.
:::

::: example ex:pdic-compare-two (Hai phép so sánh)

1. So sánh $\varphi_1(\varphi_2(0) + 1)$ với $\varphi_2(1)$. Chỉ số bên trái nhỏ hơn, nên trường hợp 2 so sánh $\varphi_2(0) + 1$ với $\varphi_2(1)$. Số thứ hai là một số giới hạn ở trên $\varphi_2(0)$, nên nó lớn hơn. Vậy $\varphi_1(\varphi_2(0) + 1) < \varphi_2(1)$.
2. So sánh $\varphi_1(\varphi_2(0))$ với $\varphi_2(0)$. Trường hợp 2 so sánh $\varphi_2(0)$ với $\varphi_2(0)$. Hai số này bằng nhau, nên hai giá trị cũng bằng nhau.
:::

Một chỉ số lớn hơn không bao giờ cho giá trị nhỏ hơn: nếu $\alpha \le \gamma$ thì từ $\beta \le \varphi_{\gamma}(\beta)$ ta được $\varphi_{\alpha}(\beta) \le \varphi_{\alpha}(\varphi_{\gamma}(\beta)) = \varphi_{\gamma}(\beta)$ khi $\alpha < \gamma$. Hai giá trị có thể bằng nhau, như ví dụ thứ hai cho thấy.

## Số thứ tự đầu tiên cần đến chính nó

::: definition def:pdic-gamma-zero (Số thứ tự $\Gamma_0$) {lean="none: dự kiến nối với các số thứ tự Gamma của Mathlib"}
Số thứ tự **Γ₀**, trong công thức viết là $\Gamma_0$, là số thứ tự $\alpha$ nhỏ nhất có $\varphi_{\alpha}(0) = \alpha$.
:::

::: proposition prop:pdic-gamma-closed (Cách đi đến $\Gamma_0$) {lean="none: dự kiến nối với hai định lý của Mathlib về số thứ tự Gamma đầu tiên"}

1. Đặt $\gamma_0 = 0$ và $\gamma_{n + 1} = \varphi_{\gamma_n}(0)$. Khi đó $\Gamma_0$ tồn tại, và nó là giới hạn của $\gamma_0 < \gamma_1 < \gamma_2 < \dots$
2. Nếu $\alpha$ và $\beta$ ở dưới $\Gamma_0$ thì $\alpha + \beta$ và $\varphi_{\alpha}(\beta)$ cũng vậy.
:::

::: proof

1. Nếu $\alpha < \alpha'$ thì $\varphi_{\alpha}(0) < \varphi_{\alpha}(\varphi_{\alpha'}(0)) = \varphi_{\alpha'}(0)$. Vì $\gamma_0 = 0 < 1 = \gamma_1$, dãy này tăng ngặt. Gọi $\Gamma$ là giới hạn của nó. Trước hết ta chỉ ra rằng $\Gamma$ thuộc $C_{\Gamma}$. Cho $\alpha < \Gamma$, và chọn một chỉ số $n$ sao cho $\alpha < \gamma_n$. Với $m \ge n$, hàm $\varphi_{\alpha}$ giữ nguyên số thứ tự $\gamma_{m + 1} = \varphi_{\gamma_m}(0)$. Vậy theo tính liên tục, $\varphi_{\alpha}(\Gamma) = \sup_m \gamma_{m + 1} = \Gamma$. Do đó $\varphi_{\Gamma}(0) \le \Gamma$, vì $\varphi_{\Gamma}(0)$ là phần tử nhỏ nhất của $C_{\Gamma}$. Và $\Gamma \le \varphi_{\Gamma}(0)$ theo @eq:pdic-two-facts. Không $\alpha < \Gamma$ nào có tính chất này: lấy $n$ với $\gamma_n \le \alpha < \gamma_{n + 1}$, khi đó $\alpha < \gamma_{n + 1} = \varphi_{\gamma_n}(0) \le \varphi_{\alpha}(0)$. Vậy $\Gamma = \Gamma_0$.
2. Theo 1, $\Gamma_0 = \varphi_{\Gamma_0}(0)$, nên $\varphi_{\alpha}$ giữ nguyên $\Gamma_0$. Do đó $\varphi_{\alpha}(\beta) < \varphi_{\alpha}(\Gamma_0) = \Gamma_0$. Vì $\Gamma_0$ là một lũy thừa của $\omega$, các tổng vẫn ở dưới nó.
:::

Dãy này bắt đầu với $0$, $1$, $\varepsilon_0$, $\varphi_{\varepsilon_0}(0)$, rồi đến $\varphi_{\varphi_{\varepsilon_0}(0)}(0)$. Phần 2 là dạng chính xác của lời hứa trong @sec:pdic-opening: ai bắt đầu từ 0 và dùng các tổng cùng với các hàm $\varphi_{\alpha}$, với bất kỳ chỉ số nào đã có sẵn, thì không bao giờ rời khỏi các số thứ tự dưới $\Gamma_0$. Mục tiếp theo chỉ ra rằng mỗi số thứ tự ấy đều nhận được theo cách này.

Ký hiệu $\Gamma_0$ luôn là số thứ tự này. Chữ $\Gamma$ không có chỉ số là một danh sách công thức, như trong các chương trước.

::: check chk:pdic-veblen

1. Sắp $\varphi_2(3)$, $\varphi_1(\varphi_2(3) + 1)$ và $\varphi_0(\varphi_2(3))$ theo thứ tự.
2. Những số thứ tự nào dưới $\varphi_3(0)$ có dạng $\varphi_1(\varphi_2(\beta))$?
3. Vì sao $\Gamma_0$ lớn hơn $\varphi_{\varepsilon_{\omega}}(\varepsilon_{\omega} + 5)$?
:::
