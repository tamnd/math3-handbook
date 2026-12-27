---
title: Đẳng thức Bézout
source: content/F1-proofs/08-integers/05-bezout.md
source_hash: "aa7b4ab5"
translator: agent
reviewed_by: ""
---

Một cửa hàng có một cái cân đĩa và hai loại quả cân, loại 5 gam và loại 3 gam, mỗi loại bao nhiêu cũng có. Cửa hàng có cân được 1 gam nghệ tây không? Đặt hai quả cân 5 gam lên một đĩa và ba quả cân 3 gam lên đĩa kia: hiệu là $2 \cdot 5 - 3 \cdot 3 = 1$ gam. Với các quả cân 4 gam và 6 gam thì không được: mọi tổng hay hiệu của các quả cân như vậy đều là số chẵn. Câu hỏi là: những số nguyên nào viết được dưới dạng $ax + by$ với các số nguyên $x$ và $y$, kể cả số âm? Câu trả lời là: đúng các bội của $\gcd(a, b)$. Mục này chứng minh điều đó và đưa ra một thuật toán tìm $x$ và $y$.

## Đẳng thức

::: theorem thm:bezout (Đẳng thức Bézout)
Cho $a$ và $b$ là các số nguyên không đồng thời bằng 0. Có các số nguyên $x$ và $y$ với
$$ ax + by = \gcd(a, b) . $$
Hơn nữa, $\gcd(a, b)$ là số nguyên dương nhỏ nhất có dạng $ax + by$ với $x, y \in \mathbb{Z}$.
:::

::: lean thm:bezout
:::

Phương trình $ax + by = \gcd(a, b)$ là **đẳng thức Bézout**, và $x$ và $y$ là các hệ số Bézout. Chẳng hạn, $\gcd(5, 3) = 1 = 5 \cdot 2 + 3 \cdot (-1)$, đó chính là phép cân nghệ tây, và $\gcd(30, 12) = 6 = 30 \cdot 1 + 12 \cdot (-2)$.

Chứng minh lại dùng nguyên lý sắp thứ tự tốt, như chứng minh của @thm:division-algorithm. Ta lấy tổ hợp nguyên dương nhỏ nhất của $a$ và $b$ và chỉ ra rằng nó là ước chung lớn nhất.

::: proof
Đặt $S = \{ax + by \mid x, y \in \mathbb{Z} \text{ và } ax + by \geq 1\}$, một tập các số tự nhiên. Tập này khác rỗng: với $x = a$ và $y = b$, ta được $a^2 + b^2 \geq 1$, vì $a$ và $b$ không đồng thời bằng 0. Theo @thm:well-ordering, $S$ có một phần tử nhỏ nhất $d = ax_0 + by_0$.

Thứ nhất, $d$ chia hết $a$. Ta chia: $a = qd + r$ với $0 \leq r < d$. Khi đó
$$ r = a - q(ax_0 + by_0) = a(1 - qx_0) + b(-qy_0) $$
là một tổ hợp nguyên của $a$ và $b$. Nếu $r \geq 1$ thì $r \in S$ và $r < d$, mâu thuẫn với cách chọn $d$. Vậy $r = 0$, và $d \mid a$. Tương tự, $d \mid b$. Vậy $d$ là một ước chung, và $d \leq \gcd(a, b)$.

Thứ hai, $g = \gcd(a, b)$ chia hết $a$ và $b$, nên nó chia hết $ax_0 + by_0 = d$, theo @prop:divides-rules, phần 3. Cả $g$ và $d$ đều dương, nên $g \leq d$ theo phần 4. Do đó $d = g$.
:::

Chứng minh cho thấy ước chung lớn nhất có dạng $ax + by$, nhưng nó không nói cách tìm $x$ và $y$. Ta sẽ làm điều đó ở dưới. Trước hết là một hệ quả: ước chung lớn nhất là lớn nhất không chỉ về độ lớn, mà còn theo quan hệ chia hết.

::: corollary cor:div-divides-gcd (Các ước chung chia hết ước chung lớn nhất)
Mỗi ước chung của $a$ và $b$ đều chia hết $\gcd(a, b)$.
:::

