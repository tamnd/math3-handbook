---
title: Dãy con tăng dài nhất
source: content/D4-probabilistic-method/07-exposure-martingales/06-expo-lis.md
source_hash: "84a878c7"
translator: agent
reviewed_by: ""
---

Cho $\sigma$ là một hoán vị ngẫu nhiên đều của $[n]$, và gọi $L_n$ là độ dài của một [[longest-increasing-subsequence|dãy con tăng dài nhất]] của $\sigma(1), \dots, \sigma(n)$. Mục này cho thấy rằng $L_n$ có cỡ $\sqrt{n}$, và với xác suất cao nó nằm trong một cửa sổ cỡ $n^{1/4}$ quanh trung vị của nó. @fig:expo-lis cho thấy một mẫu.

::: figure fig:expo-lis {fig=d4-expo-lis width=1}
Năm mươi điểm $(i, \sigma(i))$ của một hoán vị ngẫu nhiên $\sigma$ của $[50]$ (hạt giống 13). Một đường đi lên nối 12 điểm trong số đó, tạo thành một dãy con tăng dài nhất. Để so sánh, $2\sqrt{50} \approx 14.14$.
:::

## Sắp xếp patience

Trong D1, ta tính $L_n$ bằng sắp xếp patience (@alg:patience-sorting, @prop:patience-sorting): số chồng sau cùng là độ dài của một dãy con tăng dài nhất. Một phép tìm kiếm nhị phân tìm chồng cho mỗi giá trị, nên thời gian chạy là $O(n \log n)$.

::: algorithm alg:expo-patience (Sắp xếp patience với tìm kiếm nhị phân)
**Đầu vào:** một danh sách số thực $a_1, \dots, a_n$. **Đầu ra:** độ dài của một dãy con tăng ngặt dài nhất.

1. Bắt đầu với một danh sách rỗng $T$ chứa các đỉnh chồng.
2. Với $i = 1, \dots, n$, tìm bằng tìm kiếm nhị phân vị trí đầu tiên $j$ có $T_j \ge a_i$.
3. Nếu không có $j$ như vậy, nối $a_i$ vào cuối $T$. Nếu có, đặt $T_j = a_i$.
4. Trả về độ dài của $T$.
:::

```go file=examples/D4/lis/lis.go region=patience
// Length gives the length of a longest strictly increasing subsequence of a. It deals the values onto piles from
// left to right: a value goes onto the leftmost pile whose top is at least the value, or starts a new pile on the
// right. The tops increase from left to right, and the number of piles is the answer.
func Length(a []float64) int {
    var tops []float64
    for _, x := range a {
        i := sort.SearchFloat64s(tops, x) // the first pile whose top is >= x
        if i == len(tops) {
            tops = append(tops, x)
        } else {
            tops[i] = x
        }
    }
    return len(tops)
}
```

Phép thử `TestKnown` kiểm tra thứ tự đồng nhất, thứ tự đảo ngược, danh sách rỗng và một danh sách có giá trị bằng nhau. Phép thử `TestAgainstQuadratic` so sánh `Length` với quy hoạch động bậc hai trên 200 danh sách ngẫu nhiên (hạt giống 1). Phép thử `TestOneValue` kiểm tra trong 100 trường hợp ngẫu nhiên (hạt giống 2) rằng đổi một trong 500 giá trị làm độ dài thay đổi không quá 1.

## Cỡ của trung bình

Gọi $D_n$ là độ dài của một dãy con giảm dài nhất của $\sigma$. Theo định lý Erdős-Szekeres (D1, @thm:erdos-szekeres), một dãy gồm $n$ số thực phân biệt với $L_n \le r$ và $D_n \le s$ có $n \le rs$. Với $r = L_n$ và $s = D_n$, điều này cho $L_n D_n \ge n$ với mọi hoán vị.

::: proposition prop:expo-lis-size (Cỡ của $L_n$) {lean="none: random permutations and increasing subsequences; the proof is long"}
Cho $n \ge 1$.

1. Ta có $\mathbb{E} L_n \ge \sqrt{n}$.
2. Với mỗi số nguyên $k \ge 1$, ta có $\mathbb{P}(L_n \ge k) \le n^k/(k!)^2 \le (e^2 n/k^2)^k$.
3. Nếu $m_n$ là số nguyên nhỏ nhất thỏa $\mathbb{P}(L_n \le m_n) \ge 1/2$ thì $m_n$ là một trung vị của $L_n$, và $m_n \le 3\sqrt{n}$.
:::

