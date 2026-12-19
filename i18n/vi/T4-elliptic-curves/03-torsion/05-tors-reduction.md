---
title: "Rút gọn modulo p"
source: content/T4-elliptic-curves/03-torsion/05-tors-reduction.md
source_hash: "99420cc5"
translator: agent
reviewed_by: ""
---

Phép thử Nagell-Lutz chặn trên phần xoắn bằng một danh sách hữu hạn. Việc đếm điểm trên các trường hữu hạn chặn nó theo một cách thứ hai, và hai chặn này thường gặp nhau.

## Đường cong rút gọn và điểm rút gọn

::: definition def:tors-reduction (Rút gọn modulo p)
Cho $E$ được cho bởi một phương trình Weierstrass $[a_1, a_2, a_3, a_4, a_6]$ với $a_i \in \mathbb{Z}$, và cho $p$ là một số nguyên tố. Đường cong $\tilde{E}$ trên $\mathbb{F}_p$ cho bởi phương trình $[\tilde{a}_1, \tilde{a}_2, \tilde{a}_3, \tilde{a}_4, \tilde{a}_6]$ của các thặng dư là **đường cong rút gọn**, tức rút gọn đường cong $E$ modulo $p$. Với $P \in E(\mathbb{Q})$, viết $P = [X : Y : Z]$ với các số nguyên $X$, $Y$, $Z$ có gcd bằng 1. Rút gọn của $P$ là $\tilde{P} = [\tilde{X} : \tilde{Y} : \tilde{Z}]$.
:::

Bộ ba $(X, Y, Z)$ là duy nhất sai khác dấu, và các thặng dư của nó không đồng thời bằng 0, nên $\tilde{P}$ là một điểm của mặt phẳng xạ ảnh trên $\mathbb{F}_p$. Phương trình xạ ảnh của $E$ có hệ số nguyên và đúng với $(X, Y, Z)$, nên nó đúng theo mod $p$, và $\tilde{P}$ nằm trên $\tilde{E}$. Đường cong rút gọn có biệt thức $\tilde{\Delta}$, thặng dư của $\Delta$, vì $\Delta$ là một đa thức theo các $a_i$ với hệ số nguyên (@def:glaw-discriminant).

Với dạng rút gọn $y^2 = x^3 + ax + b$, viết một điểm afin dưới dạng $P = (m/e^2, n/e^3)$ tối giản, như trong @lem:tors-denominators. Khi đó
$$ P = [me : n : e^3] , $$
và gcd của $me$, $n$ và $e^3$ bằng 1, vì $n$ nguyên tố cùng nhau với $e$. Nếu $p \nmid e$ thì $\tilde{P}$ là điểm afin $(m/e^2, n/e^3)$ đọc theo mod $p$. Nếu $p \mid e$ thì $\tilde{P} = [0 : \tilde{n} : 0] = \tilde{O}$. Vậy
$$ \tilde{P} = \tilde{O} \iff P \in E(p) . $$ {#eq:tors-kernel}

::: definition def:tors-good-reduction (Rút gọn tốt và rút gọn xấu)
Một phương trình Weierstrass với hệ số nguyên có rút gọn tốt tại $p$ khi $p \nmid \Delta$, tức là khi $\tilde{E}$ là một đường cong eliptic trên $\mathbb{F}_p$ (@thm:glaw-nonsingular-delta). Một đường cong eliptic $E$ trên $\mathbb{Q}$ có **rút gọn tốt** tại $p$ khi có một phương trình nào đó của $E$ với hệ số nguyên thỏa $p \nmid \Delta$. Nếu không, $E$ có **rút gọn xấu** tại $p$.
:::

Một dạng rút gọn $y^2 = x^3 + ax + b$ có $\Delta = -16(4a^3 + 27b^2)$. Vậy nó có rút gọn tốt tại $p$ đúng khi $p$ lẻ và $p \nmid 4a^3 + 27b^2$. Nó không bao giờ có rút gọn tốt tại 2, dù đường cong mà nó định nghĩa có thể có.

## Phương trình tối tiểu

Một đường cong có nhiều phương trình, và các số nguyên tố xấu của một phương trình không nhất thiết là các số nguyên tố xấu của đường cong. Phương trình $y^2 = x^3 + 64$ có $\Delta = -1769472 = -2^{16} \cdot 3^3$. Phép đổi biến $x = 4x'$, $y = 8y'$, tức $[2, 0, 0, 0]$ trong @eq:glaw-change, biến nó thành $y'^2 = x'^3 + 1$, với $\Delta' = -432 = -2^4 \cdot 3^3$. Thừa số là $2^{12}$, như @prop:glaw-delta-scale dự đoán.

Một phương trình của $E$ với $v_p(a_i) \geq 0$ với mọi $i$ là một **phương trình Weierstrass tối tiểu** tại $p$ khi $v_p(\Delta)$ nhỏ nhất trong mọi phương trình như vậy của $E$. Nếu $v_p(\Delta) < 12$ thì phương trình là tối tiểu tại $p$. Thật vậy, một phép đổi biến $[u, r, s, t]$ cho $\Delta' = u^{-12}\Delta$, nên để hạ $v_p(\Delta)$ cần $v_p(u) \geq 1$, và khi đó $v_p(\Delta') \leq v_p(\Delta) - 12 < 0$. Một phương trình như vậy không thể có các hệ số $p$-nguyên. Mọi đường cong eliptic trên $\mathbb{Q}$ có một phương trình với hệ số nguyên tối tiểu đồng thời tại mọi $p$ [@silverman2009, Section VIII.8]. Đường cong có rút gọn tốt tại $p$ đúng khi phương trình này có $p \nmid \Delta$.

