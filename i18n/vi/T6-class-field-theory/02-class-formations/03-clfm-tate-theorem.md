---
title: "Định lý của Tate"
source: content/T6-class-field-theory/02-class-formations/03-clfm-tate-theorem.md
source_hash: "e640af8d"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi của Mục 2.1. Câu trả lời cần các giả thiết với mọi nhóm con, không chỉ với $G$. Khi đó tích cup với $u$ là một đẳng cấu ở mọi bậc, và bậc $-2$ cho $G^{\mathrm{ab}} \cong C^G/N_GC$.

::: theorem thm:clfm-tate (Định lý của Tate) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate, nên ánh xạ của định lý không được định nghĩa ở đó"}
Cho $G$ là một nhóm hữu hạn, cho $C$ là một $G$-môđun, và cho $u \in H^2(G, C)$. Giả sử rằng với mỗi nhóm con $H$ của $G$

1. $H^1(H, C) = 0$, và
2. $H^2(H, C)$ là nhóm cyclic cấp $\lvert H \rvert$, với phần tử sinh $\operatorname{res}^G_H u$.

Khi đó với mọi số nguyên $q$, ánh xạ
$$ \widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, C) , \qquad a \mapsto a \cup u $$
là một đẳng cấu. Điều này cũng đúng với mỗi nhóm con $H$, với $\operatorname{res}^G_H u$ ở vị trí của $u$.
:::

Ở đây $\mathbb{Z} \otimes C = C$, nên $a \cup u$ nằm trong $\widehat{H}^{q+2}(G, C)$. Các giả thiết chuyển sang mỗi nhóm con $H$, vì các nhóm con của $H$ là các nhóm con của $G$ và ánh xạ hạn chế có tính bắc cầu. Vậy câu cuối cùng suy ra từ câu thứ nhất.

::: remark rem:clfm-tate-generator (Phần tử sinh có được miễn phí)
Trong giả thiết 2, chỉ cần $u$ sinh ra $H^2(G, C)$ và mỗi $H^2(H, C)$ có cấp $\lvert H \rvert$. Thật vậy, $\operatorname{cor} \circ \operatorname{res} = [G : H]$ theo @prop:tcoh-cor-res, nên $\operatorname{cor}(\operatorname{res} u) = [G : H]u$ có cấp $\lvert G \rvert/[G : H] = \lvert H \rvert$. Vậy cấp của $\operatorname{res} u$ ít nhất là $\lvert H \rvert$, và $\operatorname{res} u$ sinh ra nhóm $H^2(H, C)$ cấp $\lvert H \rvert$.
:::

## Môđun tách

