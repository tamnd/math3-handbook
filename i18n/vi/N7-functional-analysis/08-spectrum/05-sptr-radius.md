---
title: Bán kính phổ
source: content/N7-functional-analysis/08-spectrum/05-sptr-radius.md
source_hash: "6af0268f"
translator: agent
reviewed_by: ""
---

Trong A2, [[spectral-radius|bán kính phổ]] $\rho(A)$ của một ma trận phức là môđun lớn nhất của các trị riêng của nó, và công thức Gelfand tính nó như giới hạn của $\lVert A^k \rVert^{1/k}$ (@thm:man-gelfand). Mục này mở rộng công thức đó cho một toán tử bị chặn $T$ trên một không gian Banach phức $X \ne \{0\}$. Theo @thm:sptr-closed-bounded và @thm:sptr-nonempty, $\sigma(T)$ compact và khác rỗng. Vậy bán kính phổ của $T$,
$$ r(T) = \max \{ |z| : z \in \sigma(T) \} , $$
tồn tại, và $r(T) \le \lVert T \rVert$. Ta viết $r(T)$, vì chứng minh dưới đây dùng chữ $\rho$ cho một bán kính.

## Đa thức của một toán tử

Với một đa thức $p(z) = c_0 + c_1 z + \dots + c_d z^d$ có hệ số phức, đặt $p(T) = c_0 I + c_1 T + \dots + c_d T^d$. Phổ của $p(T)$ được tìm từ phổ của $T$.

::: proposition prop:sptr-polynomial-mapping (Đa thức và phổ)
Với mỗi đa thức $p$ có hệ số phức,
$$ \sigma(p(T)) = p(\sigma(T)) = \{ p(z) : z \in \sigma(T) \} . $$
:::

::: proof
Nếu $p$ là một hằng số $c$, thì $p(T) = c I$, và cả hai vế đều là $\{c\}$, vì $\sigma(T)$ khác rỗng. Cho $p$ có bậc $d \ge 1$, và cố định $w \in \mathbb{C}$. Phân tích $p(z) - w = c (z - z_1) \cdots (z - z_d)$ với $c \ne 0$. Khi đó
$$ p(T) - w = c \, (T - z_1) \cdots (T - z_d) , $$
và các nhân tử giao hoán với nhau. Nếu không có $z_j$ nào nằm trong $\sigma(T)$, thì mỗi nhân tử có nghịch đảo bị chặn, và tích của chúng cũng vậy. Khi đó $w \notin \sigma(p(T))$.

Bây giờ cho $z_j \in \sigma(T)$ với một $j$ nào đó, và giả sử $p(T) - w$ có nghịch đảo bị chặn $B$. Viết $p(T) - w = (T - z_j) C = C (T - z_j)$, trong đó $C$ là $c$ nhân với tích của các nhân tử còn lại. Khi đó $(T - z_j)(C B) = I$ và $(B C)(T - z_j) = I$. Vậy $T - z_j$ có một nghịch đảo trái và một nghịch đảo phải. Hai nghịch đảo này bằng nhau, và $T - z_j$ có nghịch đảo bị chặn $C B$, trái với $z_j \in \sigma(T)$. Vậy $w \in \sigma(p(T))$ khi và chỉ khi $p(z_j) = w$ với một $z_j \in \sigma(T)$ nào đó.
:::

::: lean prop:sptr-polynomial-mapping
:::

Đây là **định lý ánh xạ phổ** cho đa thức. Chẳng hạn, $\sigma(T^n) = \{ z^n : z \in \sigma(T) \}$. Vì $\sigma(T^n)$ nằm trong đĩa bán kính $\lVert T^n \rVert$, mỗi $z \in \sigma(T)$ thỏa $|z|^n \le \lVert T^n \rVert$.

## Công thức Gelfand

::: theorem thm:sptr-gelfand (Công thức Gelfand)
Cho $X \ne \{0\}$ là một không gian Banach phức, và cho $T \in B(X)$. Khi đó
$$ r(T) = \lim_{n \to \infty} \lVert T^n \rVert^{1/n} = \inf_{n \ge 1} \lVert T^n \rVert^{1/n} . $$
:::

::: proof
Theo nhận xét trên, $r(T) \le \lVert T^n \rVert^{1/n}$ với mỗi $n \ge 1$. Vậy $r(T) \le \inf_n \lVert T^n \rVert^{1/n} \le \liminf_n \lVert T^n \rVert^{1/n}$. Ta còn phải chỉ ra rằng $\limsup_n \lVert T^n \rVert^{1/n} \le \rho$ với mỗi $\rho > r(T)$.

Cố định $x \in X$, $f \in X^*$ và $n \ge 0$. Tập giải chứa tập mở $\Omega = \{ z : |z| > r(T) \}$. Trên $\Omega$ đặt $h(z) = z^{n+1} f(R(z) x)$. Theo @lem:sptr-cauchy-riemann và quy tắc tích, $h$ thỏa các phương trình Cauchy-Riemann trên $\Omega$. Cho $r > \lVert T \rVert$ và $r > \rho$. Với $|z| = r$, @eq:sptr-neumann cho chuỗi
$$ h(z) = \sum_{k=0}^{\infty} f(T^k x) \, z^{n-k} , $$
chuỗi này hội tụ đều trên đường tròn, vì $|f(T^k x)| \le \lVert f \rVert \lVert T \rVert^k \lVert x \rVert$. Giá trị trung bình của $z^{n-k}$ trên đường tròn bằng $1$ khi $k = n$ và bằng $0$ khi $k \ne n$. Vậy giá trị trung bình của $h$ trên đường tròn bán kính $r$ là $f(T^n x)$.

