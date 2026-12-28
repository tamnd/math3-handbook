---
title: "Chỉ số của hệ số"
source: content/N24-integral-equations/08-riemann-hilbert/02-rhpr-index.md
source_hash: "ebdaf444"
translator: agent
reviewed_by: ""
---

Khi $t$ chạy một vòng trên $\Gamma$, giá trị $G(t)$ quay quanh 0 bao nhiêu lần? Với một đường cong trơn từng khúc, số vòng quấn của N2 là câu trả lời (@def:winding-number), nhưng khái niệm này cần đạo hàm. Hàm $G$ của ta chỉ liên tục. Vậy ta theo dõi một lôgarit của $G$ dọc theo $\Gamma$.

## Lôgarit dọc theo đường cong

::: lemma lem:rhpr-logarithm (Lôgarit liên tục) {lean="none: thư viện có phép nâng đường đi lên một phủ, nhưng không có chỉ số của một đường cong"}
Cho $f \colon \mathbb{R} \to \mathbb{C} \setminus \{0\}$ liên tục. Có một hàm liên tục $\ell \colon \mathbb{R} \to \mathbb{C}$ sao cho $e^{\ell(s)} = f(s)$ với mọi $s$. Nếu $\ell_1$ là một hàm khác như vậy, thì $\ell_1 - \ell = 2\pi i k$ với một số nguyên $k$ cố định.
:::

