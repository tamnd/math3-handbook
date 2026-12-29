---
title: "Băm hoàn hảo"
source: content/D15-randomized-algorithms/03-randomized-hashing/03-hash-fks.md
source_hash: "17dbb6b6"
translator: agent
reviewed_by: ""
---

Với nối chuỗi, một phép tra cứu riêng lẻ vẫn có thể chậm. Giả sử tập $S$ cố định và chỉ có các phép tra cứu. Ta có thể lưu $S$ trong $O(n)$ ô sao cho mỗi phép tra cứu tốn $O(1)$ bước trong trường hợp xấu nhất không? Một hàm $h$ là hoàn hảo đối với $S$ nếu nó là đơn ánh trên $S$. Với một hàm hoàn hảo, mỗi ô chứa nhiều nhất một khóa, và một phép tra cứu đọc một ô. **Băm hoàn hảo** dựng một hàm như vậy một cách ngẫu nhiên. Fredman, Komlós và Szemerédi làm được điều này năm 1984 với hai tầng hàm [@fredmankomlosszemeredi1984]. Phương pháp này được gọi là **băm hoàn hảo FKS**.

Một tầng không đủ với $O(n)$ ô. Đặt $n$ khóa vào $m$ ô bằng một hàm phổ quát. Số cặp xung đột kỳ vọng nhiều nhất là $\binom{n}{2}/m$, và số này nhỏ hơn $1$ chỉ khi $m > n(n - 1)/2$. Đây lại là bài toán ngày sinh (@prop:birthday). Ý tưởng của FKS là chấp nhận các xung đột ở tầng thứ nhất, rồi giải quyết mỗi ô bằng một bảng cỡ bình phương của riêng nó.

Trong mục này, $p$ là một số nguyên tố, các khóa nằm trong $\mathbb{F}_p = \{0, \dots, p - 1\}$, và “một hàm vào $s$ ô” nghĩa là một hàm $x \mapsto ((ax + b) \bmod p) \bmod s$ với $1 \le a \le p - 1$ và $0 \le b \le p - 1$ được rút đều, như trong @thm:dst-universal. Với $s = 1$, ta dùng hàm hằng $0$.

::: algorithm alg:hash-fks (Bảng hoàn hảo của Fredman, Komlós và Szemerédi)
Đầu vào: một tập $S \subseteq \mathbb{F}_p$ gồm $n \ge 2$ khóa, trong đó $p$ là một số nguyên tố với $p > n^2$.

1. Rút một hàm $h$ vào $n$ ô. Đặt $S_i = \{x \in S : h(x) = i\}$ và $b_i = |S_i|$ với $i = 0, \dots, n - 1$.
2. Nếu $\sum_i b_i^2 \ge 4n$, quay lại bước 1.
3. Với mỗi $i$ có $b_i \ge 1$:
4. $\quad$ rút một hàm $h_i$ vào $b_i^2$ ô, và đặt mỗi $x \in S_i$ vào ngăn $h_i(x)$ của một bảng $T_i$ gồm $b_i^2$ ngăn;
5. $\quad$ nếu hai khóa của $S_i$ rơi vào cùng một ngăn, xóa trắng $T_i$ và quay lại bước 4.
6. Trả về $h$, các hàm $h_i$ và các bảng $T_i$. Để tra cứu $x$, tính $i = h(x)$; nếu $b_i = 0$, trả lời “không”; nếu không, trả lời “có” đúng khi ngăn $h_i(x)$ của $T_i$ chứa $x$.
:::

Mỗi ngăn chứa một khóa và giá trị của nó. Dưới đây là tầng thứ hai trong mã Go của chương, trong đó `cells[i]` là $S_i$ và các ngăn rỗng chứa số $p$, số này không phải là một khóa.

```go file=examples/D15/hashing/hashing.go region=fks
t.Second = make([]UHash, n)
t.Slots = make([][]uint64, n)
t.Tries2 = make([]int, n)
for i, c := range cells { // second level: draw until there is no collision
    s := uint64(len(c) * len(c))
    if s == 0 {
        continue
    }
    for ok := false; !ok; {
        t.Tries2[i]++
        t.Second[i] = RandomUHash(p, s, rng)
        t.Slots[i] = make([]uint64, s)
        for j := range t.Slots[i] {
            t.Slots[i][j] = p
        }
        ok = true
        for _, x := range c {
            j := t.Second[i].Eval(x)
            if t.Slots[i][j] != p {
                ok = false
                break
            }
            t.Slots[i][j] = x
        }
    }
}
```

::: theorem thm:hash-fks (Băm hoàn hảo FKS) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $p$ là một số nguyên tố, cho $n \ge 2$ với $n^2 < p$, và cho $S \subseteq \mathbb{F}_p$ có $n$ khóa. Chạy @alg:hash-fks trên $S$, với các lần rút độc lập.

