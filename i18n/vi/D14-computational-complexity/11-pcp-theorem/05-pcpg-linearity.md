---
title: "Hàm này có tuyến tính không?"
source: content/D14-computational-complexity/11-pcp-theorem/05-pcpg-linearity.md
source_hash: "4ac0f113"
translator: agent
reviewed_by: ""
---

Để đưa bảng chữ cái trở về một kích thước cố định, ta cần những chứng minh mà ta chỉ đọc vài bit. Bước đầu tiên là một phép kiểm tra cho một tính chất. Cho một bảng có $2^k$ bit. Bảng này có phải là bảng của một hàm tuyến tính không?

## Ba câu hỏi

Cho $k \geq 1$. Các điểm là các từ trong $\mathbb{F}_2^k$, được cộng theo từng tọa độ theo môđun $2$. Với $\alpha \in \mathbb{F}_2^k$, đặt $\alpha \cdot x = \alpha_1 x_1 + \dots + \alpha_k x_k$ trong $\mathbb{F}_2$. Một hàm $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ là *tuyến tính* nếu $f(x) + f(y) = f(x + y)$ với mọi $x, y$. Các hàm tuyến tính chính là $2^k$ hàm $x \mapsto \alpha \cdot x$: đặt $\alpha_i = f(e_i)$ với từ $e_i$ có đúng một chữ số $1$ ở vị trí $i$, rồi cộng lại. Nói riêng, một hàm tuyến tính có giá trị $0$ tại $0$, nên $x \mapsto \alpha \cdot x + 1$ không tuyến tính.

*Khoảng cách* $\mathrm{dist}(f, g)$ giữa hai hàm là tỉ lệ các điểm mà tại đó hai hàm khác nhau. Nếu $\alpha \neq \beta$, thì $\alpha \cdot x$ và $\beta \cdot x$ khác nhau tại đúng một nửa số điểm $x$, vì $(\alpha + \beta) \cdot x$ có giá trị $1$ tại một nửa số điểm đó. Vậy hai hàm tuyến tính khác nhau có khoảng cách $\frac12$. Ta viết $\mathrm{dist}(f)$ cho khoảng cách từ $f$ tới một hàm tuyến tính gần nhất.

[[linearity-test|**Phép kiểm tra tính tuyến tính**]] chọn $x$ và $y$ độc lập theo phân phối đều, đọc $f(x)$, $f(y)$ và $f(x + y)$, và bác bỏ nếu $f(x) + f(y) \neq f(x + y)$. Phép kiểm tra này luôn chấp nhận các hàm tuyến tính. Phép kiểm tra bác bỏ một hàm ở xa mọi hàm tuyến tính với xác suất bao nhiêu?

## Hệ số Fourier

