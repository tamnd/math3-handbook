---
title: "Các tổng lớn lên không bị chặn"
source: content/S20-sequences-and-series/10-infinite-sums/03-inf-without-bound.md
source_hash: "007baae6"
translator: agent
reviewed_by: ""
---

Một số chuỗi không có tổng, vì các tổng riêng của chúng lớn vượt mọi số. Mục này đặt tên cho các chuỗi như vậy và tìm chúng trong số các chuỗi cấp số cộng. Sau đó, nó chuyển sang chuỗi điều hòa, chuỗi có các số hạng trở nên nhỏ nhưng các tổng riêng vẫn lớn lên không bị chặn.

## Các tổng riêng vượt qua mọi số

Chuỗi $1 + 1 + 1 + \dots$ có các tổng riêng $S_n = n$. Giả sử một số $S$ nào đó là tổng của nó. Lấy sai số cho phép $\varepsilon = 1$. Với mọi $n > S + 1$, tổng riêng $S_n = n$ lớn hơn $S + 1$, nên nó nằm ngoài dải từ $S - 1$ đến $S + 1$. Vậy không có $N$ nào dùng được, và $S$ không phải là tổng.

::: definition def:inf-divergent (Chuỗi phân kỳ)
Một chuỗi không có tổng là một **chuỗi phân kỳ**. Ta cũng nói rằng chuỗi phân kỳ.
:::

Lập luận cho $1 + 1 + 1 + \dots$ dùng được cho mọi chuỗi có các tổng riêng lớn vượt mọi số.

::: proposition prop:inf-beyond (Các tổng riêng không bị chặn)
Giả sử với mọi số $M$, có một $N$ sao cho $S_n > M$ với mọi $n \ge N$. Khi đó chuỗi là phân kỳ.
:::

::: proof
Cho $S$ là một số, và lấy $M = S + 1$. Có một $N$ sao cho $S_n > S + 1$ với mọi $n \ge N$. Vậy với sai số cho phép $\varepsilon = 1$, các tổng riêng từ $N$ trở đi nằm ngoài dải quanh $S$. Không có tổng riêng nào sau $N$ nằm trong dải, nên $S$ không phải là tổng của chuỗi. Điều này đúng với mọi số $S$, nên chuỗi không có tổng.
:::

Nếu các tổng riêng xuống dưới mọi số theo cùng cách đó, chuỗi cũng phân kỳ. Chứng minh vẫn như vậy, với $M = S - 1$.

::: example ex:inf-arith (Chuỗi cấp số cộng)
Cho $a_1, a_2, \dots$ là một cấp số cộng với bước $d > 0$. Theo @prop:ari-unbounded, có một $K$ sao cho $a_k > 1$ với mọi $k \ge K$. Vậy với $n \ge K$, tổng riêng $S_n$ ít nhất là $S_{K-1} + (n - K + 1)$, và số này lớn vượt mọi số. Theo @prop:inf-beyond, chuỗi là phân kỳ. Ví dụ, các tổng riêng của $3 + 7 + 11 + \dots$ là $S_n = n(2n + 1)$ theo @thm:gau-sum. Nếu $d < 0$, các tổng riêng xuống dưới mọi số. Nếu $d = 0$, thì $S_n = n a_1$. Vậy chuỗi cấp số cộng duy nhất có tổng là $0 + 0 + 0 + \dots$
:::

## Chuỗi điều hòa

Chuỗi
$$ 1 + \frac12 + \frac13 + \frac14 + \dots = \sum_{k=1}^{\infty} \frac1k $$
là chuỗi điều hòa. Các số hạng của nó trở nên nhỏ, và các tổng riêng $H_n$ của nó tăng chậm.

| $n$ | 1 | 2 | 4 | 8 | 10 | 100 | 1000 | $10^6$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $H_n$ | $1$ | $1.5$ | $2.083$ | $2.718$ | $2.929$ | $5.187$ | $7.485$ | $14.393$ |

Bảng có vẻ nói rằng các tổng riêng ổn định. Từ $n = 1000$ đến $n = 1\,000\,000$, chúng tăng thêm chưa đến 7. Nhưng chúng vượt qua mọi số, như Nicole Oresme đã chứng minh vào khoảng năm 1350 [@mazet2003, pages 70 to 71]. Ý tưởng của ông là xếp các số hạng thành các nhóm, mỗi nhóm có tổng ít nhất là $\frac12$, như trong @fig:inf-oresme:
$$ 1 + \frac12 + \underbrace{\frac13 + \frac14}_{\ge\, 2 \cdot \frac14} + \underbrace{\frac15 + \frac16 + \frac17 + \frac18}_{\ge\, 4 \cdot \frac18} + \underbrace{\frac19 + \dots + \frac1{16}}_{\ge\, 8 \cdot \frac1{16}} + \dots $$