Đường cong 37a, $y^2 + y = x^3 - x$ của @ex:glaw-37a-multiples, có $\Delta = 37$. Vậy số nguyên tố xấu duy nhất của nó là 37. Dạng rút gọn $Y^2 = X^3 - 16X + 16$ của nó, với $X = 4x$ và $Y = 8y + 4$, có $\Delta = 2^{12} \cdot 37$. Phương trình đó xấu tại 2, trong khi đường cong tốt tại đó. Phép thử `TestReduction` kiểm tra các số đếm 7, 8, 9 của dạng rút gọn tại $p = 3, 5, 7$.

## Phần xoắn được nhúng vào

::: theorem thm:tors-reduction-injective (Phép rút gọn là đơn ánh trên phần xoắn)
Cho $E : y^2 = x^3 + ax + b$ với $a, b \in \mathbb{Z}$, và cho $p$ là một số nguyên tố với $p \nmid 2(4a^3 + 27b^2)$. Khi đó $\tilde{E}$ là một đường cong eliptic trên $\mathbb{F}_p$, và $P \mapsto \tilde{P}$ là một đồng cấu $E(\mathbb{Q}) \to \tilde{E}(\mathbb{F}_p)$ với hạt nhân $E(p)$. Nó là đơn ánh trên $E(\mathbb{Q})_{\mathrm{tors}}$. Vậy cấp của $E(\mathbb{Q})_{\mathrm{tors}}$ chia hết $\#\tilde{E}(\mathbb{F}_p)$.
:::

::: proof
Số nguyên tố $p$ lẻ và không chia hết $\Delta = -16(4a^3 + 27b^2)$. Vậy $\tilde{E}$ không kỳ dị theo @prop:cubc-weierstrass-smooth, mệnh đề này cần $2 \neq 0$ trong $\mathbb{F}_p$.

Phần tử đối và phần tử không. Điểm $O = [0 : 1 : 0]$ rút gọn thành $\tilde{O}$. Nếu $P = [X : Y : Z]$ thì $-P = [X : -Y : Z]$, nên $\widetilde{-P} = -\tilde{P}$.

Các đường thẳng. Cho $P_1$, $P_2$, $P_3 \in E(\mathbb{Q})$ nằm trên một đường thẳng $L$, tính cả bội. Ta chứng tỏ rằng $\tilde{P}_1$, $\tilde{P}_2$, $\tilde{P}_3$ nằm trên một đường thẳng của mặt phẳng trên $\mathbb{F}_p$, tính cả bội. Viết $L$ dưới dạng $\alpha X + \beta Y + \gamma Z = 0$ với các số nguyên $\alpha$, $\beta$, $\gamma$ có gcd bằng 1. Các vectơ nguyên trên $L$ tạo thành hạt nhân $\Lambda$ của ánh xạ $\mathbb{Z}^3 \to \mathbb{Z}$, $w \mapsto \alpha w_1 + \beta w_2 + \gamma w_3$. Ánh xạ này là toàn ánh, nên $\Lambda$ có một cơ sở $u$, $v$. Nếu $c u + d v \equiv 0 \pmod p$ thì $(cu + dv)/p$ nằm trong $\Lambda$, nên $p$ chia hết $c$ và $d$. Do đó $\tilde{u}$ và $\tilde{v}$ độc lập trên $\mathbb{F}_p$, và chúng sinh ra một đường thẳng $\tilde{L}$.

