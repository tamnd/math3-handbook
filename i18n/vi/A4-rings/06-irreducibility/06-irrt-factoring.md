---
title: Phân tích trong thực hành
source: content/A4-rings/06-irreducibility/06-irrt-factoring.md
source_hash: "d97b4bb4"
translator: agent
reviewed_by: ""
---

Các phép kiểm tra cho đến giờ trả lời một câu hỏi: $f$ có bất khả quy không? Một hệ đại số máy tính còn phải tìm các nhân tử khi chúng tồn tại. Mục này mô tả cách nó làm điều đó, trước hết trên $\mathbb{F}_p$ và sau đó trên $\mathbb{Z}$. Ta chứng minh các bước chính và phác thảo phần còn lại.

## Trên một trường hữu hạn

Phương pháp đơn giản nhất mở rộng @alg:irrt-finite-field. Lần lượt thử các đa thức monic $g$ bậc $1, 2, \dots$, và chia $f$ cho $g$ nhiều lần nhất có thể. Một nhân tử tìm được theo cách này là bất khả quy, vì các nhân tử của chính nó có bậc nhỏ hơn và đã được chia ra trước đó. Phép tìm kiếm dừng khi bậc của phần còn lại nhỏ hơn hai lần bậc hiện tại, và khi đó phần còn lại bất khả quy. Hàm `FactorFp` của gói làm việc theo cách này, và các bài kiểm thử của nó kiểm tra rằng tích các nhân tử cho lại $f$ với nhiều đa thức ngẫu nhiên trên $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ và $\mathbb{F}_7$. Chẳng hạn,
$$ x^5 + x + 1 = (x^2 + x + 1)(x^3 + x^2 + 1) \quad \text{trên } \mathbb{F}_2 . $$

Chi phí tăng như $p^{n/2}$, quá chậm khi $p$ hoặc $n$ lớn. Ba bước tốt hơn đến từ @prop:irrt-frobenius-product.

1. *Nhân tử lặp.* Theo @lem:irrt-squarefree, một nhân tử bình phương của $f$ chia hết $\gcd(f, Df)$. Vậy một $\gcd(f, Df)$ khác hằng là một nhân tử thực sự của $f$, trừ khi $Df = 0$. Trong trường hợp $Df = 0$, chỉ các lũy thừa $x^{pk}$ xuất hiện trong $f$, và $f = h^p$ với một $h$ nào đó nhờ ánh xạ Frobenius. Dù thế nào bài toán cũng quy về một đa thức không có nhân tử bình phương.
2. *Các bậc phân biệt.* Với một $f$ không có nhân tử bình phương, ước chung lớn nhất của $f$ và $x^{p^d} - x$ là tích các nhân tử bất khả quy của $f$ có bậc chia hết $d$. Lần lượt lấy $d = 1, 2, 3, \dots$, và chia ra các nhân tử đã tìm được, sẽ sắp xếp các nhân tử theo bậc của chúng. Lũy thừa $x^{p^d}$ được tính modulo $f$ bằng bình phương liên tiếp, nên các hệ số của nó không bao giờ trở nên lớn.
3. *Các bậc bằng nhau.* Một tích của nhiều nhân tử bất khả quy cùng bậc cần thêm một bước, chẳng hạn phương pháp Berlekamp dưới đây.

Bước thứ hai cho phép kiểm tra của Ben-Or mà hàm `IsIrreducible` của gói `fpoly` sử dụng. Một đa thức $f$ bậc $n$ trên $\mathbb{F}_p$ bất khả quy khi và chỉ khi $\gcd(f, x^{p^d} - x) = 1$ với $d = 1, \dots, \lfloor n/2 \rfloor$. Thật vậy, một $f$ khả quy có một nhân tử bất khả quy với bậc $d \leq n/2$ nào đó, và nhân tử đó chia hết $x^{p^d} - x$. Ngược lại, các nhân tử bất khả quy của $x^{p^d} - x$ có bậc không quá $d < n$, nên chúng không chia hết một $f$ bất khả quy bậc $n$.

## Phương pháp Berlekamp

Năm 1967 Berlekamp phát hiện rằng đại số tuyến tính có thể tách một đa thức không có nhân tử bình phương [@berlekamp1967]. Cho $f$ monic, không có nhân tử bình phương, bậc $n$, với $r$ nhân tử bất khả quy $g_1, \dots, g_r$. Cho $A = \mathbb{F}_p[x]/(f)$, một không gian vectơ trên $\mathbb{F}_p$ với cơ sở $1, x, \dots, x^{n-1}$. Ánh xạ Frobenius $\beta \mapsto \beta^p$ của $A$ có tính cộng tính, và nó giữ cố định các phần tử của $\mathbb{F}_p$, nên nó là một ánh xạ tuyến tính $Q$. Cho $B$ là hạt nhân của $Q - I$, tập các $\beta$ với $\beta^p = \beta$.