Chứng minh biến lớp $u$ thành một môđun. Cho $\varphi\colon G \times G \to C$ là một đối chu trình không thuần nhất của $u$, nên
$$ \tau\varphi(\tau', \sigma) - \varphi(\tau\tau', \sigma) + \varphi(\tau, \tau'\sigma) - \varphi(\tau, \tau') = 0 \qquad (\tau, \tau', \sigma \in G) . $$ {#eq:clfm-cocycle}
Với $\tau = \tau' = 1$, đẳng thức này cho $\varphi(1, \sigma) = \varphi(1, 1)$, và với $\tau' = \sigma = 1$, nó cho $\varphi(\tau, 1) = \tau\varphi(1, 1)$. Đối xích hằng $c(\tau) = \varphi(1, 1)$ có đối bờ $(dc)(\tau, \tau') = \tau\varphi(1, 1)$. Vậy $\varphi - dc$ là một đối chu trình của $u$ nhận giá trị $0$ tại mọi cặp $(1, \sigma)$ và $(\tau, 1)$. Từ đây trở đi, $\varphi$ có tính chất này.

::: definition def:clfm-splitting-module (Môđun tách) {lean="none: Mathlib không có môđun tách của một lớp đối đồng điều"}
**Môđun tách** (splitting module) của $\varphi$ là nhóm abel
$$ C(u) = C \oplus \bigoplus_{\sigma \in G,\ \sigma \neq 1} \mathbb{Z}x_\sigma , $$
với $x_1 = 0$ và với tác động của $G$ là tác động đã cho trên $C$ và
$$ \tau x_\sigma = x_{\tau\sigma} - x_\tau + \varphi(\tau, \sigma) \qquad (\tau, \sigma \in G) . $$ {#eq:clfm-splitting-action}
Ánh xạ $\alpha\colon C(u) \to I_G$ bằng $0$ trên $C$ và gửi $x_\sigma$ đến $\sigma - 1$.
:::

Công thức @eq:clfm-splitting-action là một tác động nhóm. Nó tương thích với $x_1 = 0$, vì $\tau x_1 = x_\tau - x_\tau + \varphi(\tau, 1) = 0$. Phần tử $1$ tác động như ánh xạ đồng nhất, vì $\varphi(1, \sigma) = 0$. Với $\tau, \tau' \in G$,
$$ \tau(\tau'x_\sigma) = x_{\tau\tau'\sigma} - x_{\tau\tau'} + \big(\varphi(\tau, \tau'\sigma) - \varphi(\tau, \tau') + \tau\varphi(\tau', \sigma)\big) , $$
và theo @eq:clfm-cocycle, biểu thức trong ngoặc là $\varphi(\tau\tau', \sigma)$. Vậy $\tau(\tau'x_\sigma) = (\tau\tau')x_\sigma$. Ánh xạ $\alpha$ là $G$-tuyến tính: $\alpha(\tau x_\sigma) = (\tau\sigma - 1) - (\tau - 1) = \tau(\sigma - 1)$. Các phần tử $\sigma - 1$ với $\sigma \neq 1$ là một cơ sở của nhóm abel tự do $I_G$. Vậy $\alpha$ là toàn ánh với hạt nhân $C$, và ta có dãy khớp ở hàng trên của @fig:clfm-tate,
$$ 0 \to C \to C(u) \xrightarrow{\ \alpha\ } I_G \to 0 . $$ {#eq:clfm-splitting-sequence}

::: figure fig:clfm-tate {fig=t6-clfm-tate width=0.95}
Hai dãy khớp của chứng minh. Hàng trên là @eq:clfm-splitting-sequence với môđun tách ở giữa. Hàng dưới là dãy bổ sung với môđun cảm sinh $\mathbb{Z}[G]$ ở giữa. Hai môđun ở giữa không có đối đồng điều Tate, nên hai đồng cấu nối là các đẳng cấu. Hợp thành của chúng là tích cup với $u$.
:::

## Chứng minh

::: proof
Ta chứng minh @thm:clfm-tate. Kế hoạch có bốn bước.

1. Dựng dãy khớp @eq:clfm-splitting-sequence. Việc này đã làm ở trên.
2. Chỉ ra rằng $H^1(H, C(u)) = H^2(H, C(u)) = 0$ với mỗi nhóm con $H$.
3. Kết luận bằng @thm:tcoh-vanishing rằng các đồng cấu nối của @eq:clfm-splitting-sequence và của $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ là các đẳng cấu.
4. Chỉ ra rằng hợp thành của chúng là $a \mapsto a \cup u$.

*Bước 2.* Cố định một nhóm con $H$. Môđun $\mathbb{Z}[G] = \mathbb{Z}[G] \otimes \mathbb{Z}$ là môđun cảm sinh, nên nó không có đối đồng điều Tate trên $H$ theo @prop:tcoh-induced-trivial. Vậy các đồng cấu nối $\delta_I$ của $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ cho
$$ H^1(H, I_G) \cong \widehat{H}^0(H, \mathbb{Z}) = \mathbb{Z}/\lvert H \rvert , \qquad H^2(H, I_G) \cong H^1(H, \mathbb{Z}) = \operatorname{Hom}(H, \mathbb{Z}) = 0 . $$
Lớp $e_H = \delta_I(1)$ sinh ra $H^1(H, I_G)$. Để tính nó, nâng đối chu trình hằng $1$ lên $1 \in \mathbb{Z}[G]$. Đối bờ của nó là đồng cấu chéo $f(s) = s \cdot 1 - 1 = s - 1$ trên $H$, nên $e_H = [f]$.

Bây giờ ta tính đồng cấu nối $\delta_C\colon H^1(H, I_G) \to H^2(H, C)$ của @eq:clfm-splitting-sequence tại $e_H$. Đối xích $\tilde f(s) = x_s$ nâng $f$, vì $\alpha(x_s) = s - 1$. Theo @eq:clfm-splitting-action, đối bờ của nó là
$$ (d\tilde f)(s, t) = s x_t - x_{st} + x_s = \big(x_{st} - x_s + \varphi(s, t)\big) - x_{st} + x_s = \varphi(s, t) \qquad (s, t \in H) . $$
Đối bờ này nằm trong $C$, và nó là hạn chế của $\varphi$ lên $H \times H$. Vậy $\delta_C(e_H) = \operatorname{res}^G_H u$. Đây là lý do phần tử sinh đi đến $\operatorname{res} u$: phần tử nâng $x_s$ của $s - 1$ không phải là một đồng cấu chéo, và độ sai lệch đúng bằng $\varphi$.

Dãy khớp dài của @eq:clfm-splitting-sequence trên $H$ chứa
$$ 0 = H^1(H, C) \to H^1(H, C(u)) \to H^1(H, I_G) \xrightarrow{\ \delta_C\ } H^2(H, C) \to H^2(H, C(u)) \to H^2(H, I_G) = 0 . $$
Ánh xạ $\delta_C$ gửi phần tử sinh $e_H$ của nhóm cyclic $H^1(H, I_G)$ cấp $\lvert H \rvert$ đến phần tử sinh $\operatorname{res} u$ của nhóm cyclic $H^2(H, C)$ cấp $\lvert H \rvert$. Vậy $\delta_C$ là một đẳng cấu. Theo tính khớp, $H^1(H, C(u))$ là hạt nhân của $\delta_C$, và $H^2(H, C(u))$ là đối hạt nhân của $\delta_C$. Cả hai đều bằng $0$.

*Bước 3.* Theo bước 2 và @thm:tcoh-vanishing, môđun $C(u)$ là tầm thường về đối đồng điều. Vậy các đồng cấu nối của @eq:clfm-splitting-sequence trên $G$ là các đẳng cấu $\delta_C\colon \widehat{H}^{q+1}(G, I_G) \to \widehat{H}^{q+2}(G, C)$ với mọi $q$. Các đồng cấu nối $\delta_I\colon \widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+1}(G, I_G)$ cũng là các đẳng cấu, vì $\mathbb{Z}[G]$ không có đối đồng điều Tate.

*Bước 4.* Cho $a \in \widehat{H}^q(G, \mathbb{Z})$, và cho $e = e_G = \delta_I(1)$. Ta dùng tính chất 3 của @thm:clfm-cup ở biến thứ hai, nơi $\delta$ mang theo dấu $(-1)^q$. Hai dãy vẫn khớp sau $\mathbb{Z} \otimes$. Vậy
$$ \delta_I(a) = \delta_I(a \cup 1) = (-1)^q\, a \cup \delta_I(1) = (-1)^q\, a \cup e , $$
$$ \delta_C\delta_I(a) = (-1)^q\, \delta_C(a \cup e) = (-1)^q (-1)^q\, a \cup \delta_C(e) = a \cup u . $$
Hai dấu triệt tiêu nhau, và $a \mapsto a \cup u$ là hợp thành của hai đẳng cấu của bước 3.
:::

Với $q = -2$, định lý trả lời câu hỏi của Mục 2.1. Ta dùng các lớp $\bar g$ của @eq:clfm-gbar.

::: corollary cor:clfm-tate-ab (Nhóm đã abel hóa) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate, nên ánh xạ của hệ quả không được định nghĩa ở đó"}
Dưới các giả thiết của @thm:clfm-tate, ánh xạ
$$ G^{\mathrm{ab}} \to C^G/N_GC , \qquad g \mapsto \bar g \cup u $$
là một đẳng cấu nhóm.
:::

::: proof
Theo @prop:tcoh-agree và @prop:grco-h1-homology, $g \mapsto \bar g$ là một đẳng cấu $G^{\mathrm{ab}} \cong \widehat{H}^{-2}(G, \mathbb{Z})$. Theo @thm:clfm-tate với $q = -2$, tích cup với $u$ là một đẳng cấu $\widehat{H}^{-2}(G, \mathbb{Z}) \to \widehat{H}^0(G, C)$. Theo @prop:tcoh-agree, $\widehat{H}^0(G, C) = C^G/N_GC$. Hợp thành là ánh xạ của hệ quả.
:::

::: pitfall pit:clfm-tate-choice (Đẳng cấu phụ thuộc vào u)
Ánh xạ $g \mapsto \bar g \cup u$ phụ thuộc vào cách chọn phần tử sinh $u$. Nếu ta thay $u$ bằng $ku$ với $k$ nguyên tố cùng nhau với $\lvert G \rvert$, thì $ku$ vẫn là một phần tử sinh, và ánh xạ được nhân với $k$. Với tầng bậc $n$ trên một trường hữu hạn và $u = \delta\chi_0$, ánh xạ gửi Frobenius đến $1$. Với $-u$, nó gửi Frobenius đến $-1$. Vậy tự bản thân định lý của Tate không cho một đẳng cấu tự nhiên. Một thành hệ lớp, trong Mục 2.4, cố định $u$ bằng bất biến của nó.
:::

::: example ex:clfm-tate-complex (Các số phức)
Cho $G = \{1, \tau\}$ là nhóm Galois của $\mathbb{C}/\mathbb{R}$, và cho $C = \mathbb{C}^\times$. Ta viết $C$ với phép nhân. Ta kiểm tra các giả thiết của @thm:clfm-tate bằng những gì Chương 1 tính cho môđun này.

Nhóm con $\{1\}$ không có đối đồng điều ở các bậc dương, và một nhóm cấp $1$ là nhóm cyclic cấp $1$. Với $H = G$, Định lý 90 của Hilbert cho $H^1(G, \mathbb{C}^\times) = 0$ (@thm:grco-hilbert-90). Ngoài ra @ex:tcoh-low-examples cho $\widehat{H}^{-1}(G, \mathbb{C}^\times) = 0$, và $H^1 \cong \widehat{H}^{-1}$ theo @thm:tcoh-periodic, vì $G$ là nhóm cyclic. Cùng ví dụ đó cho $\widehat{H}^0(G, \mathbb{C}^\times) = \mathbb{R}^\times/\mathbb{R}_{>0}$, có cấp $2$ với phần tử sinh $[-1]$. Cho $\chi_\tau(\tau) = \frac12$. Theo @prop:clfm-periodic-cup, tích cup với $\delta\chi_\tau$ là một đẳng cấu $\widehat{H}^0(G, \mathbb{C}^\times) \to H^2(G, \mathbb{C}^\times)$. Vậy $H^2(G, \mathbb{C}^\times)$ là nhóm cyclic cấp $2$, với phần tử sinh
$$ u = [-1] \cup \delta\chi_\tau . $$
Định lý cho $\widehat{H}^q(G, \mathbb{Z}) \cong \widehat{H}^{q+2}(G, \mathbb{C}^\times)$ với mọi $q$. Với $q = -1$, cả hai nhóm đều bằng $0$: $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$ theo @ex:tcoh-low-examples, và $H^1(G, \mathbb{C}^\times) = 0$. Với $q = 0$, cả hai nhóm đều có cấp $2$.

Với $q = -2$, ta tính ánh xạ của @cor:clfm-tate-ab. Theo phần 2 của @prop:clfm-cup-rules ở các bậc $(-2, 0)$, $\bar\tau \cup [-1] = [-1] \cup \bar\tau$. Theo tính kết hợp và @prop:clfm-character-cup,
$$ \bar\tau \cup u = [-1] \cup (\bar\tau \cup \delta\chi_\tau) = [-1] \cup \big(2 \cdot \tfrac12 + 2\mathbb{Z}\big) = [-1] \cup 1 = [-1] . $$
Vậy đẳng cấu $G \to \mathbb{R}^\times/\mathbb{R}_{>0}$ gửi phép liên hợp phức đến lớp của $-1$. Đây là đẳng cấu mà Mục 1.1 báo trước: nhóm hai phần tử $\mathbb{R}^\times/N(\mathbb{C}^\times)$ là nhóm Galois.
:::

Với tầng bậc $n$ trên một trường hữu hạn, môđun $\mathbb{Z}$ và lớp $u = \delta\chi_0$ thỏa mãn các giả thiết theo Mục 2.1. Ở đây @cor:clfm-tate-ab là $G \cong \mathbb{Z}/n$, $F \mapsto 1$, theo @prop:clfm-character-cup. Mục tiếp theo gom mọi tầng vào một đối tượng.

::: check chk:clfm-tate-theorem
1. Cho $G$ là nhóm cyclic cấp $n$ và $C = \mathbb{Z}$. Những lớp $u \in H^2(G, \mathbb{Z})$ nào thỏa mãn các giả thiết của @thm:clfm-tate?
2. Trong chứng minh, vì sao $H^2(H, I_G) = 0$ với mọi nhóm con $H$?
3. Cho $G = \{1, \tau\}$ và $C = \mathbb{Z}$ với $u = \delta\chi_\tau$. Viết ra $\varphi(\tau, \tau)$ cho đối chu trình chuẩn hóa của số nhớ, và tác động của $\tau$ lên $x_\tau$ trong $C(u)$.
:::