Đặt $F = Y^2Z - X^3 - aXZ^2 - bZ^3$ và $G(s, t) = F(su + tv)$, một dạng bậc ba với hệ số nguyên. Vectơ nguyên thủy của $P_i$ là $s_iu + t_iv$ với các số nguyên $s_i$, $t_i$ có gcd bằng 1. Theo @def:cubc-multiplicity và @lem:cubc-no-line,
$$ G(s, t) = c \prod_{i=1}^{3} (t_is - s_it) $$
với $c \in \mathbb{Q}$ khác 0. Mỗi thừa số là nguyên thủy, nên tích của chúng nguyên thủy theo bổ đề Gauss (@thm:pring-gauss-lemma, áp dụng cho $G(s, 1)$, đa thức có cùng các hệ số). Vì $G$ có hệ số nguyên nên $c$ là một số nguyên. Rút gọn theo mod $p$: $\tilde{G} = \tilde{c} \prod (\tilde{t}_is - \tilde{s}_it)$, và $\tilde{G}(s, t) = \tilde{F}(s\tilde{u} + t\tilde{v})$. Nếu $\tilde{c} = 0$ thì $\tilde{F}$ triệt tiêu trên $\tilde{L}$, và $\tilde{E}$ chứa một đường thẳng, trái với @lem:cubc-no-line. Vậy $\tilde{c} \neq 0$, và $\tilde{L}$ cắt $\tilde{E}$ tại các điểm $[\tilde{s}_i\tilde{u} + \tilde{t}_i\tilde{v}] = \tilde{P}_i$, với bội của các thừa số.

Đồng cấu. Theo @exr:glaw-collinear-sum, $P_1 + P_2 = -P_3$ với các điểm thẳng hàng, và khi đó $\tilde{P}_1 + \tilde{P}_2 + \tilde{P}_3 = \tilde{O}$. Vậy $\widetilde{P_1 + P_2} = -\tilde{P}_3 = \tilde{P}_1 + \tilde{P}_2$. Mọi cặp $P_1$, $P_2$ đều có một điểm thứ ba $P_3$ như vậy, nên phép rút gọn là một đồng cấu. Hạt nhân của nó là $E(p)$ theo @eq:tors-kernel.

Phần xoắn. Nếu $P$ có cấp hữu hạn và $\tilde{P} = \tilde{O}$ thì $P \in E(p)$, nên $P = O$ theo phần 3 của @thm:tors-filtration. Vậy hạt nhân chỉ giao $E(\mathbb{Q})_{\mathrm{tors}}$ tại $O$. Ảnh của $E(\mathbb{Q})_{\mathrm{tors}}$ là một nhóm con của $\tilde{E}(\mathbb{F}_p)$ có cùng cấp, và cấp này chia hết $\#\tilde{E}(\mathbb{F}_p)$ theo định lý Lagrange.
:::

Định lý được phát biểu cho các dạng rút gọn, nên nó bỏ sót $p = 2$ với mọi đường cong, và $p = 3$ mỗi khi $3 \mid a$. Với một phương trình $[a_1, \dots, a_6]$ có hệ số nguyên và rút gọn tốt tại $p$, phép rút gọn vẫn là một đồng cấu [@silverman2009, Proposition VII.2.1]. Nó là đơn ánh trên các điểm xoắn có cấp nguyên tố cùng nhau với $p$ [@silverman2009, Proposition VII.3.1]. Ta không chứng minh các điều này.

## Hai ví dụ chi tiết

