---
title: "Các hàm bộ lạc"
source: content/D9-boolean-functions/02-influences/07-infl-tribes.md
source_hash: "7c16190b"
translator: agent
reviewed_by: ""
---

Phần mở đầu hỏi rằng trong một quy tắc công bằng, quyền lực của mỗi người bỏ phiếu có thể nhỏ đến mức nào. Bất đẳng thức Poincaré cho một cận dưới: một hàm có $\operatorname{Var}(f) = 1$ thì có $\mathbf{I}[f] \ge 1$, nên một tọa độ nào đó có độ ảnh hưởng ít nhất là $\frac{1}{n}$. Mục này đưa ra một quy tắc gần công bằng mà tổng độ ảnh hưởng chỉ vào khoảng $\ln n$. Khi đó mỗi độ ảnh hưởng xấp xỉ $\frac{\ln n}{n}$.

::: definition def:infl-tribes (Hàm bộ lạc) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $w, s \ge 1$ và $n = ws$. Chia các tọa độ thành $s$ *bộ lạc* $T_c = \{c w + 1, \dots, c w + w\}$ với $c = 0, \dots, s - 1$. **Hàm bộ lạc** $\mathrm{Tribes}_{w, s} : \{-1, 1\}^n \to \{-1, 1\}$ bằng $-1$ (“đúng”) khi có một $c$ để mọi tọa độ trong $T_c$ đều bằng $-1$. Trong trường hợp ngược lại, nó bằng $1$ (“sai”).
:::

Vậy kết quả là “đúng” khi có một bộ lạc nhất trí với “đúng”. Theo ngôn ngữ của các công thức, $\mathrm{Tribes}_{w, s}$ là một OR của $s$ AND rời nhau, mỗi AND có $w$ bit. @fig:infl-tribes cho thấy trường hợp $w = 3$ và $s = 5$. Hàm này là hàm tăng, và nó không đổi khi các bộ lạc đổi chỗ cho nhau, hoặc khi các thành viên của một bộ lạc đổi chỗ cho nhau.

::: figure fig:infl-tribes {fig=d9-infl-tribes width=0.85}
$\mathrm{Tribes}_{3, 5}$ dưới dạng một công thức: một OR của năm AND, mỗi AND có ba bit. Các chấm tô kín là “đúng”. Chỉ bộ lạc thứ ba nhất trí với “đúng”, nên kết quả là “đúng”. Ba thành viên của nó là các tọa độ then chốt của bộ phiếu này.
:::

Hình này cho thấy quy luật của các tọa độ then chốt. Cho $i \in T_c$. Nếu một bộ lạc khác nhất trí với “đúng” thì kết quả là “đúng” với cả hai giá trị của $x_i$. Nếu một thành viên khác của $T_c$ là “sai” thì bộ lạc $T_c$ là “sai” với cả hai giá trị của $x_i$, và các bộ lạc khác quyết định. Vậy $i$ là tọa độ then chốt khi và chỉ khi $w - 1$ thành viên kia của $T_c$ là “đúng” và không bộ lạc nào khác nhất trí với “đúng”. Các bộ lạc dùng những tọa độ rời nhau nên chúng độc lập, và

