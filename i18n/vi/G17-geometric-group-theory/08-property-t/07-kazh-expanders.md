---
title: "Các đồ thị giãn nở"
source: content/G17-geometric-group-theory/08-property-t/07-kazh-expanders.md
source_hash: "678f2d22"
translator: agent
reviewed_by: ""
---

Trong một mạng tốt, mỗi tập gồm không quá một nửa số nút có nhiều dây cáp đến các nút khác, mặc dù mỗi nút chỉ có ít dây cáp. Năm 1973, Margulis tìm ra các mạng tường minh đầu tiên thuộc loại này, và tính chất (T) là công cụ của ông [@margulis1973; @hoory2006].

::: definition def:kazh-expander (Họ đồ thị giãn nở)
Một **họ đồ thị giãn nở** là một dãy các đồ thị hữu hạn liên thông $\Gamma_1, \Gamma_2, \dots$ với các tính chất sau. Mọi đỉnh của mọi đồ thị có cùng số cạnh $d$, số đỉnh tiến ra vô cùng, và có một số $c > 0$ với $\lambda_1(\Gamma_i) \geq c$ với mọi $i$. Ở đây $\lambda_1$ là trị riêng dương nhỏ nhất của $1 - A$, và $A$ lấy trung bình cộng trên $d$ đỉnh kề.
:::

Các khuyên và cạnh bội được phép có, và mỗi cạnh đều được đếm. Số $\lambda_1$ là *khe phổ* của đồ thị. Chu trình có $n$ đỉnh có khe phổ $1 - \cos\frac{2\pi}{n}$, và số này tiến đến $0$, nên các chu trình không phải là một họ đồ thị giãn nở. Với một tập đỉnh $F$, cho $\partial F$ là tập các cạnh giữa $F$ và phần bù của nó.

::: proposition prop:kazh-boundary (Một khe phổ cho các biên lớn)
Cho $\Gamma$ là một đồ thị hữu hạn liên thông có $d$ cạnh tại mỗi đỉnh, và cho $F$ là một tập gồm không quá một nửa số đỉnh của nó. Khi đó $|\partial F| \geq \frac{d}{2}\lambda_1|F|$.
:::

::: proof
Cho $V$ là tập đỉnh và $f = 1_F - \frac{|F|}{|V|}$. Hàm này có tổng $0$, nên $\langle (1 - A)f, f \rangle \geq \lambda_1\|f\|^2$. Như trong @eq:kazh-link-energy, vế trái là tổng $\frac1d \sum |f(x) - f(y)|^2$ trên các cạnh, và tổng này bằng $\frac1d|\partial F|$. Hơn nữa $\|f\|^2 = |F|\big( 1 - \frac{|F|}{|V|} \big) \geq \frac12|F|$.
:::

Bây giờ cho $G$ là một nhóm với tập phần tử sinh hữu hạn $S$, và cho $N$ là một nhóm con chuẩn tắc có chỉ số hữu hạn. Cho $\Gamma(G/N)$ là đồ thị với tập đỉnh $G/N$, trong đó mỗi $s \in S$ cho một cạnh từ $x$ đến $xs$ với mỗi $x$. Vậy mỗi đỉnh có $2|S|$ cạnh, kể cả khi một số phần tử sinh trở nên bằng nhau trong $G/N$.

