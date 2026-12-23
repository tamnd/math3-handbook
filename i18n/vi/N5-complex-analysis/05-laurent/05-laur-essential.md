---
title: Điểm bất thường cốt yếu
source: content/N5-complex-analysis/05-laurent/05-laur-essential.md
source_hash: "f8ed4da5"
translator: agent
reviewed_by: ""
---

Gần một điểm bất thường bỏ được, hàm vẫn bị chặn, và gần một cực điểm nó dần tới $\infty$. Gần một điểm bất thường cốt yếu không điều nào trong hai điều đó xảy ra, và còn nhiều hơn thế. Các giá trị đến gần mọi số phức.

## Định lý Casorati và Weierstrass

Kết quả đầu tiên về các điểm này là **định lý Casorati-Weierstrass**.

::: theorem thm:laur-casorati-weierstrass (Định lý Casorati-Weierstrass)
Cho $f$ có một điểm bất thường cốt yếu tại $a$, và cho $f$ chỉnh hình trên $D'(a, r)$. Khi đó với mỗi $s$ thỏa $0 < s \le r$, tập giá trị $f(D'(a, s))$ trù mật trong $\mathbb{C}$.
:::

::: proof
Giả sử không phải vậy. Khi đó có $s$, một điểm $w \in \mathbb{C}$ và $\varepsilon > 0$ với $|f(z) - w| \ge \varepsilon$ với mọi $z \in D'(a, s)$. Hàm $h = 1/(f - w)$ chỉnh hình trên $D'(a, s)$, và $|h| \le 1/\varepsilon$. Theo @thm:laur-riemann-removable, $a$ là một điểm bất thường bỏ được của $h$. Hàm $h$ không có không điểm trên $D'(a, s)$, nên nó không đồng nhất bằng $0$.

Nếu hàm mở rộng có $h(a) \ne 0$, thì $f = w + 1/h$ chỉnh hình gần $a$, và $a$ là bỏ được đối với $f$. Nếu $h(a) = 0$, thì $h$ có một không điểm cấp hữu hạn $m$ tại $a$. Theo @prop:laur-reciprocal, $f - w = 1/h$ có một cực điểm cấp $m$ tại $a$, và $f$ cũng vậy, vì $f$ và $f - w$ có cùng phần chính. Trong cả hai trường hợp $a$ không phải là một điểm bất thường cốt yếu, mâu thuẫn với giả thiết.
:::

::: lean thm:laur-casorati-weierstrass
:::

Cùng với @thm:laur-riemann-removable và @thm:laur-pole-order, định lý phân loại các điểm bất thường theo hành vi của $|f|$ gần $a$. Điểm $a$ là bỏ được khi $f$ bị chặn gần $a$, là một cực điểm khi $|f(z)| \to \infty$, và là cốt yếu khi $f(z)$ không có giới hạn trong $\mathbb{C} \cup \{\infty\}$ khi $z \to a$.

## Hàm $e^{1/z}$

Với $e^{1/z}$ điều đúng còn mạnh hơn nhiều so với tính trù mật. Mỗi giá trị khác không đều được nhận, và nhận vô hạn lần, trong mỗi đĩa thủng quanh $0$.

::: example ex:laur-exp-values (Các giá trị của $e^{1/z}$ gần $0$)
Cho $w \ne 0$. Phương trình $e^{1/z} = w$ đúng khi $1/z = \operatorname{Log} w + 2\pi i k$ với một số nguyên $k$ (@def:cps-principal-log). Vậy các nghiệm là
$$ z_k = \frac{1}{\operatorname{Log} w + 2\pi i k} , \qquad |z_k| \le \frac{1}{2\pi |k| - \pi} \quad (k \ne 0) , $$
vì $|\operatorname{Im} \operatorname{Log} w| \le \pi$. Chúng dần tới $0$, nên mỗi đĩa thủng $D'(0, s)$ chứa vô hạn nghiệm như vậy. Giá trị $0$ không bao giờ được nhận, vì $e^{1/z} \ne 0$.
:::

