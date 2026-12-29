---
title: "Bài tập"
source: content/D9-boolean-functions/04-noise-stability/exercises.md
source_hash: "f77cf2d3"
translator: agent
reviewed_by: ""
---

::: exercise exr:nstb-and-two {level=1}
Dùng khai triển của $\mathrm{AND}_2$ trong @ex:wcub-and-two để tìm $T_\rho \mathrm{AND}_2$ và $\operatorname{Stab}_\rho[\mathrm{AND}_2]$. Kiểm tra giá trị của $T_\rho \mathrm{AND}_2$ tại điểm $(-1, -1)$ trực tiếp từ @def:nstb-noise-operator. Sau đó tìm $\operatorname{NS}_\delta[\mathrm{AND}_2]$ và giá trị của nó tại $\delta = \frac{1}{10}$.
:::

::: exercise exr:nstb-parity {level=1}
Cho $|S| = k$. Chỉ ra rằng $\operatorname{Stab}_\rho[\chi_S] = \rho^k$ theo hai cách: từ @eq:nstb-stability, và từ tính độc lập của các cặp $(x_i, y_i)$. Tìm $\operatorname{NS}_\delta[\chi_S]$. Với $\delta$ nào thì nó bằng $\frac{1}{2}$?
:::

::: exercise exr:nstb-dictator {level=1}
Tìm $\operatorname{NS}_\delta[x_i]$ từ @def:nstb-noise-operator, và kiểm tra nó bằng @eq:nstb-sensitivity. Chỉ ra rằng $\operatorname{NS}_\delta[-f] = \operatorname{NS}_\delta[f]$ với mọi hàm Boole $f$.
:::

::: exercise exr:nstb-mean {level=1}
Chỉ ra theo hai cách rằng $\mathbb{E}[T_\rho f] = \mathbb{E}[f]$ với mọi $f$ và mọi $\rho$: từ @eq:nstb-noise-operator, và từ sự kiện rằng bản sao $y$ của một điểm $x$ có phân phối đều cũng có phân phối đều. Chỉ ra thêm rằng $T_\rho$ biến mỗi hàm hằng thành chính nó.
:::

::: exercise exr:nstb-rankings {level=1}
Năm người bỏ phiếu có các thứ tự xếp hạng $a > b > c$, $b > a > c$, $c > b > a$, $a > c > b$ và $b > c > a$. Viết ra các phiếu theo cặp $x$, $y$ và $z$ của @def:nstb-election. Cho $\mathrm{Maj}_5$ quyết định mỗi cặp. Kết quả có hợp lý không? Nếu có, người bỏ phiếu nào có thứ tự xếp hạng này?
:::

::: exercise exr:nstb-increasing {level=2}
Chỉ ra rằng ánh xạ $\rho \mapsto \operatorname{Stab}_\rho[f]$ tăng trên $[0, 1]$ với mọi $f$. Hãy nêu một hàm Boole $f$ mà với nó ánh xạ này không tăng trên $[-1, 1]$. Chỉ ra rằng $\operatorname{NS}_\delta[f]$ tăng theo $\delta$ trên $[0, \frac{1}{2}]$ với mọi hàm Boole $f$.
:::

::: exercise exr:nstb-tribes {level=2 compute=true}
Cho $f = \mathrm{Tribes}_{3, 5}$ trên $15$ bit. Tính chính xác $\operatorname{Stab}_{1/2}[f]$ theo hai cách: bằng phép biến đổi nhanh của Chương 1 và @eq:nstb-stability, và bằng các xác suất $P$ và $A$ của @ex:nstb-tribes. Sau đó tìm $\mathbb{E}[f]$ và hiệp phương sai của $f(x)$ và $f(y)$, và so sánh nó với cận $4 s (q - p^2)$ của @ex:nstb-tribes.
:::