::: proof
Trước hết cho $s$ thuộc một khoảng bị chặn $[-r, r]$. Trên khoảng này $|f| \ge m > 0$, và $f$ liên tục đều. Vậy có các điểm $-r = s_0 < s_1 < \dots < s_n = r$ sao cho $|f(s) - f(s_{j-1})| < m$ với $s_{j-1} \le s \le s_j$. Với các $s$ ấy, số $\frac{f(s)}{f(s_{j-1})}$ thuộc hình tròn tâm 1 bán kính 1, và trên hình tròn này lôgarit chính $\operatorname{Log}$ liên tục. Chọn $\ell(s_0)$ sao cho $e^{\ell(s_0)} = f(s_0)$, và định nghĩa từng bước
$$ \ell(s) = \ell(s_{j-1}) + \operatorname{Log} \frac{f(s)}{f(s_{j-1})} \qquad (s_{j-1} \le s \le s_j) . $$ {#eq:rhpr-log-steps}
Hàm này liên tục trên $[-r, r]$, và $e^\ell = f$.

Nếu $\ell$ và $\ell_1$ là hai hàm như vậy trên một khoảng, thì $\frac{\ell_1 - \ell}{2\pi i}$ liên tục và có giá trị nguyên. Vậy đó là một hằng số. Đây là khẳng định thứ hai. Ta cộng một hằng số vào hàm trên $[-r, r]$ sao cho mọi hàm này có cùng một giá trị tại $s = 0$. Khi đó chúng trùng nhau ở chỗ cả hai cùng xác định, và kết hợp lại, ta được một hàm trên $\mathbb{R}$.
:::

Bây giờ gọi $\gamma$ là tham số hóa của $\Gamma$ có chu kỳ $2\pi$, và đặt $f = G \circ \gamma$. Khi đó $e^{\ell(s + 2\pi)} = e^{\ell(s)}$, nên $s \mapsto \ell(s + 2\pi)$ là một lôgarit khác của $f$. Theo bổ đề, $\ell(s + 2\pi) - \ell(s) = 2\pi i \kappa$ với một số nguyên $\kappa$ không phụ thuộc vào $s$. Số này cũng không phụ thuộc vào cách chọn $\ell$, vì một hằng số bị triệt tiêu trong hiệu. Phần thực $\log |f|$ của $\ell$ có chu kỳ $2\pi$. Vậy $2\pi\kappa$ là độ thay đổi của acgumen của $G$ dọc theo $\Gamma$.

::: definition def:rhpr-index (Chỉ số của hệ số) {lean="none: thư viện không có chỉ số của một hàm liên tục trên một đường cong kín"}
Cho $G$ là một hàm liên tục không có không điểm trên $\Gamma$, và cho $\ell$ là một lôgarit liên tục của $G \circ \gamma$. Với hệ số $G$, **chỉ số của hệ số trong bài toán Riemann-Hilbert** là số nguyên
$$ \kappa = \operatorname{wind} G = \frac{\ell(s + 2\pi) - \ell(s)}{2\pi i} . $$ {#eq:rhpr-index}
:::

Từ đây đến @sec:rhpr-dominant, chữ $\kappa$ luôn là số nguyên này. @sec:rhpr-arcs và @sec:rhpr-hilbert dùng chữ ấy cho một số nguyên tương tự, và định nghĩa số đó tại chỗ. Từ “chỉ số” còn có những nghĩa khác trong cuốn sách này, và @sec:rhpr-dominant đặt ba nghĩa cạnh nhau. Nếu ta chạy trên $\Gamma$ theo chiều ngược lại, thì $\kappa$ đổi dấu. Ta luôn để $D$ ở bên trái. @fig:rhpr-winding cho thấy ba ví dụ.

::: figure fig:rhpr-winding {fig=n24-rhpr-winding width=0.95}
Các đường cong $G(\Gamma)$ của ba hệ số trên đường tròn đơn vị. Bên trái: $G(t) = \frac{2t - 1}{t + 3}$ quay một vòng quanh 0, nên $\kappa = 1$. Ở giữa: $G(t) = 2 + t$ không quay quanh 0, nên $\kappa = 0$. Bên phải: $G(t) = \frac{1}{t^2} + \frac{2}{5t}$ quay hai vòng quanh 0 theo chiều ngược lại, nên $\kappa = -2$.
:::

## Cách tính với chỉ số

::: proposition prop:rhpr-index (Các tính chất của chỉ số) {lean="none: dựa trên def:rhpr-index"}
Cho $G$ và $H$ là các hàm liên tục không có không điểm trên $\Gamma$.

1. Ta có $\operatorname{wind}(GH) = \operatorname{wind} G + \operatorname{wind} H$. Nói riêng, $\operatorname{wind} \frac1G = -\operatorname{wind} G$. Ta cũng có $\operatorname{wind} \overline{G} = -\operatorname{wind} G$.
2. Nếu $|H(t) - G(t)| < |G(t)|$ với mọi $t \in \Gamma$, thì $\operatorname{wind} H = \operatorname{wind} G$.
3. Nếu $G_x(t)$ liên tục theo $(x, t) \in [0, 1] \times \Gamma$ và luôn khác 0, thì $\operatorname{wind} G_x$ không phụ thuộc vào $x$.
4. Nếu $G \circ \gamma$ trơn từng khúc, thì $\operatorname{wind} G$ là số vòng quấn của đường cong $G \circ \gamma$ quanh 0. Cho $F$ là một hàm phân hình trên một tập mở chứa $D \cup \Gamma$, không có không điểm và cũng không có cực điểm trên $\Gamma$. Nếu $G = F$ trên $\Gamma$, thì $\operatorname{wind} G$ là số không điểm trừ đi số cực điểm của $F$ trong $D$, mỗi điểm được đếm theo cấp của nó.
5. Ta có $\operatorname{wind} G = 0$ khi và chỉ khi $G = e^h$ với một hàm liên tục $h$ trên $\Gamma$. Nếu trong trường hợp này $G \in C^\alpha(\Gamma)$ với $0 < \alpha \le 1$, thì $h \in C^\alpha(\Gamma)$.
:::

::: proof
*Phần 1.* Nếu $\ell_G$ và $\ell_H$ là các lôgarit của $G \circ \gamma$ và $H \circ \gamma$, thì $\ell_G + \ell_H$ là một lôgarit của $(GH) \circ \gamma$, và $\overline{\ell_G}$ là một lôgarit của $\overline{G} \circ \gamma$. Liên hợp phức của $2\pi i \kappa$ là $-2\pi i \kappa$.

*Phần 2.* Hàm $\frac HG$ có các giá trị thuộc hình tròn tâm 1 bán kính 1. Vậy $\operatorname{Log} \frac{H}{G} \circ \gamma$ là một lôgarit liên tục có chu kỳ $2\pi$. Do đó $\operatorname{wind} \frac HG = 0$, và phần 1 cho khẳng định.

*Phần 3.* Hàm $|G_x(t)|$ có một giá trị nhỏ nhất $m > 0$ trên tập compact $[0, 1] \times \Gamma$, và $G_x(t)$ liên tục đều trên tập này. Vậy $|G_x - G_y| < m$ trên $\Gamma$ nếu $|x - y|$ đủ nhỏ. Theo phần 2, chỉ số là hằng số trên các khoảng ngắn, và do đó trên $[0, 1]$.

*Phần 4.* Cho $f = G \circ \gamma$ trơn từng khúc. Hàm $\ell(s) = \ell(0) + \int_0^s \frac{f'(u)}{f(u)} \, du$ với $e^{\ell(0)} = f(0)$ thỏa mãn $(f e^{-\ell})' = 0$ trên mỗi khúc trơn, nên đó là một lôgarit liên tục. Do đó
$$ \kappa = \frac{1}{2\pi i} \int_0^{2\pi} \frac{f'(u)}{f(u)} \, du . $$ {#eq:rhpr-index-integral}
Vì $\kappa$ là số thực, số này bằng phần thực của vế phải. Với $f = x + iy$, phần thực này là $\frac{1}{2\pi} \int \frac{x y' - y x'}{x^2 + y^2} \, du$, tức là số vòng quấn của @def:winding-number. Nếu $G = F|_\Gamma$, thì vế phải của @eq:rhpr-index-integral là $\frac{1}{2\pi i} \int_\Gamma \frac{F'(z)}{F(z)} \, dz$. Đường cong $\Gamma$ có chỉ số 1 đối với mỗi điểm của $D$ và chỉ số 0 đối với mỗi điểm của miền ngoài. Vậy khẳng định này là nguyên lý acgumen (@thm:argp-argument-principle).

*Phần 5.* Nếu $\kappa = 0$, thì $\ell$ có chu kỳ $2\pi$, nên $h(\gamma(s)) = \ell(s)$ xác định một hàm $h$ trên $\Gamma$. Hàm này liên tục, vì $\gamma$ là một phép đồng phôi từ đường tròn $\mathbb{R} / 2\pi\mathbb{Z}$ lên $\Gamma$. Nếu $G = e^h$ với $h$ liên tục, thì $\ell = h \circ \gamma$ có chu kỳ $2\pi$, và $\kappa = 0$.

Cho $G = e^h$ thuộc $C^\alpha(\Gamma)$ và $|G| \ge m > 0$. Với $|u| \le \frac12$, ta có $|e^u - 1| \ge |u| - \sum_{k \ge 2} \frac{|u|^k}{k!} \ge \frac12 |u|$. Có một số $\delta > 0$ sao cho $|h(t) - h(\tau)| \le \frac12$ với $|t - \tau| \le \delta$. Với các điểm như vậy và $u = h(t) - h(\tau)$, ta có
$$ |h(t) - h(\tau)| \le 2 \left| \frac{G(t)}{G(\tau)} - 1 \right| \le \frac{2}{m} \, |G(t) - G(\tau)| \le \frac{2 \lVert G \rVert_\alpha}{m} \, |t - \tau|^\alpha . $$
Với $|t - \tau| > \delta$, ta có $|h(t) - h(\tau)| \le 2 \max |h| \, \delta^{-\alpha} \, |t - \tau|^\alpha$.
:::

Theo phần 4, hàm $t - z_0$ có chỉ số 1 nếu $z_0 \in D$, và 0 nếu $z_0$ thuộc miền ngoài. Với một hàm hữu tỉ, ta chỉ cần đếm: trên đường tròn đơn vị, $\frac{2t - 1}{t + 3}$ có không điểm $\frac12$ ở phía trong và cực điểm $-3$ ở phía ngoài, nên $\kappa = 1$. Hàm $t^2 e^{t + 1/t}$ là tích của $t^2$ và $e^h$ với $h(t) = t + \frac1t$. Vậy các phần 1 và 5 cho $\kappa = 2$.

Phần 2 nói rằng chỉ số ổn định. Nếu ta thay đổi $G$ một lượng nhỏ hơn môđun nhỏ nhất của hàm này, thì $\kappa$ giữ nguyên. Nếu đường cong $G(\Gamma)$ đến gần 0, thì một thay đổi nhỏ có thể đẩy nó qua 0. Khi đó $\kappa$ nhảy, và nhảy 1 đơn vị nếu một khúc của đường cong đi qua 0. Ta sẽ thấy rằng khi ấy một nghiệm mất đi hoặc xuất hiện thêm.

::: algorithm alg:rhpr-index (Tính chỉ số bằng một chương trình)
Đầu vào: đường cong kín `g`, là một hàm của tham số $s$, cụ thể là $G \circ \gamma$, và số bước $n$. Đầu ra: chỉ số. Chương trình cộng các độ thay đổi của acgumen. Trong mỗi bước, acgumen của $G$ phải thay đổi một lượng có giá trị tuyệt đối nhỏ hơn $\pi$, và điều này đúng nếu $n$ đủ lớn. Đây là hàm `Winding` của gói `examples/N24/rhp`.

```go file=examples/N24/rhp/rhp.go region=winding
sum, last := 0.0, g(0)
for j := 1; j <= n; j++ {
    next := g(2 * math.Pi * float64(j) / float64(n))
    sum += cmplx.Phase(next / last)
    last = next
}
return int(math.Round(sum / (2 * math.Pi)))
```
:::

Với mỗi $n$, tổng này là một bội nguyên của $2\pi$, không kể sai số làm tròn. Vậy đầu ra luôn là một số nguyên, nhưng có thể là một số nguyên sai.

::: pitfall pit:rhpr-steps (Quá ít bước)
Với $G = t^5$ trên đường tròn đơn vị, chương trình cho 1 với 4 bước, $-1$ với 6 bước, $-3$ với 8 bước, và giá trị đúng 5 với mọi $n \ge 11$. Với $n = 8$, acgumen tăng $\frac{5\pi}{4}$ trong mỗi bước, và chương trình hiểu đó là $-\frac{3\pi}{4}$. Không có dấu hiệu nào ở đầu ra cho thấy sai lầm này. Một phép thử chỉ dùng các điểm lấy mẫu không phải là chứng minh: với $n = 5$, mọi thương đều bằng 1, và chương trình cho 0. Một cận của đạo hàm là đủ. Nếu $|G| \ge m > 0$ và $\big| \frac{d}{ds} G(\gamma(s)) \big| \le L$, hãy lấy $n > \frac{2\pi L}{m}$. Khi đó trong mỗi bước, $G$ thay đổi một lượng nhỏ hơn $m$, và acgumen thay đổi một lượng nhỏ hơn $\frac\pi2$. Tăng gấp đôi $n$ cho đến khi đầu ra không đổi nữa là một cách có ích, nhưng không phải là chứng minh.
:::

::: check chk:rhpr-index
1. Tìm chỉ số của $\frac{1}{t^2 - 4}$ trên đường tròn đơn vị và trên đường tròn $|t| = 3$.
2. Cho $G$ là một hàm liên tục trên $\Gamma$ sao cho $\operatorname{Re} G(t) > 0$ với mọi $t$. Chỉ ra rằng $\operatorname{wind} G = 0$.
3. Vì sao trên đường tròn đơn vị không có hàm liên tục $h$ nào thỏa mãn $e^{h(t)} = t$?
:::
