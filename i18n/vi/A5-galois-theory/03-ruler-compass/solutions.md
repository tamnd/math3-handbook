---
title: Lời giải
source: content/A5-galois-theory/03-ruler-compass/solutions.md
source_hash: "cbb1ba0f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcc-rules
1. Đường vuông góc với trục thực tại 1 cắt đường tròn tâm 1 đi qua 0 tại $1 + i$ và $1 - i$. Các đường tròn tâm 0 và tâm 1 bán kính 1 cắt nhau tại $\frac12 \pm \frac{\sqrt 3}{2}i$. Đường thẳng qua hai điểm này cắt trục thực tại $\frac12$.
2. Đường tròn tâm 0 đi qua $z$ và đường tròn tâm 1 đi qua $z$ cắt nhau tại $z$ và $\bar z$, vì cả hai đối xứng qua trục thực. Nếu $z = \bar z$ là số thực, thì $\bar z = z$ đã dựng được. Đường thẳng qua 0 và $z$ cắt đường tròn tâm 0 đi qua $z$ tại $z$ và $-z$.
3. Trừ hai phương trình cho $x^2 - (x - 2)^2 = 0$, tức là $4x - 4 = 0$. Dây cung chung là đường thẳng $x = 1$. Khi đó $y^2 = 3$, và hai đường tròn cắt nhau tại $1 + i\sqrt 3$ và $1 - i\sqrt 3$.
:::

::: answer chk:rcc-field
1. Với $i$: $a = 0$, $b = 1$, $r = 1$, nên $x = y = \frac{1}{\sqrt 2}$ và $\sqrt i = \frac{1 + i}{\sqrt 2}$. Với $-3 + 4i$: $r = 5$, nên $x = \sqrt{1} = 1$ và $y = \sqrt 4 = 2$. Thật vậy, $(1 + 2i)^2 = -3 + 4i$.
2. Đặt $y = x$ vào $x^2 + y^2 = 2$: khi đó $x^2 = 1$, và các giao điểm là $1 + i$ và $-1 - i$. Tọa độ của chúng nằm trong $\mathbb{Q}$, nên ở đây bước này có bậc 1.
3. $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt 2, \sqrt{1 + \sqrt 2})$. Mỗi bước ghép thêm căn bậc hai của một phần tử của trường bên dưới.
:::

::: answer chk:rcc-degree
1. $\sqrt[4]{3} = \sqrt{\sqrt 3}$ dựng được; nó có bậc 4, vì $x^4 - 3$ thỏa tiêu chuẩn Eisenstein tại 3. Số $\sqrt[5]{3}$ có bậc 5 theo Eisenstein, và 5 không phải là một lũy thừa của 2, nên nó không dựng được.
2. Một nghiệm hữu tỉ phải là một số nguyên chia hết 4. Các giá trị tại $1, -1, 2, -2, 4, -4$ là $2, 6, 6, 2, 56, -48$. Vậy đa thức bậc ba không có nghiệm hữu tỉ, nó bất khả quy, và nghiệm thực của nó có bậc 3. Nghiệm đó không dựng được.
3. Không. Theo @thm:rcc-wantzel, bậc của một số dựng được là một lũy thừa của 2, và 12 không phải.
:::

::: answer chk:rcc-trisect
1. Đặt $\theta = 40^\circ$. Khi đó $\cos 3\theta = \cos 120^\circ = -\frac12$, nên $4c^3 - 3c = -\frac12$ với $c = \cos 40^\circ$. Nhân với 2 và viết $x = 2c$: $x^3 - 3x + 1 = 0$.
2. Góc $45^\circ$ chia ba được, vì $\cos 15^\circ = \frac{\sqrt 6 + \sqrt 2}{4}$ dựng được. Góc $30^\circ$ không chia ba được bằng thước và compa. Nếu $10^\circ$ dựng được, thì góc gấp đôi của nó là $20^\circ$ cũng dựng được, trái với @prop:rcc-cos20.
3. $4 \cdot \frac{27}{64} - 3 \cdot \frac34 = \frac{27}{16} - \frac{36}{16} = -\frac{9}{16}$. Vậy $\cos\theta = \frac34$ là số hữu tỉ, và $\theta$ dựng được, với $e^{i\theta} = \frac34 + \frac{\sqrt 7}{4}i$.
:::

