---
title: "Hoa hướng dương trong hình lập phương"
source: content/D7-extremal-combinatorics/09-polynomial-method/06-capm-sunflowers.md
source_hash: "1cd98e6c"
translator: agent
reviewed_by: ""
---

## Đúng hai trong ba tập

Trong @sec:sunf-cube, ta đã hỏi có thể chọn nhiều nhất bao nhiêu tập con của $[n]$ mà không có [[sunflower|hoa hướng dương]] ba cánh. Cận trong mục ấy chỉ nhỏ hơn $2^n$ một chút. Với hạng lát, ta được một cận có cơ số nhỏ hơn.

Ba tập khác nhau $X, Y, Z$ tạo thành một hoa hướng dương nếu $X \cap Y = X \cap Z = Y \cap Z$ (@def:kkc-sunflower). Nói cách khác, không có điểm nào thuộc đúng hai trong ba tập. Thật vậy, nếu một điểm thuộc $X \cap Y$ nhưng không thuộc $Z$, thì $X \cap Y \ne X \cap Z$. Ngược lại, nếu không có điểm nào thuộc đúng hai tập, thì mỗi điểm thuộc hai tập sẽ thuộc cả ba, và do đó cả ba giao đều bằng $X \cap Y \cap Z$. Điều kiện này là một điều kiện cho từng điểm $i \in [n]$, và một đa thức có thể kiểm tra nó.