::: exercise exr:nstb-influence-bound {level=2}
Cho $f$ là hàm Boole và $0 \le \delta \le 1$. Chỉ ra rằng $\operatorname{NS}_\delta[f] \le \delta \, \mathbf{I}[f]$. Với $\delta > 0$, chỉ ra rằng đẳng thức xảy ra khi và chỉ khi $f$ là một hàm hằng, một hàm độc tài $x_i$ hoặc hàm đối của nó. Kiểm tra cận này với $\mathrm{Maj}_9$ tại $\delta = \frac{1}{10}$.
:::

::: exercise exr:nstb-contraction {level=2}
Cho $1 \le p < \infty$ và $-1 \le \rho \le 1$, với các chuẩn của @eq:wcub-inner. Chỉ ra rằng $\lVert T_\rho f \rVert_p \le \lVert f \rVert_p$ với mọi $f$, bằng @thm:jensen cho trung bình theo bản sao $y$. Chỉ ra thêm rằng $\lVert T_\rho f \rVert_\infty \le \lVert f \rVert_\infty$.
:::

::: exercise exr:nstb-dictator-rational {level=2}
Dùng cuộc bầu cử của @def:nstb-election.

1. Cho $f = g = h = x_1$. Chỉ ra mà không dùng @thm:nstb-kalai rằng kết quả luôn là thứ tự xếp hạng của người bỏ phiếu 1.
2. Cho $f = g = h$ là hằng số $1$. Tìm kết quả của mỗi bộ phiếu, và kiểm tra nó bằng @eq:nstb-kalai.
3. Cho $n = 2$ và $f = g = h = \mathrm{AND}_2$. Tìm $\Pr[\text{hợp lý}]$ bằng @eq:nstb-kalai và @exr:nstb-and-two.
4. Những điều kiện nào của @thm:nstb-arrow không thỏa ở phần 2, và những điều kiện nào không thỏa ở phần 3?
:::

::: exercise exr:nstb-culture {level=2}
@thm:nstb-kalai giả thiết mô hình văn hóa vô tư. Sau đây là hai phân phối khác cho thứ tự xếp hạng của một người bỏ phiếu, với $f = g = h$ và những người bỏ phiếu độc lập.

1. Mỗi người bỏ phiếu có $a > b > c$ hoặc thứ tự ngược lại $c > b > a$, mỗi thứ tự với xác suất $\frac{1}{2}$. Chỉ ra rằng mọi quy tắc lẻ $f$ đều cho một kết quả hợp lý với mọi bộ phiếu như vậy.
2. Mỗi người bỏ phiếu có một trong các thứ tự $a > b > c$, $b > c > a$ và $c > a > b$, mỗi thứ tự với xác suất $\frac{1}{3}$. Chỉ ra rằng $x_i$ không có phân phối đều, nhưng $\mathbb{E}[x_i y_i] = -\frac{1}{3}$ như trước.
3. Dưới phân phối của phần 2, cho $n = 3$ và $f = \mathrm{Maj}_3$. Chỉ ra rằng một vòng quẩn xuất hiện với xác suất $\frac{2}{9}$, và so sánh với @ex:nstb-three-voters. Vì sao không áp dụng được @thm:nstb-kalai?
:::

::: exercise exr:nstb-recursive {level=2}
Cho $R_h$ là hàm đa số đệ quy của @ex:nstb-recursive, và cho $t_h = \operatorname{Stab}_\rho[R_h]$ với một $\rho \in (0, 1)$ nào đó.

1. Chỉ ra rằng $t_h \le \rho \big( \frac{3 + \rho^2}{4} \big)^h$, từ đó $\operatorname{NS}_\delta[R_h] \to \frac{1}{2}$ với mỗi $\delta \in (0, \frac{1}{2})$.
2. Với $\delta = \frac{1}{10}$, tìm $h$ nhỏ nhất với $\operatorname{NS}_\delta[R_h] > 0.4$, và số bit của $R_h$ này.
3. Điều gì xảy ra với $\frac{1}{2} \le \delta < 1$?
:::