::: proof
Nếu $a = b = 0$ thì $\gcd(a, b) = 0$, và mỗi số nguyên đều chia hết 0. Trong trường hợp còn lại, viết $\gcd(a, b) = ax + by$. Một ước chung của $a$ và $b$ chia hết $ax + by$, theo @prop:divides-rules, phần 3.
:::

::: lean cor:div-divides-gcd
:::

## Thuật toán mở rộng

Để tìm $x$ và $y$, hãy chạy thuật toán Euclid và ghi lại mỗi số dư dưới dạng một tổ hợp nguyên của $a$ và $b$. Hai số đầu tiên là $a = a \cdot 1 + b \cdot 0$ và $b = a \cdot 0 + b \cdot 1$. Mỗi số dư mới là $r_{k+1} = r_{k-1} - q r_k$, nên các hệ số của nó bằng các hệ số của $r_{k-1}$ trừ đi $q$ lần các hệ số của $r_k$. Đây là **thuật toán Euclid mở rộng**. Sau đây là thuật toán với $a = 252$ và $b = 198$, hai số mà ta đã tìm ước chung lớn nhất ở @sec:gcd:

| số dư | thương | $x$ | $y$ | kiểm tra |
| --- | --- | --- | --- | --- |
| 252 | | 1 | 0 | $252 = 252 \cdot 1 + 198 \cdot 0$ |
| 198 | 1 | 0 | 1 | $198 = 252 \cdot 0 + 198 \cdot 1$ |
| 54 | 3 | 1 | $-1$ | $54 = 252 - 198$ |
| 36 | 1 | $-3$ | 4 | $36 = 198 - 3 \cdot 54$ |
| 18 | 2 | 4 | $-5$ | $18 = 54 - 36$ |
| 0 | | $-11$ | 14 | $0 = 36 - 2 \cdot 18$ |

Thương trong một hàng là thương của số dư ở hàng trước khi chia cho số dư ở hàng này, và nó cho ta hàng tiếp theo. Hàng của số dư khác 0 cuối cùng cho $18 = 252 \cdot 4 + 198 \cdot (-5)$. Kiểm tra: $1008 - 990 = 18$.

::: algorithm alg:extended-euclid (Thuật toán Euclid mở rộng)
1. cho $a, b \in \mathbb{N}$
2. đặt $(r_0, x_0, y_0) = (a, 1, 0)$ và $(r_1, x_1, y_1) = (b, 0, 1)$
3. trong khi $r_1 \neq 0$
4. | đặt $q$ bằng thương của $r_0$ khi chia cho $r_1$
5. | đặt $(r_0, x_0, y_0, r_1, x_1, y_1) = (r_1, x_1, y_1, r_0 - q r_1, x_0 - q x_1, y_0 - q y_1)$
6. trả về $(r_0, x_0, y_0)$
:::

::: lean alg:extended-euclid
:::

Các số $r_0$ và $r_1$ thay đổi như trong @alg:euclid, nên thuật toán dừng, và cuối cùng $r_0 = \gcd(a, b)$. Bất biến vòng lặp là $r_0 = a x_0 + b y_0$ và $r_1 = a x_1 + b y_1$. Nó đúng lúc bắt đầu, và một vòng giữ nguyên nó, vì
$$ r_0 - q r_1 = (a x_0 + b y_0) - q (a x_1 + b y_1) = a (x_0 - q x_1) + b (y_0 - q y_1) . $$
Vậy cuối cùng $\gcd(a, b) = a x_0 + b y_0$. Điều này chứng minh @thm:bezout lần thứ hai, với các số tự nhiên, bằng một phương pháp tính được $x$ và $y$. Cũng các dòng đó viết bằng Go:

```go file=examples/F1/euclid/euclid.go region=extended
// Invariant: r0 = a*x0 + b*y0 and r1 = a*x1 + b*y1.
r0, x0, y0 := a, int64(1), int64(0)
r1, x1, y1 := b, int64(0), int64(1)
for r1 != 0 {
    q := r0 / r1
    r0, r1 = r1, r0-q*r1
    x0, x1 = x1, x0-q*x1
    y0, y1 = y1, y0-q*y1
}
return r0, x0, y0
```

