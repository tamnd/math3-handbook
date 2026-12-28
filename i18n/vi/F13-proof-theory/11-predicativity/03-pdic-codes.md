---
title: "Các mã đến Γ₀"
source: content/F13-proof-theory/11-predicativity/03-pdic-codes.md
source_hash: "8f447f91"
translator: agent
reviewed_by: ""
---

Trong Chương 3, mỗi số thứ tự dưới $\varepsilon_0$ trở thành một biểu thức hữu hạn với chỉ một ký hiệu $\omega^a$. Một chương trình so sánh được hai biểu thức như vậy, và một lý thuyết số học nói được về chúng. Với các hàm $\varphi_{\alpha}$ thay cho phép lấy lũy thừa của $\omega$, ta muốn có điều tương tự cho mọi số thứ tự dưới $\Gamma_0$.

Có một khó khăn mới. Số thứ tự $\varepsilon_0$ là $\varphi_1(0)$, nhưng nó cũng là $\varphi_0(\varepsilon_0)$ và $\varphi_0(\varphi_0(\varepsilon_0))$. Nếu mỗi số thứ tự phải có *một* biểu thức thì ta phải cấm các biểu thức còn lại.

## Dạng chuẩn

::: theorem thm:pdic-normal-form (Dạng chuẩn dưới $\Gamma_0$) {lean="none: dự kiến làm trong math3-lean từ hai hàm ngược của hàm Veblen trong Mathlib"}
Mỗi số thứ tự $\gamma$ với $0 < \gamma < \Gamma_0$ viết được theo đúng một cách dưới dạng
$$ \gamma = \varphi_{\alpha_1}(\beta_1) + \varphi_{\alpha_2}(\beta_2) + \dots + \varphi_{\alpha_n}(\beta_n) $$ {#eq:pdic-normal-form}
với $n \ge 1$, với các giá trị không tăng từ trái sang phải, và với $\alpha_i < \varphi_{\alpha_i}(\beta_i)$ và $\beta_i < \varphi_{\alpha_i}(\beta_i)$ với mọi $i$.
:::

::: proof

1. *Chỉ cần xét một số hạng.* Dạng chuẩn Cantor viết $\gamma$ theo đúng một cách thành một tổng không tăng gồm các lũy thừa của $\omega$ (@thm:oar-cantor-normal-form, với các số hạng bằng nhau viết cạnh nhau). Mỗi giá trị $\varphi_{\alpha}(\beta)$ là một lũy thừa của $\omega$. Vậy ta phải chỉ ra: mỗi lũy thừa $\pi$ của $\omega$ với $\pi < \Gamma_0$ có đúng một cách viết là $\varphi_{\alpha}(\beta)$ với $\alpha, \beta < \pi$.
2. *Có một cách viết.* Ta có $\pi \le \varphi_{\pi}(0)$, và hai số này không bằng nhau, vì $\pi < \Gamma_0$. Vậy $\pi < \varphi_{\pi}(0) \le \varphi_{\pi}(\pi)$. Do đó có một $\alpha$ nhỏ nhất với $\varphi_{\alpha}(\pi) \ne \pi$. Mọi $\varphi_{\gamma}$ với $\gamma < \alpha$ đều giữ nguyên $\pi$, nên $\pi$ là một giá trị của $\varphi_{\alpha}$ (với $\alpha = 0$, đó là vì $\pi$ là một lũy thừa của $\omega$). Đặt $\pi = \varphi_{\alpha}(\beta)$. Khi đó $\beta \le \pi$, và $\beta \ne \pi$ theo cách chọn $\alpha$. Cũng theo cách ấy, $\alpha \le \varphi_{\alpha}(0) \le \pi$, và $\alpha = \pi$ sẽ cho $\varphi_{\pi}(0) = \pi$.
3. *Chỉ có một cách viết.* Cho $\pi = \varphi_{\alpha}(\beta) = \varphi_{\gamma}(\delta)$ với $\beta, \delta < \pi$. Nếu $\alpha < \gamma$ thì @prop:pdic-compare cho ta $\beta = \varphi_{\gamma}(\delta) = \pi$, và điều này sai. Do tính đối xứng, $\gamma < \alpha$ cũng sai. Vậy $\alpha = \gamma$, và khi đó $\beta = \delta$.
:::

Dưới $\Gamma_0$, điều kiện cho $\alpha_i$ luôn đúng, như bước 2 cho thấy. Điều kiện cho $\beta_i$ là điều kiện cấm $\varphi_0(\varepsilon_0)$. Từ dạng chuẩn của $\beta$, ta thấy được điều kiện này có đúng hay không: với $\alpha, \beta < \Gamma_0$, ta có $\varphi_{\alpha}(\beta) = \beta$ khi và chỉ khi dạng chuẩn của $\beta$ chỉ gồm một số hạng $\varphi_{\gamma}(\delta)$ với $\gamma > \alpha$.

Lý do như sau. Nếu $\beta$ có dạng này thì $\varphi_{\alpha}$ giữ nguyên nó. Bây giờ cho $\varphi_{\alpha}(\beta) = \beta$. Khi đó $\beta$ là một lũy thừa của $\omega$, nên dạng chuẩn của nó là một số hạng $\varphi_{\gamma}(\delta)$ với $\delta < \beta$. Từ $\varphi_{\alpha}(\beta) = \varphi_{\gamma}(\delta)$, ta được $\beta = \delta$ nếu $\gamma = \alpha$, và cũng được như vậy nếu $\gamma < \alpha$, theo trường hợp 3 của @prop:pdic-compare. Cả hai điều này đều sai, nên $\gamma > \alpha$.

## Mã

Bây giờ ta quên các số thứ tự đi và giữ lại các biểu thức. Định nghĩa tiếp theo và thứ tự của các mã đi cùng với nhau. Cả hai đều dùng đệ quy theo *kích thước*, tức là số các ký hiệu $\varphi$.

::: definition def:pdic-code (Các mã dưới $\Gamma_0$) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}