$$ \Pr[\mathrm{Tribes}_{w, s} = 1] = (1 - 2^{-w})^s , \qquad \operatorname{Inf}_i[\mathrm{Tribes}_{w, s}] = 2^{1 - w} (1 - 2^{-w})^{s - 1} . $$ {#eq:infl-tribes}

::: example ex:infl-tribes-three-five (Năm bộ lạc, mỗi bộ lạc ba người)
Với $w = 3$ và $s = 5$, một bộ lạc nhất trí với “đúng” với xác suất $\frac{1}{8}$. Vậy $\Pr[\text{sai}] = (\frac{7}{8})^5 = \frac{16807}{32768}$ và $\Pr[\text{đúng}] = \frac{15961}{32768} \approx 0.4871$. Mỗi tọa độ trong $15$ tọa độ có

$$ \operatorname{Inf}_i = \frac{1}{4} \Big( \frac{7}{8} \Big)^4 = \frac{2401}{16384} \approx 0.1465 , \qquad \mathbf{I} = 15 \cdot \frac{2401}{16384} = \frac{36015}{16384} \approx 2.198 . $$

Hàm đa số của $15$ bit có $\mathbf{I} = 15 \binom{14}{7} / 2^{14} \approx 3.142$, và hàm chẵn lẻ có $15$. Một phép đếm trên tất cả $2^{15}$ bộ phiếu cho đúng hai phân số mà công thức cho.
:::

Để có một quy tắc công bằng, ta muốn $(1 - 2^{-w})^s$ gần $\frac{1}{2}$. Với mỗi $w \ge 1$, gọi $s_w$ là số $s$ lớn nhất thỏa mãn $(1 - 2^{-w})^s \ge \frac{1}{2}$. Số $s$ này tồn tại vì các lũy thừa giảm về $0$, và $s_w \ge 1$ vì $1 - 2^{-w} \ge \frac{1}{2}$. Đặt $n_w = w s_w$.

::: proposition prop:infl-tribes (Độ ảnh hưởng của các hàm bộ lạc) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $w \ge 1$, $q = 1 - 2^{-w}$, $s = s_w$ và $f = \mathrm{Tribes}_{w, s}$ trên $n = n_w$ bit. Khi đó:

1. $(2^w - 1) \ln 2 - 1 < s \le 2^w \ln 2$;
2. $\frac{1}{2} - 2^{-w} < \Pr[f = -1] \le \frac{1}{2}$;
3. mỗi tọa độ có $\frac{2^{-w}}{q} \le \operatorname{Inf}_i[f] < \frac{2^{-w}}{q^2}$;
4. khi $w \to \infty$, $\operatorname{Inf}_i[f] = \frac{\ln n}{n} (1 + o(1))$ và $\mathbf{I}[f] = (\ln n)(1 + o(1))$.
:::

::: proof
Đặt $u = 2^{-w}$ và $L = -\ln q = -\ln(1 - u)$. Chuỗi $-\ln(1 - u) = \sum_{k \ge 1} u^k / k$ nằm giữa số hạng đầu của nó và $\sum_{k \ge 1} u^k$. Vậy $u \le L \le \frac{u}{1 - u} = \frac{u}{q}$.

Phần 1. Điều kiện $q^s \ge \frac{1}{2}$ chính là $s L \le \ln 2$. Vậy $s_w$ là số nguyên lớn nhất thỏa mãn $s \le \frac{\ln 2}{L}$. Khi đó $s \le \frac{\ln 2}{L} \le \frac{\ln 2}{u} = 2^w \ln 2$. Ngoài ra $s > \frac{\ln 2}{L} - 1 \ge \frac{q \ln 2}{u} - 1 = (2^w - 1) \ln 2 - 1$.

Phần 2. Theo cách chọn $s$, $q^s \ge \frac{1}{2} > q^{s + 1}$, nên $\frac{1}{2} \le q^s < \frac{1}{2q}$. Theo @eq:infl-tribes, $\Pr[f = -1] = 1 - q^s$. Vậy $\Pr[f = -1] \le \frac{1}{2}$, và $\Pr[f = -1] > 1 - \frac{1}{2q} = \frac{1}{2} - \frac{u}{2q} \ge \frac{1}{2} - u$, vì $q \ge \frac{1}{2}$.

Phần 3. Theo @eq:infl-tribes, $\operatorname{Inf}_i[f] = 2u q^{s - 1} = \frac{2u}{q} q^s$. Phần 2 cho $\frac{u}{q} \le \operatorname{Inf}_i[f] < \frac{u}{q^2}$.

Phần 4. Theo phần 1, $s u \to \ln 2$ khi $w \to \infty$. Ngoài ra $q \to 1$, nên phần 3 cho $s \operatorname{Inf}_i[f] \to \ln 2$. Tiếp theo, $\ln n = \ln w + \ln s = w \ln 2 + \ln w + \ln(s u)$. Số hạng cuối dần tới $\ln \ln 2$, và $\ln w / w \to 0$. Vậy $\ln n / w \to \ln 2$. Khi đó

$$ \frac{n \operatorname{Inf}_i[f]}{\ln n} = \frac{w}{\ln n} \cdot s \operatorname{Inf}_i[f] \to \frac{1}{\ln 2} \cdot \ln 2 = 1 . $$

Đây là khẳng định thứ nhất của phần 4. Khẳng định thứ hai suy ra từ đó, vì cả $n$ độ ảnh hưởng đều bằng nhau.
:::

Chương trình tìm $s_w$ chỉ bằng các số nguyên. Điều kiện $(1 - 2^{-w})^s \ge \frac{1}{2}$ là $2 (2^w - 1)^s \ge 2^{ws}$. Vòng lặp giữ `pow` $= 2 (2^w - 1)^s$, và `q` là $2^w - 1$.

```go file=examples/D9/influence/influence.go region=tribes-s
s := 0
pow := big.NewInt(2) // 2 (2^w - 1)^s for s = 0
for {
    next := new(big.Int).Mul(pow, q)
    if next.Cmp(new(big.Int).Lsh(big.NewInt(1), uint(w*(s+1)))) < 0 {
        return s
    }
    pow, s = next, s+1
}
```

Với các phân số chính xác, chương trình cho bảng dưới đây. Các phép thử so sánh $s_w$ với cột $s$, và so sánh @eq:infl-tribes với một phép đếm trên hình lập phương cho năm cặp $(w, s)$ nhỏ.

| $w$ | $s_w$ | $n_w$ | $\Pr[\text{đúng}]$ | $\operatorname{Inf}_i$ | $\mathbf{I}$ | $\frac{n \operatorname{Inf}_i}{\ln n}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | $1$ | $1$ | $0.5$ | $1$ | $1$ | |
| $2$ | $2$ | $4$ | $0.4375$ | $0.375$ | $1.500$ | $1.082$ |
| $3$ | $5$ | $15$ | $0.4871$ | $0.1465$ | $2.198$ | $0.812$ |
| $4$ | $10$ | $40$ | $0.4755$ | $0.06993$ | $2.797$ | $0.758$ |
| $5$ | $21$ | $105$ | $0.4866$ | $0.03312$ | $3.478$ | $0.747$ |
| $6$ | $44$ | $264$ | $0.4999$ | $0.01588$ | $4.191$ | $0.752$ |
| $7$ | $88$ | $616$ | $0.4985$ | $0.007897$ | $4.865$ | $0.757$ |
| $8$ | $177$ | $1416$ | $0.4998$ | $0.003923$ | $5.555$ | $0.766$ |
| $9$ | $354$ | $3186$ | $0.4995$ | $0.001959$ | $6.241$ | $0.774$ |
| $10$ | $709$ | $7090$ | $0.4998$ | $0.0009779$ | $6.934$ | $0.782$ |
| $11$ | $1419$ | $15609$ | $0.4999$ | $0.0004886$ | $7.626$ | $0.790$ |
| $12$ | $2838$ | $34056$ | $0.4999$ | $0.0002442$ | $8.318$ | $0.797$ |

Cột cuối dần tới $1$ một cách chậm chạp. Chứng minh cho thấy vì sao: nó xấp xỉ $\frac{w \ln 2}{\ln n}$, và $\ln n$ vượt $w \ln 2$ khoảng $\ln(w \ln 2)$. Với $w = 12$, điều này cho $\frac{8.318}{10.436} \approx 0.797$.

Họ hàm gần cân bằng này chỉ có với các độ dài $n_w = 1, 4, 15, 40, 105, 264, 616, 1416, \dots$ trong bảng. Với các $n$ khác, hãy lấy $w$ lớn nhất có $n_w \le n$, và dùng $\mathrm{Tribes}_{w, s_w}$ trên $n_w$ tọa độ đầu. Các tọa độ còn lại là những tọa độ giả, có độ ảnh hưởng $0$. Thương $n_{w + 1} / n_w$ giảm từ $3.75$ tại $w = 2$ xuống $2.17$ tại $w = 12$, và nó dần tới $2$. Với $w$ cố định, độ dài xấu nhất là $n = n_{w + 1} - 1$, vì $n / \ln n$ tăng khi $n \ge 3$. Một phép thử của chương trình tính $n \operatorname{Inf}_i / \ln n$ tại các độ dài này với $w = 2, \dots, 12$. Mọi giá trị đều nằm giữa $1.52$ và $1.99$. Vậy với mỗi $n$ thỏa mãn $4 \le n \le 73800$, có một hàm Boole với $\Pr[\text{đúng}] \in (\frac{1}{2} - 2^{-w}, \frac{1}{2}]$ và với $\operatorname{MaxInf}[f] < 2 \frac{\ln n}{n}$. Khi $w \to \infty$, thừa số này tại độ dài xấu nhất dần tới $2$, vì $n_{w + 1} / n_w \to 2$ và $\ln n_{w + 1} / \ln n_w \to 1$.

::: check chk:infl-tribes

1. Tìm $\Pr[\mathrm{Tribes}_{2, 2} = -1]$ và độ ảnh hưởng của mỗi tọa độ, theo @eq:infl-tribes.
2. Trong $\mathrm{Tribes}_{w, s}$, một bộ phiếu có hai bộ lạc nhất trí với “đúng”. Nó có bao nhiêu tọa độ then chốt?
3. Vì sao $s_w$ tăng như $2^w \ln 2$ mà không như $2^w$?
:::