::: answer chk:rcc-circle
1. Một hình vuông có diện tích $\pi$ bằng hình tròn đơn vị có cạnh $s$ với $s^2 = \pi$. Nếu $s$ dựng được, thì $s \cdot s = \pi$ cũng dựng được, vì các số dựng được tạo thành một trường.
2. Không số nào dựng được. Nếu $\pi + \sqrt 2$ dựng được, thì $\pi = (\pi + \sqrt 2) - \sqrt 2$ cũng vậy. Nếu $\pi^2$ dựng được, nó là số đại số, và khi đó $\pi$ cũng vậy, vì nó là một nghiệm của $x^2 - \pi^2$.
3. Có. Mỗi số là một nghiệm của $ax^2 + bx + c$ với các số nguyên $a, b, c$. Có đếm được các đa thức như vậy, và mỗi đa thức có nhiều nhất hai nghiệm.
:::

::: answer chk:rcc-polygons
1. $12 = 2^2 \cdot 3$, $20 = 2^2 \cdot 5$ và $51 = 3 \cdot 17$ có dạng của @thm:rcc-polygon-necessary, và cả ba đa giác đều dựng được. Đa giác đều 14 cạnh thì không, vì $14 = 2 \cdot 7$ và 7 không phải là số nguyên tố Fermat.
2. $e^{2\pi i/9}$ có bậc $3 \cdot 2 = 6$, và $e^{2\pi i/25}$ có bậc $5 \cdot 4 = 20$.
3. Đặt $y = 2^2$. Khi đó $2^6 + 1 = y^3 + 1 = (y + 1)(y^2 - y + 1)$, nên $5$ chia hết $65 = 5 \cdot 13$. Với $y = 2^4$, cùng hằng đẳng thức đó cho $4097 = 17 \cdot 241$. Không số nào trong hai số này là số nguyên tố.
:::

::: answer chk:rcc-converse
1. Đạo hàm $4x^3 - 1$ có một không điểm thực, $x_0 = 4^{-1/3} \approx 0.63$. Vậy $f$ giảm cho tới $x_0$ và tăng sau đó, và $f(x_0) \approx -1.47 < 0$. Vì $f$ tiến tới $+\infty$ ở cả hai đầu, nó có đúng hai nghiệm thực.
2. Có. Xem như phương trình bậc hai theo $x^2$, các nghiệm là $x^2 = 2 \pm \sqrt 2$, nên $x = \pm\sqrt{2 \pm \sqrt 2}$. Các số này nằm trong một tháp gồm hai bước bậc hai.
3. Mọi số bậc 2 đều dựng được, theo công thức nghiệm. Không phải mọi số bậc 8 đều dựng được. Cho $\beta = \sqrt\alpha$ với $\alpha$ là nghiệm thực của @ex:rcc-quartic. Nếu $\beta$ dựng được, thì $\alpha = \beta^2$ cũng vậy. Và $\beta$ là một nghiệm của $x^8 - x^2 - 1$, một đa thức bất khả quy trên $\mathbb{Q}$.
:::

## Bài tập

::: solution exr:rcc-sqrt-2-sqrt-3
$\left(\frac{\sqrt 6 + \sqrt 2}{2}\right)^2 = \frac{6 + 2 + 2\sqrt{12}}{4} = \frac{8 + 4\sqrt 3}{4} = 2 + \sqrt 3$. Cả hai vế đều dương, nên chúng bằng nhau.

Để dựng, ta lấy $\sqrt 3$ là chiều cao của tam giác dựng trên đoạn thẳng từ $-1$ tới $1$ với các cạnh bằng 2. Cộng thêm 2 để được $2 + \sqrt 3$. Sau đó lấy căn bậc hai của nó bằng đường tròn trên một đường kính có độ dài $3 + \sqrt 3$, như trong @fig:rcc-square-root. Một tháp là $\mathbb{Q} \subset \mathbb{Q}(\sqrt 3) \subset \mathbb{Q}(\sqrt 3, \sqrt{2 + \sqrt 3})$. Theo đẳng thức trên, $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt 2, \sqrt 3)$ là một tháp khác.
:::

::: solution exr:rcc-which-polygons
Lục giác đều, thập giác đều và đa giác đều 15 cạnh dựng được, còn cửu giác đều và đa giác đều 18 cạnh thì không, vì 9 chia hết các số đó.

- Lục giác đều: chia đôi mỗi cung của tam giác đều.
- Thập giác đều: chia đôi mỗi cung của ngũ giác đều.
- Đa giác đều 15 cạnh: $\frac{2}{5} - \frac{1}{3} = \frac{1}{15}$. Vậy cung từ đỉnh thứ hai của ngũ giác đều trở về đỉnh thứ nhất của tam giác đều là một phần mười lăm của đường tròn.
:::