Các hệ số Bézout không duy nhất. Từ $18 = 252 \cdot 4 + 198 \cdot (-5)$ và $0 = 252 \cdot (-11) + 198 \cdot 14$, ta được $18 = 252 \cdot (4 - 11t) + 198 \cdot (-5 + 14t)$ với mỗi số nguyên $t$. @exr:div-all-solutions chỉ ra rằng đây là tất cả các hệ số Bézout.

## Những phương trình nào có nghiệm

::: proposition prop:div-linear-solvable (Nghiệm nguyên của một phương trình bậc nhất)
Cho $a$ và $b$ là các số nguyên không đồng thời bằng 0, và cho $c$ là một số nguyên. Phương trình $ax + by = c$ có nghiệm nguyên $x$ và $y$ khi và chỉ khi $\gcd(a, b) \mid c$.
:::

::: proof
Đặt $g = \gcd(a, b)$. Nếu $ax + by = c$ thì $g$ chia hết $c$, vì nó chia hết $a$ và $b$. Ngược lại, cho $c = gk$. Theo @thm:bezout, $g = ax_0 + by_0$. Khi đó $c = a(kx_0) + b(ky_0)$.
:::

::: lean prop:div-linear-solvable
:::

@fig:bezout-line biểu diễn các nghiệm thành các điểm. Phương trình $ax + by = c$ là một đường thẳng trong mặt phẳng, và một nghiệm nguyên là một điểm của đường thẳng có tọa độ nguyên. Đường thẳng $3x + 5y = 1$ đi qua các điểm như vậy, mỗi điểm cách điểm kế tiếp một bước $(5, -3)$. Đường thẳng $4x + 6y = 1$ không đi qua điểm nào như vậy, vì $\gcd(4, 6) = 2$ không chia hết 1.

::: figure fig:bezout-line {fig=f1-bezout-line width=1.0}
Các điểm nguyên trên đường thẳng. (a) Đường thẳng $3x + 5y = 1$ đi qua các điểm nguyên $(-3, 2)$, $(2, -1)$ và $(7, -4)$. (b) Đường thẳng $4x + 6y = 1$ đi giữa các điểm nguyên và không gặp điểm nào; đường nét đứt $4x + 6y = 2$ đi qua các điểm rỗng $(-1, 1)$ và $(2, -1)$.
:::

## Các số nguyên tố cùng nhau

::: definition def:coprime (Các số nguyên tố cùng nhau)
Hai số nguyên $a$ và $b$ là **nguyên tố cùng nhau**, hay nguyên tố với nhau, nếu $\gcd(a, b) = 1$.
:::

::: lean def:coprime
:::

Vậy 15 và 28 nguyên tố cùng nhau, còn 12 và 18 thì không. Hai số nguyên liên tiếp nguyên tố cùng nhau (@ex:div-consecutive), và hai số Fibonacci liên tiếp cũng vậy (@exr:div-fibonacci-coprime). Theo @thm:bezout và @prop:div-linear-solvable, $a$ và $b$ nguyên tố cùng nhau khi và chỉ khi $ax + by = 1$ có nghiệm nguyên. @fig:visible-points cho một hình ảnh: một điểm $(x, y)$ có tọa độ nguyên dương thỏa mãn $\gcd(x, y) = 1$ đúng khi không có điểm nguyên nào khác nằm trên đoạn thẳng từ gốc tọa độ đến nó.

::: figure fig:visible-points {fig=f1-visible-points width=0.5}
Các điểm nguyên $(x, y)$ với $1 \leq x, y \leq 12$. Các điểm tô đặc có $\gcd(x, y) = 1$, còn các điểm rỗng thì không. Tia đi qua $(6, 4)$ gặp $(3, 2)$ trước tiên; nhìn từ gốc tọa độ, $(3, 2)$ che khuất $(6, 4)$, $(9, 6)$ và $(12, 8)$.
:::

Bổ đề sau là ứng dụng chính của các số nguyên tố cùng nhau. Đó là công cụ mà Chương 9 cần để chứng minh tính duy nhất của phân tích thành thừa số nguyên tố.

