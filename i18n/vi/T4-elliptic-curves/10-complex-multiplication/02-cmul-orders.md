---
title: "Các vành bậc hai ảo"
source: content/T4-elliptic-curves/10-complex-multiplication/02-cmul-orders.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Với một đường cong CM, @eq:cmul-end-lattice đặt $\operatorname{End}(E)$ vào bên trong trường $\mathbb{Q}(\tau)$. Các vành xuất hiện ở đây mở rộng các [[quadratic-integer-ring|vành số nguyên bậc hai]] $\mathbb{Z}[\sqrt d]$ của A4, Chương 3 (@def:idom-quadratic-ring), những vành mà @rem:idom-other-rings thấy là quá nhỏ khi $d \equiv 1 \pmod 4$.

Cho $d > 0$ là một số nguyên không có ước chính phương và $K = \mathbb{Q}(\sqrt{-d}) \subseteq \mathbb{C}$, một *trường bậc hai ảo*. Mỗi $\alpha \in K$ có dạng $r + s\sqrt{-d}$ với $r, s \in \mathbb{Q}$. Liên hợp $\bar\alpha = r - s\sqrt{-d}$ của nó chính là liên hợp phức của nó. Vết và chuẩn là
$$ \operatorname{Tr} \alpha = \alpha + \bar\alpha = 2r , \qquad N(\alpha) = \alpha\bar\alpha = r^2 + ds^2 = |\alpha|^2 , $$
và $\alpha$ là một nghiệm của $x^2 - \operatorname{Tr}(\alpha)x + N(\alpha)$. Chuẩn có tính nhân.

::: definition def:cmul-order (Vành bậc hai ảo)
Cho $K$ là một trường bậc hai ảo. Một **vành bậc hai ảo** trong $K$, tức một *order* trong trường bậc hai ảo $K$, là một vành con $\mathcal{O}$ của $K$, có cùng phần tử 1, đồng thời là một $\mathbb{Z}$-môđun tự do hạng 2.
:::

Đây là nghĩa của “order” trong @thm:isog-endomorphism-classification với một trường có số chiều 2. Các ví dụ là $\mathbb{Z}[i]$ và $\mathbb{Z}[2i]$ trong $\mathbb{Q}(i)$, và $\mathbb{Z}[\omega]$ và $\mathbb{Z}[\sqrt{-3}]$ trong $\mathbb{Q}(\sqrt{-3})$.

::: lemma lem:cmul-integral (Các phần tử của một vành bậc hai ảo)
Mọi phần tử $\alpha$ của một vành bậc hai ảo $\mathcal{O}$ đều có $\operatorname{Tr} \alpha \in \mathbb{Z}$ và $N(\alpha) \in \mathbb{Z}$. Hơn nữa $\mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$, và $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$ với một $\beta \in \mathcal{O}$ nào đó.
:::

::: proof
Cho $e_1, e_2$ là một $\mathbb{Z}$-cơ sở của $\mathcal{O}$, và viết $\alpha e_1 = m_{11}e_1 + m_{21}e_2$ và $\alpha e_2 = m_{12}e_1 + m_{22}e_2$ với các số nguyên $m_{kl}$. Ma trận $M^T - \alpha I$ triệt tiêu vectơ khác không $(e_1, e_2)$, nên $\det(M - \alpha I) = 0$. Vậy $\alpha$ là một nghiệm của $x^2 - (m_{11} + m_{22})x + \det M$, một đa thức có hệ số nguyên. Nếu $\alpha \notin \mathbb{Q}$, đây là đa thức tối tiểu $x^2 - \operatorname{Tr}(\alpha)x + N(\alpha)$ của $\alpha$. Nếu $\alpha \in \mathbb{Q}$, nó là một nghiệm hữu tỉ của một đa thức đơn khởi hệ số nguyên, nên $\alpha \in \mathbb{Z}$, và $2\alpha$ cùng $\alpha^2$ là các số nguyên. Điều này cũng cho $\mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$.

Viết $1 = ae_1 + be_2$. Một ước chung $g$ của $a$ và $b$ cho $1/g \in \mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$, nên $\gcd(a, b) = 1$. Chọn các số nguyên $c, e$ với $ae - bc = 1$. Ma trận có các hàng $(a, b)$ và $(c, e)$ có định thức 1, nên $1$ và $\beta = ce_1 + ee_2$ tạo thành một cơ sở của $\mathcal{O}$.
:::