::: proof
1. Danh sách đảo ngược $\sigma(n), \dots, \sigma(1)$ cũng là một hoán vị ngẫu nhiên đều, và các dãy con tăng dài nhất của nó là các dãy con giảm dài nhất của $\sigma$. Vậy $D_n$ có cùng phân phối với $L_n$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $\mathbb{E} L_n = \mathbb{E}[(L_n + D_n)/2] \ge \mathbb{E} \sqrt{L_n D_n} \ge \sqrt{n}$.
2. Với một tập $S \subseteq [n]$ gồm $k$ vị trí, các giá trị của $\sigma$ trên $S$ có thứ tự ngẫu nhiên đều, nên chúng tăng với xác suất $1/k!$. Có $\binom{n}{k} \le n^k/k!$ tập như vậy, và cận hợp (P1, @thm:union-bound) cho bất đẳng thức thứ nhất. Bất đẳng thức thứ hai suy ra từ $k! \ge (k/e)^k$, điều này đúng vì trong bất đẳng thức $e^k \ge k^k/k!$, vế phải là một số hạng của chuỗi cho $e^k$.
3. Một biến nhận giá trị nguyên có trung vị nguyên $m_n$, như trong @sec:expo-talagrand. Đặt $k = \lfloor 3\sqrt{n} \rfloor + 1$, sao cho $k > 3\sqrt{n}$ và $k \ge 4$. Theo phần 2, $\mathbb{P}(L_n \ge k) \le (e^2/9)^k \le (e^2/9)^4 \approx 0.4545 < 1/2$. Vậy $\mathbb{P}(L_n \le k - 1) > 1/2$, và $m_n \le k - 1 \le 3\sqrt{n}$.
:::

Vershik và Kerov [@vershik1977] cùng Logan và Shepp [@logan1977] đã chứng minh rằng $\mathbb{E} L_n/\sqrt{n} \to 2$. Ta không chứng minh điều này, và các kết quả dưới đây chỉ dùng @prop:expo-lis-size.

## Một cửa sổ cỡ $n^{1/4}$

Bất đẳng thức hiệu bị chặn áp dụng được cho $L_n$. Cho $U_1, \dots, U_n$ độc lập và phân phối đều trên $[0, 1]$. Với xác suất 1, các giá trị của chúng phân biệt, và thứ hạng của chúng tạo thành một hoán vị ngẫu nhiên đều. Vì vậy độ dài của một dãy con tăng dài nhất của $U_1, \dots, U_n$ có phân phối của $L_n$. Đổi một $U_i$ làm độ dài này thay đổi không quá 1. Không gian của các $U_i$ không hữu hạn, nhưng dạng tổng quát [@mcdiarmid1989], hoặc phép rời rạc hóa trong chứng minh của @thm:expo-lis, cho $\mathbb{P}(|L_n - \mathbb{E} L_n| \ge u) \le 2 e^{-2u^2/n}$. Cận này chỉ nhỏ khi $u$ có cỡ $\sqrt{n}$, tức là cỡ của chính $L_n$. Bất đẳng thức Talagrand làm tốt hơn, vì $L_n$ là một hàm có chứng nhận.

