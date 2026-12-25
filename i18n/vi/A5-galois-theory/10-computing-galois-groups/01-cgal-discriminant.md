---
title: Biệt thức
source: content/A5-galois-theory/10-computing-galois-groups/01-cgal-discriminant.md
source_hash: "2aa19453"
translator: agent
reviewed_by: ""
---

Đa thức bậc hai $ax^2 + bx + c$ có biệt thức $b^2 - 4ac$ của S15 (@def:qf-discriminant). Nếu $\alpha_1, \alpha_2$ là các nghiệm của nó thì $\alpha_1 + \alpha_2 = -b/a$ và $\alpha_1\alpha_2 = c/a$, nên
$$ a^2(\alpha_1 - \alpha_2)^2 = a^2\big((\alpha_1 + \alpha_2)^2 - 4\alpha_1\alpha_2\big) = b^2 - 4ac . $$
Biệt thức là bình phương của hiệu các nghiệm, nhân thêm một hệ số để khử mẫu. Cùng ý tưởng đó dùng được ở mọi bậc.

::: definition def:cgal-discriminant (Biệt thức của một đa thức)
Cho $K$ là một trường và $f = a\prod_{i=1}^n (x - \alpha_i) \in K[x]$ có bậc $n \geq 1$, với các nghiệm $\alpha_i$ trong một trường phân rã. Đặt
$$ \delta = \prod_{1 \leq i < j \leq n} (\alpha_i - \alpha_j) . $$
**Biệt thức của đa thức** $f$ là $\Delta(f) = a^{2n-2}\delta^2$. Ta viết $\Delta$ khi $f$ đã rõ.
:::

::: lean def:cgal-discriminant
:::

Biệt thức bằng 0 đúng khi hai nghiệm trùng nhau, tức là khi $f$ không tách được. Một hoán vị các nghiệm chỉ có thể đổi dấu của $\delta$, nên $\delta^2$ là một đa thức đối xứng theo các nghiệm. Theo @cor:splf-symmetric-roots, nó là một đa thức theo các hệ số của $f/a$, nên $\Delta(f)$ nằm trong $K$. Hệ số $a^{2n-2}$ làm cho $\Delta(f)$ là một đa thức với hệ số nguyên theo các hệ số của $f$. Với $n = 2$, nó là $b^2 - 4ac$, theo phép tính ở trên.

## Tính biệt thức

Các nghiệm hiếm khi đã biết, nên ta cần một công thức theo các hệ số. Đạo hàm cho ta một công thức như vậy.

::: proposition prop:cgal-cubic-formula (Biệt thức từ đạo hàm)
Cho $f = a\prod_{i=1}^n (x - \alpha_i)$ với $n \geq 2$. Khi đó
$$ \Delta(f) = (-1)^{n(n-1)/2}\, a^{n-2} \prod_{i=1}^n f'(\alpha_i) = (-1)^{n(n-1)/2}\, \frac{\operatorname{Res}(f, f')}{a} . $$
Với đa thức bậc ba $x^3 + px + q$, điều này cho $\Delta = -4p^3 - 27q^2$. Với $ax^3 + bx^2 + cx + d$, nó cho
$$ \Delta = b^2c^2 - 4ac^3 - 4b^3d - 27a^2d^2 + 18abcd . $$
:::