::: solution exr:rcc-cos-22
Theo công thức góc nhân đôi, $\cos^2 22.5^\circ = \frac{1 + \cos 45^\circ}{2} = \frac{2 + \sqrt 2}{4}$, và $\cos 22.5^\circ > 0$. Vậy $\cos 22.5^\circ = \frac12\sqrt{2 + \sqrt 2}$. Nó nằm trong tháp $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt 2, \sqrt{2 + \sqrt 2})$, nên góc này dựng được.

Với $c = \cos 22.5^\circ$, $(4c^2 - 2)^2 = 2$, nên $c$ là một nghiệm của $8x^4 - 8x^2 + 1$. Đặt $y = 2x$; khi đó $y^4 - 4y^2 + 2$ thỏa tiêu chuẩn Eisenstein tại 2. Vậy $c$ có bậc 4.
:::

::: solution exr:rcc-golden
Từ @prop:rcc-pentagon, $2\cos 72^\circ = \frac{\sqrt 5 - 1}{2}$. Vậy $1 + 2\cos 72^\circ = \frac{1 + \sqrt 5}{2} = \phi$. Khi đó $\phi^2 = \frac{6 + 2\sqrt 5}{4} = \frac{3 + \sqrt 5}{2} = \phi + 1$. Tháp là $\mathbb{Q} \subset \mathbb{Q}(\sqrt 5)$.
:::

::: solution exr:rcc-first-step
Đường thẳng là trục thực $y = 0$. Nó cắt đường tròn $x^2 + y^2 = 1$ tại $\pm 1$, và cắt đường tròn $(x - 1)^2 + y^2 = 1$ tại 0 và 2. Trừ hai phương trình đường tròn cho $2x - 1 = 0$, nên hai đường tròn cắt nhau tại $\frac12 \pm \frac{\sqrt 3}{2}i$. Các điểm mới là $-1$, $2$ và $\frac12 \pm \frac{\sqrt 3}{2}i$. Tọa độ của chúng nằm trong $\mathbb{Q}(\sqrt 3)$.

Với $F = \mathbb{Q}$, @prop:rcc-new-point-degree dự đoán $F(\sqrt d)$ với $d \in \mathbb{Q}$. Ở đây $d = 1$ với hai giao điểm đầu, cho các điểm hữu tỉ, và $d = 3$ với giao điểm thứ ba.
:::

::: solution exr:rcc-trisect-some
Góc $30^\circ$ dựng được, với $\cos 30^\circ = \frac{\sqrt 3}{2}$, và nó chia ba góc $90^\circ$. Góc $15^\circ$ là một nửa của $30^\circ$, và nó chia ba góc $45^\circ$. Nếu $\theta$ dựng được, thì chính $\theta$ chia ba góc $3\theta$.

Với $\cos\varphi = \frac{11}{16}$, đặt $c = \frac{a}{4}$ vào $4c^3 - 3c = \frac{11}{16}$. Nhân với 16 được $a^3 - 12a - 11 = 0$. Ở đây $a = -1$ là một nghiệm, và
$$ a^3 - 12a - 11 = (a + 1)(a^2 - a - 11) . $$
Vậy ba nghiệm $c$ là $-\frac14$ và $\frac{1 \pm 3\sqrt 5}{8}$, tất cả đều dựng được. Các nghiệm của $4c^3 - 3c = \cos\varphi$ là cosin của $\frac{\varphi}{3}$, $\frac{\varphi + 2\pi}{3}$ và $\frac{\varphi + 4\pi}{3}$. Về số, $\varphi \approx 46.57^\circ$, và $\cos(\varphi/3) = \frac{1 + 3\sqrt 5}{8} \approx 0.9635$. Vậy góc $\varphi/3$ dựng được, và $\varphi$ chia ba được.
:::

::: solution exr:rcc-nine-gon
Phần đầu là ý thứ nhất của mục tự kiểm tra trong @sec:rcc-trisect. Một nghiệm hữu tỉ của $x^3 - 3x + 1$ phải là $\pm 1$, và các giá trị tại đó là $-1$ và $3$. Vậy đa thức bậc ba này bất khả quy theo @thm:irrt-degree-three, và $2\cos 40^\circ$ có bậc 3.

