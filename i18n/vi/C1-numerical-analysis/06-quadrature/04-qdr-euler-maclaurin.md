---
title: Các công thức ghép và công thức Euler-Maclaurin
source: content/C1-numerical-analysis/06-quadrature/04-qdr-euler-maclaurin.md
source_hash: "c6a48cf3"
translator: agent
reviewed_by: ""
---

Công thức hình thang ghép $T_n$ của N1 có sai số $c_1 h^{2} + O(h^{4})$ (@prop:num-trapezoid-expansion), và phương pháp Romberg giả thiết rằng sai số tiếp tục như $c_1 h^{2} + c_2 h^{4} + c_3 h^{6} + \cdots$. Chương 5 tìm thấy thái cực ngược lại: với một hàm giải tích tuần hoàn trên một chu kỳ đầy đủ, sai số của cùng công thức đó giảm theo cấp số nhân (@prop:tgi-trapezoid-periodic). Cả hai sự kiện đến từ một công thức, do L. Euler và C. Maclaurin tìm ra trong các thập niên 1730 và 1740. Nó cần một họ đa thức.

## Các đa thức Bernoulli

::: definition def:qdr-bernoulli (Các đa thức và số Bernoulli)
Các **đa thức Bernoulli** $B_0, B_1, B_2, \dots$ được định nghĩa bởi $B_0(x) = 1$ và, với $k \ge 1$,
$$ B_k'(x) = k \, B_{k - 1}(x) , \qquad \int_0^1 B_k(x) \, dx = 0 . $$
Các **số Bernoulli** là $B_k = B_k(0)$.
:::

::: lean def:qdr-bernoulli
:::

Điều kiện thứ nhất xác định $B_k$ sai khác một hằng số, và điều kiện thứ hai xác định hằng số đó. Bắt đầu từ $B_0 = 1$:
$$ B_1(x) = x - \tfrac{1}{2} , \quad B_2(x) = x^{2} - x + \tfrac{1}{6} , \quad B_3(x) = x^{3} - \tfrac{3}{2} x^{2} + \tfrac{1}{2} x , \quad B_4(x) = x^{4} - 2x^{3} + x^{2} - \tfrac{1}{30} . $$
@fig:qdr-bernoulli vẽ chúng. Ba tính chất được dùng dưới đây.

1. $B_k(1) = B_k(0)$ với $k \ge 2$, vì $B_k(1) - B_k(0) = \int_0^1 B_k' = k \int_0^1 B_{k - 1} = 0$.
2. $B_k(1 - x) = (-1)^{k} B_k(x)$. Các đa thức $(-1)^{k} B_k(1 - x)$ thỏa mãn hai điều kiện của định nghĩa, nên chúng là các $B_k$.
3. $B_{2k + 1} = 0$ với $k \ge 1$. Theo tính chất 2 với $x = 0$, $B_{2k + 1}(1) = -B_{2k + 1}(0)$, và theo tính chất 1, hai giá trị này bằng nhau.