@fig:laur-essential cho thấy vì sao $|e^{1/z}|$ nhận mỗi giá trị dương gần $0$. Với $z = x + iy$ ta có $|e^{1/z}| = e^{\operatorname{Re}(1/z)}$ và $\operatorname{Re}(1/z) = x/(x^2 + y^2)$. Với $t \ne 0$ tập mức $\operatorname{Re}(1/z) = t$ là đường tròn $|z - \frac{1}{2t}| = \frac{1}{2|t|}$ bỏ đi điểm $0$. Mỗi đường tròn này đi qua $0$. Trên trục ảo $|e^{1/z}| = 1$.

::: figure fig:laur-essential {fig=n5-laur-essential width=0.5}
Các đường cong trên đó $|e^{1/z}| = e^t$ với $t = \pm 1, \pm 2, \pm 4$, và trục ảo, nơi $t = 0$. Chúng là các đường tròn đi qua $0$, tiếp xúc với trục ảo, có tâm $\frac{1}{2t}$ và bán kính $\frac{1}{2|t|}$. Các đường tròn với $t > 0$ nằm bên phải. Mỗi đĩa thủng quanh $0$ cắt tất cả chúng.
:::

@fig:laur-casorati cho thấy các điểm tại đó $e^{1/z}$ nhận hai giá trị cho trước. Các điểm ứng với giá trị $2i$ nằm trên đường tròn $\operatorname{Re}(1/z) = \ln 2$ của @fig:laur-essential, và các điểm ứng với $-1$ nằm trên trục ảo.

::: figure fig:laur-casorati {fig=n5-laur-casorati width=0.5}
Các điểm $z_k$ với $e^{1/z_k} = 2i$ (chấm đặc) và với $e^{1/z_k} = -1$ (chấm rỗng), với $1 \le |k| \le 8$, cùng với các đường tròn $|z| = 0.1$ và $|z| = 0.05$ và một cung của đường tròn $\operatorname{Re}(1/z) = \ln 2$. Các điểm với $e^{1/z} = -1$ là $1/((2k + 1)\pi i)$ trên trục ảo. Mỗi đĩa quanh $0$ chứa tất cả các điểm trừ hữu hạn điểm.
:::

## Định lý Picard

Năm 1879 và 1880 Émile Picard chứng minh rằng ví dụ $e^{1/z}$ thể hiện trường hợp tổng quát. Ta phát biểu định lý của ông mà không chứng minh. Các chứng minh cần những công cụ mà cuốn sách này không xây dựng, như hàm modular hay các định lý của Bloch và Montel.

::: theorem thm:laur-picard (Định lý Picard lớn) {lean="none: the great theorem of Picard is not in Mathlib"}
Cho $f$ có một điểm bất thường cốt yếu tại $a$. Khi đó trong mỗi đĩa thủng quanh $a$ trên đó $f$ chỉnh hình, $f$ nhận mọi giá trị phức vô hạn lần, với nhiều nhất một ngoại lệ.
:::

Hàm $e^{1/z}$ bỏ qua giá trị $0$, nên một ngoại lệ có thể xảy ra. Một phát biểu liên quan là định lý Picard nhỏ: một hàm nguyên khác hằng nhận mọi giá trị phức với nhiều nhất một ngoại lệ. Hàm $e^z$ bỏ qua $0$. @exr:laur-little-picard chứng minh định lý nhỏ cho các hàm nguyên có cấp hữu hạn, nhờ một định lý phân tích nhân tử của Chương 11.

::: check chk:laur-essential
1. Tìm mọi $z$ với $e^{1/z} = 1$, và các $z$ như vậy với $|z| < 0.01$.
2. Cho $f$ có một điểm bất thường cốt yếu tại $a$. Chứng tỏ rằng có các điểm $z_n \to a$ với $f(z_n) \to 0$.
3. Chứng tỏ rằng $\sin(1/z)$ có một điểm bất thường cốt yếu tại $0$, và tìm các điểm $z_n \to 0$ với $\sin(1/z_n) = 2$.
:::