Định lý phần dư Trung Hoa ở Chương 7 chỉ ra rằng $A$ đẳng cấu với tích các trường $K_i = \mathbb{F}_p[x]/(g_i)$. Trong một trường $K_i$, các nghiệm của $\beta^p = \beta$ là các nghiệm của $x^p - x$. Đó là $p$ phần tử của $\mathbb{F}_p$, theo định lý nhỏ Fermat, và không có nghiệm nào khác, theo @thm:pring-roots. Vậy $B$ tương ứng với các bộ $(c_1, \dots, c_r)$ với mỗi $c_i$ trong $\mathbb{F}_p$, và
$$ \dim B = r , $$
số nhân tử bất khả quy của $f$. Phép khử Gauss trên ma trận của $Q - I$ tính ra $B$. Nếu $\dim B = 1$, thì $f$ bất khả quy. Ngược lại, lấy $h$ trong $B$ không phải hằng số. Khi đó $h \equiv c_i$ modulo $g_i$ với các hằng số $c_i$ không bằng nhau hết, và
$$ f = \prod_{c \in \mathbb{F}_p} \gcd(f, h - c) $$
tách $f$ thành ít nhất hai nhân tử khác hằng, vì $\gcd(f, h - c)$ là tích các $g_i$ với $c_i = c$.

::: example ex:irrt-berlekamp (Một trường hợp nhỏ của phương pháp Berlekamp)
Cho $f = x^3 + x + 2$ trên $\mathbb{F}_5$. Modulo $f$ ta tính được $x^5 \equiv 3x^2 + x + 2$ và $x^{10} \equiv 4x^2 + 2$. Vậy $Q$ biến $1, x, x^2$ thành $1$, $2 + x + 3x^2$ và $2 + 4x^2$. Hạt nhân của $Q - I$ gồm các $a_0 + a_1 x + a_2 x^2$ với $a_1 + a_2 = 0$, nên $\dim B = 2$, và $f$ có hai nhân tử bất khả quy. Lấy $h = x - x^2$. Khi đó $\gcd(f, h - 3) = x + 1$ và $\gcd(f, h - 2) = x^2 - x + 2$, như trong @ex:irrt-cubics-f5.
:::

Chi phí của phương pháp Berlekamp tăng như một lũy thừa của $n$ nhân với $p$. Các phương pháp về sau thay thừa số $p$ bằng một lũy thừa của $\log p$, dùng các phần tử ngẫu nhiên của $B$. Chi tiết có trong Knuth [@knuth1997] và trong Lidl và Niederreiter [@lidl1997].

## Trên các số nguyên

Một nhân tử của $f$ trên $\mathbb{Z}$ có các hệ số bị chặn, nên chỉ có hữu hạn ứng viên. Cận đến từ các nghiệm phức.

::: proposition prop:irrt-factor-bound (Một cận cho các hệ số của một nhân tử)
Cho $f = a_n x^n + \dots + a_0$ trong $\mathbb{Z}[x]$ có bậc $n \geq 1$, và đặt
$$ B = 1 + \max_{i < n} \frac{\lvert a_i \rvert}{\lvert a_n \rvert} . $$

1. Mọi nghiệm phức $z$ của $f$ có $\lvert z \rvert < B$.
2. Nếu $g = b_k x^k + \dots + b_0$ trong $\mathbb{Z}[x]$ chia hết $f$, thì $\lvert b_j \rvert \leq \lvert b_k \rvert \binom{k}{j} B^{k - j}$ với mọi $j$, và $\lvert b_k \rvert \leq \lvert a_n \rvert$.
:::

::: proof
1. Cho $M = \max_{i < n} \lvert a_i \rvert$. Nếu $M = 0$, nghiệm duy nhất là $0$, và $B = 1$. Cho $M > 0$ và $\lvert z \rvert \geq B$. Khi đó $\lvert z \rvert > 1$, và
$$ \Big\lvert \sum_{i < n} a_i z^i \Big\rvert \leq M \sum_{i < n} \lvert z \rvert^i = M \frac{\lvert z \rvert^n - 1}{\lvert z \rvert - 1} < \frac{M}{\lvert z \rvert - 1} \lvert z \rvert^n \leq \lvert a_n \rvert \lvert z \rvert^n , $$
vì $\lvert z \rvert - 1 \geq B - 1 = M / \lvert a_n \rvert$. Vậy $a_n z^n$ không thể triệt tiêu các số hạng còn lại, và $f(z) \neq 0$.
2. Hệ số cao nhất $b_k$ chia hết $a_n$, nên $\lvert b_k \rvert \leq \lvert a_n \rvert$. Theo định lý cơ bản của đại số, $g = b_k (x - z_1) \cdots (x - z_k)$ trên $\mathbb{C}$, và mỗi $z_i$ là một nghiệm của $f$, nên $\lvert z_i \rvert < B$. Khai triển ra, $b_j = \pm b_k e_{k-j}$, trong đó $e_m$ là tổng các tích của $m$ nghiệm. Nó có $\binom{k}{m}$ số hạng, mỗi số hạng có giá trị tuyệt đối nhỏ hơn $B^m$. Vậy $\lvert b_j \rvert \leq \lvert b_k \rvert \binom{k}{k-j} B^{k-j}$, và $\binom{k}{k-j} = \binom{k}{j}$.
:::