Viết các giá trị của $f$ dưới dạng dấu, $F(x) = (-1)^{f(x)}$, và đặt $\chi_\alpha(x) = (-1)^{\alpha \cdot x}$. Các *hệ số Fourier* của $f$ là
$$ \hat f(\alpha) = \frac{1}{2^k} \sum_x F(x) \chi_\alpha(x) = 1 - 2 \, \mathrm{dist}(f, \alpha \cdot x) . $$ {#eq:pcpg-coefficient}
Dạng thứ hai đúng vì mỗi điểm mà hai hàm trùng nhau đóng góp $+1$, còn mỗi điểm khác đóng góp $-1$. Vậy hàm tuyến tính gần nhất ứng với hệ số lớn nhất, và $\max_\alpha \hat f(\alpha) = 1 - 2 \, \mathrm{dist}(f)$.

Với các hàm thực trên $\mathbb{F}_2^k$, hãy dùng tích vô hướng $\langle F, H \rangle = 2^{-k} \sum_x F(x) H(x)$. Các hàm $\chi_\alpha$ có độ dài $1$. Với $\alpha \neq \beta$, hàm $\chi_\alpha \chi_\beta = \chi_{\alpha + \beta}$ nhận hai giá trị $1$ và $-1$ với số lần bằng nhau, nên $\langle \chi_\alpha, \chi_\beta \rangle = 0$. Có $2^k$ hàm như vậy, nên chúng là một cơ sở trực chuẩn, và các số $\hat f(\alpha) = \langle F, \chi_\alpha \rangle$ là các tọa độ của $F$. Theo @prop:orth-parseval
$$ F = \sum_\alpha \hat f(\alpha) \chi_\alpha , \qquad \sum_\alpha \hat f(\alpha)^2 = \langle F, F \rangle = 1 . $$ {#eq:pcpg-parseval}

::: theorem thm:pcpg-blr (Blum, Luby và Rubinfeld) {lean="none: phép kiểm tra chưa có trong Mathlib; một bài tập có tổng bình phương các hệ số trong Lean"}
Cho $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$, và gọi $\delta$ là xác suất để phép kiểm tra tính tuyến tính bác bỏ $f$. Khi đó
$$ 1 - 2 \delta = \sum_\alpha \hat f(\alpha)^3 , $$ {#eq:pcpg-cubes}
và $\mathrm{dist}(f) \leq \delta$.
:::

::: proof
Tích $F(x) F(y) F(x + y)$ là $1$ nếu phép kiểm tra chấp nhận và là $-1$ nếu phép kiểm tra bác bỏ. Vậy trung bình của tích này trên mọi $x$ và $y$ là $1 - 2\delta$. Thay @eq:pcpg-parseval vào từng thừa số và dùng $\chi_\gamma(x + y) = \chi_\gamma(x) \chi_\gamma(y)$. Trung bình trở thành
$$ \sum_{\alpha, \beta, \gamma} \hat f(\alpha) \hat f(\beta) \hat f(\gamma) \, \langle \chi_\alpha, \chi_\gamma \rangle \langle \chi_\beta, \chi_\gamma \rangle . $$
Chỉ còn lại các số hạng có $\alpha = \beta = \gamma$. Đây là @eq:pcpg-cubes. Bây giờ
$$ 1 - 2\delta = \sum_\alpha \hat f(\alpha) \, \hat f(\alpha)^2 \leq \max_\alpha \hat f(\alpha) \cdot \sum_\alpha \hat f(\alpha)^2 = 1 - 2 \, \mathrm{dist}(f) . $$
:::

Đây là [[blr-theorem|**định lý Blum-Luby-Rubinfeld**]]. Phép kiểm tra này có từ bài báo [@blumlubyrubinfeld1993], và chứng minh bằng các hệ số Fourier có từ bài báo [@bellareetal1996]. Định lý đúng với mọi $f$. Nếu phép kiểm tra bác bỏ với xác suất nhiều nhất là $1$ phần $20$, thì có một hàm tuyến tính trùng với $f$ tại ít nhất $95$ phần trăm số điểm, với mỗi $k$.

Trong chương trình, một bảng là một slice có $2^k$ bit, và một điểm $x$ là số có các chữ số nhị phân $x_1, x_2, \dots$, trong đó chữ số thấp nhất đứng đầu. Khi đó `x^y` là tổng của hai điểm, và `OnesCount(alpha&x)&1` là $\alpha \cdot x$. Hàm thứ hai trả về các số nguyên $2^k \hat f(\alpha)$.

```go file=examples/D14/pcp/linearity.go region=linearity
// A function f from F_2^n to F_2 is a table with 2^n bits. The point x is the number with the binary
// digits x_1, x_2, ..., the lowest digit first. So the sum of two points is x ^ y.

// Rejections counts the pairs (x, y) for which the linearity test rejects f.
func Rejections(f []uint8) int {
    count := 0
    for x := range f {
        for y := range f {
            if f[x]^f[y] != f[x^y] {
                count++
            }
        }
    }
    return count
}

// Coefficients returns the sums of (-1)^(f(x) + alpha.x) over all x, one for each alpha. The sum for
// alpha is 2^n times the Fourier coefficient.
func Coefficients(f []uint8) []int {
    c := make([]int, len(f))
    for alpha := range c {
        for x, v := range f {
            c[alpha] += 1 - 2*(int(v)^bits.OnesCount(uint(alpha&x))&1)
        }
    }
    return c
}
```

::: example ex:pcpg-linearity (Hai hàm)
*Đa số của ba bit.* Hàm này là $1$ nếu có ít nhất hai bit là $1$. Các hệ số $\hat f(\alpha)$ là $\frac12$ với ba từ $\alpha$ có đúng một chữ số $1$, là $-\frac12$ với $\alpha = (1, 1, 1)$, và là $0$ với bốn từ còn lại. Vậy $1 - 2\delta = 3 \cdot \frac18 - \frac18 = \frac14$, và $\delta = 0.375$. Chương trình đếm được $24$ trong $64$ cặp. Khoảng cách là $\frac12 (1 - \frac12) = 0.25$: hàm này khác với $x_1$ tại $2$ trong $8$ điểm.

*Hàm $x_1 x_2 + x_3 x_4$.* Cả $16$ hệ số đều là $\pm \frac14$, trong đó mười hệ số dương và sáu hệ số âm. Vậy $1 - 2 \delta = \frac{10 - 6}{64} = \frac1{16}$ và $\delta = 0.46875$, trong chương trình là $120$ trong $256$ cặp. Khoảng cách là $0.375$, tức là $6$ trong $16$ điểm.
:::

@fig:pcpg-linearity cho thấy cặp $(\mathrm{dist}(f), \delta)$ với tất cả $65\,536$ hàm của bốn bit. Định lý nói rằng không điểm nào nằm bên dưới đường thẳng. Đường cong $\delta = 3 \eta - 6 \eta^2$ là một cận dưới khác cho một hàm ở khoảng cách $\eta$, và @exr:pcpg-lower-curve chứng minh cận này. Hai cận gặp nhau tại $\eta = \frac13$.

::: figure fig:pcpg-linearity {fig=d14-pcpg-linearity width=0.9}
Mọi hàm của bốn bit: khoảng cách tới các hàm tuyến tính và xác suất bác bỏ. Không điểm nào nằm bên dưới đường thẳng hoặc bên dưới đường cong.
:::

## Sửa lỗi

Một bảng chỉ gần với một hàm tuyến tính có thể có giá trị sai đúng tại vị trí mà ta cần. Ta vẫn có thể tìm được giá trị đúng.

::: lemma lem:pcpg-correct (Tự sửa) {lean="none: một phép đếm dài hai dòng"}
Giả sử $\mathrm{dist}(f, \ell) \leq \eta$ với một hàm tuyến tính $\ell$. Với mỗi $x$ cố định và một $z \in \mathbb{F}_2^k$ có phân phối đều, đẳng thức $f(x + z) + f(z) = \ell(x)$ đúng với xác suất ít nhất là $1 - 2 \eta$.
:::

::: proof
Cả hai điểm $z$ và $x + z$ đều có phân phối đều. Vậy $f(z) \neq \ell(z)$ có xác suất nhiều nhất là $\eta$, và $f(x + z) \neq \ell(x + z)$ cũng vậy. Nếu không có điều nào trong hai điều này xảy ra, thì tổng là $\ell(x + z) + \ell(z) = \ell(x)$.
:::

Từ “cố định” là quan trọng. Một câu hỏi tại một vị trí có phân phối đều tìm được giá trị đúng với xác suất ít nhất là $1 - \eta$ mà không cần sửa gì. Nhưng mục tiếp theo hỏi tại những vị trí có dạng đặc biệt, và tại đó bảng có thể sai trong mọi lần hỏi.

::: check chk:pcpg-linearity
1. Phép kiểm tra bác bỏ $f$ với đúng một phần tư số cặp. Định lý nói gì về khoảng cách?
2. Tính $\delta$ và $\mathrm{dist}(f)$ với hàm hằng $f = 1$.
3. Vì sao @lem:pcpg-correct đọc hai vị trí chứ không đọc một vị trí $x$?
:::
