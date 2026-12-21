---
title: "Dàn, dạng và j"
source: content/T4-elliptic-curves/10-complex-multiplication/04-cmul-j-values.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một dạng $f$ của Mục 10.3 cho dàn $\Lambda_{\tau_f}$, và do đó cho một đường cong trên $\mathbb{C}$ có phép nhân phức.

::: lemma lem:cmul-form-order (Vành bậc hai ảo của một dạng)
Cho $f = [a, b, c]$ là một dạng nguyên thủy xác định dương có biệt thức $D$. Khi đó $R(\Lambda_{\tau_f}) = \mathbb{Z} + \mathbb{Z}a\tau_f = \mathcal{O}_D$.
:::

::: proof
Viết $\tau = \tau_f$. Vì $a\tau = (-b + \sqrt{D})/2 = \beta_D - (b + D)/2$ và $b \equiv D \pmod 2$, ta có $\mathbb{Z} + \mathbb{Z}a\tau = \mathcal{O}_D$. Theo @lem:cmul-quadratic-tau, nó nằm trong $R(\Lambda_\tau)$. Ngược lại, cho $\alpha \in R(\Lambda_\tau)$, khi đó $\alpha = m + n\tau$ và $\alpha\tau = k + l\tau$ với các số nguyên $k, l, m, n$. Khi đó $n\tau^2 + (m - l)\tau - k = 0$. Vậy $(n, m - l, -k)$ là một bội hữu tỉ $(p/q)(a, b, c)$ của các hệ số của phương trình tối tiểu, với $\gcd(p, q) = 1$. Khi đó $q$ chia hết $pa$, $pb$ và $pc$, nên nó chia hết $\gcd(a, b, c) = 1$. Do đó $a \mid n$, và $\alpha = m + (n/a)a\tau \in \mathbb{Z} + \mathbb{Z}a\tau$.
:::

Vậy vành bậc hai ảo của $\Lambda_{\tau_f}$ chỉ phụ thuộc vào biệt thức của $f$.

::: proposition prop:cmul-forms-curves (Dạng và đường cong có phép nhân phức)
Cho $D < 0$ với $D \equiv 0, 1 \pmod 4$. Phép gửi $f$ tới đường cong $E_f = \mathbb{C}/\Lambda_{\tau_f}$ là một song ánh từ các dạng rút gọn có biệt thức $D$ lên các lớp đẳng cấu của các đường cong eliptic $E$ trên $\mathbb{C}$ với $\operatorname{End}(E) \cong \mathcal{O}_D$. Vậy có đúng $h(D)$ lớp như vậy, và các bất biến j của chúng là $h(D)$ số phân biệt $j(\tau_f)$.
:::

::: proof
Theo @lem:cmul-form-order và @eq:cmul-end-lattice, $\operatorname{End}(E_f) \cong \mathcal{O}_D$. Nếu $E_f \cong E_{f'}$ thì các dàn là vị tự theo @prop:ctor-homothetic-iso. Khi đó $\tau_{f'} = g\tau_f$ với một $g \in \mathrm{SL}_2(\mathbb{Z})$ nào đó theo @prop:ell-similar-lattices. Vậy $f$ và $f'$ tương đương theo @eq:cmul-tau-action, và bằng nhau theo @thm:cmul-reduced-unique.

Cho $E$ có $\operatorname{End}(E) \cong \mathcal{O}_D$, với một dàn vị tự với $\Lambda_\tau$. Khi đó $R(\Lambda_\tau)$ là một vành bậc hai ảo trong $\mathbb{C}$ đẳng cấu với $\mathcal{O}_D$. Một đẳng cấu vành giữ nguyên đa thức tối tiểu của một phần tử sinh, nên biệt thức là $D$, và $R(\Lambda_\tau) = \mathcal{O}_D$ theo phần 3 của @thm:cmul-orders. Số $\tau$ là một số bậc hai ảo theo @lem:cmul-quadratic-tau, nên $\tau = \tau_g$ với một dạng nguyên thủy $g$. Biệt thức của nó là $D$ theo @lem:cmul-form-order. Nếu $f$ là dạng rút gọn tương đương với $g$ thì $\Lambda_\tau$ vị tự với $\Lambda_{\tau_f}$, và $E \cong E_f$. Các bất biến j là $j(E_f) = j(\tau_f)$ theo @thm:ctor-j-agree. Chúng phân biệt theo @thm:ell-uniformization, vì các $\tau_f$ không tương đương với nhau.
:::

