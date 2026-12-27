---
title: "Định lý của Gohberg và Krein"
source: content/N24-integral-equations/11-index-theorems/04-gkrn-gohberg-krein.md
source_hash: "09f21f69"
translator: agent
reviewed_by: ""
---

Bây giờ ta tìm chỉ số của $T(a)$ với mỗi ký hiệu liên tục. Câu trả lời chỉ dùng đường cong $a(\mathbb{T})$. Toán tử là một toán tử Fredholm nếu đường cong không đi qua 0, và chỉ số đếm số vòng quanh 0.

## Định lý

::: theorem thm:gkrn-gohberg-krein (Định lý chỉ số Gohberg-Krein) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy"}
Cho $a \in C(\mathbb{T})$, và cho $K$ là một toán tử compact trên $H^2$.

1. Toán tử $T(a) + K$ là một toán tử Fredholm khi và chỉ khi $a$ không có không điểm trên $\mathbb{T}$.
2. Nếu $a$ không có không điểm trên $\mathbb{T}$, thì
$$ \operatorname{ind}(T(a) + K) = - \operatorname{wind} a . $$ {#eq:gkrn-gohberg-krein}
:::

Kế hoạch của chứng minh có bốn dòng.

- Các toán tử compact không làm thay đổi tính chất Fredholm và cũng không làm thay đổi chỉ số, nên ta có thể lấy $K = 0$.
- Nếu $a$ không có không điểm, thì $T(\frac1a)$ là một nghịch đảo của $T(a)$ modulo các toán tử compact.
- Nếu $T(a)$ là một toán tử Fredholm, thì các hàm thử được dịch chuyển của @lem:gkrn-translates cho một cận dưới dương của $|a|$.
- Ký hiệu $a = z^\kappa e^b$ được nối với $z^\kappa$ bằng đường $z^\kappa e^{sb}$. Vậy chỉ số là chỉ số của một lũy thừa của toán tử dịch.

::: proof
Theo @thm:fred-index-stable, ta có thể giả sử $K = 0$.

*Bước 1. Không có không điểm thì ta có một toán tử Fredholm.* Giả sử $a$ không có không điểm trên $\mathbb{T}$. Khi đó $c = \frac1a$ liên tục. Theo @prop:gkrn-semicommutator, các toán tử $I - T(c) T(a) = T(ca) - T(c) T(a)$ và $I - T(a) T(c)$ compact. Vậy $T(a)$ là một toán tử Fredholm theo @thm:gkrn-atkinson.

*Bước 2. Một toán tử Fredholm có ký hiệu không có không điểm.* Cho $T(a)$ là một toán tử Fredholm. Theo @thm:gkrn-atkinson, có $B \in B(H^2)$ và một toán tử compact $L$ với $B T(a) = I + L$. Cho $q$ là một đa thức lượng giác. Với $n$ đủ lớn, hàm $q_n = z^n q$ thuộc $H^2$, và
$$ \lVert q \rVert_2 = \lVert q_n \rVert_2 \le \lVert B \rVert \, \lVert T(a) q_n \rVert_2 + \lVert L q_n \rVert_2 . $$ {#eq:gkrn-lower-bound}
Cho $n \to \infty$. Theo @lem:gkrn-translates, vế phải tiến tới $\lVert B \rVert \, \lVert aq \rVert_2$. Vậy $\lVert aq \rVert_2 \ge \lVert B \rVert^{-1} \lVert q \rVert_2$ với mỗi $q$. Theo phần 2 của @lem:tplz-multiplication, $|a| \ge \lVert B \rVert^{-1}$ hầu khắp nơi, và vì $a$ liên tục, điều này đúng tại mỗi điểm.

*Bước 3. Chỉ số.* Giả sử $a$ không có không điểm, và đặt $\kappa = \operatorname{wind} a$. Hàm $z^{-\kappa} a$ có số vòng quấn 0 (@prop:rhpr-index, phần 1). Theo phần 5 của cùng mệnh đề đó, có một hàm liên tục $b$ trên $\mathbb{T}$ với
$$ a = z^\kappa e^b . $$ {#eq:gkrn-power-times-exponential}
Đặt $a_s = z^\kappa e^{sb}$ với $0 \le s \le 1$. Các hàm $a_s$ không có không điểm, nên mỗi $T(a_s)$ là một toán tử Fredholm theo Bước 1. Ngoài ra
$$ \lVert T(a_s) - T(a_t) \rVert \le \lVert e^{sb} - e^{tb} \rVert_\infty \longrightarrow 0 \qquad (s \to t) . $$
Vậy chỉ số không thay đổi dọc theo đường này (@cor:gkrn-calkin, phần 3), và $\operatorname{ind} T(a) = \operatorname{ind} T(z^\kappa)$. Với $\kappa \ge 0$, ta có $T(z^\kappa) = T(z)^\kappa$. Chỉ số của toán tử dịch phải là $-1$ (@prop:fred-shift-index), nên lũy thừa này có chỉ số $-\kappa$ (@prop:fred-index-product). Với $\kappa < 0$, ta có $T(z^\kappa) = T(z^{-1})^{|\kappa|}$. Toán tử dịch trái có chỉ số 1, và chỉ số cần tìm là $|\kappa| = -\kappa$.
:::

Đây là **định lý chỉ số Gohberg-Krein** cho các toán tử Toeplitz. Vế trái của @eq:gkrn-gohberg-krein là một khẳng định về một phương trình: số hằng số tự do trừ đi số điều kiện. Vế phải chỉ cần một hình vẽ của đường cong. Công thức cũng giải thích bảng trong @ex:gkrn-opening, với ký hiệu là $a - \lambda$. Với ký hiệu của ví dụ đó, @fig:gkrn-homotopy cho thấy đường được dùng trong chứng minh.

::: figure fig:gkrn-homotopy {fig=n24-gkrn-homotopy width=0.62}
Đường của Bước 3 với $a(z) = z^2 + \frac12 z = z^2 \big( 1 + \frac{1}{2z} \big)$. Các đường cong ứng với $a_s(z) = z^2 \big( 1 + \frac{1}{2z} \big)^s$, trong đó $s = 1$, $s = \frac12$ và $s = 0$. Đường cong cuối cùng là đường tròn, được đi hai lần. Không có đường cong nào trong số này đi qua 0, nên số vòng và chỉ số giữ nguyên.
:::

::: example ex:gkrn-two-symbols (Hai ký hiệu có một không điểm)
Hàm $a(z) = z - \frac12$ có không điểm nằm trong đĩa. Đường cong là đường tròn tâm $-\frac12$ bán kính 1, và nó quay một vòng quanh 0. Vậy $\operatorname{ind} T(a) = -1$. Theo @eq:gkrn-opening-kernel, hạt nhân của toán tử liên hợp chứa vectơ $\sum_j 2^{-j} z^j$. Vậy $T(a) f = g$ có nghiệm khi và chỉ khi
$$ \sum_{j \ge 0} 2^{-j} g_j = 0 , $$
tức là khi và chỉ khi $g(\frac12) = 0$. Khi đó $f = \frac{g}{z - 1/2}$.

Hàm $a(z) = 1 - \frac z2$ có không điểm tại 2. Đường cong là đường tròn tâm 1 bán kính $\frac12$, và nó không quay quanh 0. Chỉ số là 0. Ở đây $T(a)$ khả nghịch, và nghịch đảo là $T\big( \frac{1}{1 - z/2} \big)$ theo @prop:tplz-product, vì cả hai ký hiệu đều thuộc $H^\infty$.
:::

## Các hệ quả

Với $T(a) + K$, số chiều của hạt nhân và đối chiều của ảnh còn phụ thuộc vào $K$. Đường cong chỉ quyết định hiệu của chúng. Với $K = 0$, đường cong cho cả hai số, như @sec:gkrn-spectrum chỉ ra. Có ba hệ quả thường được dùng.

1. *Một thay đổi nhỏ của ký hiệu giữ nguyên chỉ số.* Nếu $b$ liên tục và $|b - a| < |a|$ trên $\mathbb{T}$, thì $\operatorname{wind} b = \operatorname{wind} a$ (@prop:rhpr-index, phần 2).
2. *Tích.* Với các hàm liên tục $a$ và $b$ không có không điểm, chỉ số của $T(a) T(b)$ là $-\operatorname{wind} a - \operatorname{wind} b$. Đây cũng là chỉ số của $T(ab)$, phù hợp với @prop:gkrn-semicommutator.
3. *Mỗi số nguyên đều xuất hiện.* Các toán tử $T(z^\kappa)$, $\kappa \in \mathbb{Z}$, có chỉ số là mọi số nguyên. Nếu $a$ và $b$ liên tục, không có không điểm, và $\operatorname{ind} T(a) = \operatorname{ind} T(b)$, thì $\frac ba = e^h$ với một hàm liên tục $h$, và $a e^{sh}$ nối $a$ với $b$. Vậy chỉ số cho ta biết chính xác khi nào có thể nối $T(a)$ với $T(b)$ bằng các toán tử Fredholm có ký hiệu liên tục.

::: algorithm alg:gkrn-index (Chỉ số của một toán tử Toeplitz)
Đầu vào: một hàm liên tục $a$ trên $\mathbb{T}$. Đầu ra: chỉ số của $T(a)$, hoặc kết luận rằng $T(a)$ không phải là toán tử Fredholm.

1. Tính $m = \min |a|$. Nếu $m = 0$, dừng lại: $T(a)$ không phải là toán tử Fredholm.
2. Chọn các điểm $z_0, z_1, \dots, z_N = z_0$ quanh đường tròn, gần nhau đến mức $|a(z) - a(z_{j-1})| < m$ trên cung từ $z_{j-1}$ đến $z_j$.
3. Cộng các góc của $\frac{a(z_j)}{a(z_{j-1})}$, mỗi góc nằm giữa $-\frac\pi2$ và $\frac\pi2$. Chia tổng cho $2\pi$, rồi đổi dấu.
:::

Các bước này là các bước của @alg:rhpr-index, với một dấu trừ ở cuối. Hàm `Toeplitz` của `examples/N24/index` thực hiện thuật toán này. Đầu vào của nó là ký hiệu, dưới dạng một hàm của chương trình, và số điểm.

::: pitfall pit:gkrn-direction (Chiều của đường cong)
Số vòng có dấu. Các ký hiệu $z$ và $z^{-1}$ có cùng một đường cong, đường tròn đơn vị, nhưng đường cong được đi theo hai chiều ngược nhau. Toán tử $T(z)$ là đơn ánh và có một điều kiện, còn $T(z^{-1})$ là toàn ánh và có hạt nhân với số chiều 1. Một hình vẽ của đường cong mà không có mũi tên chỉ cho giá trị tuyệt đối của chỉ số.
:::

::: check chk:gkrn-gohberg-krein
1. Tìm chỉ số của $T(a)$ với $a(z) = 3z + z^{-1}$ và với $a(z) = z + 3z^{-1}$.
2. Với những số $\lambda$ nào thì $T(z + z^{-1}) - \lambda$ là một toán tử Fredholm? Chỉ số của nó là bao nhiêu?
3. Trong Bước 2 của chứng minh, ta chỉ dùng việc $B T(a) - I$ compact. Những toán tử $T(a)$ nào, với $a$ liên tục, có một $B$ như vậy?
:::
