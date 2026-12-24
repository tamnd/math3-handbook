---
title: "L với một tập con của ω₁"
source: content/F9-forcing/03-choice-gch-in-l/08-gchl-relative.md
source_hash: "c87ae2f1"
translator: agent
reviewed_by: ""
---

Nếu ta thêm một tập $A$ vào $\mathbf{L}$ thì giả thuyết continuum có còn đúng không? Nếu $A$ mã hóa $\aleph_2$ số thực thì không nhất thiết. Vậy ta lấy $A$ nhỏ: một tập con của $\omega_1$. Lớp $\mathbf{L}[A]$ là một mô hình của ZFC (@def:cstr-relative và @thm:cstr-l-of-a). Các lũy thừa trong mô hình này có giá trị bao nhiêu?

Với các bản số $\kappa \ge \omega_1$, chứng minh cũ vẫn dùng được, vì $A \subseteq \kappa$ ở nguyên chỗ cũ. Trường hợp khó là $\kappa = \omega$. Một mô hình con đếm được không thể chứa toàn bộ $\omega_1$. Vậy phép co cắt $A$, và ta đến $L_\beta[A \cap \alpha]$ thay vì $L_\beta[A]$. Lối ra là đếm mọi cặp $(\alpha, \beta)$.

## Sự cô đặc với một tham số

Cho $\sigma(z)$ là công thức sau đây với một biến tự do $z$. Công thức này là hội của một danh sách hữu hạn các tiên đề của ZF, trừ tiên đề tập lũy thừa, và của câu “mỗi tập thuộc $L_\alpha[z]$ với một số thứ tự $\alpha$ nào đó”. Danh sách được chọn như với $\sigma$ trong @eq:cstr-sigma, nhưng bây giờ cho hàm $\alpha \mapsto L_\alpha[z]$. Hàm này tuyệt đối với các lớp bắc cầu chứa $z$, theo chứng minh của @thm:cstr-l-of-a. Vậy với các chứng minh của Mục 2.6, ta được hai sự kiện.

1. Nếu $M$ là một tập bắc cầu, $z \in M$, và $\sigma(z)$ đúng trong $M$ thì $M = L_\delta[z]$ với số thứ tự giới hạn $\delta = M \cap \mathbf{Ord}$.
2. Nếu $\mathbf{V} = \mathbf{L}[A]$ với một tập $A$ các số thứ tự thì với mỗi số thứ tự $\alpha$, có một số thứ tự giới hạn $\delta > \alpha$ với $A \in L_\delta[A]$ sao cho $\sigma(A)$ đúng trong $L_\delta[A]$. Đây là sự phản chiếu của @lem:cstr-reflection cho các tầng $L_\alpha[A]$.

::: theorem thm:gchl-l-of-a (GCH với một tập con của $\omega_1$)
Cho $A \subseteq \omega_1$ và $\mathbf{V} = \mathbf{L}[A]$. Khi đó $2^\kappa = \kappa^+$ với mỗi bản số vô hạn $\kappa$.
:::

::: proof
Tiên đề chọn đúng (@thm:cstr-l-of-a).

*Trường hợp $\kappa \ge \omega_1$.* Cho $B \subseteq \kappa$. Lấy $\delta > \kappa$ với $A, B \in L_\delta[A]$ và $\sigma(A)$ đúng trong $L_\delta[A]$. Theo @rem:lsk-downward-general, có một $X \preccurlyeq L_\delta[A]$ với $\kappa \cup \{A, B\} \subseteq X$ và $|X| = \kappa$. Cho $\pi : X \to M$ là phép co. Vì $A$ và $B$ là các tập con của $\kappa \subseteq X$, ta có $\pi(A) = A$ và $\pi(B) = B$. Vậy $\sigma(A)$ đúng trong $M$, và $M = L_\beta[A]$ theo sự kiện 1. Như trước, $|\beta| = |M| = \kappa$, nên $B \in L_{\kappa^+}[A]$. Tập này có lực lượng $\kappa^+$, nên $2^\kappa \le \kappa^+$.

*Trường hợp $\kappa = \omega$.* Cho $x \subseteq \omega$. Với mỗi số thứ tự đếm được $\gamma > 0$, có một hàm từ $\omega$ lên $\gamma$. Ta chọn một hàm cho mỗi $\gamma$. Các hàm này tạo thành một tập, nên có một số thứ tự lớn hơn mọi bậc xây dựng của chúng. Theo sự kiện 2, có một $\delta > \omega_1$ sao cho $L_\delta[A]$ chứa $x$, $A$ và mọi hàm này, và sao cho $\sigma(A)$ đúng trong $L_\delta[A]$. Cho $X \preccurlyeq L_\delta[A]$ đếm được với $x, A \in X$.