::: exercise exr:nstb-polynomial {level=2}
Cố định $f$ và $x$. Chỉ ra rằng $\rho \mapsto T_\rho f(x)$ là một đa thức có bậc không quá $n$, trong đó hệ số của $\rho^k$ là $f^{=k}(x) = \sum_{|S| = k} \hat{f}(S) \chi_S(x)$. Sau đó chứng minh lại điều này mà không dùng @prop:nstb-noise-operator: chỉ ra rằng
$$ T_\rho f(x) = \sum_{y} f(y) \prod_{i=1}^{n} \frac{1 + \rho x_i y_i}{2} , $$
rồi khai triển tích. Suy ra rằng $\operatorname{Stab}_\rho[f]$, xem như một hàm của $\rho$, xác định các trọng lượng $W^k[f]$.
:::

::: exercise exr:nstb-derivative {level=3}
Cho $f$ là hàm Boole.

1. Chỉ ra rằng đạo hàm của $\rho \mapsto \operatorname{Stab}_\rho[f]$ tại $\rho = 1$ là $\mathbf{I}[f]$. Kiểm tra điều này với $\mathrm{Maj}_3$.
2. Suy ra rằng $\operatorname{NS}_\delta[f] = \delta \, \mathbf{I}[f] + O(\delta^2)$ khi $\delta \to 0$, với $n$ cố định.
3. Chứng minh lại phần 2 mà không dùng hệ số Fourier. Chia biến cố $f(x) \ne f(y)$ theo số tọa độ mà nhiễu làm thay đổi, và chặn xác suất để nhiễu thay đổi hai tọa độ trở lên.
:::

::: exercise exr:nstb-odd-negative {level=3}
Cho $-1 < \rho < 0$.

1. Chỉ ra rằng mọi hàm lẻ $f$ đều có $\operatorname{Stab}_\rho[f] = -\operatorname{Stab}_{-\rho}[f]$.
2. Chỉ ra rằng mọi hàm Boole lẻ $f$ đều có $\operatorname{Stab}_\rho[f] \ge \rho$, và đẳng thức chỉ xảy ra với $f = \pm x_i$. Vậy trong các hàm Boole lẻ, các hàm độc tài là kém ổn định nhất.
3. Chỉ ra rằng cùng cận đó đúng với mọi hàm Boole $f$, lẻ hay không, với cùng trường hợp đẳng thức.
4. Điều gì xảy ra tại $\rho = -1$?
5. Trình bày Bước 2 của chứng minh @thm:nstb-arrow với phần 3 thay cho sự kiện rằng $f$ là hàm lẻ. Chứng minh vẫn cần Bước 1 để làm gì?
:::

::: exercise exr:nstb-three-rules {level=3}
Cho $f$, $g$ và $h$ là ba hàm Boole bất kỳ trên $n$ bit.

1. Chỉ ra rằng trong mô hình văn hóa vô tư
$$ \Pr[\text{hợp lý}] = \frac{3}{4} - \frac{1}{4} \sum_{S} \Big( -\frac{1}{3} \Big)^{|S|} \big( \hat{f}\hat{g} + \hat{g}\hat{h} + \hat{h}\hat{f} \big)(S) , $$
trong đó $(\hat{f}\hat{g})(S) = \hat{f}(S) \hat{g}(S)$.
2. Cho $n = 2$, $f = g = x_1$ và $h = x_2$. Tìm $\Pr[\text{hợp lý}]$ từ phần 1, và kiểm tra nó bằng cách đếm $36$ bộ phiếu.
3. Cho $n = 3$, $f = x_1$, $g = x_2$ và $h = x_3$. Tìm $\Pr[\text{hợp lý}]$, và giải thích giá trị này mà không dùng hệ số Fourier.
:::

::: exercise exr:nstb-decisive-arrow {level=4}
Bài tập này chứng minh lại @cor:nstb-arrow-many mà không dùng hệ số Fourier. Có $m \ge 3$ ứng viên, mỗi người bỏ phiếu xếp hạng các ứng viên, không có hai ứng viên nào đồng hạng, và các quy tắc $f_{uw}$ tôn trọng các phiếu nhất trí và cho một thứ tự xếp hạng với mọi bộ phiếu. Ta nói rằng xã hội xếp $u$ trên $w$ khi quy tắc của cặp này cho kết quả đó. Cố định một ứng viên $b$.

