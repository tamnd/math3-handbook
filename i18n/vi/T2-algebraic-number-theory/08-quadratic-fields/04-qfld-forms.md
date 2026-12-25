---
title: "Iđêan và dạng"
source: content/T2-algebraic-number-theory/08-quadratic-fields/04-qfld-forms.md
source_hash: "722e991e"
translator: agent
reviewed_by: ""
---

Chuẩn trên iđêan $\mathfrak{p}_2$ đã cho dạng $2x^2 + 2xy + 3y^2$ trong @sec:qfld-opening. Trong mục này mọi iđêan cho một dạng, và mọi dạng đến từ một iđêan. Sau đó ta đếm các dạng.

## Các dạng và các lớp của chúng

Một *dạng* là một đa thức $f(x, y) = ax^2 + bxy + cy^2$ với $a, b, c \in \mathbb{Z}$. Ta viết nó là $[a, b, c]$. Biệt thức của nó là $b^2 - 4ac$. Nó *nguyên thủy* nếu $\gcd(a, b, c) = 1$. Từ
$$ 4a f(x, y) = (2ax + by)^2 - (b^2 - 4ac)y^2 $$ {#eq:qfld-complete-square}
ta thấy một dạng có biệt thức âm chỉ nhận các giá trị cùng một dấu. Nó *xác định dương* nếu dấu này là dương, tức là nếu $a > 0$. Một dạng có biệt thức dương nhận cả giá trị dương lẫn giá trị âm.

Nếu $d$ là biệt thức cơ bản thì mọi dạng có biệt thức $d$ đều nguyên thủy. Nếu một số nguyên tố $p$ chia hết $a$, $b$ và $c$ thì $d/p^2 = (b/p)^2 - 4(a/p)(c/p)$ sẽ bằng $0$ hoặc $1$ modulo $4$. Với $p$ lẻ, điều này mâu thuẫn với việc $p^2 \nmid d$. Với $p = 2$, nó mâu thuẫn với việc $d/4 = m \equiv 2, 3 \pmod 4$.

Ta có thể đổi biến bằng một ma trận nguyên có định thức $1$. Hai dạng $f$ và $g$ là *tương đương thực sự*, $f \sim g$, nếu
$$ g(x, y) = f(px + qy, rx + sy), \qquad p, q, r, s \in \mathbb{Z}, \quad ps - qr = 1 . $$ {#eq:qfld-equivalence}
Các ma trận này tạo thành nhóm $\mathrm{SL}_2(\mathbb{Z})$, nên đây là một quan hệ tương đương. Một *lớp các dạng* là một lớp theo sự tương đương thực sự. Biệt thức được nhân với $(ps - qr)^2 = 1$, và các dạng tương đương có cùng các giá trị. Hai bước sau được dùng luôn luôn:
$$ [a, b, c] \sim [a, b + 2ak, ak^2 + bk + c], \qquad [a, b, c] \sim [c, -b, a] . $$ {#eq:qfld-steps}
Bước thứ nhất thay $x$ bởi $x + ky$, và bước thứ hai thay $(x, y)$ bởi $(-y, x)$. Nếu ta cho phép cả định thức $-1$ thì $[a, b, c]$ và $[a, -b, c]$ sẽ luôn tương đương. Khi đó cấu trúc nhóm ở dưới sẽ mất đi.

## Từ iđêan đến dạng

Cho $\mathfrak{a}$ là một iđêan phân khác không của $\mathcal{O}_K$. Ta đặt $\operatorname{N}\mathfrak{a} = \operatorname{N}(n\mathfrak{a})/n^2$, trong đó $n$ là một số nguyên dương với $n\mathfrak{a} \subseteq \mathcal{O}_K$. Theo @thm:idfn-norm-multiplicative, giá trị này không phụ thuộc vào $n$, và chuẩn vẫn có tính nhân. Theo @prop:idfn-norm-principal ta có $\operatorname{N}(\lambda\mathcal{O}_K) = \lvert \operatorname{N}(\lambda) \rvert$.

Cho $\alpha, \beta$ là một cơ sở của $\mathfrak{a}$ trên $\mathbb{Z}$. Theo @prop:nrmd-change và @prop:idfn-norm-determinant, sau khi nhân với $n$, $(\alpha\beta' - \alpha'\beta)^2 = \operatorname{disc}(\alpha, \beta) = (\operatorname{N}\mathfrak{a})^2 d$. Vậy $\alpha'\beta - \alpha\beta' = \pm\operatorname{N}\mathfrak{a}\sqrt d$. Ta gọi cơ sở là *định hướng* nếu dấu là $+$. Với $d < 0$, điều này có nghĩa là $\beta/\alpha$ nằm trong nửa mặt phẳng trên. Một trong hai cơ sở $(\alpha, \beta)$ và $(\alpha, -\beta)$ là định hướng, và hai cơ sở định hướng sai khác nhau một ma trận của $\mathrm{SL}_2(\mathbb{Z})$. Dạng của một cơ sở định hướng là
$$ f_{\mathfrak{a}}(x, y) = \frac{\operatorname{N}(\alpha x + \beta y)}{\operatorname{N}\mathfrak{a}} . $$ {#eq:qfld-form-of-ideal}

::: example ex:qfld-form-of-ideal (Các iđêan có một phần tử cơ sở là số nguyên hữu tỉ)
Theo @prop:idfn-quadratic-ideals, mọi iđêan của $\mathcal{O}_K$ là một bội hữu tỉ của
$$ \mathfrak{a} = \mathbb{Z}a + \mathbb{Z}\frac{b + \sqrt d}{2}, \qquad a \geq 1, \quad b^2 - d = 4ac \text{ với } c \in \mathbb{Z} , $$ {#eq:qfld-standard-ideal}
trong đó $b$ là một số modulo $2a$, và $\operatorname{N}\mathfrak{a} = a$. Cơ sở này là định hướng, vì $\alpha'\beta - \alpha\beta' = a\sqrt d$. Dạng của nó là
$$ \frac1a\Bigl(a^2x^2 + abxy + \frac{b^2 - d}{4}y^2\Bigr) = ax^2 + bxy + cy^2 . $$
Vậy $[a, b, c]$ và iđêan @eq:qfld-standard-ideal tương ứng với nhau. Với $\mathcal{O}_K$ ta lấy $a = 1$ và $b = 0$ hoặc $1$. Dạng thu được là *dạng chính* $x^2 - \frac d4y^2$ hoặc $x^2 + xy + \frac{1 - d}{4}y^2$.
:::

Những iđêan nào cho các dạng tương đương? Một phần tử $\lambda$ có chuẩn âm đổi dấu trong @eq:qfld-form-of-ideal, nên các lớp thông thường quá lớn. Hai iđêan thuộc cùng một *lớp hẹp* nếu $\mathfrak{a} = \lambda\mathfrak{b}$ với $\operatorname{N}(\lambda) > 0$. Ta viết $[\mathfrak{a}]^+$ cho lớp hẹp.

::: definition def:qfld-narrow (Nhóm lớp hẹp)
Ta gọi **nhóm lớp hẹp** $\operatorname{Cl}^+(K)$ là nhóm các iđêan phân khác không của $\mathcal{O}_K$ modulo nhóm các iđêan chính $\lambda\mathcal{O}_K$ với $\operatorname{N}(\lambda) > 0$. Cấp của nó là $h^+(d)$, còn cấp của $\operatorname{Cl}(K)$ là $h(d)$, số lớp.
:::

::: lean def:qfld-narrow
:::

Với $d < 0$, chuẩn của mọi phần tử khác không đều dương, nên $\operatorname{Cl}^+(K) = \operatorname{Cl}(K)$. Với $d > 0$, nhóm $\operatorname{Cl}(K)$ là một nhóm thương của $\operatorname{Cl}^+(K)$. Ta so sánh hai nhóm trong @prop:qfld-narrow. Trong cả hai trường hợp, $[\mathfrak{a}']^+$ là nghịch đảo của $[\mathfrak{a}]^+$, vì $\mathfrak{a}\mathfrak{a}' = (\operatorname{N}\mathfrak{a})$ (@lem:idfn-conjugate) và $\operatorname{N}(\operatorname{N}\mathfrak{a}) > 0$.

::: theorem thm:qfld-forms (Các lớp hẹp của iđêan là các lớp dạng) {lean="none: Mathlib không có các dạng toàn phương nhị phân cùng các lớp của chúng dưới các phép đổi biến có định thức 1"}
Cho $d$ là một biệt thức cơ bản. Ánh xạ $\mathfrak{a} \mapsto f_{\mathfrak{a}}$ cho một song ánh từ $\operatorname{Cl}^+(K)$ lên các lớp dạng có biệt thức $d$, trong đó với $d < 0$ ta chỉ lấy các dạng xác định dương.
:::

::: proof
*Dạng có hệ số nguyên và biệt thức $d$.* Các hệ số là $\alpha\alpha'$, $\alpha\beta' + \alpha'\beta$ và $\beta\beta'$, chia cho $\operatorname{N}\mathfrak{a}$. Ba số này hữu tỉ và nằm trong $\mathfrak{a}\mathfrak{a}' = \operatorname{N}\mathfrak{a} \cdot \mathcal{O}_K$, nên các thương là số nguyên. Biệt thức là $(\alpha\beta' - \alpha'\beta)^2/(\operatorname{N}\mathfrak{a})^2 = d$. Với $d < 0$ các giá trị đều dương.

*Lớp được định nghĩa tốt.* Một cơ sở định hướng khác cho một dạng tương đương thực sự. Nếu $\operatorname{N}(\lambda) > 0$ thì $\lambda\alpha, \lambda\beta$ là một cơ sở của $\lambda\mathfrak{a}$. Nó là định hướng, vì $\alpha'\beta - \alpha\beta'$ được nhân với $\operatorname{N}(\lambda)$. Tử số và mẫu số của @eq:qfld-form-of-ideal đều được nhân với $\operatorname{N}(\lambda)$, nên dạng không đổi.

*Toàn ánh.* Cho $f = [a, b, c]$ có biệt thức $d$. Nếu $d > 0$ và $a < 0$, ta chọn các số nguyên nguyên tố cùng nhau $p, r$ với $f(p, r) > 0$ và bổ sung chúng thành một ma trận có định thức $1$. Hệ số thứ nhất mới là $f(p, r)$. Vậy ta có thể giả sử $a > 0$, và @ex:qfld-form-of-ideal cho một iđêan với dạng $f$.

*Đơn ánh.* Cho $\mathfrak{a}$ và $\mathfrak{b}$ có các dạng tương đương. Sau một phép đổi cơ sở, cả hai có cùng dạng $[a, b, c]$, ứng với các cơ sở định hướng $\alpha, \beta$ và $\gamma, \delta$. Đặt $\theta = \beta/\alpha$. Từ $\operatorname{N}(\alpha x + \beta y) = \operatorname{N}(\alpha)(x + \theta y)(x + \theta'y)$ và $\operatorname{N}(\alpha) = a\operatorname{N}\mathfrak{a}$ ta được $\theta + \theta' = b/a$. Tính định hướng cho $\theta - \theta' = \operatorname{N}\mathfrak{a}\sqrt d/\operatorname{N}(\alpha) = \sqrt d/a$. Vậy
$$ \frac\beta\alpha = \theta = \frac{b + \sqrt d}{2a} , $$ {#eq:qfld-root}
và $\delta/\gamma$ là cùng một số đó. Do đó $\mathfrak{b} = \gamma(\mathbb{Z} + \mathbb{Z}\theta) = \lambda\mathfrak{a}$ với $\lambda = \gamma/\alpha$. Chuẩn của nó là $\operatorname{N}(\gamma)/\operatorname{N}(\alpha) = \operatorname{N}\mathfrak{b}/\operatorname{N}\mathfrak{a} > 0$.
:::

Lớp của $\mathfrak{a}'$ ứng với $[a, -b, c]$, vì $\alpha', -\beta'$ là một cơ sở định hướng của $\mathfrak{a}'$. Dạng này là dạng *đối* của $[a, b, c]$, và nó nhận cùng các giá trị. Bổ đề tiếp theo nói các giá trị có nghĩa gì.

::: lemma lem:qfld-values (Các giá trị của một dạng là chuẩn của các iđêan) {lean="none: bổ đề dùng các dạng toàn phương nhị phân gắn với các iđêan, mà Mathlib không có"}
Cho $n$ là một số nguyên dương. Dạng $f_{\mathfrak{a}}$ nhận giá trị $n$ khi và chỉ khi lớp hẹp của $\mathfrak{a}$ chứa một iđêan của $\mathcal{O}_K$ có chuẩn $n$.
:::

::: proof
Vì $f_{\mathfrak{a}}$ và $f_{\mathfrak{a}'}$ có cùng các giá trị, ta có thể tìm một iđêan $\mathfrak{c}$ trong lớp của $\mathfrak{a}'$. Nếu $n = f_{\mathfrak{a}}(x, y)$, đặt $\xi = \alpha x + \beta y$. Khi đó $\xi \in \mathfrak{a}$, nên $\xi\mathcal{O}_K = \mathfrak{a}\mathfrak{c}$ với một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$. Ở đây $\operatorname{N}(\xi) = n\operatorname{N}\mathfrak{a} > 0$, nên $\operatorname{N}\mathfrak{c} = n$ và $\mathfrak{c}$ nằm trong lớp nghịch đảo. Ngược lại, nếu $\mathfrak{a}\mathfrak{c} = \xi\mathcal{O}_K$ với $\operatorname{N}(\xi) > 0$ và $\operatorname{N}\mathfrak{c} = n$ thì $\xi \in \mathfrak{a}$ và $f_{\mathfrak{a}}$ nhận giá trị $\operatorname{N}(\xi)/\operatorname{N}\mathfrak{a} = n$.
:::

Với một số nguyên tố $p$, điều này rất chính xác. Nếu $p$ trơ thì không dạng nào có biệt thức $d$ nhận giá trị $p$. Nếu $p = \mathfrak{p}\mathfrak{p}'$ hoặc $p = \mathfrak{p}^2$ với tư cách iđêan thì các dạng có giá trị $p$ là các dạng trong lớp của $\mathfrak{p}$ và của $\mathfrak{p}'$. Hai lớp này nghịch đảo của nhau.

## Các dạng rút gọn

Cho $d < 0$. Bây giờ ta chọn một dạng trong mỗi lớp.

::: theorem thm:qfld-reduced (Các dạng rút gọn có biệt thức âm) {lean="none: Mathlib không có lý thuyết rút gọn của các dạng toàn phương nhị phân xác định dương"}
Cho $d < 0$ là một biệt thức cơ bản. Mỗi lớp các dạng xác định dương có biệt thức $d$ chứa đúng một dạng $[a, b, c]$ với
$$ \lvert b \rvert \leq a \leq c, \qquad \text{và } b \geq 0 \text{ nếu } \lvert b \rvert = a \text{ hoặc } a = c . $$ {#eq:qfld-reduced}
Dạng đó thỏa mãn $a \leq \sqrt{\lvert d \rvert/3}$. Vậy số lớp $h(d)$ là hữu hạn, và nó là số các *dạng rút gọn* này.
:::

::: proof
*Sự tồn tại.* Trong lớp, lấy một dạng $[a, b, c]$ có $a$ nhỏ nhất có thể. Bằng bước thứ nhất của @eq:qfld-steps, ta đạt được $-a < b \leq a$ mà không đổi $a$. Theo bước thứ hai, $c$ cũng là một hệ số thứ nhất, nên $c \geq a$. Nếu $a = c$ và $b < 0$ thì bước thứ hai cho $[a, -b, a]$. Vậy mọi điều kiện đều thỏa mãn.

*Cận.* Ta có $\lvert d \rvert = 4ac - b^2 \geq 4a^2 - a^2 = 3a^2$. Với mỗi $a$ có hữu hạn $b$, và $c$ được xác định bởi $a$ và $b$.

*Tính duy nhất.* Cho $f = [a, b, c]$ thỏa mãn @eq:qfld-reduced. Với $x, y$ đều khác $0$, đặt $\mu = \min(\lvert x \rvert, \lvert y \rvert)$. Khi đó
$$ f(x, y) \geq a x^2 - \lvert b \rvert\lvert xy \rvert + cy^2 \geq (a - \lvert b \rvert + c)\mu^2 \geq c . $$ {#eq:qfld-minima}
Để thấy bước thứ hai, cho $\lvert x \rvert \geq \lvert y \rvert$. Khi đó $ax^2 - \lvert b \rvert\lvert xy \rvert \geq (a - \lvert b \rvert)x^2 \geq (a - \lvert b \rvert)y^2$. Trường hợp kia cũng như vậy với $c$ thay cho $a$. Vậy $a$ là giá trị nhỏ nhất của $f$ tại một vectơ khác không, và các giá trị tại các vectơ không nằm trên trục $y = 0$ ít nhất là $c$, với $f(0, 1) = c$.

Cho $g = [a_1, b_1, c_1]$ là một dạng thứ hai trong lớp và thỏa mãn @eq:qfld-reduced. Giá trị nhỏ nhất là như nhau, nên $a_1 = a$. Nếu $a < c$ thì các vectơ duy nhất có giá trị $a$ là $\pm(1, 0)$. Vậy $g$ cũng chỉ có hai vectơ với giá trị $a$, và do đó $c_1 > a$. Ma trận của @eq:qfld-equivalence đưa $(1, 0)$ tới $\pm(1, 0)$, nên $g(x, y) = f(x + ky, y)$ với một $k$ nào đó, và $b_1 = b + 2ak$. Cả $b$ và $b_1$ đều nằm trong khoảng $-a < b \leq a$, nên $b_1 = b$ và $g = f$. Nếu $a = c$ thì $c_1 = a$, vì nếu không thì trường hợp thứ nhất với $f$ và $g$ đổi chỗ cho $c > a$. Khi đó $b_1^2 = d + 4a^2 = b^2$, và cả hai số đều $\geq 0$. Vậy $g = f$.
:::

Một dạng nhận một giá trị bao nhiêu lần? Các ma trận của $\mathrm{SL}_2(\mathbb{Z})$ không làm đổi $f_{\mathfrak{a}}$ đưa một cơ sở định hướng của $\mathfrak{a}$ tới một cơ sở khác có cùng dạng. Theo @eq:qfld-root, hai cơ sở sai khác nhau một nhân tử $\lambda$ với $\lambda\mathfrak{a} = \mathfrak{a}$ và $\operatorname{N}(\lambda) = 1$. Vậy các ma trận này tương ứng với các phần tử khả nghịch có chuẩn $1$. Với $d < 0$ có $w = 2$ phần tử như vậy, nhưng $w = 4$ với $d = -4$ và $w = 6$ với $d = -3$. Theo chứng minh của @lem:qfld-values, các nghiệm của $f_{\mathfrak{a}}(x, y) = p$ đến từ $\mathfrak{p}$ và $\mathfrak{p}'$. Vậy một số nguyên tố $p$ phân rã được nhận $w$ lần bởi mỗi lớp trong hai lớp đối nhau, hoặc $2w$ lần bởi một lớp có cấp nhiều nhất là $2$. Chẳng hạn $29 = x^2 + 5y^2$ có bốn nghiệm $(\pm 3, \pm 2)$, và $3 = 2x^2 + xy + 3y^2$ có hai nghiệm $(0, \pm 1)$.

Chứng minh sự tồn tại là một thuật toán. Dịch $b$ vào $-a < b \leq a$, đổi chỗ $a$ và $c$ nếu $c < a$, rồi lặp lại. Mỗi lần như vậy hệ số thứ nhất giảm, nên quá trình kết thúc. @fig:qfld-reduction theo dõi dạng $[31, 45, 17]$ có biệt thức $-83$.

::: figure fig:qfld-reduction {fig=t2-qfld-reduction width=0.95}
Các nghiệm $\tau = (-b + \sqrt d)/(2a)$ của các dạng trên đường đi từ $[31, 45, 17]$ tới $[3, -1, 7]$. Một phép dịch chuyển $\tau$ vào dải $\lvert \operatorname{Re}\tau \rvert \leq \frac12$, và một phép đổi chỗ là ánh xạ $\tau \mapsto -1/\tau$, ánh xạ nâng một điểm nằm dưới đường tròn đơn vị lên. Quá trình dừng trong miền tô bóng.
:::

::: algorithm alg:qfld-class-number (Số lớp của một biệt thức âm) {lean="none: thuật toán đếm các dạng rút gọn, và Mathlib không có lý thuyết rút gọn của các dạng toàn phương nhị phân"}
Đầu vào: một biệt thức cơ bản $d < 0$, hoặc đối với hàm thứ nhất là một dạng xác định dương. Đầu ra: dạng rút gọn trong lớp của dạng đã cho; danh sách mọi dạng rút gọn, có độ dài là $h(d)$.

```go file=examples/T2/quadratic/quadratic.go region=classnumber
// Reduce returns the reduced form that is properly equivalent to the positive
// definite form f.
func Reduce(f Form) Form {
    a, b, c := f.A, f.B, f.C
    for {
        k := floorDiv(a-b, 2*a) // now -a < b + 2ak <= a
        b, c = b+2*a*k, c+k*b+a*k*k
        if a <= c {
            break
        }
        a, b, c = c, -b, a
    }
    if a == c {
        b = abs(b)
    }
    return Form{a, b, c}
}

// Reduced returns the reduced forms of the fundamental discriminant d < 0.
// Their number is the class number.
func Reduced(d int64) []Form {
    var fs []Form
    for a := int64(1); 3*a*a <= -d; a++ {
        for b := -a + 1; b <= a; b++ {
            if (b*b-d)%(4*a) != 0 {
                continue
            }
            c := (b*b - d) / (4 * a)
            if a < c || a == c && b >= 0 {
                fs = append(fs, Form{a, b, c})
            }
        }
    }
    return fs
}
```
:::

::: example ex:qfld-class-numbers (Các số lớp nhỏ)
Với $d = -20$ ta cần $a \leq \sqrt{20/3} < 3$ và $b$ chẵn. Các dạng $[1, 0, 5]$ và $[2, 2, 3]$ là rút gọn. Với $a = 2$, $b = 0$, số $c = 20/8$ không phải số nguyên. Vậy $h(-20) = 2$.

Với $d = -23$ ta cần $a \leq 2$ và $b$ lẻ. Với $a = 1$ có $[1, 1, 6]$. Với $a = 2$ có $[2, 1, 3]$ và $[2, -1, 3]$. Vậy $h(-23) = 3$. Hai dạng cuối đối nhau, và chúng không tương đương thực sự (@fig:qfld-shapes).

Với $d = -163$ ta cần $a \leq 7$ và $b$ lẻ với $\lvert b \rvert \leq a$. Với $b = \pm 1, \pm 3, \pm 5, \pm 7$, tích $ac = (b^2 + 163)/4$ là $41$, $43$, $47$ hoặc $53$. Đây là các số nguyên tố, nên $a = 1$ và dạng duy nhất là $[1, 1, 41]$. Vậy $h(-163) = 1$. Tương tự, $h(-19) = 1$, vì $a \leq 2$ và $ac = 5$ với $b = \pm 1$.

Chương trình tìm được $h(-47) = 5$, $h(-56) = 4$, $h(-71) = 7$ và $h(-104) = 6$. Số cuối khớp với @prop:idfn-class-26.
:::

::: figure fig:qfld-shapes {fig=t2-qfld-shapes width=0.95}
Ba lớp với $d = -23$. Bên trái, các nghiệm $\tau$ của các dạng rút gọn trong miền các dạng rút gọn, với các chữ cái chỉ hình vẽ các dàn của chúng. Bên phải, các dàn $\mathbb{Z} + \mathbb{Z}\tau$ ứng với $[1, 1, 6]$, $[2, 1, 3]$ và $[2, -1, 3]$. Dàn thứ hai và dàn thứ ba là ảnh gương của nhau.
:::

::: pitfall pit:qfld-proper (Đếm mà không xét hướng)
Các dạng $[2, 1, 3]$ và $[2, -1, 3]$ nhận cùng các giá trị, và phép đổi $y \mapsto -y$ đưa dạng này tới dạng kia. Nếu ta đếm chúng là một thì ta được $2$ thay vì $h(-23) = 3$. Số $2$ ở đây không phải cấp của một nhóm. Nhưng $[2, 2, 3]$ và $[2, -2, 3]$ thì tương đương thực sự, bởi phép dịch $x \mapsto x - y$. Vậy chỉ một trong hai dạng đó nằm trong danh sách các dạng rút gọn.
:::

::: check chk:qfld-forms
1. Tìm dạng của iđêan $\mathbb{Z}3 + \mathbb{Z}(1 + \sqrt{-26})$. Nó có rút gọn không?
2. Chứng tỏ rằng $[3, 4, 6]$ và $[3, -4, 6]$ không thuộc cùng một lớp, còn $[5, 4, 5]$ và $[5, -4, 5]$ thì có.
3. Những số nguyên dương $n \leq 10$ nào là giá trị của $[2, 1, 3]$? Với $n = 4$, tìm một iđêan có chuẩn $4$ trong lớp của nó.
:::
