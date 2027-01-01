---
title: "Sơ đồ của Karp và Luby"
source: content/D15-randomized-algorithms/10-counting-and-sampling/05-cntg-karp-luby.md
source_hash: "eeb31d68"
translator: agent
reviewed_by: ""
---

Một *literal* là một biến Boole $x_r$ hoặc phủ định $\neg x_r$ của nó. Ở đây, một *mệnh đề hội* là một hội của các literal, chẳng hạn $x_1 \wedge \neg x_2 \wedge x_5$, và một công thức ở *dạng chuẩn tuyển* là một tuyển $C_1 \vee \dots \vee C_m$ của các mệnh đề hội. Một phép gán các giá trị $0$ và $1$ cho $x_1, \dots, x_n$ thỏa mãn công thức nếu nó thỏa mãn ít nhất một mệnh đề hội. Chúng ta muốn biết số phép gán thỏa mãn.

Quyết định xem một công thức ở dạng chuẩn tuyển có nghiệm hay không là dễ: nó có nghiệm khi và chỉ khi có một mệnh đề hội không chứa đồng thời một biến và phủ định của biến đó. Việc đếm các nghiệm là $\#\mathrm{P}$-đầy đủ. Thật vậy, nếu $\varphi$ là một công thức ở dạng chuẩn hội thì $\neg \varphi$ là một công thức ở dạng chuẩn tuyển có một mệnh đề hội cho mỗi mệnh đề tuyển của $\varphi$. Số nghiệm của nó là $2^n$ trừ đi số nghiệm của $\varphi$ (D14 Chương 7). Một mệnh đề hội có $w$ literal và không có mâu thuẫn có đúng $2^{n - w}$ nghiệm, vì $n - w$ biến còn lại là tự do. Khó khăn là các mệnh đề hội chồng lên nhau. Ước lượng Monte Carlo đơn giản thất bại khi có ít nghiệm (@pit:cntg-additive). Phương pháp của Karp và Luby chỉ lấy mẫu trong số các nghiệm, và nó loại bỏ các phần chồng nhau bằng một quy tắc đếm mỗi nghiệm một lần [@karplubymadras1989].

## Hợp của các tập

Phương pháp này dùng được cho mọi hợp của các tập có ba tính chất. Cho $S_1, \dots, S_m$ là các tập hữu hạn. Giả sử chúng ta biết mỗi kích thước $|S_j|$, chúng ta có thể rút một phần tử đều của mỗi $S_j$, và với một phần tử $a$ và một chỉ số $i$, chúng ta có thể kiểm tra xem $a \in S_i$ hay không. Chúng ta muốn biết kích thước của $S = S_1 \cup \dots \cup S_m$.

::: algorithm alg:cntg-karp-luby (Bộ ước lượng của Karp và Luby) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Đầu vào: các tập $S_1, \dots, S_m$, cho bởi các kích thước của chúng, các bộ lấy mẫu đều và các phép kiểm tra thuộc tập, và một số lần thử $N$. Đầu ra: một ước lượng $Z$ của $|S_1 \cup \dots \cup S_m|$.

1. Tính $W = |S_1| + \dots + |S_m|$. Nếu $W = 0$, cho ra $0$ và dừng.
2. Lặp lại $N$ lần: rút $j$ với xác suất $|S_j|/W$, rút một phần tử đều $a$ của $S_j$, và ghi nhận một lần trúng nếu $a \notin S_i$ với mọi $i < j$.
3. Cho $H$ là số lần trúng, và cho ra $Z = W H/N$.
:::

Đây là một thuật toán Monte Carlo: nó dừng sau $N$ lần thử, và với một xác suất nhỏ, đầu ra của nó có thể cách xa giá trị thật.

::: theorem thm:cntg-karp-luby (Karp và Luby) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the trials as independent Bernoulli variables"}
Cho $S = S_1 \cup \dots \cup S_m$ với $W > 0$. Khi đó một lần thử của @alg:cntg-karp-luby ghi nhận một lần trúng với xác suất $p = |S|/W \ge 1/m$, và $\mathbb{E} Z = |S|$. Nếu $0 < \varepsilon \le 1$ và $N \ge 4m/\varepsilon^2$ thì
$$
\mathbb{P}\big(|Z - |S|| \ge \varepsilon |S|\big) \le \tfrac14 .
$$
Vậy trung vị của $2k + 1 \ge 8 \ln(1/\delta)$ lần chạy độc lập với $N = \lceil 4m/\varepsilon^2 \rceil$ là một ước lượng $(\varepsilon, \delta)$ của $|S|$.
:::