1. Một *số hạng* $\varphi_a(b)$ là một cặp gồm hai mã $a$ và $b$ sao cho $b$ không phải là mã chỉ gồm một số hạng $\varphi_c(d)$ với $a < c$.
2. Một *mã* là một tổng hữu hạn các số hạng không tăng từ trái sang phải. Tổng rỗng là $0$.

Thứ tự $<$ của các mã là thứ tự cho bởi @alg:pdic-compare.
:::

::: algorithm alg:pdic-compare (So sánh hai mã) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Đầu vào: các mã $a$ và $b$. Đầu ra: $<$, $=$ hoặc $>$.

1. So sánh số hạng thứ nhất của $a$ và của $b$ theo bước 3, rồi so sánh các số hạng thứ hai, và cứ thế tiếp tục. Ở vị trí đầu tiên mà các số hạng khác nhau, trả về câu trả lời cho vị trí này.
2. Nếu không có vị trí nào như vậy, trả về kết quả so sánh số các số hạng của hai mã.
3. Để so sánh hai số hạng $\varphi_c(d)$ và $\varphi_e(f)$, hãy so sánh $c$ với $e$. Nếu $c = e$, so sánh $d$ với $f$. Nếu $c < e$, so sánh $d$ với mã $\varphi_e(f)$. Nếu $c > e$, so sánh mã $\varphi_c(d)$ với $f$. Trả về câu trả lời.
:::

Bước 3 là @prop:pdic-compare, còn bước 1 và bước 2 so sánh các dạng chuẩn Cantor (@prop:oar-normal-compare). Vậy nếu ta đọc một mã như một số thứ tự thì thuật toán cho câu trả lời đúng. Theo @thm:pdic-normal-form, mỗi số thứ tự dưới $\Gamma_0$ có đúng một mã.

*Thuật toán có kết thúc không?* Hãy đếm các ký hiệu $\varphi$ trong hai thứ mà ta so sánh. Bước 1 chuyển từ hai tổng sang hai số hạng của chúng, và số đếm không tăng. Bước 3 trước hết so sánh $c$ với $e$, và hai ký hiệu ở ngoài cùng đã mất. Trong trường hợp $c = e$, điều này cũng đúng với $d$ và $f$. Trong trường hợp $c < e$, ta so sánh $d$ với $\varphi_e(f)$, nên $\varphi_c$ và toàn bộ $c$ ở bên trái đã mất. Trong trường hợp $c > e$, điều tương tự xảy ra ở bên phải. Vậy mỗi bước 3 dẫn đến các phép so sánh có số đếm nhỏ hơn.

::: example ex:pdic-codes (Một vài mã)
Ta viết $1$ thay cho $\varphi_0(0)$, và viết $n$ thay cho một tổng gồm $n$ số hạng $1$. Vậy $\omega$ là $\varphi_0(1)$, và $\varepsilon_0$ là $\varphi_1(0)$.