Nếu cửu giác đều dựng được, thì $e^{2\pi i/9}$ dựng được, và phần thực $\cos 40^\circ$ của nó cũng vậy. Bậc 3 không phải là một lũy thừa của 2, nên điều này không thể xảy ra. @lem:rcc-prime-power cho cùng kết luận: $e^{2\pi i/9}$ có bậc $3 \cdot 2 = 6$, không phải là một lũy thừa của 2.
:::

::: solution exr:rcc-fourth-root
$\sqrt[4]{2} = \sqrt{\sqrt 2}$ nằm trong $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$, nên nó dựng được. $\sqrt[3]{2}$ thì không, theo @thm:rcc-cube.

Tổng $s = \sqrt[4]{2} + \sqrt[3]{2}$ không dựng được. Nếu nó dựng được, thì $s - \sqrt[4]{2} = \sqrt[3]{2}$ cũng dựng được, vì các số dựng được tạo thành một trường. Tích $\sqrt[3]{2}\cdot\sqrt[3]{4} = \sqrt[3]{8} = 2$ dựng được. Vậy tích hoặc tổng của các số không dựng được có thể dựng được.
:::

::: solution exr:rcc-cos-2pi-9
Theo @exr:rcc-nine-gon, $2\cos(2\pi/9)$ là một nghiệm của đa thức bậc ba bất khả quy $x^3 - 3x + 1$. Vậy $\cos(2\pi/9)$ có bậc 3. Theo @lem:rcc-prime-power, $\zeta = e^{2\pi i/9}$ có bậc 6.

Cho $c = \cos(2\pi/9)$. Khi đó $\zeta + \zeta^{-1} = 2c$, nên $\zeta$ là một nghiệm của $x^2 - 2cx + 1$ trên $\mathbb{Q}(c)$. Vì $\zeta$ không phải là số thực và $\mathbb{Q}(c) \subset \mathbb{R}$, đa thức bậc hai này bất khả quy trên $\mathbb{Q}(c)$. Vậy $[\mathbb{Q}(\zeta) : \mathbb{Q}(c)] = 2$, và theo công thức tháp, $6 = 2 \cdot 3$.
:::

::: solution exr:rcc-quartic-tower
Xem như phương trình bậc hai theo $\beta^2$, ta có $\beta^2 = 5 \pm 2\sqrt 6$. Vậy $\beta = \pm\sqrt{5 \pm 2\sqrt 6}$ nằm trong tháp $\mathbb{Q} \subset \mathbb{Q}(\sqrt 6) \subset \mathbb{Q}(\sqrt 6, \sqrt{5 + 2\sqrt 6})$, với dấu $+$. Với dấu $-$, dùng $\sqrt{5 - 2\sqrt 6}$ thay cho $\sqrt{5 + 2\sqrt 6}$.

Vì $(\sqrt 2 + \sqrt 3)^2 = 5 + 2\sqrt 6$, bốn nghiệm là $\pm\sqrt 2 \pm \sqrt 3$. Đỉnh của tháp là $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$, và trường ở giữa là $\mathbb{Q}(\sqrt 6)$. Tháp đi qua $\mathbb{Q}(\sqrt 2)$ hoặc $\mathbb{Q}(\sqrt 3)$ cũng tới cùng một đỉnh.
:::

::: solution exr:rcc-polygon-list
Một vòng lặp trên gói này làm được việc đó:

```text
for n := 3; n <= 300; n++ {
    if construct.PowerOfTwo(construct.Phi(n)) != construct.Constructible(n) {
        panic(n)
    }
}
```

Vòng lặp không bao giờ panic, và danh sách có 37 phần tử, đó chính là phép thử `TestPhiAgrees`:

- Tới 100: 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, 32, 34, 40, 48, 51, 60, 64, 68, 80, 85, 96.
- Từ 101 tới 300: 102, 120, 128, 136, 160, 170, 192, 204, 240, 255, 256, 257, 272.

Phần tử lẻ nhỏ nhất lớn hơn 100 là $255 = 3 \cdot 5 \cdot 17$. Phần tử lẻ kế tiếp là số nguyên tố 257.
:::

::: solution exr:rcc-lean-power-of-two
Nếu 3 chia hết $2^n$, thì 3 chia hết 2, vì 3 là số nguyên tố. Điều đó sai, và `omega` nhận ra điều này:

```lean
example (n : ℕ) : ¬ (3 ∣ 2 ^ n) := by
  intro h
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
  omega
```

Trong @thm:rcc-cube, sự kiện này cho thấy bậc 3 của $\sqrt[3]{2}$ không chia hết bất kỳ $2^n$ nào.
:::