1. Mỗi lần thử của các bước 1 và 2 thành công với xác suất lớn hơn $\frac{1}{2}$, nên số lần thử kỳ vọng ở tầng thứ nhất nhỏ hơn $2$.
2. Với mỗi $i$ có $b_i \ge 2$, mỗi lần thử của các bước 4 và 5 thành công với xác suất lớn hơn $\frac{1}{2}$, nên số lần thử kỳ vọng cho ô $i$ nhỏ hơn $2$. Với $b_i = 1$, lần thử đầu tiên thành công.
3. Kết quả có $n$ ô ở tầng thứ nhất, ít hơn $4n$ ngăn ở tầng thứ hai và $n + 1$ hàm. Một phép tra cứu tính hai hàm và đọc một ngăn của $T_i$, với mọi khóa, trong trường hợp xấu nhất.
4. Nếu các phép tính số học theo môđun $p$ mất một bước thì thời gian chạy kỳ vọng là $O(n)$.
:::

::: proof
*Tầng thứ nhất.* Các giả thiết của @thm:dst-universal đúng với $m = n$, vì $2 \le n < n^2 < p$. Gọi $C$ là số cặp $\{x, y\}$ gồm hai khóa khác nhau của $S$ với $h(x) = h(y)$. Một ô có $b_i$ khóa chứa $\binom{b_i}{2}$ cặp như vậy, nên
$$ \sum_{i=0}^{n-1} b_i^2 = \sum_{i=0}^{n-1} \Bigl(b_i + 2\binom{b_i}{2}\Bigr) = n + 2C . $$
Mỗi cặp xung đột với xác suất nhiều nhất $\frac{1}{n}$, theo @thm:dst-universal. Theo tính tuyến tính của kỳ vọng, $\mathbb{E}C \le \binom{n}{2}\frac{1}{n} = \frac{n - 1}{2}$, nên $\mathbb{E}\sum_i b_i^2 \le 2n - 1$. Bất đẳng thức Markov (@thm:markov-inequality) cho
$$ \mathbb{P}\Bigl(\sum_i b_i^2 \ge 4n\Bigr) \le \frac{2n - 1}{4n} < \frac{1}{2} . $$
Vậy mỗi lần thử thành công với một xác suất $s > \frac{1}{2}$. Các lần thử độc lập, nên số lần thử có phân phối hình học với trung bình $1/s < 2$.

*Tầng thứ hai.* Cố định kết quả của tầng thứ nhất, và cho $b_i \ge 2$. Khi đó $4 \le b_i^2 \le n^2 < p$, nên @thm:dst-universal áp dụng được với $m = b_i^2$. Gọi $D$ là số cặp khóa của $S_i$ với $h_i(x) = h_i(y)$. Khi đó
$$ \mathbb{E}D \le \binom{b_i}{2}\frac{1}{b_i^2} = \frac{b_i - 1}{2b_i} < \frac{1}{2} , $$
và $\mathbb{P}(D \ge 1) \le \mathbb{E}D < \frac{1}{2}$ theo bất đẳng thức Markov. Vậy mỗi lần thử thành công với xác suất lớn hơn $\frac{1}{2}$, và số lần thử kỳ vọng nhỏ hơn $2$. Nếu $b_i = 1$, bảng có một ngăn và hàm hằng $0$ đặt khóa vào đó.

*Kích thước và phép tra cứu.* Tầng thứ nhất có $n$ ô, mỗi ô chứa $b_i$, hai số của $h_i$ và một con trỏ tới $T_i$. Tầng thứ hai có $\sum_i b_i^2 < 4n$ ngăn theo bước 2. Một phép tra cứu tính $h(x)$ và $h_i(x)$ và đọc một ngăn, dù $x$ và $S$ là gì.

*Thời gian.* Một lần thử ở tầng thứ nhất mất nhiều nhất $c_1 n$ bước với một hằng số $c_1$, và số lần thử kỳ vọng ít hơn $2$. Một lần thử cho ô $i$ xóa trắng $b_i^2$ ngăn và đặt $b_i$ khóa, trong nhiều nhất $c_2 b_i^2$ bước. Khi biết tầng thứ nhất, chi phí kỳ vọng cho ô $i$ nhiều nhất là $2c_2 b_i^2$, và tổng trên các ô nhỏ hơn $8c_2 n$, cộng với $O(n)$ cho các ô rỗng.
:::

Chứng minh chỉ dùng tính phổ quát, ở cả hai tầng, cho các cặp khóa. Giả thiết $p > n^2$ chỉ dùng để có $b_i^2 < p$ với mọi số khóa $b_i \le n$ có thể có của một ô.