::: proof
Theo quy tắc đạo hàm của tích, $f'(\alpha_i) = a\prod_{j \neq i}(\alpha_i - \alpha_j)$. Vậy $\prod_i f'(\alpha_i) = a^n \prod_{i \neq j}(\alpha_i - \alpha_j)$, một tích trên các cặp có thứ tự. Mỗi cặp không thứ tự $\{i, j\}$ với $i < j$ cho hai nhân tử $(\alpha_i - \alpha_j)(\alpha_j - \alpha_i) = -(\alpha_i - \alpha_j)^2$. Có $n(n-1)/2$ cặp, nên
$$ \prod_i f'(\alpha_i) = (-1)^{n(n-1)/2} a^n \delta^2 , $$
và nhân với $a^{n-2}$ ta được công thức thứ nhất. Theo @def:splf-resultant, $\operatorname{Res}(f, f') = a^{n-1}\prod_i f'(\alpha_i)$, vì $f'$ có bậc $n - 1$ trong đặc số 0. Điều này cho công thức thứ hai.

Với $x^3 + px + q$, @thm:kumm-cubic, phần 2, đã tính $\delta^2 = -4p^3 - 27q^2$. Với một đa thức bậc ba tổng quát, chia cho $a$ và thế $x = y - b/(3a)$. Phép dịch này không đổi các hiệu của các nghiệm, và kết quả là $y^3 + py + q$ với $p = (3ac - b^2)/(3a^2)$ và $q = (2b^3 - 9abc + 27a^2d)/(27a^3)$. Khi đó $\Delta = a^4(-4p^3 - 27q^2)$, và khai triển ra ta được công thức.
:::

::: lean prop:cgal-cubic-formula
:::

Kết thức là định thức của ma trận Sylvester (@exr:splf-sylvester), nên công thức thứ hai tính $\Delta$ bằng số học chính xác, không cần các nghiệm. Gói `galoisgroup` tính theo cách này, với hàm `Resultant` của gói `symmetric` ở Chương 2.

::: algorithm alg:cgal-discriminant (Biệt thức từ kết thức)
1. đầu vào một đa thức monic $f \in \mathbb{Z}[x]$ bậc $n \geq 2$
2. $r \gets \operatorname{Res}(f, f')$, bằng ma trận Sylvester
3. nếu $n(n-1)/2$ lẻ, $r \gets -r$
4. trả về $r$
:::

```go file=examples/A5/galoisgroup/galoisgroup.go region=discriminant
n := f.Deg()
r := symmetric.Resultant(toRat(f), toRat(Derivative(f))) // prod f'(a_i)
if (n*(n-1)/2)%2 == 1 {
    r.Neg(r) // the sign (-1)^(n(n-1)/2)
}
```

::: example ex:cgal-cubic-discriminants (Sáu đa thức bậc ba)
Công thức $-4p^3 - 27q^2$ cho:

| $f$ | $p$ | $q$ | $\Delta(f)$ |
| --- | --- | --- | --- |
| $x^3 - 3x + 1$ | $-3$ | $1$ | $108 - 27 = 81 = 9^2$ |
| $x^3 - 2$ | $0$ | $-2$ | $-108$ |
| $x^3 - 7x + 7$ | $-7$ | $7$ | $1372 - 1323 = 49 = 7^2$ |
| $x^3 - x - 1$ | $-1$ | $-1$ | $4 - 27 = -23$ |
| $x^3 + x + 1$ | $1$ | $1$ | $-4 - 27 = -31$ |

Với $x^3 + x^2 - 2x - 1$, với $a = b = 1$, $c = -2$ và $d = -1$, công thức tổng quát cho $4 + 32 + 4 - 27 + 36 = 49$.
:::

## Dấu của biệt thức

Trên $\mathbb{R}$, dấu của $\Delta$ đếm các nghiệm thực. Cho $f \in \mathbb{R}[x]$ có các nghiệm phân biệt, với $s$ cặp nghiệm phức liên hợp không thực. Trong $\delta^2$, một nhân tử $(\alpha_i - \alpha_j)^2$ với cả hai nghiệm thực là dương. Một cặp liên hợp $\beta, \overline\beta$ cho $(\beta - \overline\beta)^2 = (2i\operatorname{Im}\beta)^2 < 0$. Các nhân tử còn lại đi theo từng cặp liên hợp, chẳng hạn $(\gamma - \beta)^2$ và $(\gamma - \overline\beta)^2$ với $\gamma$ thực, và mỗi cặp như vậy có tích dương. Vậy $\Delta$ có dấu $(-1)^s$.

Một đa thức bậc ba thực có $s = 0$ hoặc $s = 1$. Vậy $x^3 + px + q$ có ba nghiệm thực khi $-4p^3 - 27q^2 > 0$, và một nghiệm thực khi nó âm. Đường cong $4p^3 + 27q^2 = 0$ trong mặt phẳng $(p, q)$ là một đường có điểm lùi, và nó tách hai trường hợp (@fig:cgal-discriminant).

::: figure fig:cgal-discriminant {fig=a5-cgal-discriminant width=0.8}
Dấu của $\Delta = -4p^3 - 27q^2$ với các đa thức bậc ba $x^3 + px + q$. Bên trong miền tô bóng có điểm lùi, $\Delta > 0$ và có ba nghiệm thực; bên ngoài miền đó, $\Delta < 0$ và có một nghiệm thực. Trên đường cong, hai nghiệm trùng nhau. Các chấm là bốn đa thức bậc ba của chương. Trục $q$ được vẽ với tỉ lệ bằng một nửa tỉ lệ của trục $p$.
:::

## Biệt thức và nhóm thay phiên

Dấu của $\delta$ mang nhiều thông tin hơn số nghiệm thực. Đánh số các nghiệm của một đa thức tách được $f \in K[x]$ là $\alpha_1, \dots, \alpha_n$, để mỗi $\sigma \in G = \operatorname{Gal}(f)$ là một hoán vị của $\{1, \dots, n\}$, với $\sigma(\alpha_i) = \alpha_{\sigma(i)}$.

::: theorem thm:cgal-discriminant-square (Biệt thức quyết định nhóm thay phiên)
Cho $K$ có đặc số 0, và cho $f \in K[x]$ tách được, bậc $n \geq 2$, với trường phân rã $L$ và nhóm $G \leq S_n$. Khi đó:

1. $\sigma(\delta) = \operatorname{sgn}(\sigma)\,\delta$ với mọi $\sigma \in G$;
2. $G \subseteq A_n$ đúng khi $\Delta(f)$ là một bình phương trong $K$;
3. trường cố định của $G \cap A_n$ là $K(\delta) = K(\sqrt{\Delta(f)})$.
:::

::: proof
1. Áp dụng $\sigma$ cho tích: $\sigma(\delta) = \prod_{i < j}(\alpha_{\sigma(i)} - \alpha_{\sigma(j)})$. Mỗi cặp nghiệm không thứ tự xuất hiện đúng một lần trong tích này, theo thứ tự của $\delta$ khi $\sigma(i) < \sigma(j)$ và theo thứ tự ngược lại khi $\sigma(i) > \sigma(j)$. Trường hợp thứ hai là một nghịch thế của dãy $\sigma(1), \dots, \sigma(n)$, và nó tốn một nhân tử $-1$. Vậy $\sigma(\delta) = (-1)^{N(\sigma)}\delta$, trong đó $N(\sigma)$ là số nghịch thế, và đây là $\operatorname{sgn}(\sigma)\,\delta$ theo @def:permutation-sign.
2. Các nghiệm phân biệt, nên $\delta \neq 0$, và $\delta \neq -\delta$ trong đặc số 0. Theo phần 1, $\sigma$ giữ cố định $\delta$ đúng khi $\sigma$ chẵn. Trường cố định của $G$ là $K$ (@thm:ftgt-galois-equiv), nên $\delta \in K$ đúng khi $G \subseteq A_n$. Vì $a \in K^\times$, $\Delta = a^{2n-2}\delta^2$ là một bình phương trong $K$ đúng khi $\delta^2$ là một bình phương trong $K$, và các căn bậc hai của $\delta^2$ trong $L$ là $\pm\delta$. Vậy $\Delta$ là một bình phương trong $K$ đúng khi $\delta \in K$.
3. Theo phần 1, nhóm con của $G$ giữ cố định $\delta$ là $G \cap A_n$. Theo định lý cơ bản (@thm:ftgt-fundamental), trường cố định của nó là trường $K(\delta)$, và $K(\delta) = K(a^{n-1}\delta) = K(\sqrt\Delta)$.
:::

::: lean thm:cgal-discriminant-square
:::

Vậy nhóm con $G \cap A_n$ có chỉ số 1 hoặc 2 trong $G$, và trường cố định của nó là $K$ hoặc trường bậc hai $K(\sqrt\Delta)$. Với các đa thức bậc ba của @ex:cgal-cubic-discriminants, nhóm của $x^3 - 3x + 1$ nằm trong $A_3$, còn nhóm của $x^3 - 2$ thì không. @sec:cgal-cubics hoàn tất cả hai trường hợp.

Định lý cũng đúng trong đặc số $p \neq 2$ với cùng chứng minh, và nó sai trong đặc số 2, ở đó $\delta = -\delta$.

::: check chk:cgal-discriminant
1. Tính biệt thức của $x^3 - 4x + 1$, và cho biết nó có bao nhiêu nghiệm thực.
2. Tính $\Delta(x^2 + 1)$ từ các nghiệm $\pm i$ và từ $b^2 - 4ac$.
3. Cho $f = x^4 - 2$. Không dùng các nghiệm, chứng tỏ rằng $\Delta(f) = -2048$ nhờ @prop:cgal-cubic-formula. (Dùng $f'(\alpha) = 4\alpha^3$, nên $\prod f'(\alpha_i) = 4^4(\prod\alpha_i)^3$.) $\operatorname{Gal}(f)$ có nằm trong $A_4$ không?
:::