Với $x^4 + 4$ ta có $B = 5$, và một nhân tử bậc hai monic có $\lvert b_1 \rvert \leq 2 \cdot 5 = 10$ và $\lvert b_0 \rvert \leq 25$. Các nhân tử thực sự $x^2 \pm 2x + 2$ nằm sâu bên trong các cận này. @fig:irrt-factor-bound cho thấy một ví dụ lớn hơn. Cận này thô, và người ta biết những cận chặt hơn [@knuth1997], nhưng bất kỳ cận hữu hạn nào cũng làm phép tìm kiếm trở nên hữu hạn.

::: figure fig:irrt-factor-bound {fig=a4-irrt-factor-bound width=0.9}
Cận của @prop:irrt-factor-bound cho $f = x^6 + x^5 - 3x^4 + x^3 + x^2 - 9x + 3 = (x^3 - 3x + 1)(x^3 + x^2 + 3)$, trong đó $B = 10$. Trái: các nghiệm phức của $f$ trong mặt phẳng, tất cả nằm trong đường tròn bán kính $B$. Chúng nằm trong đường tròn nét đứt bán kính 1.9. Phải: với một nhân tử monic bậc 3, cận $\binom{3}{j} 10^{3-j}$ cho hệ số của $x^j$, vẽ thành các cột cao trên thang logarit, bên cạnh các hệ số $1, 3, 0, 1$ của nhân tử $x^3 - 3x + 1$, vẽ thành các cột thấp.
:::

Một phép tìm kiếm qua mọi đa thức nguyên nằm trong cận vẫn còn quá chậm. Năm 1969 Zassenhaus đưa ra kế hoạch mà các hệ thống ngày nay dùng [@zassenhaus1969]:

1. làm cho $f$ nguyên bản và không có nhân tử bình phương;
2. chọn một số nguyên tố $p$ không chia hết hệ số cao nhất, sao cho $\overline{f}$ không có nhân tử bình phương, và phân tích $\overline{f}$ trên $\mathbb{F}_p$;
3. nâng các nhân tử modulo $p$ thành các nhân tử modulo $p^k$, trong đó $p^k$ lớn hơn hai lần cận của @prop:irrt-factor-bound; bước này là bổ đề Hensel, một dạng của phương pháp Newton;
4. với mỗi tập các nhân tử đã nâng, nhân chúng lại, lấy các hệ số modulo $p^k$ nằm giữa $-p^k/2$ và $p^k/2$, và kiểm tra bằng phép chia xem tích có phải một nhân tử của $f$ trên $\mathbb{Z}$ không.

Việc chọn $p^k > 2 \cdot \text{cận}$ ở bước 3 làm cho bước 4 hoạt động. Với một $f$ monic, một nhân tử monic trên $\mathbb{Z}$ đồng dư modulo $p^k$ với một tích các nhân tử đã nâng, và các hệ số của nó là các đại diện duy nhất trong khoảng đó. Bước 4 là chỗ $x^4 + 1$ tốn thời gian. Modulo mọi số nguyên tố nó có ít nhất hai nhân tử, và thuật toán phải thử mọi tập con trước khi kết luận rằng chỉ có tích đầy đủ, chính $f$, chia hết $f$. Với các đa thức bậc lớn phân tích thành nhiều mảnh modulo mọi số nguyên tố, số tập con tăng theo hàm mũ. Một phương pháp dựa trên lưới, được tìm ra năm 1982, loại bỏ sự tăng này.

::: check chk:irrt-factoring
1. Tính $\gcd(f, Df)$ với $f = x^3 + x^2 + x + 1$ trên $\mathbb{F}_2$, và tìm nhân tử lặp.
2. Trên $\mathbb{F}_3$, tính $\gcd(x^4 + 1, x^9 - x)$. Điều đó cho biết gì về các nhân tử của $x^4 + 1$?
3. Tính $B$ với $f = 2x^3 - 5x + 3$, và chặn các hệ số của một nhân tử $x + b_0$.
4. Vì sao bước 4 trong kế hoạch của Zassenhaus cần $p^k$ lớn hơn hai lần cận, chứ không chỉ lớn hơn cận?
:::