::: theorem thm:expo-lis (Sự tập trung của dãy con tăng dài nhất) {lean="none: rests on thm:expo-certifiable"}
Cho $n \ge 1$, cho $m_n$ là trung vị trong @prop:expo-lis-size, và cho $0 < s \le n^{1/4}$. Khi đó
$$ \mathbb{P}\big( |L_n - m_n| \ge s n^{1/4} \big) \le 4 e^{-s^2/16} . $$ {#eq:expo-lis}
:::

::: proof
Trước hết ta chứng minh rằng với mỗi số nguyên $b \ge 1$ và mỗi $t > 0$,
$$ \mathbb{P}\big( L_n \le b - t\sqrt{b} \big) \, \mathbb{P}(L_n \ge b) \le e^{-t^2/4} . $$ {#eq:expo-lis-product}
Không gian của các $U_i$ không hữu hạn, nên ta dùng một không gian hữu hạn. Cho $K \ge 2$, đặt $\xi_i = \lceil K U_i \rceil$, và gọi $f_K(\xi)$ là độ dài của một dãy con tăng ngặt dài nhất của $\xi_1, \dots, \xi_n$. Các $\xi_i$ độc lập và phân phối đều trên $[K]$. Hàm $f_K$ là một hàm có chứng nhận: nếu $f_K(y) \ge s$ thì $s$ vị trí của một dãy con tăng ngặt có độ dài $s$ chứng nhận điều đó. Đổi một tọa độ làm $f_K$ thay đổi không quá 1. Vậy @thm:expo-certifiable cho @eq:expo-lis-product với $f_K(\xi)$ thay cho $L_n$. Nếu các $\xi_i$ phân biệt thì chúng có cùng thứ tự với các $U_i$, và $f_K(\xi)$ bằng độ dài ứng với các $U_i$. Hai $\xi_i$ cho trước bằng nhau với xác suất $1/K$, nên cận hợp cho thấy hai độ dài khác nhau với xác suất không quá $\binom{n}{2}/K$. Do đó mỗi xác suất trong @eq:expo-lis-product cho $f_K(\xi)$ khác xác suất tương ứng cho $L_n$ không quá $\binom{n}{2}/K$. Cho $K \to \infty$.

Đặt $u = s n^{1/4}$ và $m = m_n$, và lưu ý rằng $m \ge 1$ vì $L_n \ge 1$. Với đuôi dưới, ta lấy $b = m$ và $t = u/\sqrt{m}$ trong @eq:expo-lis-product, rồi chia cho $\mathbb{P}(L_n \ge m) \ge 1/2$. Vì $m \le 3\sqrt{n}$,
$$ \mathbb{P}(L_n \le m - u) \le 2 e^{-u^2/(4m)} \le 2 e^{-u^2/(12\sqrt{n})} = 2 e^{-s^2/12} . $$
Với đuôi trên, đặt $b = \lceil m + u \rceil$ và $t = (b - m)/\sqrt{b}$, sao cho $b - t\sqrt{b} = m$. Khi đó $\mathbb{P}(L_n \le b - t\sqrt{b}) = \mathbb{P}(L_n \le m) \ge 1/2$, và @eq:expo-lis-product cho $\mathbb{P}(L_n \ge b) \le 2 e^{-(b - m)^2/(4b)}$. Ánh xạ $y \mapsto (y - m)^2/y$ tăng khi $y \ge m$, và $b \ge m + u$, nên $(b - m)^2/b \ge u^2/(m + u)$. Vì $s \le n^{1/4}$ nên $u \le \sqrt{n}$ và $m + u \le 4\sqrt{n}$. Vì $L_n$ là số nguyên nên $\mathbb{P}(L_n \ge m + u) = \mathbb{P}(L_n \ge b)$, do đó
$$ \mathbb{P}(L_n \ge m + u) \le 2 e^{-u^2/(16\sqrt{n})} = 2 e^{-s^2/16} . $$
Tổng của hai đuôi không quá $4 e^{-s^2/16}$.
:::

Với $n = 10^4$ ta có $n^{1/4} = 10$. Cách chọn $s = 4\sqrt{\ln 40} \approx 7.683$ làm cận trong @eq:expo-lis bằng $4/40 = 0.1$, nên với xác suất ít nhất $0.9$, $L_n$ cách trung vị của nó không quá $76.83$. @fig:expo-lis-law cho thấy cửa sổ này quanh trung vị mẫu của 500 mẫu, và @fig:expo-tails so sánh hai cận đuôi với các mẫu.

::: figure fig:expo-lis-law {fig=d4-expo-lis-law width=1}
Độ dài của một dãy con tăng dài nhất của 500 danh sách ngẫu nhiên gồm $10^4$ giá trị (hạt giống 12). Các độ dài chạy từ 181 đến 205, với trung vị mẫu 192, trung bình mẫu 192.316 và độ lệch chuẩn mẫu 4.37. Một đường nét đứt đánh dấu $2\sqrt{n} = 200$. Dấu ngoặc là cửa sổ từ 115.17 đến 268.83 quanh trung vị mẫu, mà ngoài cửa sổ đó @thm:expo-lis cho phép xác suất không quá 0.1.
:::

::: figure fig:expo-tails {fig=d4-expo-tails width=1}
Các cận đuôi cho $L_n$ với $n = 10^4$. Cận hiệu bị chặn $2\exp(-2u^2/10^4)$ bằng $0.2707$ tại $u = 100$ và chỉ nhỏ hơn 1 từ $u = 58.9$. Cận $4\exp(-u^2/1600)$ của @thm:expo-lis nhỏ hơn 1 từ $u = 47.1$ và bằng $0.0077$ tại $u = 100$. Tỉ lệ quan sát được trong 500 mẫu của @fig:expo-lis-law có $|L_n - 192| \ge u$ là $0.31$ tại $u = 5$, $0.03$ tại $u = 10$ và bằng 0 từ $u = 14$ (hạt giống 12).
:::

Hai cận có tâm khác nhau, trung bình và trung vị, nhưng ở đây cả hai đều cách 192 vài đơn vị. Các mẫu cho thấy cửa sổ $n^{1/4}$ vẫn còn quá rộng: độ lệch chuẩn mẫu là $4.37$, gần với $n^{1/6} \approx 4.64$. Baik, Deift và Johansson [@baikdeiftjohansson1999] đã chứng minh rằng $(L_n - 2\sqrt{n})/n^{1/6}$ hội tụ theo phân phối về phân phối Tracy-Widom của lý thuyết ma trận ngẫu nhiên. Bất đẳng thức Talagrand không đạt tới số mũ $1/6$.

::: check chk:expo-lis
1. Hãy dùng phần 2 của @prop:expo-lis-size để chặn $\mathbb{P}(L_{100} \ge 40)$.
2. Tại sao chứng minh của @thm:expo-lis cần cận $m_n \le 3\sqrt{n}$?
3. Với $n = 10^4$, giá trị $s$ nào làm cận trong @eq:expo-lis bằng $0.01$, và nửa độ rộng của cửa sổ là bao nhiêu?
:::
