---
title: Không giao hoán cũng không đối giao hoán
source: content/F14-monoidal-categories/04-hopf-algebras/07-hpfm-taft.md
source_hash: "c301c13a"
translator: agent
reviewed_by: ""
---

Các đại số nhóm là đối giao hoán, còn các hàm trên một nhóm là giao hoán. Trong cả hai trường hợp, $S \circ S = 1$ theo @thm:hpfm-antipode. Có đại số Hopf nào với $S \circ S \neq 1$ không? Một đại số như thế không thể giao hoán và cũng không thể đối giao hoán.

## Đại số của Taft

Cho $n \ge 2$, và giả sử trường $K$ chứa một căn nguyên thủy bậc $n$ của đơn vị $q$. Vậy $q^n = 1$ và $q^k \neq 1$ với $0 < k < n$. Ta tìm một đại số có một phần tử kiểu nhóm $g$ cấp $n$ và một phần tử $x$ với
$$ g^n = 1 , \qquad x^n = 0 , \qquad g x = q \, x g . $$ {#eq:hpfm-taft-relations}
Hệ thức thứ ba dời mỗi $g$ sang phải. Vậy mỗi từ theo $g$ và $x$ là một bội của một $x^i g^j$ nào đó, và
$$ (x^i g^j)(x^k g^l) = q^{jk} \, x^{i + k} g^{j + l} . $$ {#eq:hpfm-taft-product}

::: definition def:hpfm-taft (Đại số Taft)
**Đại số Taft** $H_{n, q}$ là không gian vectơ với cơ sở $x^i g^j$, trong đó $0 \le i < n$ và $j \in \mathbb{Z}/n$, và phép nhân @eq:hpfm-taft-product, trong đó $x^{i + k} = 0$ khi $i + k \ge n$. Với $n = 2$ và $q = -1$, nó là *đại số Sweedler*.
:::

Lũy thừa $q^{jk}$ được xác định với $j \in \mathbb{Z}/n$, vì $q^n = 1$. Phép nhân có tính kết hợp: cả hai cách nhân $x^i g^j$, $x^k g^l$ và $x^r g^s$ đều cho $q^{jk + jr + lr} x^{i + k + r} g^{j + l + s}$. Số chiều là $n^2$, và @eq:hpfm-taft-relations đúng. Nếu $a$ và $b$ trong một đại số $A$ thỏa mãn các hệ thức ấy thay cho $g$ và $x$, thì $x^i g^j \mapsto b^i a^j$ là một đồng cấu $H_{n, q} \to A$, vì @eq:hpfm-taft-product suy ra từ các hệ thức.

## Một phép đối nhân cho x

Giả sử $g$ có kiểu nhóm. Nếu $x$ là nguyên thủy, thì $\Delta(x)^n$ sẽ chứa số hạng $n \, x^{n - 1} \otimes x$. Số hạng này khác 0, vì một trường có căn nguyên thủy bậc $n$ của đơn vị thì có $n \neq 0$. Ta đặt $g$ vào một chỗ:
$$ \Delta(g) = g \otimes g , \qquad \Delta(x) = 1 \otimes x + x \otimes g . $$ {#eq:hpfm-taft-coproduct}
Có phải $\Delta(x)^n = 0$ không? Hai số hạng $A = 1 \otimes x$ và $B = x \otimes g$ không giao hoán với nhau. Chúng thỏa mãn $BA = x \otimes gx = q \, x \otimes xg = q AB$. Trong đặc số $p$, các hệ số nhị thức ở giữa của $(A + B)^p$ bằng 0. Ở đây một căn của đơn vị cũng làm được như thế.

::: lemma lem:hpfm-q-binomial (Định lý nhị thức tại một căn của đơn vị)
Cho $q$ là một căn nguyên thủy bậc $n$ của đơn vị, và cho $A$ và $B$ là các phần tử của một đại số trên $K$ sao cho $BA = q AB$. Khi đó $(A + B)^n = A^n + B^n$.
:::

::: proof
Khai triển $(A + B)^m$ thành $2^m$ từ. Để viết một từ thành một bội của $A^k B^{m - k}$, hãy dời mỗi $A$ sang trái, qua các chữ $B$ đứng trước nó. Mỗi lần đổi chỗ cho một nhân tử $q$. Vậy
$$ (A + B)^m = \sum_{k = 0}^m c(m, k) \, A^k B^{m - k} , $$
trong đó $c(m, k)$ là tổng của $q^r$ trên mọi từ có $k$ chữ $A$, và $r$ là số các cặp gồm một chữ $B$ và một chữ $A$ đứng sau nó.

Ta đếm các từ có $n + 1$ chữ, trong đó có $k$ chữ $A$, theo hai cách, với $1 \le k \le n$. Nếu chữ cuối là $A$, thì có $n + 1 - k$ chữ $B$ đứng trước nó. Nếu chữ cuối là $B$, thì nó không thuộc cặp nào. Nếu chữ đầu là $A$, thì nó không thuộc cặp nào, và nếu chữ đầu là $B$, thì có $k$ chữ $A$ đứng sau nó. Vậy
$$ q^{n + 1 - k} c(n, k - 1) + c(n, k) = c(n + 1, k) = c(n, k - 1) + q^k c(n, k) . $$
Do đó $(1 - q^k) \, c(n, k) = (1 - q^{n + 1 - k}) \, c(n, k - 1)$. Với $k = 1$, vế phải bằng 0, vì $q^n = 1$. Vậy $c(n, 1) = 0$. Với $k = 2, \dots, n - 1$, ta được $c(n, k) = 0$ từ $c(n, k - 1) = 0$, vì $1 - q^k \neq 0$. Chỉ còn lại $c(n, 0) = c(n, n) = 1$.
:::

::: theorem thm:hpfm-taft (Đại số của Taft)
Trên đại số $H_{n, q}$ có đúng một cấu trúc đại số Hopf thỏa mãn @eq:hpfm-taft-coproduct. Cấu trúc ấy có $\varepsilon(g) = 1$, $\varepsilon(x) = 0$, $S(g) = g^{-1}$ và $S(x) = -x g^{-1}$. Nó không giao hoán và cũng không đối giao hoán. Hơn nữa $S^2(x) = q x$, và $S$ có cấp $2n$.
:::

::: proof
Kế hoạch: định nghĩa $\Delta$, $\varepsilon$ và $S$ trên $g$ và $x$, kiểm tra @eq:hpfm-taft-relations cho các ảnh, rồi kiểm tra các tiên đề trên các phần tử sinh.

*Phép đối nhân.* Ta có $\Delta(g)^n = 1$, và $\Delta(x)^n = A^n + B^n = 1 \otimes x^n + x^n \otimes g^n = 0$ theo @lem:hpfm-q-binomial. Ngoài ra
$$ \Delta(g) \Delta(x) = g \otimes gx + gx \otimes g^2 = q \, (g \otimes xg + xg \otimes g^2) = q \, \Delta(x) \Delta(g) . $$
Vậy $\Delta$ mở rộng được thành một đồng cấu $H_{n, q} \to H_{n, q} \otimes H_{n, q}$. Các số $\varepsilon(g) = 1$ và $\varepsilon(x) = 0$ cũng thỏa mãn các hệ thức, nên $\varepsilon$ là một đồng cấu đến $K$.

*Các luật của một đối đại số.* Mọi ánh xạ trong @eq:hpfm-comonoid đều là đồng cấu, nên ta so sánh chúng trên $g$ và $x$. Với $g$, chúng đúng như trong @ex:hpfm-coalgebras. Với $x$, cả hai vế của luật đối kết hợp là
$$ 1 \otimes 1 \otimes x + 1 \otimes x \otimes g + x \otimes g \otimes g . $$
Các luật đối đơn vị là $1 \cdot x + 0 \cdot g = x$ và $1 \cdot 0 + x \cdot 1 = x$. Vậy $H_{n, q}$ là một song đại số.

*Ánh xạ đối cực.* Đặt $a = g^{-1}$ và $b = -x g^{-1}$. Ta muốn một ánh xạ tuyến tính $S$ đảo thứ tự các tích, với $S(g) = a$ và $S(x) = b$. Để có điều đó, $a$ và $b$ phải thỏa mãn các hệ thức với thứ tự của mọi tích đảo lại. Ta có $a^n = 1$. Theo @eq:hpfm-taft-product, lũy thừa $b^n$ là một bội của $x^n = 0$. Hệ thức thứ ba trở thành $b a = q \, a b$, và nó đúng: từ $g^{-1} x = q^{-1} x g^{-1}$ ta được $q \, a b = -q \, g^{-1} x g^{-1} = -x g^{-2} = b a$. Vậy $S$ tồn tại. Theo @lem:hpfm-generators, ta kiểm tra tiên đề trên các phần tử sinh. Với $g$, đó là $g^{-1} g = 1 = g g^{-1}$. Với $x$, ta được
$$ S(1) x + S(x) g = x - x g^{-1} g = 0 , \qquad 1 \cdot S(x) + x S(g) = -x g^{-1} + x g^{-1} = 0 . $$

*Tính duy nhất.* Một đồng cấu $\Delta$ được xác định bởi các giá trị của nó trên các phần tử sinh. Đối đơn vị được xác định bởi $\Delta$ (@exr:hpfm-counit), và $S$ được xác định theo @thm:hpfm-antipode.

*Các khẳng định cuối.* Vì $q \neq 1$, ta có $gx = q x g \neq xg$. Các phần tử $1 \otimes x$ và $x \otimes 1$ trong cơ sở của tích tensor cho thấy $1 \otimes x + x \otimes g$ không đối xứng. Tiếp theo,
$$ S^2(x) = -S(x g^{-1}) = -S(g^{-1}) S(x) = g x g^{-1} = q x , \qquad S^2(g) = g . $$
Ánh xạ $S^2$ bảo toàn tích, nên $S^{2k}(x^i g^j) = q^{ki} x^i g^j$. Đây là ánh xạ đồng nhất khi và chỉ khi $n$ chia hết $k$. Một lũy thừa lẻ của $S$ đưa $x$ đến một bội của $S(x) = -x g^{-1}$, và bội này không phải là $x$. Vậy cấp của $S$ là $2n$.
:::

::: example ex:hpfm-sweedler (Đại số Sweedler)
Cho $n = 2$ và $q = -1$, trong đặc số khác 2. Cơ sở là $1, g, x, gx$ với $g^2 = 1$, $x^2 = 0$ và $xg = -gx$. Chẳng hạn $x \cdot gx = -g x^2 = 0$ và $gx \cdot g = -g^2 x = -x$. @fig:hpfm-sweedler cho thấy mọi tích. Các phép đối nhân là
$$ \Delta(x) = 1 \otimes x + x \otimes g , \qquad \Delta(gx) = \Delta(g) \Delta(x) = g \otimes gx + gx \otimes 1 . $$
Ánh xạ đối cực là $S(x) = -xg = gx$ và $S(gx) = S(x) S(g) = gx \cdot g = -x$. Vậy $S$ chạy qua $x \mapsto gx \mapsto -x \mapsto -gx \mapsto x$, một chu trình độ dài 4.
:::

::: figure fig:hpfm-sweedler {fig=f14-hpfm-sweedler width=0.95}
Đại số Sweedler. Bên trái: bảng nhân, với hàng là nhân tử thứ nhất. Bảng không đối xứng, vì $gx = -xg$: các tích được tô màu thay đổi nếu hai nhân tử đổi chỗ. Bên phải: ánh xạ đối cực là một phép quay cấp 4 trên mặt phẳng của $x$ và $gx$.
:::

Chương trình Go trong `examples/F14/hopf` lưu một đại số như thế bằng các bảng của nó. Nó kiểm tra mọi tiên đề trên cơ sở và đếm cấp của $S$.

```go file=examples/F14/hopf/hopf.go region=taft
at := func(i, j int) int { return i*n + j%n } // the place of x^i g^j
h.One[at(0, 0)] = 1
for i := range n {
    for j := range n {
        for k := range n - i { // (x^i g^j)(x^k g^l) = q^(jk) x^(i+k) g^(j+l)
            for l := range n {
                h.Mul[at(i, j)][at(k, l)][at(i+k, j+l)] = power(q, j*k, p)
            }
        }
    }
}
g, x := h.basis(at(0, 1)), h.basis(at(1, 0))
h.extend(at, n,
    h.Tensor(g, g), h.sum(h.Tensor(h.One, x), h.Tensor(x, g)), // Δ(g), Δ(x)
    h.basis(at(0, n-1)), h.scale(p-1, h.basis(at(1, n-1)))) // S(g), S(x)
```

::: check chk:hpfm-taft
1. Tính $c(2, 1)$ và $c(3, 1)$ trong chứng minh của @lem:hpfm-q-binomial với $q$ bất kỳ. Khi nào chúng bằng 0?
2. Tìm $\Delta(x^2)$ trong $H_{3, q}$.
3. Vì sao không có đại số Taft $H_{2, q}$ trong đặc số 2?
:::