::: figure fig:inf-oresme {fig=s20-inf-oresme width=0.8}
Các số hạng $\frac1k$ với $k = 1, \dots, 16$ dưới dạng các cột. Mỗi nhóm cột từ $2^{m} + 1$ đến $2^{m+1}$ lần lượt được tô màu. Đường nét đứt trong mỗi nhóm nằm ở chiều cao của cột cuối cùng trong nhóm. Mọi cột của nhóm đều chạm tới đường này, nên nhóm cộng thêm ít nhất $\frac12$.
:::

::: theorem thm:inf-oresme (Cách nhóm của Oresme)
Với mọi số tự nhiên $m \ge 0$,
$$ H_{2^m} = 1 + \frac12 + \dots + \frac1{2^m} \ge 1 + \frac m2. $$
:::

::: proof
Ta dùng quy nạp theo $m$. Bước cơ sở: với $m = 0$, $H_1 = 1 = 1 + \frac02$.

Bước quy nạp. Giả sử $H_{2^m} \ge 1 + \frac m2$ với một $m \ge 0$ nào đó. Tổng riêng $H_{2^{m+1}}$ cộng thêm vào $H_{2^m}$ các số hạng từ $\frac1{2^m + 1}$ đến $\frac1{2^{m+1}}$. Có $2^{m+1} - 2^m = 2^m$ số hạng như vậy, và mỗi số hạng ít nhất bằng số hạng cuối cùng, $\frac1{2^{m+1}}$. Vậy chúng cộng thêm ít nhất $2^m \cdot \frac1{2^{m+1}} = \frac12$, và
$$ H_{2^{m+1}} \ge 1 + \frac m2 + \frac12 = 1 + \frac{m + 1}2. $$
Theo nguyên lý quy nạp, bất đẳng thức đúng với mọi $m \ge 0$.
:::

::: theorem thm:inf-harmonic (Chuỗi điều hòa phân kỳ)
Chuỗi điều hòa $1 + \frac12 + \frac13 + \dots$ là phân kỳ.
:::

::: proof
Các số hạng đều dương, nên các tổng riêng tăng: $H_{n+1} = H_n + \frac1{n+1} > H_n$. Cho $M$ là một số, và chọn một số tự nhiên $m > 2M$. Khi đó $H_{2^m} \ge 1 + \frac m2 > M$ theo @thm:inf-oresme. Với mọi $n \ge 2^m$, $H_n \ge H_{2^m} > M$. Theo @prop:inf-beyond, chuỗi là phân kỳ.
:::

## Chuỗi điều hòa tăng chậm đến mức nào

Định lý nói rằng $H_n \ge 10$ từ $n = 2^{18} = 262\,144$ trở đi, vì $1 + \frac{18}{2} = 10$. Thực ra, $H_n$ vượt qua 10 lần đầu tiên tại $n = 12\,367$. Để vượt qua 100, cần nhiều hơn $10^{43}$ số hạng. Nhóm theo chiều ngược lại cho một cận trên: $H_{2^m} \le 1 + m$ (@exr:inf-upper). Vậy $H_{2^m}$ nằm giữa $1 + \frac m2$ và $1 + m$, và các tổng riêng tăng giống như số mũ $m$, không giống như $2^m$.

Có một phát biểu chính xác hơn. Trong một bài báo viết năm 1734, Leonhard Euler đã chứng tỏ rằng hiệu $H_n - \ln n$ ổn định gần một hằng số, và ông đã tính nó đến năm chữ số thập phân [@euler1740]. Ngày nay ta viết
$$ H_n \approx \ln n + 0.5772. $$

| $n$ | 10 | 100 | 1000 | $10^6$ |
|:-:|:-:|:-:|:-:|:-:|
| $H_n - \ln n$ | $0.6264$ | $0.5822$ | $0.5777$ | $0.5772$ |

@fig:inf-harmonic-log so sánh các tổng riêng với đường cong $y = \ln x + 0.5772$.

::: figure fig:inf-harmonic-log {fig=s20-inf-harmonic-log width=0.65}
Các tổng riêng $H_n$ của chuỗi điều hòa với $n = 1, \dots, 40$, dưới dạng các chấm, và đường cong $y = \ln x + 0.5772$. Các chấm leo lên chậm nhưng không bao giờ dừng, và chúng tiến gần tới đường cong.
:::

Ta không chứng minh điều này ở đây. Lôgarit lớn vượt mọi số, nhưng chậm: $\ln n > 100$ cần $n > e^{100}$. Chuỗi điều hòa là một lời cảnh báo rằng một bảng các tổng riêng không thể cho thấy một chuỗi có tổng hay không.

::: check chk:inf-without-bound
1. Viết các tổng riêng của $2 + 2 + 2 + \dots$. Giải thích bằng @prop:inf-beyond vì sao chuỗi không có tổng.
2. Tìm một công thức cho các tổng riêng của $5 + 8 + 11 + \dots$. Từ $n$ nào trở đi thì chúng lớn hơn 1000?
3. Dùng @thm:inf-oresme để đưa ra một số tự nhiên $n$ với $H_n > 6$.
4. Ana nói: “Các số hạng của chuỗi điều hòa dần tới 0, nên chuỗi có tổng.” Bạn ấy có đúng không? Hãy đưa ra một lý do.
:::