::: example ex:tors-x3-plus-1-reduction (Phần xoắn của y^2 = x^3 + 1 bằng cách đếm)
Ở đây $4a^3 + 27b^2 = 27$, nên được phép lấy $p = 5$ và $p = 7$. Trên $\mathbb{F}_5$, các số chính phương là 0, 1, 4. Các giá trị $x^3 + 1$ với $x = 0, \dots, 4$ là 1, 2, 4, 3, 0, nên $x = 0$ và $x = 2$ mỗi giá trị cho hai điểm, và $x = 4$ cho một điểm. Cùng với $\tilde{O}$, ta có 6 điểm. Trên $\mathbb{F}_7$, cách đếm tương tự cho 12. Vậy phần xoắn có cấp chia hết $\gcd(6, 12) = 6$. Sáu điểm của @prop:glaw-e1-z6 có cấp hữu hạn, nên $E(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/6\mathbb{Z}$, và phép rút gọn mod 5 là một song ánh lên $\tilde{E}(\mathbb{F}_5)$ (@fig:tors-reduction).
:::

::: figure fig:tors-reduction {fig=t4-tors-reduction width=0.9}
Các điểm của $y^2 = x^3 + 1$ trên $\mathbb{F}_5$ (bên trái, 6 điểm kể cả $\tilde{O}$) và trên $\mathbb{F}_7$ (bên phải, 12 điểm). Năm điểm xoắn afin của $E(\mathbb{Q})$ rút gọn thành các chấm tô đặc. Theo mod 5, chúng lấp đầy cả nhóm. Theo mod 7, chúng tạo thành một nhóm con có chỉ số 2.
:::

Phép rút gọn đã chứng minh, không cần tìm kiếm các ứng viên của Nagell-Lutz, rằng có nhiều nhất sáu điểm xoắn. Đây là cách thông thường để xác định phần xoắn: hai hoặc ba số nguyên tố tốt cho một chặn trên, và việc tìm các điểm có độ cao nhỏ cho một chặn dưới.

::: example ex:tors-x3-plus-17 (Phần xoắn của y^2 = x^3 + 17)
Ở đây $4a^3 + 27b^2 = 7803 = 3^3 \cdot 17^2$, nên được phép lấy $p = 5$ và $p = 7$. Đếm điểm cho $\#\tilde{E}(\mathbb{F}_5) = 6$ và $\#\tilde{E}(\mathbb{F}_7) = 13$. Vì $\gcd(6, 13) = 1$ nên phần xoắn tầm thường. Mọi điểm hữu tỉ khác $O$, chẳng hạn $(-2, 3)$ hay $(2, 5)$, đều có cấp vô hạn.
:::

::: algorithm alg:tors-reduce (Một chặn cho phần xoắn bằng phép rút gọn)
Đầu vào: các số nguyên $a$, $b$ với $D = 4a^3 + 27b^2 \neq 0$, và một cận $N$.

1. đặt $g = 0$.
2. với mỗi số nguyên tố lẻ $p \leq N$ có $p \nmid D$, đếm $n_p = \#\tilde{E}(\mathbb{F}_p)$: một điểm $\tilde{O}$, cộng với, cho mỗi $x \in \mathbb{F}_p$, số các $y$ có $y^2 = x^3 + ax + b$.
3. thay $g$ bằng $\gcd(g, n_p)$.
4. trả về $g$, một bội của cấp của $E(\mathbb{Q})_{\mathrm{tors}}$.
:::

Việc đếm ở bước 2 tốn $p$ bước cho mỗi số nguyên tố, nếu các số chính phương mod $p$ được lập bảng một lần. Hàm Go dưới đây dùng `Count` từ cùng gói.

```go file=examples/T4/torsion/reduce.go region=reduce
// ReductionBound returns the primes p <= maxP of good reduction for
// y^2 = x^3 + ax + b, that is p odd and p not dividing 4a^3 + 27b^2, the
// counts #E(F_p) at these primes, and their gcd. The torsion subgroup of
// E(Q) injects into each E(F_p), so its order divides the gcd.
func ReductionBound(a, b, maxP int64) (primes []int64, counts []int, g int) {
    D := Disc(a, b)
    for p := int64(3); p <= maxP; p += 2 {
        if !big.NewInt(p).ProbablyPrime(0) {
            continue
        }
        if new(big.Int).Rem(D, big.NewInt(p)).Sign() == 0 {
            continue // bad reduction at p
        }
        n := Count(a, b, p)
        primes, counts = append(primes, p), append(counts, n)
        g = gcd(g, n)
    }
    return primes, counts, g
}
```

Chặn này không nhất thiết chặt. Với $y^2 = x^3 - 4x$, phần xoắn là $\{O, (0, 0), (2, 0), (-2, 0)\}$, có cấp 4, và gcd bằng 4. Với $y^2 = x^3 + 4x$, phần xoắn là nhóm cyclic cấp 4 và gcd lại bằng 4. Gcd thấy được cấp nhưng không thấy được cấu trúc.

::: check chk:tors-reduction
1. Với những số nguyên tố nào thì $y^2 = x^3 + 8$, như đã viết, có rút gọn tốt?
2. $y^2 = x^3 + 64$ có tối tiểu tại 2 không? Tại 3 thì sao?
3. @thm:tors-reduction-injective nói gì về $y^2 = x^3 + 4$, biết $\#\tilde{E}(\mathbb{F}_5) = 6$ và $\#\tilde{E}(\mathbb{F}_7) = 3$?
:::