::: solution exr:rcc-phi-power-two
Viết $n = 2^k \prod p^{a}$ lấy trên các số nguyên tố lẻ $p$ chia hết $n$, với $p^a$ chia hết đúng $n$. Khi đó
$$ \varphi(n) = \varphi(2^k)\prod p^{a - 1}(p - 1) , $$
và $\varphi(2^k)$ bằng 1 hoặc $2^{k-1}$.

Giả sử $\varphi(n)$ là một lũy thừa của 2. Khi đó mỗi nhân tử $p^{a-1}(p - 1)$ là một lũy thừa của 2. Số nguyên tố lẻ $p$ không thể chia hết nó, nên $a = 1$. Và $p - 1 = 2^m$, nên $p = 2^m + 1$. Theo phần 1 của @exr:rcc-fermat-form, $m$ là một lũy thừa của 2, và $p$ là một số nguyên tố Fermat.

Ngược lại, nếu $n = 2^k p_1 \cdots p_r$ với các số nguyên tố Fermat phân biệt, thì $\varphi(n) = \varphi(2^k)\prod(p_i - 1)$, một tích của các lũy thừa của 2.
:::

::: solution exr:rcc-trisect-criterion
1. Các chứng minh của @prop:rcc-new-point-degree và @thm:rcc-tower không hề dùng việc trường ở đáy là $\mathbb{Q}$. Thay $\mathbb{Q}$ bằng trường thực $F$ chứa tọa độ của các điểm xuất phát. Cùng lập luận đó cho thấy một điểm dựng được nằm trên một tháp mở rộng bậc hai thực của $F$. Ghép thêm $i$ cho một tháp trên $F(i)$. Ngược lại, mọi phần tử của một tháp như vậy dựng được từ 0, 1 và $e^{i\varphi}$, bằng cùng phép quy nạp.
2. Góc $\varphi$ chia ba được đúng khi $\cos(\varphi/3)$ dựng được từ các điểm xuất phát. Nó là một nghiệm của $g = 4x^3 - 3x - \cos\varphi \in F[x]$, theo @eq:rcc-triple. Nếu $g$ có một nghiệm trong $F$, thì $g$ là nhân tử tuyến tính đó nhân với một đa thức bậc hai, và cả ba nghiệm đều dựng được. Nếu $g$ không có nghiệm trong $F$, thì nó bất khả quy trên $F$, vì nó là đa thức bậc ba. Khi đó $\cos(\varphi/3)$ có bậc 3 trên $F$. Mọi phần tử của một tháp trên $F(i)$ có bậc trên $F$ chia hết $2^{n+1}$. Vậy $\cos(\varphi/3)$ không dựng được từ các điểm xuất phát.
:::

::: solution exr:rcc-fermat-form
1. Giả sử $m$ có một ước lẻ $q > 1$, và viết $m = jq$. Đặt $y = 2^j$. Vì $q$ lẻ, $y + 1$ chia hết $y^q + 1 = 2^m + 1$. Và $1 < y + 1 < 2^m + 1$, nên $2^m + 1$ không phải là số nguyên tố. Do đó $m$ không có ước lẻ nào lớn hơn 1, và nó là một lũy thừa của 2.
2. $5 \cdot 2^7 + 1 = 641$ và $5^4 + 2^4 = 625 + 16 = 641$. Vậy theo mod 641, $5 \cdot 2^7 \equiv -1$. Nâng lên lũy thừa bậc bốn, $5^4 \cdot 2^{28} \equiv 1$. Vì $5^4 \equiv -2^4$, điều này cho $-2^{32} \equiv 1$, nên 641 chia hết $2^{32} + 1$.
3. Cho $F_k = 2^{2^k} + 1$. Khi đó $F_0 F_1 \cdots F_{k-1} = F_k - 2$, bằng quy nạp: $(F_k - 2)F_k = (2^{2^k} - 1)(2^{2^k} + 1) = F_{k+1} - 2$. Vậy với $j < k$, một ước chung của $F_j$ và $F_k$ chia hết 2. Mọi $F_k$ đều lẻ, nên chúng nguyên tố cùng nhau.
:::

::: solution exr:rcc-countable
Một phép dựng là một danh sách hữu hạn các bước. Mỗi bước chỉ ra hai trong số hữu hạn điểm đã có, và một trong ba thao tác. Vậy chỉ có hữu hạn phép dựng có độ dài $m$, và tập các phép dựng là một hợp đếm được của các tập hữu hạn. Mỗi phép dựng tạo ra hữu hạn điểm. Vậy tập các số dựng được là đếm được. Vì $\mathbb{R}$ không đếm được, có một số thực không dựng được.