Theo phần 2 của @lem:sptr-cauchy-riemann, giá trị trung bình của $h$ trên đường tròn bán kính $\rho$ cũng là $f(T^n x)$. Giải thức liên tục trên đường tròn này, nên $C_\rho = \max_{|z| = \rho} \lVert R(z) \rVert$ hữu hạn. Do đó
$$ |f(T^n x)| \le \rho^{n+1} \max_{|z| = \rho} |f(R(z) x)| \le C_\rho \, \rho^{n+1} \lVert f \rVert \lVert x \rVert . $$
Lấy giá trị lớn nhất theo các $f$ với $\lVert f \rVert \le 1$. Theo dạng phức của @cor:hahn-separates-points (@exr:hahn-complex-real), giá trị đó là $\lVert T^n x \rVert$, nên $\lVert T^n \rVert \le C_\rho \rho^{n+1}$. Khi đó $\lVert T^n \rVert^{1/n} \le (C_\rho \rho)^{1/n} \rho \to \rho$.
:::

::: lean thm:sptr-gelfand
:::

Đây là **công thức bán kính phổ** của Gelfand. Với ma trận, nó là @thm:man-gelfand, và như vậy điều A2, Mục 14.6 đã hứa được thực hiện.

## Phép dịch và toán tử Volterra

Phép dịch phải bảo toàn chuẩn, nên $\lVert S^n \rVert = 1$ với mỗi $n$, và $r(S) = 1$. Điều này phù hợp với $\sigma(S) = \overline{\mathbb{D}}$ (@prop:sptr-shift).

::: proposition prop:sptr-volterra (Phổ của $V$)
Toán tử Volterra $V$ trên $L^2[0, 1]$ không có trị riêng, và $\sigma(V) = \sigma_c(V) = \{0\}$. Vậy $r(V) = 0$.
:::

::: proof
Theo @prop:bop-volterra-powers, $\lVert V^n \rVert \le 1/n!$, và $(1/n!)^{1/n} \to 0$. Theo @thm:sptr-gelfand, $r(V) = 0$, nên $\sigma(V) \subseteq \{0\}$. Theo @thm:sptr-nonempty, $\sigma(V) = \{0\}$. @ex:sptr-volterra-no-eigenvalue chỉ ra rằng $V$ không có trị riêng. Ảnh của nó trù mật và không phải là toàn bộ $L^2[0, 1]$, theo @prop:bop-volterra-range. Vậy $0 \in \sigma_c(V)$.
:::

::: lean prop:sptr-volterra
:::

Như vậy điều Chương 3 đã hứa được thực hiện: giới hạn của $\lVert V^n \rVert^{1/n}$ là bán kính phổ của $V$, và phổ của $V$ là $\{0\}$. @fig:sptr-gelfand so sánh các ước lượng $\lVert V^n \rVert^{1/n}$ với $\lVert S^n \rVert^{1/n} = 1$. Mỗi $z \ne 0$ thuộc tập giải của $V$. Vậy phương trình $(z - V) f = g$ có đúng một nghiệm $f \in L^2[0, 1]$ với mỗi $g$, như @thm:bop-volterra-inverse đã tìm ra với $z = 1/\lambda$.

::: figure fig:sptr-gelfand {fig=n7-sptr-gelfand width=0.75}
Các ước lượng $\lVert V^n \rVert^{1/n}$ với $n = 1, \dots, 20$ (các chấm), được tính từ một bản rời rạc hóa của $V$, cùng với cận $(1/n!)^{1/n}$ của @prop:bop-volterra-powers (đường liền), và các ước lượng hằng $\lVert S^n \rVert^{1/n} = 1$ của phép dịch phải (các vòng tròn nhỏ). Các ước lượng cho $V$ giảm dần về $r(V) = 0$, và ước lượng đầu tiên là $\lVert V \rVert = 2/\pi$.
:::

## Ước lượng từ các lũy thừa

Công thức này cho một phương pháp ước lượng bán kính phổ của một ma trận từ chuẩn của các lũy thừa của nó.

::: algorithm alg:sptr-radius (Các ước lượng bán kính phổ)
1. cho một ma trận phức cỡ $m \times m$, ký hiệu $A$, và một số lũy thừa $N$
2. đặt $P = A$
3. với $n = 1, \dots, N$: trả về $e_n = \lVert P \rVert^{1/n}$, với chuẩn của @alg:sptr-resolvent, và thay $P$ bởi $P A$
:::

```go file=examples/N7/spectrum/spectrum.go region=radius
e := make([]float64, nmax)
p := a
for n := 1; n <= nmax; n++ {
    e[n-1] = math.Pow(Norm(p), 1/float64(n))
    p = Mul(p, a)
}
```

Với $A = \begin{pmatrix} 1/2 & 1 \\ 0 & 1/2 \end{pmatrix}$, bán kính phổ là $\frac12$. Các ước lượng là $e_{10} \approx 0.675$, $e_{100} \approx 0.527$ và $e_{400} \approx 0.508$. Chúng giảm chậm, vì $A^n$ có phần tử $n \, 2^{1-n}$ phía trên đường chéo, và $n^{1/n} \to 1$ chậm.

::: check chk:sptr-radius
1. Tìm $\sigma(T^2 + T)$ với phép dịch phải $T = S$, và với $T = M$.
2. Cho $T$ lũy linh, $T^m = 0$ với một $m$ nào đó. Tìm $\sigma(T)$.
3. Tìm $r(2 S^*)$ và $r(M)$ từ công thức, và so sánh với các phổ của Mục 8.3.
:::