Như trong @ex:gchl-collapse-omega-two, $\omega \subseteq X$, và mỗi số thứ tự đếm được $\gamma \in X$ là một tập con của $X$: một hàm nào đó từ $\omega$ lên $\gamma$ thuộc $X$. Vậy $X \cap \omega_1$ là một số thứ tự đếm được $\alpha$. Cho $\pi : X \to M$ là phép co. Khi đó
$$ \pi(x) = x, \qquad \pi(A) = \{\pi(\gamma) : \gamma \in A \cap X\} = A \cap \alpha . $$
Vậy câu $\sigma(A \cap \alpha)$ đúng trong $M$, và theo sự kiện 1, ta có $M = L_\beta[A \cap \alpha]$ với một $\beta$ đếm được. Điều này chỉ ra rằng
$$ \mathcal{P}(\omega) \subseteq \bigcup_{\alpha, \beta < \omega_1} L_\beta[A \cap \alpha] . $$ {#eq:gchl-pairs}
Có $\aleph_1 \cdot \aleph_1 = \aleph_1$ cặp $(\alpha, \beta)$ (@thm:crd-hessenberg), và mỗi tập ở vế phải đếm được. Vậy hợp này có nhiều nhất là $\aleph_1$ phần tử (@thm:crd-union-bound), và $2^{\aleph_0} = \aleph_1$.
:::

Với một tập $A$ lớn hơn thì sao? Với $A \subseteq \omega_2$, chứng minh cho $2^\kappa = \kappa^+$ với $\kappa \ge \omega_2$. Với $\kappa = \omega$, bây giờ các cặp chứa ảnh của tập này qua phép co, tức là những tập con của các số thứ tự đếm được, và có thể có quá nhiều cặp như vậy. Thật ra CH có thể sai trong $\mathbf{L}[A]$ với một tập $A \subseteq \omega_2$: mỗi mô hình của ZFC với $\mathfrak{c} = \aleph_2$ có một tập $A$ như vậy, liệt kê $\aleph_2$ số thực.

## Số ω₁ của L[a]

Bây giờ cho $a$ là một số thực. Đây là một tập con của $\omega$, nên cũng là một tập con của $\omega_1$. Áp dụng định lý bên trong $\mathbf{L}[a]$, ta thấy mô hình $\mathbf{L}[a]$ thỏa GCH. Ta so sánh số thứ tự không đếm được đầu tiên của mô hình này với số thứ tự không đếm được đầu tiên của ta.

Một hàm trong $\mathbf{L}[a]$ từ $\omega$ lên một số thứ tự cũng là một hàm trong $\mathbf{V}$. Vậy $\omega_1^{\mathbf{L}[a]} \le \omega_1$, giống như với $\mathbf{L}$ trong @ex:cstr-cardinals. Nếu $a$ biết nhiều hơn thì $\mathbf{L}[a]$ có nhiều hàm hơn, và số thứ tự $\omega_1^{\mathbf{L}[a]}$ chỉ có thể lớn lên.

::: example ex:gchl-omega-one-la (Một số thực làm cho một số thứ tự đếm được)
Cho $\gamma$ là một số thứ tự vô hạn đếm được. Chọn một song ánh $f$ từ $\omega$ lên $\gamma$, và đặt
$$ a = \{2^m 3^n : f(m) < f(n)\} . $$
Trong $\mathbf{L}[a]$ ta tìm thấy quan hệ $\{(m, n) : 2^m 3^n \in a\}$ trên $\omega$. Đây là một thứ tự tốt có kiểu $\gamma$. Kiểu của một thứ tự tốt là tuyệt đối, nên $\mathbf{L}[a]$ chứa một đẳng cấu từ thứ tự này lên $\gamma$. Vậy $\gamma$ đếm được trong $\mathbf{L}[a]$, và $\gamma < \omega_1^{\mathbf{L}[a]}$.

Với mỗi số thứ tự đếm được có một số thực thuộc loại này. Có *một* số thực $a$ dùng được cho mọi số thứ tự đếm được cùng một lúc không? Nếu có thì $\omega_1^{\mathbf{L}[a]} = \omega_1$. Với giả thiết $\mathbf{V} = \mathbf{L}$, mọi số thực đều dùng được, chẳng hạn $a = \emptyset$. Nếu ZFC với một bản số không đạt tới được phi mâu thuẫn thì ZFC không chứng minh rằng có một số thực như vậy.
:::

Nếu dùng một tập con của $\omega_1$ thay cho một số thực thì luôn làm được. Với mỗi $\gamma > 0$ đếm được, chọn một hàm $f_\gamma$ từ $\omega$ lên $\gamma$, và cho $A \subseteq \omega_1$ mã hóa mọi bộ ba $(\gamma, n, f_\gamma(n))$ bằng một song ánh thuộc $\mathbf{L}$ giữa $\omega_1^3$ và $\omega_1$. Khi đó $\mathbf{L}[A]$ là một mô hình của GCH, và $\omega_1^{\mathbf{L}[A]} = \omega_1$.

Nếu không số thực nào dùng được thì có một hệ quả bất ngờ: $\omega_1$ là một bản số không đạt tới được trong mỗi $\mathbf{L}[a]$. @exr:gchl-omega-one-inaccessible chứng minh điều này, và chứng minh dùng GCH trong $\mathbf{L}[a]$. Vậy một phát biểu về các số thứ tự đếm được và các số thực có ít nhất là độ mạnh của một bản số không đạt tới được. Mục 10.7 gặp cùng tình huống này ở phía dưới một bản số đo được, và Mục 11.6 xét lại các số thực của $\mathbf{L}$.

::: check chk:gchl-relative
1. Trong trường hợp $\kappa = \omega$, chứng minh dùng ở đâu việc $A$ là một tập con của $\omega_1$, chứ không phải của $\omega_2$?
2. Với một số thực $a$, hãy rút gọn @eq:gchl-pairs. Tầng nào của $\mathbf{L}[a]$ chứa mọi số thực của mô hình này?
3. Số thứ tự $\omega_1^{\mathbf{L}[a]}$ có luôn là một bản số trong $\mathbf{V}$ không?
4. Cho $a$ và $b$ là các số thực với $b \in \mathbf{L}[a]$. So sánh $\omega_1^{\mathbf{L}[a]}$ và $\omega_1^{\mathbf{L}[b]}$.
:::
