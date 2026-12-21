---
title: "Dạng toàn phương hai biến"
source: content/T4-elliptic-curves/10-complex-multiplication/03-cmul-forms.md
source_hash: "36e43470"
translator: agent
reviewed_by: ""
---

Gauss đã phân loại các dàn trước khi chúng có tên gọi, thông qua các dạng $ax^2 + bxy + cy^2$ [@gauss1801]. Chúng là các [[quadratic-form|dạng toàn phương]] của A1 theo hai biến, với hệ số nguyên.

::: definition def:cmul-form (Dạng toàn phương hai biến)
Một **dạng toàn phương hai biến** là một đa thức $f(x, y) = ax^2 + bxy + cy^2$ với $a, b, c \in \mathbb{Z}$, được viết là $[a, b, c]$. *Biệt thức* của nó là $D = b^2 - 4ac$. Dạng được gọi là *nguyên thủy* khi $\gcd(a, b, c) = 1$, và *xác định dương* khi $a > 0$ và $D < 0$.
:::

Biệt thức thỏa mãn $D \equiv b^2 \equiv 0$ hoặc $1 \pmod 4$. Một dạng xác định dương chỉ nhận giá trị dương tại $(x, y) \neq (0, 0)$, vì $4af(x, y) = (2ax + by)^2 - Dy^2$. Từ đây trở đi, mọi dạng đều nguyên thủy và xác định dương. Một dạng như vậy có nghiệm
$$ \tau_f = \frac{-b + \sqrt{D}}{2a} \in \mathbb{H} , \qquad f(x, y) = a(x - \tau_f y)(x - \bar\tau_f y) = a|x - \tau_f y|^2 $$ {#eq:cmul-tau-f}
với $x$ và $y$ thực. Dạng được xác định bởi $D$ và $\tau_f$, vì $\operatorname{Im}\tau_f = \sqrt{|D|}/(2a)$ và $\operatorname{Re}\tau_f = -b/(2a)$. Ngược lại, một số bậc hai ảo $\tau \in \mathbb{H}$ có đúng một phương trình $a\tau^2 + b\tau + c = 0$ với $a > 0$ và $\gcd(a, b, c) = 1$. Vậy $\tau = \tau_f$ với đúng một dạng.

## Các dạng tương đương

Với $g = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$ trong [[modular-group|nhóm modula]] $\mathrm{SL}_2(\mathbb{Z})$ (@def:ell-modular-group), đặt
$$ (f \circ g)(x, y) = f(px + qy, \ rx + sy) . $$
Dạng $f \circ g$ có cùng biệt thức, vì $\det g = 1$, và nó nguyên thủy, vì $f = (f \circ g) \circ g^{-1}$. Hai dạng được gọi là *tương đương* khi $f' = f \circ g$ với một $g$ nào đó. Đây là một quan hệ tương đương, vì $(f \circ g) \circ h = f \circ (gh)$. Theo @eq:cmul-tau-f,
$$ (f \circ g)(x, y) = a|(p - \tau_f r)x - (\tau_f s - q)y|^2 , \qquad \tau_{f \circ g} = \frac{s\tau_f - q}{-r\tau_f + p} = g^{-1}\tau_f . $$ {#eq:cmul-tau-action}
Hai bước biến đổi sinh ra phép rút gọn dưới đây. Với $S$ và $T$ như trong N5,
$$ f \circ S = [c, -b, a] , \quad \tau \mapsto -1/\tau ; \qquad f \circ T^k = [a, \ b + 2ak, \ ak^2 + bk + c] , \quad \tau \mapsto \tau - k . $$ {#eq:cmul-moves}

::: definition def:cmul-reduced (Dạng rút gọn)
Một dạng nguyên thủy xác định dương $[a, b, c]$ là một **dạng toàn phương rút gọn** khi $|b| \le a \le c$, và $b \ge 0$ nếu $|b| = a$ hoặc $a = c$.
:::

Vì $|\tau_f|^2 = c/a$, bất đẳng thức $|b| \le a$ nói rằng $|\operatorname{Re}\tau_f| \le 1/2$, và $a \le c$ nói rằng $|\tau_f| \ge 1$. Vậy $f$ rút gọn khi và chỉ khi $\tau_f$ nằm trong miền cơ bản $F$ của @prop:ell-fundamental-domain, ngoài cạnh phải $\operatorname{Re}\tau = 1/2$ của nó và ngoài nửa phải của cung tròn của nó. Gọi tập này là $F'$.

::: theorem thm:cmul-reduced-unique (Các dạng rút gọn)
Mọi dạng nguyên thủy xác định dương đều tương đương với đúng một dạng rút gọn.
:::

::: proof
Sự tồn tại. Theo khẳng định thứ nhất của @prop:ell-fundamental-domain, được chứng minh trong N5, có $g \in \mathrm{SL}_2(\mathbb{Z})$ với $g\tau_f \in F$. Theo @eq:cmul-tau-action, dạng $f \circ g^{-1}$ có nghiệm $g\tau_f$. Nếu nghiệm này có phần thực $1/2$, bước biến đổi $\tau \mapsto \tau - 1$ đưa nó sang cạnh trái. Nếu nó nằm trên cung tròn với phần thực dương, bước biến đổi $\tau \mapsto -1/\tau = -\bar\tau$ đưa nó sang nửa trái của cung tròn. Kết quả là một dạng có nghiệm trong $F'$, tức một dạng rút gọn.

Tính duy nhất. Cho $f$ và $f'$ là rút gọn và tương đương. Khi đó $\tau_f$ và $\tau_{f'}$ nằm trong $F'$ và tương đương. Theo khẳng định thứ hai của @prop:ell-fundamental-domain, mà N5 trích dẫn từ [@serre1973, Chapter VII], các điểm tương đương phân biệt của $F$ nằm trên biên và sai khác nhau bởi $T^{\pm1}$ hoặc $S$. Ánh xạ $T^{\pm1}$ nối hai cạnh, và $S$ nối $\tau$ với $-\bar\tau$ trên cung tròn. Trong mỗi trường hợp, một trong hai điểm nằm ngoài $F'$, trừ khi chúng trùng nhau. Vậy $\tau_f = \tau_{f'}$, và $f = f'$ vì cả hai có biệt thức $D$.
:::

@exr:cmul-reduced-unique-proof chứng minh tính duy nhất mà không dùng khẳng định được trích dẫn.

## Phép rút gọn

Chứng minh sự tồn tại trở thành một thuật toán, với hai bước biến đổi của @eq:cmul-moves.

::: algorithm alg:cmul-reduce (Rút gọn một dạng)
Đầu vào: một dạng xác định dương $[a, b, c]$.
1. lặp:
2. | $k \gets \lfloor (a - b)/(2a) \rfloor$; $(b, c) \gets (b + 2ak, \ ak^2 + bk + c)$
3. | nếu $a > c$: $(a, b, c) \gets (c, -b, a)$, và lặp lại vòng lặp
4. | nếu $a = c$ và $b < 0$: $b \gets -b$
5. | trả về $[a, b, c]$
:::

Bước 2 là bước biến đổi $T^k$, và cách chọn $k$ đưa $b$ vào $(-a, a]$. Bước 3 là bước biến đổi $S$, và bước 4 là $S$ trên một dạng có $a = c$. Mỗi lần hoán đổi ở bước 3 thay $a$ bởi một số nguyên dương nhỏ hơn $c$, nên vòng lặp kết thúc. Ở cuối, $-a < b \le a \le c$, với $b \ge 0$ nếu $a = c$, nên dạng là rút gọn. Gói `examples/T4/cm` cài đặt thuật toán này.

```go file=examples/T4/cm/forms.go region=reduce
// Reduce returns the reduced form equivalent to a positive definite form f.
func Reduce(f Form) Form {
    a, b, c := f.A, f.B, f.C
    for {
        k := floorDiv(a-b, 2*a) // b + 2ak lies in (-a, a]
        b, c = b+2*a*k, c+b*k+a*k*k
        if a > c {
            a, b, c = c, -b, a
            continue
        }
        if a == c && b < 0 {
            b = -b
        }
        return Form{a, b, c}
    }
}

```

Lấy $[21, 34, 14]$, có biệt thức $34^2 - 4 \cdot 21 \cdot 14 = 1156 - 1176 = -20$.

1. Ở đây $k = \lfloor -13/42 \rfloor = -1$, nên $b = 34 - 42 = -8$ và $c = 21 - 34 + 14 = 1$. Dạng $[21, -8, 1]$ có $a > c$, và phép hoán đổi cho $[1, 8, 21]$.
2. Bây giờ $k = \lfloor -7/2 \rfloor = -4$, nên $b = 8 - 8 = 0$ và $c = 16 - 32 + 21 = 5$. Dạng $[1, 0, 5]$ là rút gọn.

Các nghiệm di chuyển như trong @fig:cmul-reduction. Tương tự, $[3, 4, 3]$ đi tới $[3, -2, 2]$, rồi tới $[2, 2, 3]$, là một dạng rút gọn.

::: figure fig:cmul-reduction {fig=t4-cmul-reduction width=0.85}
Phép rút gọn $[21, 34, 14]$ (nét liền) và $[3, 4, 3]$ (nét đứt), cả hai có biệt thức $-20$, dưới dạng các đường đi của nghiệm của chúng. Đường nét liền đi từ $-0.810 + 0.106i$ qua $0.190 + 0.106i$ và $-4 + 2.236i$ tới $\sqrt{-5}$. Đường nét đứt đi từ $-0.667 + 0.745i$ qua $0.333 + 0.745i$ tới $(-1 + \sqrt{-5})/2$. Cả hai đều kết thúc trong $F$ (được tô bóng).
:::

## Số lớp

::: proposition prop:cmul-h-small (Ít dạng rút gọn)
Cho $D < 0$. Một dạng rút gọn $[a, b, c]$ có biệt thức $D$ thỏa $3a^2 \le |D|$, nên chỉ có hữu hạn dạng như vậy. Dạng rút gọn duy nhất có biệt thức $-3$ là $[1, 1, 1]$, và dạng duy nhất có biệt thức $-4$ là $[1, 0, 1]$. Các dạng rút gọn có biệt thức $-20$ là $[1, 0, 5]$ và $[2, 2, 3]$.
:::

::: proof
Từ $|b| \le a \le c$ ta được $|D| = 4ac - b^2 \ge 4a^2 - a^2 = 3a^2$. Với mỗi $a$ có nhiều nhất $2a$ giá trị của $b$, và $c = (b^2 - D)/(4a)$. Ở đây $b \equiv D \pmod 2$. Với $D = -3$ và $D = -4$, ta cần $a = 1$ và $b \in \{0, 1\}$. Điều này cho $[1, 1, 1]$ và $[1, 0, 1]$. Với $D = -20$, $a \le 2$ và $b$ chẵn. Với $a = 1$, $b = 0$ và $c = 5$. Với $a = 2$, $b \in \{0, 2\}$, và $b = 0$ cho $c = 20/8$, không phải số nguyên, còn $b = 2$ cho $c = 3$.
:::

::: definition def:cmul-class-number (Số lớp)
Cho $D < 0$ với $D \equiv 0, 1 \pmod 4$. **Số lớp của một biệt thức** $D$, ký hiệu $h(D)$, là số các dạng rút gọn nguyên thủy có biệt thức $D$.
:::

Theo @thm:cmul-reduced-unique, $h(D)$ là số các lớp dạng nguyên thủy xác định dương có biệt thức $D$. Vậy $h(-3) = h(-4) = 1$ và $h(-20) = 2$.

@fig:cmul-fundamental-domain cho thấy nghiệm của mọi dạng rút gọn với $-100 \le D \le -3$.

::: figure fig:cmul-fundamental-domain {fig=t4-cmul-fundamental-domain width=0.8}
Các nghiệm $\tau_f$ của 132 dạng rút gọn nguyên thủy thuộc 50 biệt thức $-100 \le D \le -3$, trong miền cơ bản $F$ (được tô bóng). Ký hiệu đánh dấu cho biết $a$, từ 1 tới 5. 38 nghiệm nằm trên cạnh trái và 11 nghiệm nằm trên cung tròn.
:::

@fig:cmul-class-numbers vẽ $h(D)$ với $-2000 \le D \le -3$. Đúng 13 biệt thức trong số này có số lớp bằng 1:
$$ D = -3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163 . $$ {#eq:cmul-class-one-list}
Hình vẽ và một phép tìm kiếm tới $|D| = 5000$ không tìm thấy biệt thức nào khác. Mục 10.4 phát biểu rằng không có biệt thức nào khác cả.

::: figure fig:cmul-class-numbers {fig=t4-cmul-class-numbers width=0.95}
Số lớp $h(D)$ của 1000 biệt thức $-2000 \le D \le -3$, vẽ theo $|D|$. 13 biệt thức có $h(D) = 1$ được khoanh tròn, biệt thức cuối cùng tại $|D| = 163$. Giá trị lớn nhất là $h(-1991) = 56$.
:::

::: check chk:cmul-forms
1. Hãy rút gọn $[5, 8, 4]$ bằng @alg:cmul-reduce.
2. $[2, -2, 3]$ có rút gọn không? Hãy tìm dạng rút gọn tương đương với nó.
3. Hãy tìm $h(-8)$.
:::
