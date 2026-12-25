---
title: "Bổ đề tô màu một phần"
source: content/D4-probabilistic-method/10-discrepancy/03-dsc-partial.md
source_hash: "0a8efebb"
translator: agent
reviewed_by: ""
---

Một phép tô màu ngẫu nhiên có vài tổng lớn vì nó cho mọi điểm một màu cùng một lúc. Ý tưởng của Beck là trong một bước chỉ tô màu một phần các điểm, nhưng giữ cho mọi tổng đều nhỏ. Sau đó ta tô màu phần còn lại trong các bước sau.

::: definition def:dsc-partial-coloring (Tô màu một phần)
Ta gọi **tô màu một phần** của một tập hữu hạn $X$ là một ánh xạ $y \colon X \to \{-1, 0, 1\}$. Các điểm $j$ với $y(j) \ne 0$ được tô màu, còn các điểm với $y(j) = 0$ thì không. Với $S \subseteq X$, đặt $y(S) = \sum_{j \in S} y(j)$.
:::

::: lean def:dsc-partial-coloring
:::

Một phép tô màu là một phép tô màu một phần không có số không nào. Hai phép tô màu $\chi_1$ và $\chi_2$ cho phép tô màu một phần
$$ y = \frac{\chi_1 - \chi_2}{2} , \qquad y(S) = \frac{\chi_1(S) - \chi_2(S)}{2} . $$ {#eq:dsc-half-difference}
Giá trị $y(j)$ bằng 0 ở chỗ $\chi_1$ và $\chi_2$ trùng nhau, và bằng $\chi_1(j)$ ở chỗ chúng khác nhau. Vậy $y$ tô màu đúng $d_H(\chi_1, \chi_2)$ điểm, trong đó $d_H$ là [[hamming-distance|khoảng cách Hamming]] (@def:ms-hamming-distance) của hai vectơ dấu. Nếu $\chi_1(S)$ và $\chi_2(S)$ gần nhau với mỗi tập, thì mọi $y(S)$ đều nhỏ. Nếu thêm vào đó $\chi_1$ và $\chi_2$ ở xa nhau, thì $y$ tô màu nhiều điểm.

## Các hộp

Cho $\Delta > 0$. Với một phép tô màu $\chi$ và một tập $S_i$, đặt
$$ B_i(\chi) = \left\lfloor \frac{\chi(S_i)}{2 \Delta} + \frac{1}{2} \right\rfloor , $$ {#eq:dsc-box}
để $B_i(\chi) = k$ đúng khi $(2k - 1) \Delta \le \chi(S_i) < (2k + 1) \Delta$. Vectơ $B(\chi) = (B_1(\chi), \dots, B_m(\chi))$ là hộp của $\chi$. Nếu $\chi_1$ và $\chi_2$ nằm trong cùng một hộp, thì $\chi_1(S_i)$ và $\chi_2(S_i)$ nằm trong cùng một khoảng độ dài $2 \Delta$ mở ở bên phải. Vậy $\lvert \chi_1(S_i) - \chi_2(S_i) \rvert < 2 \Delta$, và phép tô màu một phần @eq:dsc-half-difference có $\lvert y(S_i) \rvert < \Delta$ với mỗi $i$. @fig:dsc-boxes cho thấy các hộp của một hệ nhỏ.

::: figure fig:dsc-boxes {fig=d4-dsc-boxes width=1}
Các điểm từ 1 đến 10 với $S_1 = \{1, \dots, 6\}$ và $S_2 = \{4, \dots, 10\}$. Mỗi phép tô màu trong 1024 phép tô màu cho điểm $(\chi(S_1), \chi(S_2))$, và một chấm có diện tích tỉ lệ với số phép tô màu tại đó. Với $\Delta = 5/2$, các đường màu xám cắt mặt phẳng thành các hộp của @eq:dsc-box, là các hình vuông cạnh 5 có tâm tại các bội của 5. Hộp ở giữa chứa 460 phép tô màu, nhiều nhất trong mọi hộp.
:::

Phần lớn các phép tô màu có các tổng nhỏ, nên một vài hộp chứa phần lớn các phép tô màu. Ta cần một hộp có nhiều phép tô màu đến mức hai trong số chúng ở xa nhau. @fig:dsc-partial cho thấy hai phép tô màu thuộc hộp ở giữa của @fig:dsc-boxes.

::: figure fig:dsc-partial {fig=d4-dsc-partial width=1}
Hai phép tô màu $\chi_1$ và $\chi_2$ thuộc hộp ở giữa của @fig:dsc-boxes, cả hai đều có $\chi(S_1) = 0$ và $\chi(S_2) = -1$. Chúng khác nhau ở 6 điểm. Nửa hiệu của chúng $y = (\chi_1 - \chi_2)/2$ là một phép tô màu một phần có 6 điểm được tô màu, và $y(S_1) = y(S_2) = 0$.
:::

## Một hộp có nhiều phép tô màu

Cận sau đây tìm ra một hộp có nhiều phép tô màu từ các trọng số đặt trên các giá trị của các tọa độ của nó.

::: proposition prop:dsc-box-count (Một hộp có nhiều phép tô màu) {lean="none: an entropy argument with pigeonhole over boxes; the proof is long"}
Cho $n \ge 1$, $m \ge 1$ và $c > 0$. Cho $\chi$ là một phép tô màu ngẫu nhiên đều của $[n]$, và cho $B_1, \dots, B_m$ là các số nguyên phụ thuộc vào $\chi$. Với mỗi $i$, cho $w_i \colon \mathbb{Z} \to [0, 1]$ là một hàm với $\sum_{k \in \mathbb{Z}} w_i(k) \le 1$ và $w_i(B_i) > 0$ với mọi $\chi$. Nếu
$$ \sum_{i=1}^{m} \mathbb{E} \left[ \log_2 \frac{1}{w_i(B_i)} \right] \le \frac{c n}{2} , $$ {#eq:dsc-box-condition}
thì có một $b \in \mathbb{Z}^m$ thỏa $B = b$ với ít nhất $2^{(1 - c) n - 1}$ phép tô màu.
:::

::: proof
Với $b \in \mathbb{Z}^m$, đặt $W(b) = \prod_i w_i(b_i)$, và gọi $T$ là tập các $b$ với $W(b) \ge 2^{-cn}$. Tổng của $W(b)$ trên mọi $b$ là $\prod_i \sum_k w_i(k) \le 1$. Mỗi $b \in T$ góp ít nhất $2^{-cn}$ vào tổng đó, nên $\lvert T \rvert \le 2^{cn}$.

Đặt $L = \log_2 (1/W(B)) = \sum_i \log_2 (1/w_i(B_i))$. Khi đó $L \ge 0$, và $\mathbb{E}[L] \le cn/2$ theo @eq:dsc-box-condition. Hộp $B$ nằm ngoài $T$ đúng khi $L > cn$. Bất đẳng thức Markov (@thm:markov-inequality) cho
$$ \mathbb{P}(B \notin T) \le \mathbb{P}(L \ge c n) \le \frac{c n / 2}{c n} = \frac{1}{2} . $$
Vậy ít nhất $2^{n-1}$ trong số $2^n$ phép tô màu có hộp thuộc $T$. Tập $T$ khác rỗng và có không quá $2^{cn}$ phần tử. Theo nguyên lý chuồng bồ câu (@thm:pigeonhole-general), có một $b \in T$ là hộp của ít nhất $2^{n-1}/2^{cn}$ phép tô màu.
:::

## Các tổng nhị thức

Hai phép tô màu có khoảng cách Hamming nhỏ hơn $n/10$ cho một phép tô màu một phần có ít hơn $n/10$ điểm được tô màu. Vì vậy ta phải đếm các phép tô màu ở gần một phép tô màu cho trước, và các số đếm này là các tổng của các hệ số nhị thức.

::: proposition prop:dsc-binomial-sum (Các tổng nhị thức)
Cho $n \ge 1$ và $0 < \alpha \le 1/2$, và đặt $h(\alpha) = -\alpha \log_2 \alpha - (1 - \alpha) \log_2 (1 - \alpha)$. Khi đó
$$ \sum_{0 \le i \le \alpha n} \binom{n}{i} \le 2^{h(\alpha) n} . $$
:::

::: proof
Đặt $x = \alpha/(1 - \alpha)$. Khi đó $0 < x \le 1$, nên $x^{i - \alpha n} \ge 1$ với mỗi $i \le \alpha n$. Do đó
$$ \sum_{0 \le i \le \alpha n} \binom{n}{i} \le \sum_{i=0}^{n} \binom{n}{i} x^{i - \alpha n} = x^{-\alpha n} (1 + x)^n . $$
Ở đây $1 + x = 1/(1 - \alpha)$ và $x^{-\alpha n} = \alpha^{-\alpha n} (1 - \alpha)^{\alpha n}$. Vậy vế phải là $\alpha^{-\alpha n} (1 - \alpha)^{-(1 - \alpha) n} = 2^{h(\alpha) n}$.
:::

::: lean prop:dsc-binomial-sum
:::

Số $\sum_{i \le \alpha n} \binom{n}{i}$ đếm các điểm của khối lập phương Hamming $\{-1, 1\}^n$ có khoảng cách không quá $\alpha n$ đến một điểm cho trước. Với $\alpha = 1/10$ ta được $h(0.1) = 0.469$, chính xác đến ba chữ số. Vậy có ít hơn $2^{0.469 n}$ phép tô màu nằm trong khoảng cách $n/10$ quanh một phép tô màu cho trước. @fig:dsc-binomial so sánh $h$ với các tổng chính xác.

::: figure fig:dsc-binomial {fig=d4-dsc-binomial width=1}
Hàm $f_n(\alpha) = \frac{1}{n} \log_2 \sum_{i \le \alpha n} \binom{n}{i}$ với $n = 10$, $40$ và $160$, so với $h(\alpha)$, với $0 < \alpha \le 1/2$. Mỗi $f_n$ là một hàm bậc thang nằm dưới $h$, như @prop:dsc-binomial-sum khẳng định, và nó tiến gần $h$ hơn khi $n$ tăng. Tại $\alpha = 0.1$ các giá trị là $0.346$, $0.416$ và $0.450$, còn $h(0.1) = 0.469$.
:::

## Bổ đề

Tổng $\chi(S_i)$ có độ lệch chuẩn $\sqrt{\lvert S_i \rvert} \le \sqrt{n}$. Vì vậy ta lấy các hộp có bề rộng $2 \Delta$ với $\Delta = \lambda \sqrt{n}$. Bất đẳng thức Hoeffding làm cho $B_i \ne 0$ hiếm khi xảy ra nếu $\lambda$ lớn.

::: lemma lem:dsc-partial-general (Bổ đề tô màu một phần) {lean="none: rests on prop:dsc-box-count"}
Cho $n \ge 1$ và $m \ge 1$, cho $\mathcal{S}$ là một hệ gồm $m$ tập trên một tập $X$ có $n$ điểm, và cho $\lambda \ge 2$ với
$$ m \, e^{-\lambda^2/2} \left( \frac{\lambda^2}{\ln 2} + 6 \right) \le \frac{n}{5} . $$ {#eq:dsc-partial-condition}
Khi đó $X$ có một phép tô màu một phần $y$ với ít nhất $n/10$ điểm được tô màu và $\lvert y(S_i) \rvert < \lambda \sqrt{n}$ với mỗi $i$.
:::

::: proof
Với $n = 1$, lấy $y = 1$ tại điểm duy nhất: mỗi $\lvert y(S_i) \rvert \le 1 < \lambda$. Cho $n \ge 2$ và $\Delta = \lambda \sqrt{n}$, và định nghĩa các hộp bằng @eq:dsc-box. Cho $\chi$ là một phép tô màu ngẫu nhiên đều, và cố định $i$ và $k \ge 1$. Nếu $S_i = \emptyset$ thì $B_i = 0$. Nếu không, theo bất đẳng thức Hoeffding như trong chứng minh của @thm:dsc-random,
$$ \mathbb{P}(B_i \ge k) = \mathbb{P} \bigl( \chi(S_i) \ge (2k - 1) \Delta \bigr) \le e^{-(2k-1)^2 \lambda^2/2} , $$ {#eq:dsc-box-tail}
và $\mathbb{P}(B_i \le -k) \le \mathbb{P}(\chi(S_i) \le -(2k - 1) \Delta)$ có cùng cận đó.

Đặt $u = 2 e^{-\lambda^2/2}$, để $u \le 2 e^{-2} < 0.271$. Lấy các trọng số $w(0) = 1 - u$ và $w(k) = u \, 2^{-\lvert k \rvert - 1}$ với $k \ne 0$. Chúng dương, và tổng của chúng là $1 - u + 2u \sum_{k \ge 1} 2^{-k-1} = 1$. Ta chặn ba phần của $\mathbb{E}[\log_2 (1/w(B_i))]$.

1. Giá trị $B_i = 0$ góp không quá $\log_2 (1/(1 - u)) \le u/((1 - u) \ln 2) \le 1.98 u$, vì $\ln(1/(1 - u)) \le u/(1 - u)$.
2. Số hạng $\log_2 (2/u)$ của $\log_2 (1/w(k)) = \log_2 (2/u) + \lvert k \rvert$ góp không quá $\log_2 (2/u) \, \mathbb{P}(B_i \ne 0) \le u \log_2 (2/u)$, theo @eq:dsc-box-tail với $k = 1$.
3. Số hạng $\lvert k \rvert$ góp $\sum_{k \ge 1} \bigl( \mathbb{P}(B_i \ge k) + \mathbb{P}(B_i \le -k) \bigr)$. Với $k \ge 2$ ta có $(2k - 1)^2 - 1 = 4k(k - 1) \ge 8(k - 1)$, nên số hạng thứ $k$ của tổng này không quá $u e^{-4(k-1) \lambda^2} \le u e^{-16(k-1)}$. Tổng này không quá $u (1 + 2 e^{-16}) \le 1.000001 u$.

Gộp lại, với $\log_2 (2/u) = \lambda^2/(2 \ln 2)$,
$$ \mathbb{E} \left[ \log_2 \frac{1}{w(B_i)} \right] \le u \left( \log_2 \frac{2}{u} + 3 \right) = e^{-\lambda^2/2} \left( \frac{\lambda^2}{\ln 2} + 6 \right) . $$
Theo @eq:dsc-partial-condition, tổng trên $m$ tập không quá $n/5 = cn/2$ với $c = 2/5$. Theo @prop:dsc-box-count, có một hộp $b$ chứa ít nhất $2^{0.6 n - 1}$ phép tô màu.

Cho $\chi_1$ là một phép tô màu trong hộp này. Với $n \ge 8$ ta có $0.6 n - 1 > 0.469 n$. Vậy theo @prop:dsc-binomial-sum với $\alpha = 1/10$, hộp có nhiều phép tô màu hơn hình cầu gồm các phép tô màu có khoảng cách không quá $n/10$ đến $\chi_1$. Vậy có một $\chi_2$ trong hộp với $d_H(\chi_1, \chi_2) > n/10$. Với $2 \le n \le 7$, hộp chứa ít nhất $2^{0.2} > 1$ phép tô màu, nên nó có một phép tô màu thứ hai $\chi_2$, và $d_H(\chi_1, \chi_2) \ge 1 > n/10$. Trong cả hai trường hợp, $y = (\chi_1 - \chi_2)/2$ tô màu nhiều hơn $n/10$ điểm, và $\lvert y(S_i) \rvert < \Delta$ với mỗi $i$ theo nhận xét sau @eq:dsc-box.
:::

Điều kiện @eq:dsc-partial-condition đòi hỏi $m e^{-\lambda^2/2}$ là một bội nhỏ của $n$. Vì vậy khi $m$ lớn hơn $n$ nhiều, số $\lambda$ phải có cỡ $\sqrt{\ln(m/n)}$. Với $m \ge n$, một cách chọn thuận tiện cho định lý sau.

::: theorem thm:dsc-partial-coloring (Các phép tô màu một phần) {lean="none: rests on lem:dsc-partial-general"}
Cho $m \ge n \ge 1$, và cho $\mathcal{S}$ là một hệ gồm $m$ tập trên một tập $X$ có $n$ điểm. Khi đó $X$ có một phép tô màu một phần $y$ với ít nhất $n/10$ điểm được tô màu và
$$ \lvert y(S_i) \rvert < 4 \sqrt{n \ln(2m/n)} \quad \text{với mỗi } i . $$ {#eq:dsc-partial-bound}
:::

::: proof
Đặt $x = 2m/n \ge 2$ và $\lambda = 4 \sqrt{\ln x}$. Khi đó $\lambda^2 = 16 \ln x \ge 16 \ln 2 > 11$, nên $\lambda > 3$. Ngoài ra $e^{-\lambda^2/2} = x^{-8}$ và $m = xn/2$. Vậy vế trái của @eq:dsc-partial-condition là
$$ \frac{n}{2} \, g(x) , \qquad g(x) = x^{-7} \left( 16 \log_2 x + 6 \right) . $$
Đạo hàm của $g$ là $x^{-8} (16/\ln 2 - 7 (16 \log_2 x + 6))$. Với $x \ge 2$, số hạng thứ hai ít nhất bằng $154$ và $16/\ln 2 < 24$, nên $g$ giảm. Do đó $g(x) \le g(2) = 22/128 < 0.172$, và vế trái nhỏ hơn $0.086 n \le n/5$. @lem:dsc-partial-general cho $y$, với $\lambda \sqrt{n} = 4 \sqrt{n \ln(2m/n)}$.
:::

Với $m = n$, cận @eq:dsc-partial-bound là $4 \sqrt{\ln 2} \sqrt{n} < 3.34 \sqrt{n}$. Vậy một phần mười số điểm nhận được màu với mọi tổng cỡ $\sqrt{n}$, trong khi một phép tô màu ngẫu nhiên đầy đủ có các tổng cỡ $\sqrt{n \ln n}$.

## Phép tìm kiếm dưới dạng chương trình

Với $n$ nhỏ, ta có thể đi theo chứng minh với cả $2^n$ phép tô màu.

::: algorithm alg:dsc-partial-search (Tô màu một phần bằng vét cạn)
1. với mỗi phép tô màu trong $2^n$ phép tô màu $\chi$, tính hộp $B(\chi)$ của nó theo @eq:dsc-box
2. lấy một hộp có nhiều phép tô màu nhất, và phép tô màu đầu tiên $\chi_1$ của nó
3. lấy một phép tô màu $\chi_2$ của hộp này có khoảng cách Hamming lớn nhất đến $\chi_1$
4. trả về $y = (\chi_1 - \chi_2)/2$
:::

Hộp lớn nhất chứa ít nhất cũng nhiều phép tô màu như hộp của @prop:dsc-box-count. Vậy với $n \ge 2$ và dưới giả thiết của @lem:dsc-partial-general, thuật toán trả về một phép tô màu một phần có các tính chất nêu trong bổ đề. Hàm `PartialSearch` trong `examples/D4/discrepancy` làm theo các bước này với $n \le 20$. Nó mã hóa một phép tô màu bằng một số nguyên có bit $j$ bằng 1 khi điểm $j$ có màu $+1$.

```go file=examples/D4/discrepancy/discrepancy.go region=partial
for c := uint32(0); c < 1<<s.N; c++ {
    x := coloring(c, s.N)
    b := make([]byte, 0, 4*len(s.Sets))
    for _, set := range s.Sets {
        v := int32(math.Floor(float64(SetSum(set, x))/(2*delta) + 0.5))
        b = append(b, byte(v), byte(v>>8), byte(v>>16), byte(v>>24))
    }
    k := key(b)
    boxes[k] = append(boxes[k], c)
    if len(boxes[k]) > len(boxes[bigK]) {
        bigK = k
    }
}
box := boxes[bigK]
c1, c2 := box[0], box[0]
for _, c := range box {
    if dist(c, c1) > dist(c2, c1) {
        c2 = c
    }
}
```

Bài kiểm thử lấy năm hệ ngẫu nhiên gồm 16 tập trên 16 điểm, với $\Delta = 4 \sqrt{16 \ln 2} = 13.3$, $\Delta = 3$ và $\Delta = 1.5$. Nó kiểm tra rằng $y$ có các phần tử thuộc $\{-1, 0, 1\}$ và rằng mọi $\lvert y(S_i) \rvert < \Delta$. Với $\Delta$ đầu tiên, giả thiết của @thm:dsc-partial-coloring đúng, và bài kiểm thử kiểm tra rằng $y$ tô màu ít nhất 2 điểm.

## Entropy

Lấy các trọng số $w_i$ bằng phân phối của các $B_i$. Khi đó vế trái của @eq:dsc-box-condition là tổng các entropy của các $B_i$ trong lý thuyết thông tin, và $h(\alpha)$ là entropy của một đồng xu không cân. Chứng minh thường gặp của bổ đề dùng entropy, còn @prop:dsc-box-count thay nó bằng bất đẳng thức Markov và một phép đếm.

::: check chk:dsc-partial
1. Cho $\chi_1 = (1, 1, -1, -1)$ và $\chi_2 = (1, -1, 1, -1)$. Tìm $y = (\chi_1 - \chi_2)/2$, số điểm được nó tô màu, và $y(\{1, 2, 3\})$.
2. Trong @fig:dsc-boxes, một phép tô màu với $\chi(S_1) = 4$ và $\chi(S_2) = -3$ nằm trong hộp nào? Hãy tìm một phép tô màu như vậy.
3. Với $n = 100$ và $m = 1000$, hãy tính cận @eq:dsc-partial-bound và so sánh nó với cận của @thm:dsc-random.
:::