1. Cho mỗi người bỏ phiếu đặt $b$ ở đầu hoặc ở cuối thứ tự xếp hạng. Chỉ ra rằng xã hội cũng đặt $b$ ở đầu hoặc ở cuối. Gợi ý: nếu xã hội có $a$ trên $b$ và $b$ trên $c$, hãy chuyển $c$ đến vị trí ngay trên $a$ trong mọi thứ tự xếp hạng.
2. Bắt đầu với một bộ phiếu trong đó tất cả những người bỏ phiếu đều đặt $b$ ở cuối. Chuyển $b$ lên đầu, trước hết với người bỏ phiếu 1, sau đó với người bỏ phiếu 2, và cứ thế. Chỉ ra rằng có một người bỏ phiếu $i$ đầu tiên sao cho sau khi người đó chuyển $b$ lên đầu, xã hội cũng đặt $b$ ở đầu. Vậy tại điểm này, người bỏ phiếu $i$ là một tọa độ then chốt đối với quy tắc của mỗi cặp $\{a, b\}$.
3. Chỉ ra rằng người bỏ phiếu $i$ quyết định mọi cặp $\{a, c\}$ không chứa $b$: $f_{ac} = x_i$. Gợi ý: cho người bỏ phiếu $i$ đặt $b$ giữa $a$ và $c$.
4. Chỉ ra rằng người bỏ phiếu $i$ cũng quyết định các cặp chứa $b$. Gợi ý: dùng một ứng viên thứ ba và phần 3 cho ứng viên đó.
:::

::: exercise exr:nstb-lean-one-bit {level=2 lean=true}
Trên một bit, viết `true` cho $-1$. Toán tử nhiễu trên một bit là $T_\rho f(b) = \frac{1 + \rho}{2} f(b) + \frac{1 - \rho}{2} f(\lnot b)$. Chứng minh trong Lean rằng $T_\rho T_\sigma f = T_{\rho \sigma} f$, tức là phần 2 của @prop:nstb-noise-operator với $n = 1$.

```lean
import Mathlib.Tactic

noncomputable def T (ρ : ℝ) (f : Bool → ℝ) (b : Bool) : ℝ := (1 + ρ) / 2 * f b + (1 - ρ) / 2 * f (!b)

theorem T_comp (ρ σ : ℝ) (f : Bool → ℝ) (b : Bool) : T ρ (T σ f) b = T (ρ * σ) f b := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng hàm đa số là quy tắc an toàn nhất, vì nó đối xử với tất cả những người bỏ phiếu như nhau. Dùng bảng của @sec:nstb-opening và @prop:nstb-stability để giải thích hàm độc tài làm tốt hơn ở điểm nào, và kém hơn ở điểm nào.
- Công thức Kalai giả thiết rằng mỗi người bỏ phiếu chọn một thứ tự xếp hạng một cách ngẫu nhiên. Những người bỏ phiếu thật không làm vậy. Số $0.91226$ có còn là một số hữu ích không? @exr:nstb-culture nói gì về nó?
- *Dạy lại cho người khác.* Giải thích chứng minh của @thm:nstb-arrow trên bảng đen trong mười phút. Trước hết, cho thấy vì sao bộ phiếu với các phiếu $x$, $-x$ và $\mathbf{1}$ tồn tại, sau đó cho thấy vì sao trọng lượng ở mức 1 phải bằng $1$.
- Dự án: tính $\operatorname{Stab}_\rho$ với mọi nửa không gian trên $5$ bit có các trọng số nguyên nhỏ, và tìm các giá trị $\rho$ mà tại đó có một nửa không gian kém ổn định hơn $\mathrm{Maj}_5$. So sánh kết quả của bạn với @rem:nstb-least-stable.