1. Số thứ tự $\varphi_1(\varphi_2(0))$ có mã là $\varphi_2(0)$. Biểu thức $\varphi_1(\varphi_2(0))$ không phải là một số hạng, vì đối số của nó chỉ gồm một số hạng, với chỉ số $2$ lớn hơn.
2. Nhưng $\varphi_1(\varphi_2(0) + 1)$ là một số hạng, vì đối số là một tổng gồm hai số hạng.
3. Các số thứ tự $\alpha_1 = \omega^{\varepsilon_0 + 1}$ và $\alpha_2 = \omega^{\alpha_1}$ của @ex:pdic-epsilon-one có các mã là $\varphi_0(\varphi_1(0) + 1)$ và $\varphi_0(\varphi_0(\varphi_1(0) + 1))$.
4. Để so sánh $\varphi_1(\varphi_2(0) + 1)$ với $\varphi_2(1)$, thuật toán so sánh các chỉ số $1 < 2$. Sau đó nó so sánh $\varphi_2(0) + 1$ với $\varphi_2(1)$. Các số hạng thứ nhất có cùng chỉ số $2$ và có các đối số $0 < 1$, nên câu trả lời là $<$, như trong @ex:pdic-compare-two. @fig:pdic-codes cho thấy mã thứ nhất trong hai mã này cùng với một số hạng thứ hai.
:::

::: figure fig:pdic-codes {fig=f13-pdic-codes width=0.92}
Mã $\varphi_1(\varphi_2(0) + 1) + \omega$ dưới dạng một cây. Một nút tròn là một mã, và các hình vuông ở dưới nó là các số hạng của mã ấy, từ trái sang phải. Mỗi hình vuông có hai nhánh, đi tới chỉ số của nó ở bên trái và tới đối số của nó ở bên phải. Mã này có tám hình vuông, nên kích thước của nó là 8.
:::

Các mã của Chương 3 vẫn còn đó. Hãy viết $\varphi_0(a)$ thay cho mỗi $\omega^a$. Không chỉ số nào lớn hơn $0$, nên không có gì bị cấm, và phép so sánh chính là phép so sánh cũ, vì bước 3 luôn có $c = e$.

Trong Go, một mã là một danh sách số hạng, và một số hạng có hai trường là hai mã. Chương trình làm theo thuật toán từng dòng một. Ở đây `single(t)` là mã chỉ có một số hạng `t`.

```go file=examples/F13/veblen/code.go region=compare
// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:pdic-compare).
func Compare(a, b Code) int {
    for i := 0; i < len(a.terms) && i < len(b.terms); i++ {
        if c := compareTerms(a.terms[i], b.terms[i]); c != 0 {
            return c // the first terms that differ decide
        }
    }
    return cmp.Compare(len(a.terms), len(b.terms))
}

// compareTerms compares two values with the three cases of prop:pdic-compare.
func compareTerms(s, t Term) int {
    switch c := Compare(s.Index, t.Index); {
    case c < 0:
        return Compare(s.Arg, single(t))
    case c > 0:
        return Compare(single(s), t.Arg)
    default:
        return Compare(s.Arg, t.Arg)
    }
}
```

## Một lý thuyết yếu biết gì về các mã

Hãy đánh số các mã theo cách thông thường, sao cho mỗi phần của một mã có số nhỏ hơn số của mã ấy. Khi đó, một số có phải là số của một mã hay không, và $a < b$ có đúng hay không, đều tìm được bằng đệ quy theo các trường hợp nhỏ hơn. Vậy cả hai câu hỏi đều là đệ quy nguyên thủy, như đối với các mã của Chương 3 (@alg:onot-compare).

Do đó một lý thuyết yếu có thể nói về mỗi số thứ tự dưới $\Gamma_0$. Đó là một đối tượng hữu hạn cùng với một quy tắc so sánh. Mệnh đề rằng thứ tự này là tuyến tính cũng nói về các đối tượng hữu hạn. Nhưng mệnh đề rằng nó là một *thứ tự tốt*, tức là không có dãy mã vô hạn nào giảm, thì thuộc một loại khác. Đối với ta, điều này suy ra từ @thm:pdic-normal-form, vì các số thứ tự được sắp thứ tự tốt. Một lý thuyết cần có bao nhiêu để chứng minh nó? Mục tiếp theo cho câu trả lời chính xác đối với chỉ một bước, từ một thứ tự $X$ đến $\omega^X$.

::: check chk:pdic-codes

1. Tìm mã của $\varphi_0(\varphi_1(3))$, của $\varepsilon_0^2$ và của $\varphi_2(\varphi_1(5))$.
2. Các biểu thức $\varphi_0(\varphi_1(0))$ và $\varphi_0(0) + \varphi_0(1)$ vi phạm quy tắc nào của @def:pdic-code?
3. So sánh $\varphi_1(\varphi_0(\varphi_2(0) + 1))$ với $\varphi_2(1)$ bằng thuật toán.
:::