Ta viết một tập $X \subseteq [n]$ thành vectơ $x \in \{0, 1\}^n$ với $x_i = 1$ đúng khi $i \in X$. Số $x_i + y_i + z_i$ đếm các tập chứa $i$. Vậy đa thức
$$ T(x, y, z) = \prod_{i=1}^{n} \big( 2 - x_i - y_i - z_i \big) $$ {#eq:capm-sunflower-polynomial}
với hệ số thực bằng 0 khi và chỉ khi có một điểm thuộc đúng hai trong ba tập.

::: theorem thm:capm-naslund-sawin (Naslund-Sawin)
Cho $n \ge 1$, và cho $\mathcal{F}$ là một họ các tập con của $[n]$ không có hoa hướng dương ba cánh. Khi đó
$$ \lvert \mathcal{F} \rvert \le 3(n+1) \sum_{0 \le k \le n/3} \binom nk \le 3(n+1) \Big( \frac{3}{2^{2/3}} \Big)^n . $$
Ở đây $\frac{3}{2^{2/3}} = 1.88988\ldots$, nên $\lvert \mathcal{F} \rvert \le (1.89 + o(1))^n$ khi $n \to \infty$.
:::

Kế hoạch là chia $\mathcal{F}$ theo số phần tử của các thành viên. Trên các tập có cùng số phần tử, $T$ là một hàm đường chéo.

::: proof
*Cùng số phần tử.* Với $0 \le a \le n$, gọi $\mathcal{F}_a$ là họ các thành viên của $\mathcal{F}$ có $a$ điểm. Ta chứng minh với $X, Y, Z \in \mathcal{F}_a$ rằng $T(x, y, z) \ne 0$ khi và chỉ khi $X = Y = Z$.

Nếu $X = Y = Z$, thì mỗi thừa số trong @eq:capm-sunflower-polynomial bằng 2 hoặc $-1$. Vậy tích khác 0. Bây giờ giả sử $T(x, y, z) \ne 0$. Khi đó không có điểm nào thuộc đúng hai trong ba tập. Nếu ba tập đôi một khác nhau, thì chúng sẽ tạo thành một hoa hướng dương, vô lý. Vậy có hai tập bằng nhau, chẳng hạn $X = Y$. Một điểm của $X \setminus Z$ sẽ thuộc đúng hai tập, là $X$ và $Y$. Vậy $X \subseteq Z$, và $X = Z$ vì cả hai tập đều có $a$ điểm.

Theo @lem:capm-diagonal trên trường $\mathbb{R}$, hàm $T$ trên $\mathcal{F}_a \times \mathcal{F}_a \times \mathcal{F}_a$ có hạng lát $\lvert \mathcal{F}_a \rvert$. Đa thức $T$ có bậc toàn phần $n$, và mỗi biến chỉ có mặt trong một thừa số, với số mũ 1. Theo @lem:capm-low-degree với $d = 1$ và $D = n$, hạng lát không vượt quá $3N$. Ở đây $N$ đếm các $\alpha \in \{0, 1\}^n$ có không quá $\frac n3$ số 1. Vậy
$$ \lvert \mathcal{F}_a \rvert \le 3 \sum_{0 \le k \le n/3} \binom nk . $$ {#eq:capm-one-level}

*Mọi số phần tử.* Có $n + 1$ giá trị của số phần tử là $a = 0, 1, \dots, n$. Tổng của @eq:capm-one-level theo $a$ là bất đẳng thức thứ nhất.

*Cơ số.* Với $0 < u \le 1$ và $k \le \frac n3$, ta có $u^k \ge u^{n/3}$. Vậy
$$ u^{n/3} \sum_{0 \le k \le n/3} \binom nk \le \sum_{k=0}^{n} \binom nk u^k = (1 + u)^n . $$
Ta chia cho $u^{n/3}$ và lấy $u = \frac 12$. Tổng không vượt quá $\big( 2^{1/3} \cdot \frac 32 \big)^n = \big( \frac{3}{2^{2/3}} \big)^n$. Thừa số $3(n+1)$ có căn bậc $n$ bằng $1 + o(1)$, và từ đó ta có khẳng định cuối cùng.
:::

Cách chọn $u = \frac 12$ là tốt nhất: đạo hàm của $\log(1 + u) - \frac 13 \log u$ là $\frac{1}{1 + u} - \frac{1}{3u}$, và đạo hàm này âm với $u < \frac 12$ và dương với $u > \frac 12$. Định lý này là của E. Naslund và W. Sawin [@naslundsawin2017]. Định lý chứng minh giả thuyết của Erdős và Szemerédi trong @sec:sunf-cube với ba cánh.

::: pitfall pit:capm-one-size (Tại sao ta chia theo số phần tử)
Trên họ gồm mọi tập con của $[n]$, hàm $T$ không phải là hàm đường chéo. Lấy $X = Y = \emptyset$ và $Z = \{1\}$. Không có điểm nào thuộc đúng hai tập, và $T(x, y, z) = 1 \cdot 2^{n-1} \ne 0$. Nhưng ba tập này không bằng nhau, và chúng cũng không phải là một hoa hướng dương, vì chỉ có hai tập khác nhau trong số đó. Tình huống này xảy ra với mọi $X = Y \subsetneq Z$. Hai tập khác nhau có cùng số phần tử thì không thể như vậy. Vì thế ta dùng bổ đề riêng cho từng số phần tử và phải trả giá bằng thừa số $n + 1$.
:::

::: example ex:capm-cube-numbers (Từ $n$ nào trở đi, cận này tốt hơn $2^n$?)
Với $n = 10$, cận là $3 \cdot 11 \cdot (1 + 10 + 45 + 120) = 5808$, lớn hơn $2^{10} = 1024$. Với $n = 60$, cận vẫn là $1.23 \cdot 2^{60}$. Số $n$ đầu tiên mà cận nhỏ hơn $2^n$ là $n = 56$. Cận cũng nhỏ hơn $2^n$ với $n = 59$, $61$, $62$ và với mọi $n \ge 64$. Chương trình kiểm tra với $n \le 110$ rằng $n = 63$ là ngoại lệ cuối cùng. Với $n \ge 102$, điều này suy ra từ dạng đóng: bất đẳng thức $3(n+1) \big( \frac{3}{2^{5/3}} \big)^n < 1$ đúng với $n = 102$, và vế trái giảm từ đó trở đi. Với $n = 100$, cận là $0.132 \cdot 2^{100}$, và với $n = 200$, cận nhỏ hơn $0.0006 \cdot 2^{200}$.

Cận của @cor:sunf-cube-log với $r = 3$ không cho thông tin gì khi $n \le 16128$. Về cận dưới, ta có các họ với khoảng $1.442^n$ thành viên trong @ex:sunf-cube-lower. Vậy với ba cánh, vẫn còn một khoảng cách lớn.
:::

## Nhiều hơn ba cánh

Tại sao không làm với bốn cánh? Bốn tập khác nhau không tạo thành một hoa hướng dương nếu có một điểm thuộc đúng hai hoặc đúng ba tập trong số đó. Đa thức phải bằng 0 trong cả hai trường hợp, nên với mỗi điểm $i$, ta cần một thừa số bậc 2, chẳng hạn $(2 - s_i)(3 - s_i)$ với $s_i = w_i + x_i + y_i + z_i$. Bậc toàn phần là $2n$. Khi đó một trong bốn phần của mỗi đơn thức có bậc không vượt quá $\frac{2n}{4} = \frac n2$. Nhưng ít nhất một nửa trong tất cả $2^n$ đơn thức không chứa bình phương có bậc không vượt quá $\frac n2$. Vậy cận trở thành ít nhất $4 \cdot 2^{n-1}$, và cận này không cho thông tin gì. Với $r \ge 5$ cánh, các thừa số cần có bậc $r - 2$, mỗi phần nhận bậc $\frac{r-2}{r} n$, và số này còn lớn hơn. Trường hợp ấy cần những ý tưởng khác. @sec:sunf-cube nêu một bản thảo năm 2026 tuyên bố đã có những ý tưởng đó.

::: check chk:capm-sunflowers
1. Tính $T(x, y, z)$ với $n = 3$ và các tập $\{1\}$, $\{2\}$, $\{3\}$, rồi với $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$. Bộ ba nào là một hoa hướng dương?
2. Giả sử mọi thành viên của $\mathcal{F}$ có cùng số phần tử. Ta có thể bỏ thừa số nào trong cận?
3. Trong chứng minh, ta có thể dùng trường $\mathbb{F}_2$ hoặc $\mathbb{F}_3$ thay cho $\mathbb{R}$ không?
:::