::: lemma lem:div-coprime-divides (Giản ước một thừa số nguyên tố cùng nhau)
Cho $a$, $b$ và $c$ là các số nguyên với $a \mid bc$ và $\gcd(a, b) = 1$. Khi đó $a \mid c$.
:::

::: proof
Theo @thm:bezout, có $x$ và $y$ với $ax + by = 1$. Nhân với $c$: $c = acx + bcy$. Bây giờ $a$ chia hết $acx$, và $a$ chia hết $bcy$ vì $a \mid bc$. Vậy $a$ chia hết tổng của chúng, tức là $c$.
:::

::: lean lem:div-coprime-divides
:::

Điều này hoàn tất @ex:div-combination. Ta đã có $7 \mid 2(5n + 4)$, và $\gcd(7, 2) = 1$, nên $7 \mid 5n + 4$. Giả thiết $\gcd(a, b) = 1$ là cần thiết: $6 \mid 4 \cdot 3$, nhưng $6 \nmid 3$.

::: corollary cor:div-coprime-product (Các ước nguyên tố cùng nhau)
Nếu $a \mid c$, $b \mid c$ và $\gcd(a, b) = 1$ thì $ab \mid c$.
:::

::: proof
Viết $c = ak$. Khi đó $b \mid ak$ và $\gcd(b, a) = 1$, nên $b \mid k$ theo @lem:div-coprime-divides. Viết $k = bl$. Khi đó $c = abl$.
:::

::: lean cor:div-coprime-product
:::

Chẳng hạn, một số nguyên chia hết cho 3 và cho 4 thì chia hết cho 12. Hệ quả sai nếu thiếu giả thiết: 12 chia hết cho 4 và cho 6, nhưng không chia hết cho 24.

## Bội chung nhỏ nhất

::: definition def:lcm (Bội chung nhỏ nhất)
Cho $a$ và $b$ là các số nguyên. Một số nguyên $m$ với $a \mid m$ và $b \mid m$ là một **bội chung** của $a$ và $b$. Nếu $a$ và $b$ đều khác 0, thì **bội chung nhỏ nhất** $\operatorname{lcm}(a, b)$ là bội chung dương nhỏ nhất. Ta cũng đặt $\operatorname{lcm}(a, 0) = \operatorname{lcm}(0, b) = 0$.
:::

::: lean def:lcm
:::

Trong các bội chung dương của $a$ và $b$ có $\lvert ab \rvert$, nên theo nguyên lý sắp thứ tự tốt, có một bội chung dương nhỏ nhất. Chẳng hạn, các bội của 4 là $4, 8, 12, 16, 20, 24, \dots$ và các bội của 6 là $6, 12, 18, 24, \dots$, nên $\operatorname{lcm}(4, 6) = 12$. Bội chung nhỏ nhất là mẫu số chung mà bạn dùng khi cộng các phân số: $\frac14 + \frac16 = \frac{3}{12} + \frac{2}{12} = \frac{5}{12}$.

::: proposition prop:div-lcm-divides (Các bội chung là bội của bội chung nhỏ nhất)
Mỗi bội chung của $a$ và $b$ đều là một bội của $\operatorname{lcm}(a, b)$.
:::

::: proof
Nếu $a$ hoặc $b$ bằng 0, thì bội chung duy nhất là 0, và 0 là một bội của 0. Trong trường hợp còn lại, đặt $l = \operatorname{lcm}(a, b)$, cho $m$ là một bội chung, và chia: $m = ql + r$ với $0 \leq r < l$. Khi đó $r = m - ql$ là một bội chung, vì $a$ và $b$ chia hết cả $m$ và $l$. Nếu $r \geq 1$ thì nó là một bội chung dương nhỏ hơn $l$, điều này không thể xảy ra. Vậy $r = 0$, và $l \mid m$.
:::

::: lean prop:div-lcm-divides
:::

Ước chung lớn nhất và bội chung nhỏ nhất liên hệ với nhau qua một công thức.

::: proposition prop:gcd-times-lcm (Tích của ước chung lớn nhất và bội chung nhỏ nhất)
Với các số nguyên dương $a$ và $b$, $\gcd(a, b) \cdot \operatorname{lcm}(a, b) = ab$.
:::