Vậy $\beta \notin \mathbb{Q}$ thỏa mãn $\beta^2 = t\beta - n$ với $t = \operatorname{Tr}\beta$ và $n = N(\beta)$ là các số nguyên. *Biệt thức* của $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$ là
$$ \operatorname{disc}(\mathcal{O}) = (\beta - \bar\beta)^2 = t^2 - 4n . $$ {#eq:cmul-disc}
Mọi phần tử sinh khác đều có dạng $\pm\beta + m$ với $m \in \mathbb{Z}$, và điều này không làm thay đổi $\beta - \bar\beta$, sai khác một dấu. Biệt thức là một số nguyên âm, vì $\beta - \bar\beta = 2i\operatorname{Im}\beta$, và nó $\equiv t^2 \equiv 0$ hoặc $1 \pmod 4$.

Ngược lại, cho $D < 0$ là một số nguyên với $D \equiv 0$ hoặc $1 \pmod 4$, và đặt
$$ \mathcal{O}_D = \mathbb{Z} + \mathbb{Z}\beta_D , \qquad \beta_D = \frac{D + \sqrt{D}}{2} . $$ {#eq:cmul-order-d}
Khi đó $\beta_D$ có vết $D$ và chuẩn $(D^2 - D)/4 = D(D - 1)/4$, một số nguyên vì $D \equiv 0, 1 \pmod 4$. Vậy $\beta_D^2 = D\beta_D - D(D - 1)/4$ nằm trong $\mathcal{O}_D$, và $\mathcal{O}_D$ là một vành. Biệt thức của nó là $D^2 - D(D - 1) = D$.

::: theorem thm:cmul-orders (Các vành bậc hai ảo của một trường bậc hai ảo)
Cho $d > 0$ không có ước chính phương và $K = \mathbb{Q}(\sqrt{-d})$.

1. Tập $\mathcal{O}_K$ gồm các $\alpha \in K$ với $\operatorname{Tr}\alpha \in \mathbb{Z}$ và $N(\alpha) \in \mathbb{Z}$ là một vành bậc hai ảo, gọi là *vành các số nguyên* của $K$. Nó là $\mathbb{Z}[\sqrt{-d}]$, có biệt thức $d_K = -4d$, nếu $-d \equiv 2, 3 \pmod 4$. Nó là $\mathbb{Z}[(1 + \sqrt{-d})/2]$, có biệt thức $d_K = -d$, nếu $-d \equiv 1 \pmod 4$.
2. Mọi vành bậc hai ảo trong $K$ đều có dạng $\mathcal{O} = \mathbb{Z} + f\mathcal{O}_K$ với một số nguyên $f \geq 1$ duy nhất, và $\operatorname{disc}(\mathcal{O}) = f^2 d_K$.
3. Với mỗi số nguyên $D < 0$ thỏa $D \equiv 0, 1 \pmod 4$, vành $\mathcal{O}_D$ là vành bậc hai ảo duy nhất có biệt thức $D$ trong $\mathbb{C}$.
:::

Số nguyên $f$ là *chuẩn dẫn* của $\mathcal{O}$. Ta chứng minh các phần 2 và 3. Phần 1 là @exr:cmul-orders-proof.

::: proof
2. Cho $\mathcal{O}$ là một vành bậc hai ảo trong $K$. Theo @lem:cmul-integral, $\mathcal{O} \subseteq \mathcal{O}_K$ và $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$. Theo phần 1, $\mathcal{O}_K = \mathbb{Z} + \mathbb{Z}w$ với $w = \sqrt{-d}$ hoặc $w = (1 + \sqrt{-d})/2$, và $(w - \bar w)^2 = d_K$. Viết $\beta = m + fw$ với các số nguyên $m$ và $f$. Khi đó $f \neq 0$, vì $\beta \notin \mathbb{Q}$. Thay $\beta$ bởi $\pm\beta - m$, ta có thể lấy $\beta = fw$ với $f \geq 1$. Vậy $\mathcal{O} = \mathbb{Z} + \mathbb{Z}fw = \mathbb{Z} + f\mathcal{O}_K$, và $\operatorname{disc}(\mathcal{O}) = f^2(w - \bar w)^2 = f^2 d_K$. Điều này cũng xác định $f$.

3. Cho $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$ là một vành bậc hai ảo có biệt thức $D = t^2 - 4n$. Khi đó $t \equiv D \pmod 2$, và $\beta' = \beta + (D - t)/2$ cũng sinh ra $\mathcal{O}$, với vết $D$ và cùng biệt thức. Đa thức tối tiểu $x^2 - Dx + n'$ của nó có $D^2 - 4n' = D$, nên $\beta' = (D \pm \sqrt{D})/2$. Vì $(D - \sqrt{D})/2 = D - \beta_D$, cả hai dấu đều cho $\mathcal{O} = \mathcal{O}_D$.
:::

Vậy các vành bậc hai ảo được liệt kê theo biệt thức của chúng, và $\mathcal{O}_D$ có chuẩn dẫn $f$ khi $D = f^2 d_K$. Một vài vành trong số đó:

| Vành | $D$ | $f$ | $d_K$ |
| --- | --- | --- | --- |
| $\mathbb{Z}[\omega]$ | $-3$ | 1 | $-3$ |
| $\mathbb{Z}[i]$ | $-4$ | 1 | $-4$ |
| $\mathbb{Z}[(1 + \sqrt{-7})/2]$ | $-7$ | 1 | $-7$ |
| $\mathbb{Z}[\sqrt{-2}]$ | $-8$ | 1 | $-8$ |
| $\mathbb{Z}[\sqrt{-3}]$ | $-12$ | 2 | $-3$ |
| $\mathbb{Z}[2i]$ | $-16$ | 2 | $-4$ |
| $\mathbb{Z}[\sqrt{-7}]$ | $-28$ | 2 | $-7$ |

Chẳng hạn $\beta_{-3} = (-3 + \sqrt{-3})/2 = \omega - 1$, nên $\mathcal{O}_{-3} = \mathbb{Z}[\omega]$. Và $\beta_{-4} = -2 + i$, nên $\mathcal{O}_{-4} = \mathbb{Z}[i]$. Một hình bình hành cơ bản của $\mathcal{O}_D$ có diện tích $\operatorname{Im}\beta_D = \sqrt{|D|}/2$ (@fig:cmul-orders). Vậy $\mathbb{Z} + f\mathcal{O}_K$ có chỉ số $f$ trong $\mathcal{O}_K$.

::: figure fig:cmul-orders {fig=t4-cmul-orders width=0.95}
Ba vành bậc hai ảo như các dàn trong $\mathbb{C}$, trong cửa sổ $|\operatorname{Re} z| \le 2$, $|\operatorname{Im} z| \le 2.7$: $\mathbb{Z}[i]$ (bên trái, 25 điểm), $\mathbb{Z}[2i]$ (ở giữa, 15 điểm) và $\mathbb{Z}[(1 + \sqrt{-7})/2]$ (bên phải, 23 điểm). Trong mỗi khung, hình bình hành được tô bóng được căng bởi 1 và phần tử sinh thứ hai. Diện tích của chúng là 1, 2 và $\sqrt7/2 \approx 1.32$, chính là $\sqrt{|D|}/2$ với $D = -4$, $-16$ và $-7$.
:::

Một phần tử $\alpha$ của một vành bậc hai ảo là phần tử khả nghịch khi và chỉ khi $N(\alpha) = 1$, vì chuẩn có tính nhân và nhận giá trị trong $\mathbb{Z}_{\geq 0}$. Vậy các phần tử khả nghịch của $\mathbb{Z}[i]$ là $\pm1$ và $\pm i$, và các phần tử khả nghịch của $\mathbb{Z}[\omega]$ là $\pm1$, $\pm\omega$ và $\pm\omega^2$.

## Dàn như iđêan

::: proposition prop:cmul-lattice-ideal (Dàn của các đường cong CM là các iđêan)
Cho $\tau \in \mathbb{H}$ thỏa mãn $a\tau^2 + b\tau + c = 0$ với các số nguyên $a \geq 1$, $b$ và $c$. Khi đó $\mathcal{O} = R(\Lambda_\tau)$ là một vành bậc hai ảo trong $K = \mathbb{Q}(\tau)$, và $a\Lambda_\tau$ là một [[ideal|iđêan]] khác không của $\mathcal{O}$. Vậy dàn của một đường cong có phép nhân phức vị tự với một iđêan của vành tự đồng cấu của nó.
:::

::: proof
Tập $R(\Lambda_\tau)$ là một vành con của $\mathbb{C}$. Nó nằm trong $\Lambda_\tau \subseteq K$, vì $\alpha = \alpha \cdot 1 \in \Lambda_\tau$. Vậy nó là một nhóm con của một nhóm tự do hạng 2. Nó chứa $1$ và $a\tau$ theo @lem:cmul-quadratic-tau, nên hạng của nó là 2, và nó là một vành bậc hai ảo. Tiếp theo, $a\Lambda_\tau = \mathbb{Z}a + \mathbb{Z}a\tau$ nằm trong $\mathcal{O}$. Nó đóng với phép nhân bởi $\mathcal{O}$, vì $R(a\Lambda_\tau) = R(\Lambda_\tau)$. Vậy nó là một iđêan. Khẳng định cuối suy ra từ @eq:cmul-end-lattice.
:::

Ngược lại, một iđêan khác không $I$ của $\mathcal{O}$ là một dàn với $R(I) \supseteq \mathcal{O}$. Bao hàm này có thể là thực sự, như $I = 2\mathbb{Z}[i]$ trong $\mathbb{Z}[2i]$ cho thấy.

::: check chk:cmul-orders
1. Hãy tìm biệt thức và chuẩn dẫn của $\mathbb{Z}[3i]$.
2. $(1 + \sqrt{-5})/2$ có nằm trong một vành bậc hai ảo của $\mathbb{Q}(\sqrt{-5})$ không?
3. Hãy chứng minh rằng $\operatorname{End}(E) = \mathbb{Z}[i]$ với $y^2 = x^3 - x$ trên $\mathbb{C}$.
:::