::: proof
Cho $U$ là tập các cặp $(j, a)$ với $1 \le j \le m$ và $a \in S_j$. Nó có $W$ phần tử. Một lần thử rút cặp $(j, a)$ với xác suất
$$
\frac{|S_j|}{W} \cdot \frac{1}{|S_j|} = \frac{1}{W} ,
$$
nên nó rút một phần tử đều của $U$. Gọi $(j, a)$ là *đầu tiên* nếu $j$ là chỉ số nhỏ nhất với $a \in S_j$. Mỗi $a \in S$ có đúng một cặp đầu tiên, và lần thử ghi nhận một lần trúng khi và chỉ khi nó rút được một cặp đầu tiên. Vậy có $|S|$ cặp đầu tiên, và $p = |S|/W$. Mỗi $a \in S$ nằm trong nhiều nhất $m$ tập, nên $W \le m|S|$ và $p \ge 1/m$.

Các lần thử là độc lập, nên $H$ có phân phối nhị thức với các tham số $N$ và $p$. Do đó $\mathbb{E} Z = W p = |S|$ và
$$
\frac{\operatorname{Var} Z}{|S|^2} = \frac{W^2 p (1 - p)}{N W^2 p^2}
    = \frac{1 - p}{N p} \le \frac{m}{N} \le \frac{\varepsilon^2}{4} .
$$
Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) với độ lệch $\varepsilon |S|$ cho xác suất không quá $\frac14$. Mẹo trung vị (@prop:bins-median-trick) với $\theta = |S|$ và sai số $\varepsilon |S|$ cho khẳng định cuối cùng.
:::

Chứng minh không bao giờ cần kích thước của các giao. Quy tắc chỉ số đầu tiên đếm mỗi phần tử của $S$ một lần, và tỉ lệ các cặp đầu tiên ít nhất là $1/m$, dù các tập chồng lên nhau nhiều đến đâu. Vậy số lần thử phụ thuộc vào $m$ và $\varepsilon$, và không phụ thuộc vào $n$.

## Các công thức ở dạng chuẩn tuyển

Với một công thức ở dạng chuẩn tuyển, hãy bỏ các mệnh đề hội chứa một biến và phủ định của biến đó, vì chúng không có nghiệm nào. Cho $S_j$ là tập các phép gán thỏa mãn $C_j$, và cho $w_j$ là số literal của nó. Khi đó $|S_j| = 2^{n - w_j}$. Một phần tử đều của $S_j$ cố định các literal của $C_j$ và rút các biến còn lại bằng các đồng xu cân đối. Phép kiểm tra $a \in S_i$ kiểm tra các literal của $C_i$. Vậy một lần thử tốn $O(mn)$ bước, và trung vị của $\lceil 8 \ln(1/\delta) \rceil$ lần chạy, làm tròn lên thành một số lẻ, tốn
$$
O\Big(\frac{m^2 n}{\varepsilon^2} \ln \frac1\delta\Big)
$$
bước. Đây là một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho số nghiệm. Chương trình lưu một phép gán dưới dạng các bit của một từ máy, và một mệnh đề hội dưới dạng hai mặt nạ: các biến phải bằng $1$ và các biến phải bằng $0$.

```go file=examples/D15/counting/dnf.go region=kl-trial
// trial draws a clause j with the chance |S_j|/sum, a uniform assignment a in
// S_j, and reports whether j is the first clause that a satisfies.
func (k *klSampler) trial(rng *rand.Rand) bool {
    u := rng.Int64N(k.tot)
    j := sort.Search(len(k.cum), func(i int) bool { return k.cum[i] > u })
    c := k.f.Clauses[j]
    free := (uint64(1)<<uint(k.f.N) - 1) &^ (c.Pos | c.Neg)
    a := c.Pos | (rng.Uint64() & free)
    for i := 0; i < j; i++ {
        if k.f.Clauses[i].Sat(a) {
            return false
        }
    }
    return true
}

```