::: proof
Đặt $d = \gcd(a, b)$, và viết $a = da'$ và $b = db'$. Từ $d = ax + by$, ta được $d = d(a'x + b'y)$, nên $a'x + b'y = 1$, và $a'$ và $b'$ nguyên tố cùng nhau. Đặt $L = da'b'$. Khi đó $L = ab' = a'b$ là một bội chung của $a$ và $b$.

Cho $m$ là một bội chung dương, $m = ak = da'k$. Vì $b = db'$ chia hết $m = da'k$, giản ước $d$ cho ta $b' \mid a'k$. Vì $\gcd(b', a') = 1$, @lem:div-coprime-divides cho $b' \mid k$, chẳng hạn $k = b't$ với $t \geq 1$. Khi đó $m = da'b't = Lt \geq L$. Vậy $L$ là bội chung dương nhỏ nhất: $L = \operatorname{lcm}(a, b)$. Cuối cùng $d \cdot L = da' \cdot db' = ab$.
:::

::: lean prop:gcd-times-lcm
:::

Với $a = 252$ và $b = 198$, công thức cho $\operatorname{lcm}(252, 198) = 252 \cdot 198 / 18 = 14 \cdot 198 = 2772$. Để tính một bội chung nhỏ nhất, hãy tính ước chung lớn nhất bằng thuật toán Euclid rồi chia; cách này không cần liệt kê các bội.

Ước chung lớn nhất và bội chung nhỏ nhất cũng là hai cận ở Chương 6. Hãy sắp thứ tự các ước dương của 60 theo quan hệ chia hết, như trong biểu đồ Hasse ở @fig:hasse-divisors-12. Trong @fig:divisor-lattice-60, các ước chung của 12 và 20 là các ước nằm dưới cả hai số, và theo @cor:div-divides-gcd, ước lớn nhất trong số đó theo thứ tự này là $\gcd(12, 20) = 4$. Các bội chung là các phần tử nằm trên cả hai số, và theo @prop:div-lcm-divides, phần tử nhỏ nhất trong số đó là $\operatorname{lcm}(12, 20) = 60$. Theo ngôn ngữ của Chương 6, bội chung nhỏ nhất là cận trên nhỏ nhất (@def:least-upper-bound) của $\{a, b\}$ theo quan hệ chia hết, và ước chung lớn nhất là cận dưới lớn nhất.

::: figure fig:divisor-lattice-60 {fig=f1-divisor-lattice-60 width=0.5}
Mười hai ước dương của 60, sắp thứ tự theo quan hệ chia hết: một đoạn thẳng nối $d$ với $pd$ khi $p$ là số nguyên tố. Các ước 12 và 20 được đánh dấu. Ước chung lớn nhất của chúng, 4, là ước cao nhất nằm dưới cả hai số, và bội chung nhỏ nhất của chúng, 60, là ước thấp nhất nằm trên cả hai số.
:::

::: pitfall pit:div-bezout-converse
Từ $ax + by = c$, bạn có thể kết luận rằng $\gcd(a, b)$ chia hết $c$, nhưng không thể kết luận $\gcd(a, b) = c$. Chẳng hạn, $3 \cdot 2 + 4 \cdot (-1) = 2$, nhưng $\gcd(3, 4) = 1$. Chiều ngược lại chỉ đúng khi $c = 1$: nếu $ax + by = 1$ thì $\gcd(a, b)$ chia hết 1, nên nó bằng 1. Để chứng minh $d = \gcd(a, b)$, hãy chỉ ra rằng $d$ là một ước chung và $d = ax + by$ với các số nguyên $x$ và $y$ nào đó.
:::

::: check chk:div-bezout
1. Hãy tìm các số nguyên $x$ và $y$ với $21x + 13y = 1$, bằng thuật toán mở rộng.
2. Phương trình $6x + 15y = 9$ có nghiệm nguyên không? Còn $6x + 15y = 10$ thì sao?
3. Hãy tính $\operatorname{lcm}(21, 6)$ bằng @prop:gcd-times-lcm.
4. Hãy chứng minh rằng nếu $\gcd(a, b) = 1$ thì $\gcd(a, a + b) = 1$.
:::