::: example ex:hash-fks-small (Sáu khóa theo môđun 31)
Fredman, Komlós và Szemerédi minh họa phương pháp của họ bằng tập $S = \{2, 4, 5, 15, 18, 30\}$ và số nguyên tố $p = 31$ [@fredmankomlosszemeredi1984]. Ở đây $n = 6$ và $p < n^2$, nhưng mọi ô dưới đây có $b_i \le 2$ và $b_i^2 = 4 < 31$, và đó là điều chứng minh cần. Giả sử lần rút đầu tiên là $a = 2$, $b = 0$, nên $h(x) = (2x \bmod 31) \bmod 6$. Các giá trị là
$$ h(2) = 4,\ h(4) = 2,\ h(5) = 4,\ h(15) = 0,\ h(18) = 5,\ h(30) = 5 , $$
vì $2 \cdot 18 = 36 \equiv 5$ và $2 \cdot 30 = 60 \equiv 29 \pmod{31}$. Vậy $S_0 = \{15\}$, $S_2 = \{4\}$, $S_4 = \{2, 5\}$ và $S_5 = \{18, 30\}$, và $\sum_i b_i^2 = 1 + 1 + 4 + 4 = 10 < 24$. Lần thử đầu tiên thành công.

Ô $4$ nhận một bảng gồm $4$ ngăn. Lần rút $a = 1$, $b = 0$ cho $h_4(x) = x \bmod 4$, nên $2$ vào ngăn $2$ và $5$ vào ngăn $1$, không có xung đột. Ô $5$ cũng nhận $4$ ngăn. Lần rút $a = 1$, $b = 0$ gửi cả $18$ và $30$ vào ngăn $2$. Lần rút $a = 2$, $b = 0$ gửi cả hai vào ngăn $1$. Lần rút $a = 3$, $b = 0$ cho $54 \equiv 23$ và $90 \equiv 28 \pmod{31}$, nên $18$ vào ngăn $3$ và $30$ vào ngăn $0$. @fig:hash-fks cho thấy kết quả, với tổng cộng $10$ ngăn.

Một phép tra cứu $5$ tính $h(5) = 4$ và $h_4(5) = 1$, và tìm thấy $5$ trong ngăn $1$ của $T_4$. Một phép tra cứu $7$ tính $h(7) = 14 \bmod 6 = 2$, và thấy $4 \ne 7$ trong ngăn duy nhất của $T_2$, nên câu trả lời là “không”.
:::

::: figure fig:hash-fks {fig=d15-hash-fks width=0.8}
Bảng hoàn hảo của @ex:hash-fks-small. Tầng thứ nhất $h(x) = (2x \bmod 31) \bmod 6$ có sáu ô. Các ô $0$ và $2$ chứa $15$ và $4$ trong các bảng một ngăn. Các ô $4$ và $5$ chứa mỗi ô hai khóa trong các bảng bốn ngăn, với các hàm tầng thứ hai $(ax \bmod 31) \bmod 4$ với $a = 1$ và $a = 3$. Các ô $1$ và $3$ rỗng.
:::

Phép thử `TestFKSBuilds` dựng $10^4$ bảng cho một tập gồm $n = 1000$ khóa nhỏ hơn $p = 2^{31} - 1$, với bộ sinh `rand.NewPCG(2026, 3)` của Go cho các khóa và các hàm. Giá trị lớn nhất của $\sum_i b_i^2$ là $2198$, thấp hơn nhiều so với $4n = 4000$. Trung bình $1999.18$ cách cận $2n - 1 = 1999$ không quá một sai số chuẩn ($0.447$, trên $10^4$ lần dựng). Mọi lần thử ở tầng thứ nhất đều thành công ngay, và số lần thử trung bình ở tầng thứ hai cho mỗi ô không rỗng là $1.155$.

::: pitfall pit:hash-fks-linear (Vì sao tầng thứ hai có cỡ bình phương)
Một bảng thứ hai gồm $b_i$ ngăn cho $b_i$ khóa của một ô không dùng được: bất đẳng thức Markov không cho gì với $(b_i - 1)/2$ xung đột kỳ vọng. Với một hàm ngẫu nhiên, xác suất để không có xung đột nào là $b_i!/b_i^{b_i}$, và số này nhỏ hơn $0.04$ ngay từ $b_i = 5$. Bình phương $b_i^2$ làm cho số xung đột kỳ vọng nhỏ hơn $\frac{1}{2}$, và tầng thứ nhất giữ cho tổng các bình phương là tuyến tính.
:::

::: check chk:hash-fks

1. Trong @ex:hash-fks-small, một phép tra cứu $18$ đọc ngăn nào của bảng nào?
2. Nếu tầng thứ nhất đặt cả $n$ khóa vào một ô, $\sum_i b_i^2$ bằng bao nhiêu, và bước 2 có chấp nhận nó không?
3. Chứng minh của @thm:hash-fks dùng giả thiết $p > n^2$ ở đâu?
:::