Cho $C$ là trường các số dựng được. Với mỗi $n$, số $\sqrt[2^n]{2}$ nằm trong $C$, bằng cách lấy căn bậc hai $n$ lần bắt đầu từ 2. Nó là một nghiệm của $x^{2^n} - 2$, một đa thức bất khả quy theo Eisenstein tại 2. Vậy $[C : \mathbb{Q}] \geq 2^n$ với mọi $n$, và $C$ không phải là một mở rộng hữu hạn. Mọi phần tử của $C$ nằm trong một tháp bậc $2^n$, một mở rộng hữu hạn, nên nó là số đại số.
:::

::: solution exr:rcc-wantzel
1. Cho chuỗi là $r_1, \dots, r_n$, với $r_j^2 = d_j$ được xây bằng các phép toán trường từ $r_1, \dots, r_{j-1}$. Đặt $K_j = \mathbb{Q}(r_1, \dots, r_j)$. Khi đó $d_j \in K_{j-1}$, và $[K_j : K_{j-1}]$ bằng 1 hoặc 2. Nghiệm nằm trong $K_n$, và $[K_n : \mathbb{Q}]$ chia hết $2^n$ theo công thức tháp. Bậc của phương trình bất khả quy của nghiệm là bậc của nghiệm trên $\mathbb{Q}$. Nó chia hết $[K_n : \mathbb{Q}]$, nên nó chia hết $2^n$.
2. $x^3 - 2$ không có nghiệm hữu tỉ, nên nó bất khả quy bậc 3, và 3 không chia hết $2^n$. Với $4x^3 - 3x - a$ và $a = \pm\frac{u}{16}$, đặt $y = 4x$. Khi đó $y^3 - 12y \mp u = 0$. Với $a = \pm\frac12, \pm\frac14, \pm\frac34$, giá trị $u$ là 8, 4 hoặc 12. Một nghiệm hữu tỉ phải là một số nguyên chia hết $u$, và thử từng số cho thấy không có nghiệm nào. Với $a = \frac{11}{16}$, $y = -1$ là một nghiệm, và với $a = -\frac{11}{16}$, $y = 1$ là một nghiệm. Đây là @exr:rcc-trisect-some.
3. Nếu $p$-giác đều dựng được, thì $e^{2\pi i/p}$ có bậc $p - 1$ là một lũy thừa của 2, theo @lem:rcc-prime-power. Nếu $p^2$-giác đều dựng được, thì $e^{2\pi i/p^2}$ có bậc $p(p - 1)$, chia hết cho số nguyên tố lẻ $p$. Đó không phải là một lũy thừa của 2.
:::

::: solution exr:rcc-gauss
1. Danh sách của @exr:rcc-polygon-list chính là danh sách của Gauss: mỗi phần tử là một lũy thừa của 2 nhân với các số nguyên tố phân biệt trong số 3, 5, 17 và 257.
2. Khẳng định của Gauss là $n$-giác đều chỉ dựng được với các $n$ này. Đó chính là phát biểu của @thm:rcc-polygon-necessary.
3. Cho $\eta_0 = \sum_{k \in S}\zeta^k$ và $\eta_1$ là tổng trên tám thặng dư khác không còn lại. Vì $1 + \zeta + \dots + \zeta^{16} = 0$, ta có $\eta_0 + \eta_1 = -1$. Tích $\eta_0\eta_1$ có 64 số hạng $\zeta^{s + t}$ với $s \in S$ và $t \notin S$. Vì $-1 = 16 \in S$, không bao giờ xảy ra $s + t \equiv 0$: khi đó $t = -s$ sẽ là một bình phương. Nhân với một bình phương $q$ biến các cặp có tổng $r$ thành các cặp có tổng $qr$. Với một số $m$ không phải bình phương, ánh xạ $(s, t) \mapsto (mt, ms)$ biến chúng thành các cặp có tổng $mr$. Vậy mỗi $r$ khác không là tổng của $64/16 = 4$ cặp, và $\eta_0\eta_1 = 4\eta_0 + 4\eta_1 = -4$. Do đó $\eta_0$ và $\eta_1$ là các nghiệm của $x^2 + x - 4$. Về số, $\eta_0 \approx 1.562$ và $\eta_1 \approx -2.562$, chính là $\frac{-1 \pm \sqrt{17}}{2}$.
:::