::: theorem thm:kazh-margulis (Margulis)
Cho $(S, \varepsilon)$ là một cặp Kazhdan của $G$. Với mỗi nhóm con chuẩn tắc $N \neq G$ có chỉ số hữu hạn,
$$ \lambda_1(\Gamma(G/N)) \geq \frac{\varepsilon^2}{2|S|} . $$ {#eq:kazh-margulis}
Vậy giả sử $G$ có các nhóm con chuẩn tắc $N_1, N_2, \dots$ có chỉ số hữu hạn và chỉ số này tiến ra vô cùng. Khi đó các đồ thị $\Gamma(G/N_i)$ tạo thành một họ đồ thị giãn nở.
:::

::: proof
Tập $S$ sinh ra $G$ theo @thm:kazh-generated, nên đồ thị liên thông. Cho $G$ tác động lên các hàm $f \colon G/N \to \mathbb{C}$ có tổng $0$ bởi $(\rho(g)f)(x) = f(xg)$. Một hàm bất động là hằng, nên nó là $0$. Do đó với mỗi $f$, có một $s_0 \in S$ với $\|\rho(s_0)f - f\| \geq \varepsilon\|f\|$. Toán tử $A$ là trung bình cộng của $2|S|$ toán tử $\rho(s)$ và $\rho(s^{-1})$ với $s \in S$. Như trong @eq:grow-energy,
$$ \langle (1 - A)f, f \rangle = \frac{1}{4|S|} \sum_{s \in S} \big( \|\rho(s)f - f\|^2 + \|\rho(s^{-1})f - f\|^2 \big) \geq \frac{2\varepsilon^2}{4|S|}\|f\|^2 , $$
vì $s_0$ và $s_0^{-1}$ dịch chuyển $f$ những khoảng bằng nhau.
:::

::: example ex:kazh-sl3-gaps (Các nhóm SL(3, Z/p))
Phép rút gọn theo modulo một số nguyên tố $p$ đưa $SL(3, \mathbb{Z})$ lên $SL(3, \mathbb{Z}/p)$, vì các ma trận sơ cấp cũng sinh ra nhóm này. Cấp của nó là $p^3(p^3 - 1)(p^2 - 1)$. Với sáu ma trận sơ cấp, mỗi đỉnh có $12$ cạnh. Với $p = 2$, mỗi $e_{ij}$ là nghịch đảo của chính nó, và các cạnh của nó là cạnh kép. Các khe phổ được tính bằng một chương trình, và bên cạnh chúng là khe phổ của các chu trình có cùng số đỉnh (@fig:kazh-gaps).

| $p$ | số đỉnh | khe phổ của $SL(3, \mathbb{Z}/p)$ | khe phổ của chu trình |
|---|---|---|---|
| $2$ | $168$ | 0.264 | $7.0 \cdot 10^{-4}$ |
| $3$ | $5616$ | 0.226 | $6.3 \cdot 10^{-7}$ |
| $5$ | $372000$ | 0.147 | $1.4 \cdot 10^{-10}$ |
| $7$ | $5630688$ | 0.123 | $6.2 \cdot 10^{-13}$ |

Cận @eq:kazh-margulis với $\varepsilon = \frac{1}{480}$ chỉ là $3.6 \cdot 10^{-7}$, nhưng nó đúng với mọi $p$. Chứng minh bằng máy tính trong [@kalubanowak2018] cho $0.0450$ với mọi thương hữu hạn của $SL(3, \mathbb{Z})$.
:::

::: figure fig:kazh-gaps {fig=g17-kazh-gaps width=0.85}
Khe phổ theo số đỉnh, cả hai theo thang lôgarit. Khe phổ của các chu trình giảm với hệ số góc $-2$. Khe phổ của các nhóm $SL(3, \mathbb{Z}/p)$ với $p = 2, 3, 5, 7$ vẫn nằm phía trên đường nét đứt ở độ cao $0.0450$.
:::

::: algorithm alg:kazh-gap (Khe phổ của một đồ thị Cayley)
Đầu vào: một nhóm hữu hạn với một danh sách các phần tử sinh có chứa các nghịch đảo, và một dung sai $\tau$. Đầu ra: một xấp xỉ của $\lambda_1$ từ phía trên.

1. Tìm mọi phần tử, bắt đầu từ $1$, bằng cách nhân với các phần tử sinh, và lưu danh sách các đỉnh kề của mỗi phần tử.
2. Bắt đầu với một hàm $f$ có các giá trị ngẫu nhiên. Trừ đi trung bình cộng của nó và chia nó cho chuẩn của nó.
3. Tính $Af$ và năng lượng $E = \langle f, (1 - A)f \rangle$. Nếu ở bước vừa rồi $E$ giảm ít hơn $\tau$, trả về $E$.
4. Thay $f$ bằng $\frac12(f + Af)$, chuẩn hóa nó như ở bước 2, và đi đến bước 3.
:::

Mọi trị riêng của $\frac12(1 + A)$ nằm trong $[0, 1]$. Trên các hàm có tổng $0$, trị riêng lớn nhất là $1 - \frac12\lambda_1$, và các vectơ riêng của nó dần chiếm ưu thế. Ta luôn có $E \geq \lambda_1$, nên đầu ra không bao giờ quá nhỏ, trừ sai số làm tròn.

```go file=examples/G17/property_t/gap.go region=gap
// Gap returns the least positive eigenvalue of 1 - A for a connected regular
// graph with a symmetric list of neighbours. It iterates (1 + A)/2 on the
// functions with sum 0.
func Gap(next [][]int32, tolerance float64) float64 {
    n := len(next)
    f, h := make([]float64, n), make([]float64, n)
    x := uint64(1)
    for i := range f { // a start with no symmetry
        x = x*6364136223846793005 + 1442695040888963407
        f[i] = float64(x>>40) / (1 << 24)
    }
    for old := math.Inf(1); ; {
        normalize(f)
        energy := 0.0
        for i, row := range next {
            mean := 0.0
            for _, j := range row {
                mean += f[j]
            }
            mean /= float64(len(row))
            energy += f[i] * (f[i] - mean)
            h[i] = (f[i] + mean) / 2
        }
        if old-energy < tolerance {
            return energy
        }
        old = energy
        f, h = h, f
    }
}
```

::: check chk:kazh-expanders
1. Với những $n$ nào thì khe phổ của chu trình có $n$ đỉnh nhỏ hơn $\frac{1}{100}$?
2. Một đồ thị có $4$ cạnh tại mỗi đỉnh có $1000$ đỉnh và khe phổ $0.1$. Có ít nhất bao nhiêu cạnh đi ra khỏi một tập gồm $500$ đỉnh?
3. Nhóm $\mathbb{Z}$ có các thương hữu hạn $\mathbb{Z}/n$. Với chúng, ở chỗ nào chứng minh của @thm:kazh-margulis không còn đúng?
:::