Các số $j(\tau_f)$, với $f$ là một dạng nguyên thủy xác định dương, được gọi là các **môđun kỳ dị**. Với $D = -3$ và $-4$, các dạng rút gọn $[1, 1, 1]$ và $[1, 0, 1]$ có các nghiệm $\omega$ và $i$. Vậy các đường cong có $\operatorname{End}(E) \cong \mathbb{Z}[\omega]$ hoặc $\mathbb{Z}[i]$, sai khác một đẳng cấu, là $y^2 = x^3 + 1$ và $y^2 = x^3 - x$, với $j(\omega) = 0$ và $j(i) = 1728$ (@def:ell-j-invariant).

## Tính j

Các tổng trên dàn của N5 hội tụ chậm, và $q = e^{2\pi i\tau}$ cho một công thức nhanh hơn:
$$ j(\tau) = \frac{1}{q} + 744 + \sum_{n \ge 1} c_n q^n = \frac{1}{q} + 744 + 196884q + 21493760q^2 + 864299970q^3 + \cdots . $$ {#eq:cmul-q-expansion}
Nó đến từ $j = E_4^3/\Delta$ với $E_4 = 1 + 240\sum_{n \ge 1} \sigma_3(n)q^n$ và $\Delta = q\prod_{n \ge 1}(1 - q^n)^{24}$ [@serre1973, Chapter VII]. Ở đây $\sigma_3(n)$ là tổng các lập phương của các ước của $n$. Ta tạm thừa nhận các công thức này. Cả $E_4^3$ lẫn $\prod(1 - q^n)^{-24} = \prod(1 + q^n + q^{2n} + \cdots)^{24}$ đều có các hệ số dương, nên mọi $c_n$ đều là số nguyên dương.

Với một dạng rút gọn, $\operatorname{Im}\tau_f = \sqrt{|D|}/(2a) \ge \sqrt3/2$, nên
$$ q = e^{2\pi i\tau_f} = e^{-\pi\sqrt{|D|}/a} \, e^{-\pi i b/a} , \qquad |q| \le e^{-\pi\sqrt3} \approx 0.00433 . $$ {#eq:cmul-q-tau}

::: algorithm alg:cmul-j (j bằng khai triển q)
Đầu vào: một dạng rút gọn $[a, b, c]$ có biệt thức $D$; một số $N$ các số hạng; một độ chính xác tính bằng bit.
1. $q \gets e^{-\pi\sqrt{|D|}/a} \, e^{-\pi i b/a}$
2. tính $c_1, \dots, c_N$ từ các chuỗi của $E_4^3$ và $\Delta$
3. $j \gets 1/q + 744$
4. với $n = 1, \dots, N$: $j \gets j + c_nq^n$
5. trả về $j$
:::

Hàm `J` làm việc với các số thực dấu phẩy động của `math/big`. Nó dùng 90 số hạng, đủ cho 256 bit, vì $c_n|q|^n < 2^{-400}$ với $n \ge 80$.

```go file=examples/T4/cm/j.go region=j
// J returns j(tau_f) for a reduced form f by the q-expansion, with prec bits.
func J(f Form, prec uint) (Complex, error) {
    if f.A <= 0 || Reduce(f) != f {
        return Complex{}, ErrNotReduced
    }
    w := prec + 64 // guard bits
    p := pi(w)
    r := newF(w).Sqrt(newF(w).SetInt64(-f.Disc()))
    r.Quo(r.Mul(r, p), newF(w).SetInt64(f.A))
    r.Quo(newF(w).SetInt64(1), expPos(r, w)) // |q|
    theta := newF(w).Quo(newF(w).Mul(p, newF(w).SetInt64(-f.B)), newF(w).SetInt64(f.A))
    c, s := cosSin(theta, w)
    q := Complex{newF(w).Mul(r, c), newF(w).Mul(r, s)}
    coef := JCoefficients(nTerms)
    sum := cInv(q, w) // the term 1/q
    sum.Re.Add(sum.Re, newF(w).SetInt(coef[1]))
    qn := q
    for n := 2; n < nTerms; n++ {
        sum = cAdd(sum, cScale(qn, newF(w).SetInt(coef[n]), w), w)
        qn = cMul(qn, q, w)
    }
    return Complex{newF(prec).Set(sum.Re), newF(prec).Set(sum.Im)}, nil
}

```

Ở 256 bit, `J` cho $j(\sqrt{-2}) \approx 8000$ và $j((-1 + \sqrt{-7})/2) \approx -3375$. Kết quả tiếp theo chứng minh các giá trị này.

::: proposition prop:cmul-j-values (Hai môđun kỳ dị)
$j(\sqrt{-2}) = 8000$ và $j((1 + \sqrt{-7})/2) = -3375$.
:::

::: proof
Ta tìm hai đường cong có tự đồng cấu bậc 2. Với $y^2 = x^3 + ax^2 + bx$, Chương 2 cho $c_4 = 16(a^2 - 3b)$ và $\Delta = 16b^2(a^2 - 4b)$, nên $j = 256(a^2 - 3b)^3/(b^2(a^2 - 4b))$ theo @eq:glaw-j.

Gọi $E_1$ là $y^2 = x^3 + 4x^2 + 2x$, với $j(E_1) = 256 \cdot 1000/(4 \cdot 8) = 8000$. Theo @prop:isog-two-isogeny, nó có một đẳng giống bậc 2 lên $y^2 = x^3 - 8x^2 + 8x$. Phép thế $x = -2X$, $y = \sqrt{-8}\,Y$ biến phương trình này thành $-8Y^2 = -8(X^3 + 4X^2 + 2X)$, tức là lại $E_1$. Vậy $E_1$ có một tự đồng cấu $\alpha$ bậc 2. Nó không nằm trong $\mathbb{Z}$, vì $\deg[n] = n^2$.

Gọi $E_2$ là $y^2 = x^3 - 35x - 98 = (x - 7)(x^2 + 7x + 14)$. Ở đây $c_4 = 1680$ và $\Delta = -1404928$, nên $j(E_2) = 1680^3/(-1404928) = -3375$. Điểm $(x_0, 0)$ với $x_0 = (-7 + \sqrt{-7})/2$ có cấp 2. Phép tịnh tiến $x \mapsto x + x_0$ cho $y^2 = x^3 + Ax^2 + Bx$ với $A = 3x_0$ và $B = 3x_0^2 - 35$. Đẳng giống bậc 2 của nó đi tới một đường cong có $j = -3375$ (@exr:cmul-seven-isogeny). Theo @thm:glaw-j-classifies, đường cong đó đẳng cấu với $E_2$ trên $\mathbb{C}$. Vậy $E_2$ cũng có một tự đồng cấu $\alpha$ bậc 2 không nằm trong $\mathbb{Z}$.

Trong cả hai trường hợp, phần 1 của @thm:isog-endomorphism-classification cho $\alpha^2 - t\alpha + 2 = 0$ với $t^2 < 8$. Vậy $\mathbb{Z}[\alpha] = \mathcal{O}_{t^2 - 8}$, có biệt thức $-8$, $-7$ hoặc $-4$. Ba vành bậc hai ảo này có chuẩn dẫn 1, nên $\operatorname{End}(E_k) = \mathbb{Z}[\alpha]$ theo phần 2 của @thm:cmul-orders. Vì $h(-4) = 1$, đường cong duy nhất có vành tự đồng cấu $\mathbb{Z}[i]$ có $j = 1728$, theo @prop:cmul-forms-curves. Vậy mỗi $E_k$ có vành tự đồng cấu $\mathcal{O}_{-8}$ hoặc $\mathcal{O}_{-7}$.

Vì $h(-8) = h(-7) = 1$, hai đường cong có các vành này có $j(\sqrt{-2})$ và $j((-1 + \sqrt{-7})/2)$, với $\sqrt{-2}$ và $(-1 + \sqrt{-7})/2$ là các nghiệm của $[1, 0, 2]$ và $[1, 1, 2]$. Các đường cong $E_1$ và $E_2$ không đẳng cấu, nên $\{8000, -3375\} = \{j(\sqrt{-2}), j((-1 + \sqrt{-7})/2)\}$. Với $\tau = \sqrt{-2}$, $q = e^{-2\pi\sqrt2}$ dương, và mọi số hạng của @eq:cmul-q-expansion đều dương. Vậy $j(\sqrt{-2}) > 0$, điều này cho $j(\sqrt{-2}) = 8000$. Cuối cùng, $j((1 + \sqrt{-7})/2) = j((-1 + \sqrt{-7})/2)$, vì $j(\tau + 1) = j(\tau)$.
:::

## Số lớp bằng một

Các bảng dạng của Gauss gợi ý rằng danh sách @eq:cmul-class-one-list là đầy đủ.

::: theorem thm:cmul-class-one (Số lớp bằng một)
Cho $D < 0$ với $D \equiv 0, 1 \pmod 4$. Khi đó $h(D) = 1$ khi và chỉ khi $D$ là một trong 13 biệt thức $-3$, $-4$, $-7$, $-8$, $-11$, $-12$, $-16$, $-19$, $-27$, $-28$, $-43$, $-67$ và $-163$.
:::

Ta không chứng minh định lý này. Một chiều là phép kiểm tra hữu hạn của Mục 10.3. Heegner [@heegner1952], Baker [@baker1966] và Stark [@stark1967] chứng minh chiều kia, như phần Ghi chú kể lại.

| $D$ | $\tau_f$ | $j(\tau_f)$ |
| --- | --- | --- |
| $-3$ | $(-1 + \sqrt{-3})/2$ | $0$ |
| $-4$ | $i$ | $1728 = 12^3$ |
| $-7$ | $(-1 + \sqrt{-7})/2$ | $-3375 = -15^3$ |
| $-8$ | $\sqrt{-2}$ | $8000 = 20^3$ |
| $-11$ | $(-1 + \sqrt{-11})/2$ | $-32768 = -32^3$ |
| $-12$ | $\sqrt{-3}$ | $54000 = 2 \cdot 30^3$ |
| $-16$ | $2i$ | $287496 = 66^3$ |
| $-19$ | $(-1 + \sqrt{-19})/2$ | $-884736 = -96^3$ |
| $-27$ | $(-1 + \sqrt{-27})/2$ | $-12288000 = -3 \cdot 160^3$ |
| $-28$ | $\sqrt{-7}$ | $16581375 = 255^3$ |
| $-43$ | $(-1 + \sqrt{-43})/2$ | $-884736000 = -960^3$ |
| $-67$ | $(-1 + \sqrt{-67})/2$ | $-147197952000 = -5280^3$ |
| $-163$ | $(-1 + \sqrt{-163})/2$ | $-262537412640768000 = -640320^3$ |

Bảng liệt kê 13 môđun kỳ dị với $h(D) = 1$, được `J` tính ở 256 bit. Mỗi giá trị cách số nguyên ghi trong bảng chưa tới $10^{-30}$. @fig:cmul-class-one đặt các nghiệm tương ứng vào $F$, và @fig:cmul-j-values so sánh chúng với $e^{\pi\sqrt{|D|}}$.

::: figure fig:cmul-class-one {fig=t4-cmul-class-one width=0.6}
Các nghiệm $\tau_f$ của 13 dạng rút gọn với $h(D) = 1$, trong miền cơ bản $F$ (tô đậm). Tám nghiệm với $D$ lẻ nằm trên cạnh trái $\operatorname{Re}\tau = -1/2$, từ $\omega$ với $D = -3$ lên tới $(-1 + \sqrt{-163})/2$ ở độ cao $\sqrt{163}/2 \approx 6.38$. Năm nghiệm với $D$ chẵn nằm trên trục ảo, từ $i$ lên tới $\sqrt{-7}$.
:::

::: figure fig:cmul-j-values {fig=t4-cmul-j-values width=0.85}
Các giá trị $|j((1 + \sqrt{-d})/2)|$ với bảy số lẻ $d = 7, 11, 19, 27, 43, 67, 163$ có $h(-d) = 1$ (các chấm), trên thang logarit theo $\sqrt d$, cùng với đường cong $e^{\pi\sqrt d}$ (nét liền). Mỗi giá trị j này đều âm. Tỉ số $|j|/e^{\pi\sqrt d}$ vào khoảng $0.83$ với $d = 7$, và khác 1 chưa tới $10^{-14}$ với $d = 163$. Trường hợp $d = 3$, với $j = 0$, bị bỏ qua.
:::

::: check chk:cmul-j-values
1. Dạng rút gọn nào cho đường cong có vành tự đồng cấu $\mathbb{Z}[\sqrt{-3}]$, và bất biến j của nó là bao nhiêu?
2. Vì sao $j(\tau_f)$ là số thực khi $b = 0$ hoặc $b = a$?
3. Có bao nhiêu lớp đẳng cấu các đường cong trên $\mathbb{C}$ có vành tự đồng cấu $\mathbb{Z}[\sqrt{-5}]$?
:::
