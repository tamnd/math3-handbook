---
title: Chạy dài, tính khả nghịch và PageRank
source: content/P1-probability/12-markov/08-markov-ergodic.md
source_hash: "259e4024"
translator: agent
reviewed_by: ""
---

Định lý hội tụ nói về một thời điểm $n$. Một đường đi dài duy nhất của một xích cũng mang thông tin: tỉ lệ thời gian mà nó ở trong một trạng thái. Mục này chứng minh rằng tỉ lệ này tiến đến xác suất dừng. Sau đó nó cho một cách nhanh để tìm phân phối dừng của nhiều xích, và kết thúc với xích xếp hạng các trang web.

## Định lý ergodic

::: theorem thm:markov-ergodic (Định lý ergodic cho xích Markov)
Cho $(X_n)$ là một xích tối giản trên một tập hữu hạn $S$ với phân phối dừng $\pi$, và một phân phối ban đầu bất kỳ. Với mọi hàm $f : S \to \mathbb{R}$, với xác suất 1,
$$ \frac1n \sum_{t=0}^{n-1} f(X_t) \to \sum_{i \in S} \pi(i) f(i) \qquad (n \to \infty) . $$ {#eq:markov-ergodic}
Đặc biệt, tỉ lệ các thời điểm $t < n$ với $X_t = i$ tiến đến $\pi(i) = \frac{1}{\mathbb{E}_i[T_i]}$.
:::

::: proof (Phác thảo)
Lấy $f$ là hàm chỉ thị của một trạng thái $k$; một hàm $f$ tổng quát là một tổ hợp của các hàm này. Cho $\tau_1 < \tau_2 < \cdots$ là các thời điểm thăm $k$. Chúng hữu hạn với xác suất 1, vì một xích hữu hạn tối giản là hồi quy. Theo @prop:markov-restart tại mỗi lần thăm, các độ dài $\tau_{r+1} - \tau_r$ của các chuyến đi từ $k$ là độc lập, và mỗi độ dài có phân phối của $T_k$ dưới $\mathbb{P}_k$; @exr:markov-excursions chứng minh điều này. Kỳ vọng $\mathbb{E}_k[T_k]$ của nó hữu hạn theo @lem:markov-geometric-tail. Theo luật mạnh số lớn (@thm:strong-law), $\frac{\tau_r}{r} \to \mathbb{E}_k[T_k]$ với xác suất 1. Cho $V_n$ là số lần thăm $k$ trước thời điểm $n$, nên $\tau_{V_n} < n \le \tau_{V_n + 1}$. Chia cho $V_n$, đại lượng tiến đến $\infty$:
$$ \frac{\tau_{V_n}}{V_n} < \frac{n}{V_n} \le \frac{\tau_{V_n + 1}}{V_n + 1} \cdot \frac{V_n + 1}{V_n} . $$
Cả hai vế tiến đến $\mathbb{E}_k[T_k]$, nên $\frac{V_n}{n} \to \frac{1}{\mathbb{E}_k[T_k]} = \pi(k)$ theo @eq:markov-kac.
:::

Định lý cần tính tối giản nhưng không cần tính không tuần hoàn. Về lâu dài, xích Ehrenfest dành tỉ lệ $\frac38$ thời gian của nó ở trạng thái 1, mặc dù phân phối của $X_n$ không hội tụ. Định lý là luật số lớn cho một dãy phụ thuộc, và đó là kết quả mà Markov muốn có năm 1906.

Phép kiểm thử `TestOccupationMatchesStationary` chạy xích thời tiết trong $10^6$ ngày. Tỉ lệ các ngày nắng, nhiều mây và mưa là $0.4562$, $0.2823$ và $0.2614$, so với $0.4565$, $0.2826$ và $0.2609$. Đây là lý do gọi $\pi$ là phân phối dài hạn của thời tiết.

Định lý giới hạn trung tâm của Chương 11 cũng có một phiên bản cho xích. Với một xích hữu hạn tối giản, sai số $\frac1n \sum_{t<n} f(X_t) - \sum_i \pi(i) f(i)$, nhân với $\sqrt n$, hội tụ theo phân phối về một phân phối chuẩn. Phương sai của nó không phải là phương sai của $f$ dưới $\pi$: nó còn chứa các tương quan giữa $f(X_t)$ và $f(X_{t+s})$ với mọi độ trễ $s$. Ta phát biểu điều này mà không chứng minh; phần ghi chú cho một tài liệu tham khảo.

Định lý ergodic là nền tảng của Monte Carlo xích Markov. Để tính một trung bình $\sum_i \pi(i) f(i)$ trên một tập $S$ khổng lồ, hãy xây dựng một xích với phân phối dừng $\pi$, chạy nó, và lấy trung bình của $f$ dọc theo đường đi. Chương 13 xây dựng các xích như vậy.

## Xích khả nghịch

Giải $\pi P = \pi$ nghĩa là giải một phương trình cho mỗi trạng thái. Nhiều xích thỏa mãn một điều kiện mạnh hơn, với một phương trình cho mỗi cặp trạng thái, và các phương trình này thường dễ giải.

::: definition def:reversible-chain (Xích khả nghịch)
Một phân phối $\pi$ thỏa mãn các phương trình **cân bằng chi tiết** đối với $P$ nếu
$$ \pi(i) \, P(i, j) = \pi(j) \, P(j, i) \quad \text{với mọi trạng thái } i, j . $$ {#eq:markov-detailed-balance}
Một xích là **khả nghịch** nếu nó có một phân phối $\pi$ thỏa mãn @eq:markov-detailed-balance.
:::

::: proposition prop:detailed-balance-stationary (Cân bằng chi tiết cho một phân phối dừng)
Nếu $\pi$ thỏa mãn cân bằng chi tiết đối với $P$ thì $\pi$ là dừng. Hơn nữa, xích bắt đầu từ $\pi$ trông như nhau khi đi xuôi và đi ngược thời gian: với mọi $n$, đường đi $(X_n, X_{n-1}, \dots, X_0)$ có cùng phân phối với $(X_0, X_1, \dots, X_n)$.
:::

::: proof
Cộng @eq:markov-detailed-balance theo $i$: $\sum_i \pi(i) P(i, j) = \pi(j) \sum_i P(j, i) = \pi(j)$, vì hàng của $j$ có tổng bằng 1. Với khẳng định thứ hai, theo @eq:markov-path và cân bằng chi tiết áp dụng cho từng thừa số một,
$$ \pi(i_0) P(i_0, i_1) \cdots P(i_{n-1}, i_n) = P(i_1, i_0) \, \pi(i_1) P(i_1, i_2) \cdots P(i_{n-1}, i_n) = \cdots = \pi(i_n) P(i_n, i_{n-1}) \cdots P(i_1, i_0) . $$
Vế trái là xác suất để $X_0, \dots, X_n$ là đường đi $i_0, \dots, i_n$, và vế phải là xác suất để nó là đường đi ngược $i_n, \dots, i_0$.
:::

Nói bằng lời, @eq:markov-detailed-balance nói rằng ở trạng thái dừng, dòng từ $i$ đến $j$ bằng dòng từ $j$ đến $i$, với mọi cặp. Xích Ehrenfest là khả nghịch: $\binom{M}{k} 2^{-M} \frac{M - k}{M} = \binom{M}{k+1} 2^{-M} \frac{k + 1}{M}$, đây là đẳng thức thứ hai của @ex:markov-ehrenfest-stationary. Mọi xích chỉ di chuyển giữa các số nguyên kề nhau, như bài toán phá sản của con bạc, đều có dạng này.

Xích thời tiết không khả nghịch. Phân phối dừng của nó có các dòng
$$ \pi(0) P(0, 1) = \tfrac{21}{46} \cdot 0.2 = \tfrac{4.2}{46} , \qquad \pi(1) P(1, 0) = \tfrac{13}{46} \cdot 0.3 = \tfrac{3.9}{46} . $$
Số ngày nắng chuyển thành nhiều mây nhiều hơn số ngày nhiều mây chuyển thành nắng. Các dòng từ nhiều mây sang mưa và từ mưa sang nắng cũng vượt các dòng ngược lại, cùng một lượng $\frac{0.3}{46}$, nên thời tiết có một vòng tuần hoàn ròng: nắng, nhiều mây, mưa, nắng. Một bộ phim về thời tiết dừng chiếu ngược sẽ trông khác với bộ phim chiếu xuôi.

## Bước ngẫu nhiên trên đồ thị

::: example ex:markov-graph-walk (Phân phối dừng của một bước ngẫu nhiên trên đồ thị)
Cho $G$ là một đồ thị hữu hạn liên thông với tập cạnh $E$, và cho bước ngẫu nhiên di chuyển từ $u$ đến một đỉnh kề được chọn đều. Cho
$$ \pi(u) = \frac{\deg u}{2 |E|} . $$
Đây là một phân phối, vì các bậc có tổng bằng $2|E|$ theo bổ đề bắt tay (@thm:handshake). Với mỗi cạnh $uv$, $\pi(u) P(u, v) = \frac{\deg u}{2|E|} \cdot \frac{1}{\deg u} = \frac{1}{2|E|}$, đối xứng theo $u$ và $v$. Với một cặp không phải là cạnh, cả hai vế của @eq:markov-detailed-balance bằng 0. Vậy bước ngẫu nhiên là khả nghịch, và $\pi$ là phân phối dừng của nó theo @prop:detailed-balance-stationary. Bước ngẫu nhiên là tối giản, nên $\pi$ là phân phối dừng duy nhất, và bước ngẫu nhiên dành tỉ lệ $\frac{\deg u}{2|E|}$ thời gian của nó tại $u$. @fig:random-walk-graph cho thấy một đồ thị có 6 đỉnh và 8 cạnh, với các bậc $2, 2, 4, 3, 3, 2$. Trong $10^5$ bước, mỗi tỉ lệ thời gian sai khác với $\frac{\deg u}{16}$ không quá $0.005$.
:::

::: figure fig:random-walk-graph {fig=p1-random-walk-graph width=1}
(a) Một đồ thị có 6 đỉnh và 8 cạnh; mỗi đỉnh ghi bậc của nó. (b) Tỉ lệ thời gian mà bước ngẫu nhiên ở tại mỗi đỉnh trong $10^5$ bước (các cột), so với phân phối dừng $\frac{\deg u}{16}$ (các vạch nét đứt). Đỉnh bậc 4 nhận phần lớn nhất, $\frac{4}{16} = 0.25$.
:::

Phân phối không phụ thuộc vào hình dạng của đồ thị ngoài các bậc. Cùng với @eq:markov-kac, điều này cho các thời gian quay lại mà không cần tính toán. Một quân mã di chuyển trên một bàn cờ trống, ở mỗi bước đến một ô được chọn đều trong số các nước đi hợp lệ của nó. Đồ thị quân mã có 64 đỉnh và 168 cạnh, và một ô góc có bậc 2. Vậy một quân mã bắt đầu ở một góc quay lại góc đó sau trung bình $\frac{2 \cdot 168}{2} = 168$ nước đi.

## PageRank

Năm 1998 Sergey Brin và Larry Page xếp hạng các trang web bằng một xích Markov [@brin1998]. Một người lướt web ngẫu nhiên đọc một trang rồi đi theo một trong các liên kết của nó, được chọn đều. Một trang là quan trọng nếu người lướt web thường ở trên nó, tức là nếu xác suất dừng của nó lớn. Có hai vấn đề. Một trang không có liên kết nào giữ chân người lướt web, và web không tối giản. Brin và Page giải quyết cả hai bằng một bước nhảy: ở mỗi bước, với xác suất $d$ người lướt web đi theo một liên kết, và với xác suất $1 - d$ cô ấy nhảy đến một trang được chọn đều trong số tất cả $m$ trang. Một trang không có liên kết gửi cô ấy đến một trang đều. Ma trận là
$$ G(i, j) = \frac{1 - d}{m} + d \, \frac{\mathbb{1}[i \text{ có liên kết đến } j]}{\text{số liên kết trên trang } i} $$
với một trang $i$ có liên kết, và $G(i, j) = \frac1m$ với một trang không có liên kết. Mỗi phần tử của $G$ dương khi $d < 1$, nên xích tối giản và không tuần hoàn. Theo @thm:stationary-exists-unique nó có một phân phối dừng, PageRank, và theo @thm:markov-convergence phép lặp lũy thừa @alg:power-iteration tìm được nó từ mọi điểm xuất phát, với sai số không quá $C d^n$ (@exr:markov-pagerank-rate). Brin và Page dùng $d = 0.85$. Hàm `Google` xây dựng ma trận.

```go file=examples/P1/markov/markov.go region=google
n := len(out)
P := make([][]float64, n)
for i := range P {
    P[i] = make([]float64, n)
    if len(out[i]) == 0 { // a dead end: jump anywhere
        for j := range P[i] {
            P[i][j] = 1 / float64(n)
        }
        continue
    }
    for j := range P[i] {
        P[i][j] = (1 - d) / float64(n)
    }
    for _, j := range out[i] {
        P[i][j] += d / float64(len(out[i]))
    }
}
return P
```

::: example ex:markov-pagerank (Một web gồm sáu trang)
Đánh số sáu trang $0, \dots, 5$. Trang 0 liên kết đến 1 và 2, trang 1 đến 2, trang 2 đến 0, trang 3 đến 0, 2 và 4, trang 4 đến 3 và 5, và trang 5 không có liên kết nào. Với $d = 0.85$, phép lặp lũy thừa dừng sau 52 bước với dung sai $10^{-12}$, và PageRank là
$$ (0.3347, \ 0.1747, \ 0.3381, \ 0.0526, \ 0.0473, \ 0.0526) . $$
Các trang 0, 1 và 2 chỉ liên kết đến nhau, nên người lướt web ở lại giữa chúng cho đến khi cô ấy nhảy; chúng giữ khoảng $85\%$ thứ hạng. Trang 2 xếp thứ nhất: nó nhận liên kết từ ba trang. Một người lướt web ngẫu nhiên mà phép kiểm thử `TestPageRank` chạy trong $10^6$ bước dành các tỉ lệ $0.3347$, $0.1753$, $0.3382$, $0.0525$, $0.0472$, $0.0521$ thời gian của nó trên các trang, đúng như định lý ergodic nói.
:::

::: pitfall pit:markov-detailed-balance-not-needed
Cân bằng chi tiết là đủ cho một phân phối dừng, nhưng nó không cần thiết. Xích thời tiết có một phân phối dừng, và cân bằng chi tiết không đúng với nó. Để tìm $\pi$ cho một xích, hãy thử cân bằng chi tiết trước, vì nó dễ. Nếu các phương trình của nó vô nghiệm, hãy quay lại $\pi P = \pi$.
:::

::: check chk:markov-ergodic
1. Một bước ngẫu nhiên di chuyển trên đồ thị chu trình với 7 đỉnh. Nó dành tỉ lệ thời gian bao nhiêu tại mỗi đỉnh, và thời gian quay lại trung bình về một đỉnh là bao nhiêu?
2. Hãy chứng minh rằng xích của @ex:markov-three không khả nghịch. Gợi ý: hãy xem mũi tên từ 3 đến 1.
3. Một quân xe di chuyển trên một bàn cờ trống, ở mỗi bước đến một ô được chọn đều trong số 14 nước đi hợp lệ của nó. Thời gian quay lại trung bình về ô góc là bao nhiêu?
:::