::: example ex:cntg-kl-three (Ba mệnh đề hội và bốn biến)
Lấy công thức
$$
(x_1 \wedge x_2) \vee (x_3 \wedge \neg x_2) \vee (x_3 \wedge x_4)
$$
theo các biến $x_1, \dots, x_4$. Mỗi mệnh đề hội có hai literal, nên $|S_1| = |S_2| = |S_3| = 4$ và $W = 12$. Hai mệnh đề hội đầu tiên không có nghiệm chung, vì một mệnh đề cần $x_2 = 1$ và mệnh đề kia cần $x_2 = 0$. Các nghiệm của $S_1 \cap S_3$ có $x_1 = x_2 = x_3 = x_4 = 1$, một phép gán. Các nghiệm của $S_2 \cap S_3$ có $x_2 = 0$ và $x_3 = x_4 = 1$, hai phép gán. Vậy nguyên lý bao hàm và loại trừ cho $|S| = 12 - 1 - 2 = 9$, và $p = \frac{9}{12} = \frac34$ (@fig:cntg-karp-luby).

Với $\varepsilon = \frac14$ và $\delta = \frac{1}{20}$, định lý đòi $N = \lceil 4 \cdot 3 \cdot 16 \rceil = 192$ lần thử trong mỗi lần chạy, và $25$ lần chạy, là số lẻ nhỏ nhất lớn hơn $8 \ln 20 \approx 23.97$. Chương trình `TestNumbersKarpLubyExample` thực hiện năm lần chạy với bộ sinh `rand.NewPCG(2026, 50)` và nhận được $8.6875$, $9.25$, $8.375$, $8.5625$ và $9.8125$, tất cả đều là bội của $\frac{12}{192} = \frac{1}{16}$. Một trung vị đầy đủ của $25$ lần chạy tiếp theo cho $9.125$.
:::

::: figure fig:cntg-karp-luby {fig=d15-cntg-karp-luby width=0.85}
$16$ phép gán của $x_1, \dots, x_4$ cho công thức của @ex:cntg-kl-three, dưới dạng các ô của một hình vuông: hàng cho $x_1 x_2$ và cột cho $x_3 x_4$. Ba tập $S_1$, $S_2$ và $S_3$ được vẽ viền, và mỗi nghiệm trong $9$ nghiệm mang chỉ số của mệnh đề hội đầu tiên của nó. $3$ cặp không phải là đầu tiên nằm trong $S_3$.
:::

Chương trình `TestNumbersKarpLubyRandom` rút $1000$ công thức ngẫu nhiên có từ $4$ đến $12$ biến và từ $1$ đến $8$ mệnh đề hội, mỗi mệnh đề có từ $1$ đến $4$ literal, với bộ sinh `rand.NewPCG(2026, 51)`. Nó so sánh bộ ước lượng trung vị với $\varepsilon = \frac14$ và $\delta = \frac{1}{20}$ với số đếm chính xác. Không ước lượng nào trong $1000$ ước lượng có sai số tương đối lớn hơn $\frac14$, và sai số tương đối lớn nhất là $0.0500$. Định lý cho phép khoảng $50$ lần thất bại. Ở đây, bất đẳng thức Chebyshev và mẹo trung vị cho các cận còn rất xa mới chặt.

::: remark rem:cntg-fair-coins (Chỉ dùng đồng xu cân đối)
Để rút $j$ với xác suất $|S_j|/W$, một chương trình rút một số nguyên đều $z$ trong $[0, W)$ và tìm $j$ bằng các tổng dồn của các kích thước. Một máy chỉ có các đồng xu cân đối có thể rút $b = \lceil \log_2 W \rceil$ bit, và do đó rút một $z$ đều trong $[0, 2^b)$. Nếu $z \ge W$, hãy tính lần thử đó là một lần trượt. Khi đó một lần trúng có xác suất $|S|/2^b \ge |S|/(2W) \ge 1/(2m)$, ước lượng là $2^b H/N$, và gấp đôi số lần thử là đủ. D14 Chương 7 chứng minh sơ đồ ở dạng này.
:::

::: check chk:cntg-karp-luby

1. Trong @ex:cntg-kl-three, hãy liệt kê ba cặp $(j, a)$ không phải là đầu tiên.
2. Vì sao sơ đồ thất bại với một công thức ở dạng chuẩn hội, tức là một hội của các tuyển?
:::