Bằng quy nạp từ định nghĩa, $B_k(x) = \sum_{j = 0}^{k} \binom{k}{j} B_j \, x^{k - j}$. Cùng với tính chất 1 tại $x = 1$, điều này cho hệ thức truy hồi
$$ \sum_{j = 0}^{k} \binom{k + 1}{j} B_j = 0 , \qquad k \ge 1 , $$ {#eq:qdr-bernoulli-recurrence}
hệ thức này tính ra $B_1 = -\frac{1}{2}, B_2 = \frac{1}{6}, B_4 = -\frac{1}{30}, B_6 = \frac{1}{42}, B_8 = -\frac{1}{30}, B_{10} = \frac{5}{66}, B_{12} = -\frac{691}{2730}$. Hàm Go chạy nó với các phân số chính xác:

```go file=examples/C1/quad/quad.go region=euler-maclaurin
B := make([]*big.Rat, m+1)
B[0] = big.NewRat(1, 1)
for k := 1; k <= m; k++ {
    s := new(big.Rat)
    for j := 0; j < k; j++ {
        c := new(big.Rat).SetInt(new(big.Int).Binomial(int64(k+1), int64(j)))
        s.Add(s, c.Mul(c, B[j]))
    }
    B[k] = s.Quo(s.Neg(s), big.NewRat(int64(k+1), 1)) // C(k+1, k) = k + 1
}
return B
```

::: figure fig:qdr-bernoulli {fig=c1-qdr-bernoulli width=0.85}
Các đa thức Bernoulli $B_1$ đến $B_4$ trên $[0, 1]$. $B_1$ và $B_3$ (nét đứt) lẻ đối với $x = \frac{1}{2}$, còn $B_2$ và $B_4$ (màu nhấn) chẵn, như tính chất 2 nói. Mỗi đa thức có tích phân 0 trên $[0, 1]$. Các đa thức chẵn nhận cùng giá trị $B_{2k}$ tại hai đầu, và $B_3$ bằng 0 tại hai đầu.
:::

## Công thức

::: theorem thm:qdr-euler-maclaurin (Công thức Euler-Maclaurin) {lean="none: Mathlib có các đa thức Bernoulli, nhưng không có công thức Euler-Maclaurin"}
Cho $f \in C^{2m}[a, b]$ với $m \ge 1$, cho $h = (b - a)/n$, và cho $\tilde{B}_{2m}$ là hàm tuần hoàn chu kỳ 1 bằng $B_{2m}$ trên $[0, 1)$. Khi đó
$$ T_n(f) - \int_a^b f = \sum_{k = 1}^{m} \frac{B_{2k}}{(2k)!} \, h^{2k} \bigl( f^{(2k - 1)}(b) - f^{(2k - 1)}(a) \bigr) + R_m , $$ {#eq:qdr-euler-maclaurin}
với
$$ R_m = -\frac{h^{2m}}{(2m)!} \int_a^b \tilde{B}_{2m}\Bigl( \frac{x - a}{h} \Bigr) f^{(2m)}(x) \, dx , \qquad \lvert R_m \rvert \le C_m \, (b - a) \, h^{2m} \max_{[a, b]} \lvert f^{(2m)} \rvert , $$
trong đó $C_m = \max_{[0, 1]} \lvert B_{2m} \rvert/(2m)!$.
:::

::: proof
Trước hết cho $g \in C^{2m}[0, 1]$, $n = 1$ và $h = 1$. Vì $B_1' = 1$ và $B_1(1) = -B_1(0) = \frac{1}{2}$, tích phân từng phần cho
$$ \int_0^1 g = \int_0^1 B_1' g = \frac{g(0) + g(1)}{2} - \int_0^1 B_1 g' . $$
Vậy sai số hình thang là $\int_0^1 B_1 g'$. Lấy tích phân từng phần lần nữa với $B_1 = B_2'/2$, rồi với $B_2/2 = B_3'/3!$, và cứ thế. Mỗi bước có dạng
$$ \int_0^1 \frac{B_{j}}{j!} g^{(j)} = \Bigl[ \frac{B_{j + 1}}{(j + 1)!} g^{(j)} \Bigr]_0^1 - \int_0^1 \frac{B_{j + 1}}{(j + 1)!} g^{(j + 1)} . $$
Theo tính chất 1, ngoặc vuông bằng $\frac{B_{j + 1}}{(j + 1)!} (g^{(j)}(1) - g^{(j)}(0))$, và theo tính chất 3, nó triệt tiêu khi $j + 1$ lẻ. Dấu của các bước đổi xen kẽ, nên các ngoặc vuông còn lại, những ngoặc có $j + 1$ chẵn, đều vào với dấu $+$. Sau $2m - 1$ bước,
$$ \frac{g(0) + g(1)}{2} - \int_0^1 g = \sum_{k = 1}^{m} \frac{B_{2k}}{(2k)!} \bigl( g^{(2k - 1)}(1) - g^{(2k - 1)}(0) \bigr) - \int_0^1 \frac{B_{2m}}{(2m)!} g^{(2m)} . $$
Bây giờ lấy đoạn con $[x_i, x_i + h]$ và $g(s) = f(x_i + sh)$, sao cho $g^{(j)}(s) = h^{j} f^{(j)}(x_i + sh)$. Nhân đẳng thức với $h$. Vế trái trở thành sai số hình thang trên đoạn con, các số hạng ngoặc vuông trở thành $\frac{B_{2k}}{(2k)!} h^{2k} (f^{(2k - 1)}(x_{i + 1}) - f^{(2k - 1)}(x_i))$, và tích phân cuối trở thành $\frac{h^{2m}}{(2m)!} \int_{x_i}^{x_{i + 1}} \tilde{B}_{2m}((x - a)/h) f^{(2m)}(x) \, dx$. Cộng trên $n$ đoạn con. Các số hạng ngoặc vuông triệt tiêu dần thành các giá trị tại $b$ và $a$, và các tích phân ghép lại thành $R_m$. Cận của $R_m$ suy ra từ $\lvert \tilde{B}_{2m} \rvert \le (2m)! \, C_m$.
:::

Đẳng thức @eq:qdr-euler-maclaurin là **công thức Euler-Maclaurin**. Với $m = 1$, số hạng đầu tiên là $\frac{B_2}{2} h^{2} (f'(b) - f'(a)) = \frac{h^{2}}{12} (f'(b) - f'(a))$, số hạng của @prop:num-trapezoid-expansion. Các số hạng tiếp theo là $-\frac{h^{4}}{720} (f'''(b) - f'''(a))$ và $\frac{h^{6}}{30240} (f^{(5)}(b) - f^{(5)}(a))$.

## Ba hệ quả

*Phương pháp Romberg.* @eq:qdr-euler-maclaurin cho thấy $T_n(f) = I + c_1 h^{2} + c_2 h^{4} + \dots + c_{m - 1} h^{2m - 2} + O(h^{2m})$ với các hằng số $c_k$ không phụ thuộc vào $h$. Đây là giả thiết đằng sau @alg:romberg: cột $j$ của bảng khử số hạng $c_j h^{2j}$. @fig:qdr-romberg cho thấy kết quả với $\int_0^1 e^{x} \, dx$. Mỗi cột giảm nhanh hơn cột trước, và góc của bảng đạt $2.2 \cdot 10^{-16}$ với 33 giá trị của $f$.

::: figure fig:qdr-romberg {fig=c1-qdr-romberg width=0.95}
Các sai số của bảng Romberg $R(k, j)$ với $\int_0^1 e^{x} \, dx$ theo hàng $k$, hàng này dùng $2^{k} + 1$ giá trị của $f$. Cột $j = 0$ là công thức hình thang, với sai số giảm 4 lần mỗi hàng; cột $j = 1$ (màu nhấn) là công thức Simpson, giảm 16 lần mỗi hàng. Cột $j$ giảm $4^{j + 1}$ lần mỗi hàng cho đến khi gặp mức làm tròn. Đoạn thẳng ngắn ở dưới cùng là cột 5.
:::

*Hiệu chỉnh đầu mút.* Nếu biết các đạo hàm cấp lẻ tại hai đầu thì có thể trừ đi các số hạng. Với $\int_0^1 e^{x}$ và $n = 8$, các sai số của $T_8$ trừ đi $m$ số hạng đầu là $2.2 \cdot 10^{-3}$, $5.8 \cdot 10^{-7}$, $2.2 \cdot 10^{-10}$ và $8.5 \cdot 10^{-14}$ với $m = 0, 1, 2, 3$. Hàm Go `TrapezoidCorrected` làm việc này. Thay các đạo hàm bằng các sai phân của các giá trị gần hai đầu cho các công thức Gregory cổ điển.

*Các hàm tuần hoàn.* Nếu $f$ trơn và tuần hoàn với chu kỳ $b - a$ thì mọi số hạng đầu mút triệt tiêu, và $\lvert T_n(f) - I \rvert \le C_m (b - a) h^{2m} \max \lvert f^{(2m)} \rvert$ với mọi $m$. Sai số giảm nhanh hơn mọi lũy thừa của $h$. Với $f$ giải tích, Chương 5 đã làm sắc điều này thành một tốc độ cấp số nhân. @fig:qdr-trapezoid-periodic so sánh $f(x) = e^{\cos x}$ trên chu kỳ đầy đủ $[0, 2\pi]$ và trên $[0, \frac{\pi}{2}]$. Trên chu kỳ đầy đủ, $n = 16$ cho $4.4 \cdot 10^{-15}$. Trên một phần tư chu kỳ, $f'(\frac{\pi}{2}) = -1 \ne f'(0) = 0$, số hạng đầu tiên của @eq:qdr-euler-maclaurin có mặt, và $n^{2}$ nhân với sai số tiến đến $\frac{1}{12} (\frac{\pi}{2})^{2} = 0.2056$.

::: figure fig:qdr-trapezoid-periodic {fig=c1-qdr-trapezoid-periodic width=0.95}
Sai số của công thức hình thang $T_n$ với $\int e^{\cos x} \, dx$ theo $n$. Trên chu kỳ đầy đủ $[0, 2\pi]$ (màu nhấn), sai số giảm theo cấp số nhân và đạt mức làm tròn tại $n = 14$. Trên $[0, \frac{\pi}{2}]$ (màu đen), các số hạng đầu mút không triệt tiêu và sai số chỉ giảm như $n^{-2}$, từ $1.3 \cdot 10^{-2}$ tại $n = 4$ đến $5.0 \cdot 10^{-5}$ tại $n = 64$.
:::

Nói chung, chuỗi không hội tụ khi $m \to \infty$, vì $B_{2k}/(2k)!$ hành xử như $\pm 2/(2\pi)^{2k}$ và $B_{2k}$ tăng nhanh hơn mọi lũy thừa. Công thức được dùng với một $m$ nhỏ cố định.

Một phản ví dụ: với $f(x) = \sqrt{x}$ trên $[0, 1]$, đạo hàm không bị chặn tại 0, định lý không áp dụng được ngay cả với $m = 1$, và không có khai triển theo các lũy thừa của $h^{2}$. Các sai số của $T_n$ giảm như $h^{3/2}$, từ $-2.3 \cdot 10^{-2}$ tại $n = 4$ đến $-5.0 \cdot 10^{-5}$ tại $n = 256$. Ở đây, phương pháp Romberg giả thiết một quy luật sai và được lợi rất ít.

::: pitfall pit:qdr-periodic-full-period
Sự hội tụ nhanh với các hàm tuần hoàn đòi hỏi khoảng phải gồm một số nguyên chu kỳ. Cùng hàm tuần hoàn trơn $f$ đó trên một phần của chu kỳ chỉ cho tốc độ $h^{2}$ của một hàm tổng quát, như các chấm đen của @fig:qdr-trapezoid-periodic cho thấy.
:::

::: check chk:qdr-euler-maclaurin
1. Tìm $B_3$ từ $B_2$ với hai điều kiện của @def:qdr-bernoulli.
2. Kiểm tra @eq:qdr-euler-maclaurin với $m = 1$ cho $f(x) = x^{2}$ trên $[0, 1]$ và $n = 1$, khi đó $R_1 = 0$.
3. Giải thích vì sao công thức hình thang với $n$ điểm lấy tích phân chính xác $\cos kx$ trên $[0, 2\pi]$ khi $k$ không là bội của $n$.
:::
