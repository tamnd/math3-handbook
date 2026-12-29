---
title: "Các số đều từ các từ"
source: content/C13-monte-carlo-methods/02-generating-random-variables/02-rvgn-uniform.md
source_hash: "e9dba6e5"
translator: agent
reviewed_by: ""
---

Một [[pseudorandom-generator|bộ sinh số giả ngẫu nhiên]] (P1, @def:pseudorandom-generator) là một ánh xạ tất định từ một trạng thái đến trạng thái tiếp theo, với một đầu ra cho mỗi trạng thái. Từ đó trở đi, P1 giả sử rằng một chương trình lấy được các số đều độc lập trên $(0, 1)$ (@rem:sim-ideal). Mục này xem xét những gì nằm bên dưới giả thiết đó. Trước hết, ta xem một số đều của máy tính là gì. Sau đó, ta nghiên cứu ba loại bộ sinh: các bộ sinh đồng dư tuyến tính, các bộ sinh tuyến tính trên trường $\mathbb{F}_2$ có hai phần tử, và các bộ sinh dựa trên bộ đếm.

## Số thực kép đều

Một số thực độ chính xác kép, gọi tắt là số thực kép, có 53 bit có nghĩa. Vậy mọi số $k \, 2^{-53}$ với $k$ nguyên và $0 \le k < 2^{53}$ đều là một số thực kép, không cần làm tròn. Phần lớn các thư viện, trong đó có Go, tạo một số đều từ một từ theo cách này.

::: definition def:rvgn-float-uniform (Số thực kép đều) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $B$ đều trên $\{0, 1, \dots, 2^{64} - 1\}$. Số thực kép đều tạo từ $B$ là
$$ U = 2^{-53} \lfloor B / 2^{11} \rfloor . $$
Nó nhận giá trị trong lưới $G = \{ k \, 2^{-53} : k = 0, 1, \dots, 2^{53} - 1 \}$.
:::

Kết quả tiếp theo cho biết $U$ gần một số đều trên $[0, 1]$ đến mức nào, và nó khác ở đâu.

::: proposition prop:rvgn-float-uniform (Số thực kép đều) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $U$ là số thực kép đều của @def:rvgn-float-uniform, và đặt $h = 2^{-53}$.

1. $U$ đều trên $G$: $\mathbb{P}(U = kh) = h$ với mỗi $k = 0, 1, \dots, 2^{53} - 1$.
2. Cho $g : [0, 1] \to \mathbb{R}$ thỏa mãn $\lvert g(x) - g(y) \rvert \le L \lvert x - y \rvert$. Khi đó
$$ \Big\lvert \mathbb{E} g(U) - \int_0^1 g(x) \, dx \Big\rvert \le \frac{L h}{2} = L \, 2^{-54} , $$
với dấu bằng khi $g(x) = x$ và $L = 1$.
3. $U$ không bao giờ nhận giá trị $1$, và không bao giờ nhận một giá trị trong khoảng $(0, 2^{-53})$. Nó nhận giá trị $0$ với xác suất $2^{-53}$.
:::

::: proof
1. Số nguyên $\lfloor B / 2^{11} \rfloor$ bằng $k$ khi và chỉ khi $B$ nằm trong $\{k \, 2^{11}, \dots, k \, 2^{11} + 2^{11} - 1\}$. Đây là $2^{11}$ trong $2^{64}$ từ đồng khả năng, nên $\mathbb{P}(U = kh) = 2^{11} / 2^{64} = h$.
2. Chia $[0, 1)$ thành các ô $I_k = [kh, (k + 1)h)$, mỗi ô ứng với một điểm của $G$. Mỗi ô có độ dài $h$, nên theo phần 1
$$ \mathbb{E} g(U) - \int_0^1 g(x) \, dx = \sum_{k=0}^{2^{53} - 1} \Big( h \, g(kh) - \int_{I_k} g(x) \, dx \Big) = \sum_{k} \int_{I_k} \big( g(kh) - g(x) \big) \, dx . $$
Với $x \in I_k$, giá trị tuyệt đối của số hạng dưới dấu tích phân không vượt quá $L (x - kh)$, và $\int_{I_k} L (x - kh) \, dx = L h^2 / 2$. Có $2^{53} = 1/h$ ô, nên giá trị tuyệt đối của tổng không vượt quá $L h / 2$. Với $g(x) = x$, phần 1 cho $\mathbb{E} U = h (0 + 1 + \dots + (2^{53} - 1)) = h \cdot \frac{(2^{53} - 1) 2^{53}}{2} = \frac12 - \frac{h}{2}$, trong khi $\int_0^1 x \, dx = \frac12$. Hiệu là $h/2$.
3. Điểm lớn nhất của $G$ là $1 - h$, và điểm dương nhỏ nhất là $h$. Theo phần 1, điểm $0$ có xác suất $h$.
:::

Vậy với các hàm Lipschitz, sai số $L \, 2^{-54} \approx 5.6 \cdot 10^{-17} L$ nhỏ hơn rất nhiều so với mọi sai số Monte Carlo. Vấn đề nằm ở hai đầu: $-\log U$ bằng vô cùng với xác suất $2^{-53}$. Vì thế @sec:rvgn-opening dùng $-\log(1 - U)$, là số không vượt quá $53 \log 2 = 36.7368$. Ở chỗ một phương pháp cần một số trong $(0, 1]$, mã nguồn dùng $1 - U$.

Bộ sinh của @sec:rvgn-opening là SplitMix64 của Steele, Lea và Flood [@steele2014]. Trạng thái của nó là một từ $s$. Mỗi bước cộng hằng số lẻ $\gamma = \mathtt{9e3779b97f4a7c15}$ theo môđun $2^{64}$ và trả về một bản sao đã trộn của trạng thái mới.

```go file=examples/C13/rng/splitmix.go region=splitmix
// Uint64 returns the next 64-bit word.
func (g *SplitMix64) Uint64() uint64 {
    g.state += 0x9e3779b97f4a7c15
    return Mix64(g.state)
}

// Mix64 is the output bijection of SplitMix64.
func Mix64(z uint64) uint64 {
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
    z = (z ^ (z >> 27)) * 0x94d049bb133111eb
    return z ^ (z >> 31)
}

// Uniform returns 2^-53 floor(B / 2^11) for the next word B: one of the
// 2^53 numbers k 2^-53 with 0 <= k < 2^53, each with probability 2^-53.
func Uniform(s Source) float64 {
    return float64(s.Uint64()>>11) * 0x1p-53
}
```

Vì $\gamma$ lẻ, các trạng thái $s + j \gamma \bmod 2^{64}$ đi qua tất cả các từ trong một chu kỳ. Mỗi dòng của Mix64 là một song ánh trên tập các từ, nên mỗi từ xuất hiện đúng một lần làm đầu ra. Tệp kiểm thử cố định đầu ra đầu tiên $\mathtt{e220a8397b1dcdaf}$ cho hạt giống $0$.

## Các bộ sinh đồng dư tuyến tính

P1 đã gặp họ bộ sinh lâu đời nhất, trong @eq:sim-lcg. Bây giờ ta chứng minh khuyết điểm chính của nó.

::: definition def:rvgn-lcg (Bộ sinh đồng dư tuyến tính) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $m \ge 2$, $a$ và $b$ là các số nguyên. **Bộ sinh đồng dư tuyến tính** với môđun $m$, hệ số nhân $a$ và số gia $b$ biến một hạt giống $x_0 \in \{0, \dots, m - 1\}$ thành dãy
$$ x_{k+1} = (a x_k + b) \bmod m , \qquad u_k = x_k / m . $$
Nó được gọi là nhân tính khi $b = 0$.
:::

Với $d \ge 1$, các điểm $(u_k, u_{k+1}, \dots, u_{k+d-1})$ nằm trong khối lập phương $[0, 1)^d$. Với một bộ sinh nhân tính, chúng nằm trên ít siêu phẳng song song. Marsaglia chứng minh điều này năm 1968 cho các bộ sinh nhân tính có $0 < x_k < m$ với mọi $k$ [@marsaglia1968, Theorem 1]. Marsaglia chứng minh phần 2 dưới đây bằng định lý Minkowski về vật lồi. Chương 5 của T2 chứng minh bổ đề Blichfeldt và hệ quả về các vật compact cho mọi dàn của $\mathbb{R}^d$. Ở đây ta chứng minh trường hợp ta cần, cho dàn $\Lambda$ dưới đây. Cố định $d \ge 1$ và hệ số nhân $a$. Chứng minh dùng các vectơ nguyên $c = (c_1, \dots, c_d)$ thỏa mãn
$$ c_1 + c_2 a + c_3 a^2 + \dots + c_d a^{d-1} \equiv 0 \pmod m . $$ {#eq:rvgn-lattice-congruence}
Chúng tạo thành một tập $\Lambda \subseteq \mathbb{Z}^d$. Tập này là hạt nhân của đồng cấu $c \mapsto c_1 + c_2 a + \dots + c_d a^{d-1} \bmod m$ từ $\mathbb{Z}^d$ lên $\mathbb{Z}/m\mathbb{Z}$. Ánh xạ này là toàn ánh vì vectơ $(j, 0, \dots, 0)$ được biến thành $j \bmod m$. Vậy $\Lambda$ là một nhóm con, và $\mathbb{Z}^d$ là hợp của đúng $m$ lớp kề rời nhau $z + \Lambda$. Ta viết $\lambda$ cho độ đo Lebesgue trên $\mathbb{R}^d$.

::: lemma lem:rvgn-blichfeldt (Bổ đề Blichfeldt) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $S \subseteq \mathbb{R}^d$ đo được với $\lambda(S) > m$. Khi đó có $s \ne s'$ trong $S$ với $s - s' \in \Lambda$.
:::

::: proof
Đặt $Q = [0, 1)^d$. Với $z \in \mathbb{Z}^d$, đặt $S_z = (S \cap (z + Q)) - z$, là một tập con của $Q$. Các khối lập phương $z + Q$ rời nhau và phủ $\mathbb{R}^d$, và $\lambda$ bất biến qua phép tịnh tiến (N6, @prop:omeas-dilation). Vậy $\sum_z \lambda(S_z) = \lambda(S) > m$. Xếp các $z$ vào $m$ lớp kề của $\Lambda$. Với ít nhất một lớp kề $C$, ta có $\sum_{z \in C} \lambda(S_z) > 1$. Theo định lý hội tụ đơn điệu, hàm $\phi = \sum_{z \in C} \mathbf{1}_{S_z}$ có tích phân $\int_Q \phi \, d\lambda = \sum_{z \in C} \lambda(S_z) > 1 = \lambda(Q)$. Vậy $\phi(y) \ge 2$ với một $y \in Q$ nào đó: có $z \ne z'$ trong $C$ với $y \in S_z \cap S_{z'}$. Khi đó $s = y + z$ và $s' = y + z'$ nằm trong $S$, và $s - s' = z - z'$ là một vectơ khác không của $\Lambda$, vì $z$ và $z'$ nằm trong cùng một lớp kề.
:::

::: lemma lem:rvgn-minkowski (Định lý Minkowski cho các vật compact) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $K \subseteq \mathbb{R}^d$ compact và lồi, với $-x \in K$ cho mọi $x \in K$, và với $\lambda(K) \ge 2^d m$. Khi đó $K$ chứa một vectơ khác không của $\Lambda$.
:::

::: proof
Trước hết, giả sử $\lambda(K) > 2^d m$. Theo @prop:omeas-dilation, tập $S = \frac12 K$ có $\lambda(S) = 2^{-d} \lambda(K) > m$. Theo @lem:rvgn-blichfeldt, có $s \ne s'$ trong $S$ với $s - s' \in \Lambda$. Viết $s = \frac12 x$ và $s' = \frac12 y$ với $x, y \in K$. Khi đó $-y \in K$, và theo tính lồi, $s - s' = \frac12 x + \frac12 (-y)$ nằm trong $K$.

Bây giờ giả sử $\lambda(K) = 2^d m$. Với $0 < \varepsilon \le 1$, tập $(1 + \varepsilon) K$ lồi và đối xứng, với thể tích lớn hơn $2^d m$. Vậy nó chứa một $c_\varepsilon \in \Lambda$ khác không. Tất cả các vectơ này nằm trong tập bị chặn $2K$, là tập chỉ chứa hữu hạn vectơ nguyên. Vậy có một vectơ $c$ bằng $c_\varepsilon$ dọc theo một dãy $\varepsilon \to 0$. Khi đó $c / (1 + \varepsilon) \in K$ dọc theo dãy này, và $K$ đóng, nên $c \in K$.
:::

::: theorem thm:rvgn-lcg-lattice (Marsaglia: các điểm nằm trên ít siêu phẳng) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $x_{k+1} = a x_k \bmod m$ là một bộ sinh đồng dư tuyến tính nhân tính với $x_k \ne 0$ cho mọi $k$, và cho $d \ge 1$. Đặt $P_k = (u_k, u_{k+1}, \dots, u_{k+d-1})$, là một điểm của khối lập phương mở $(0, 1)^d$.

1. Cho $c \in \Lambda$, $c \ne 0$. Khi đó mỗi điểm $P_k$ nằm trên một trong các siêu phẳng $c_1 x_1 + \dots + c_d x_d = j$, $j \in \mathbb{Z}$, và nhiều nhất $\lvert c_1 \rvert + \dots + \lvert c_d \rvert - 1$ siêu phẳng trong số đó cắt khối lập phương mở.
2. Có một $c$ như vậy với $\lvert c_1 \rvert + \dots + \lvert c_d \rvert \le (d! \, m)^{1/d}$. Vậy tất cả các điểm $P_k$ nằm trên ít hơn $(d! \, m)^{1/d}$ siêu phẳng song song.
:::

Phát biểu của Marsaglia ghi “nhiều nhất $\lvert c_1 \rvert + \dots + \lvert c_d \rvert$” ở phần 1. Cận với $-1$ đến từ khối lập phương mở, và nó cho ngay chữ “ít hơn” theo nghĩa chặt ở phần 2.

::: proof
Kế hoạch: phần 1 đúng vì $c \cdot P_k$ là một số nguyên và khối lập phương mở chặn $c \cdot x$; phần 2 áp dụng @lem:rvgn-minkowski cho một đa diện chéo có thể tích $2^d m$.

1. Bằng quy nạp, $x_{k+i} \equiv a^i x_k \pmod m$. Vậy
$$ c_1 x_k + c_2 x_{k+1} + \dots + c_d x_{k+d-1} \equiv x_k (c_1 + c_2 a + \dots + c_d a^{d-1}) \equiv 0 \pmod m , $$
và $c \cdot P_k = (c_1 x_k + \dots + c_d x_{k+d-1}) / m$ là một số nguyên $j$. Gọi $p$ là tổng các $c_i$ dương và $q$ là tổng các $\lvert c_i \rvert$ theo các $c_i$ âm, sao cho $p + q = \sum_i \lvert c_i \rvert$. Với $x$ trong khối lập phương mở, $-q < c \cdot x < p$: cả hai bất đẳng thức đều chặt, vì $c \ne 0$ và mỗi $x_i$ nằm thực sự giữa $0$ và $1$. Vậy $j$ là một trong $p + q - 1$ số nguyên của khoảng mở $(-q, p)$.
2. Cho $t > 0$ và $K_t = \{ x : \lvert x_1 \rvert + \dots + \lvert x_d \rvert \le t \}$. Tập này compact, lồi và đối xứng. Phần của nó trong góc tọa độ $x_i \ge 0$ là đơn hình $T_t = \{ x \ge 0 : x_1 + \dots + x_d \le t \}$. Theo định lý Tonelli (N6, @thm:fub-tonelli) và quy nạp theo $d$,
$$ \lambda(T_t) = \int_0^t \frac{(t - s)^{d-1}}{(d - 1)!} \, ds = \frac{t^d}{d!} . $$
Các $2^d$ góc tọa độ chỉ gặp nhau trên các siêu phẳng tọa độ, là các tập có độ đo không, nên $\lambda(K_t) = 2^d t^d / d!$. Với $t = (d! \, m)^{1/d}$, số này bằng $2^d m$, và @lem:rvgn-minkowski cho một $c \in \Lambda \cap K_t$ khác không. Cùng với phần 1, số siêu phẳng không vượt quá $\sum_i \lvert c_i \rvert - 1 \le (d! \, m)^{1/d} - 1$.
:::

Định lý chặn số siêu phẳng với mọi hệ số nhân. Với $m = 2^{31} - 1$ và $d = 3$, cận là $(6 m)^{1/3} = 2344.37$. Với một số gia $b \ne 0$, $c \cdot P_k$ nằm trong $e/m + \mathbb{Z}$ với một số nguyên $e$ không phụ thuộc vào $k$, nên các điểm nằm trên nhiều nhất $\sum_i \lvert c_i \rvert$ siêu phẳng đã tịnh tiến.

::: example ex:rvgn-randu (RANDU nằm trên 15 mặt phẳng)
RANDU (P1, @alg:randu) có $m = 2^{31}$ và $a = 65539 = 2^{16} + 3$. Khi đó $a^2 = 2^{32} + 6 \cdot 2^{16} + 9 \equiv 6 a - 9 \pmod{2^{31}}$, nên $c = (9, -6, 1)$ thỏa mãn @eq:rvgn-lattice-congruence. Từ đó P1 tìm ra 15 mặt phẳng của @eq:sim-randu-planes. @thm:rvgn-lcg-lattice cho cùng con số: $\sum_i \lvert c_i \rvert - 1 = 15$, cụ thể là
$$ 9 u_k - 6 u_{k+1} + u_{k+2} \in \{-5, -4, \dots, 9\} . $$
Chương trình của chúng tôi kiểm tra hệ thức $9 x_k - 6 x_{k+1} + x_{k+2} \equiv 0 \pmod{2^{31}}$ trên toàn bộ chu kỳ từ hạt giống $1$. Chu kỳ có $2^{29} = 536\,870\,912$ bước, và cả 15 mặt phẳng đều chứa điểm. Một phép tìm kiếm trên mọi $c$ với $\lvert c_2 \rvert + \lvert c_3 \rvert \le 2345$ không tìm thấy vectơ nào cho ít hơn 15 mặt phẳng. Hai mặt phẳng kề nhau cách nhau $1 / \lvert c \rvert = 1/\sqrt{118} = 0.0921$.
:::

@fig:rvgn-randu cho thấy các mặt phẳng. Phép tìm kiếm là hàm MinPlanes của examples/C13/rng/lcg.go.

::: figure fig:rvgn-randu {fig=c13-rvgn-randu-planes width=0.9}
Các bộ ba đầu ra liên tiếp, nhìn dọc theo hướng $c = (9, -6, 1)$. Tọa độ ngang là $c \cdot P_k$, và tọa độ dọc là tích vô hướng của $P_k$ với một vectơ đơn vị trực giao với $c$. (a) RANDU từ hạt giống $1$: cả 3000 bộ ba nằm trên 15 đường thẳng $c \cdot P_k = -5, \dots, 9$. (b) SplitMix64 từ hạt giống $2026$: 3000 bộ ba lấp đầy dải mà không tạo thành đường thẳng nào.
:::

## Các bộ sinh tuyến tính trên trường có hai phần tử

Nhiều bộ sinh được dùng rộng rãi làm việc với các bit, các phép dịch bit và phép hoặc loại trừ. Chúng là các ánh xạ tuyến tính trên trường $\mathbb{F}_2 = \{0, 1\}$.

::: definition def:rvgn-f2-linear (Bộ sinh tuyến tính trên $\mathbb{F}_2$) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Một **bộ sinh tuyến tính trên $\mathbb{F}_2$** có một trạng thái $x_k \in \mathbb{F}_2^s$, một ma trận chuyển $A$ và một ma trận đầu ra $B$ cỡ $w \times s$ trên $\mathbb{F}_2$. Nó chạy theo
$$ x_{k+1} = A x_k , \qquad y_k = B x_k , \qquad u_k = \sum_{j=1}^{w} y_{k,j} \, 2^{-j} . $$
:::

Mersenne Twister MT19937 của Matsumoto và Nishimura thuộc loại này, với $s = 19937$ [@matsumoto1998]. Chu kỳ của một bộ sinh như vậy chỉ phụ thuộc vào $A$. Trạng thái $0$ là điểm bất động, nên chu kỳ không vượt quá $2^s - 1$.

::: theorem thm:rvgn-f2-period (Chu kỳ đầy đủ của một bộ sinh tuyến tính trên $\mathbb{F}_2$) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $A$ là một ma trận khả nghịch cỡ $s \times s$ trên $\mathbb{F}_2$. Dãy $x_{k+1} = A x_k$ có chu kỳ $2^s - 1$ với mọi hạt giống $x_0 \ne 0$ khi và chỉ khi đa thức đặc trưng của $A$ là nguyên thủy trên $\mathbb{F}_2$.
:::

Ở đây, một đa thức $p$ bậc $s$ trên $\mathbb{F}_2$ là nguyên thủy khi $p(0) = 1$ và số $n \ge 1$ nhỏ nhất sao cho $x^n - 1$ chia hết cho $p$ là $n = 2^s - 1$.

Cuốn sách này không chứng minh @thm:rvgn-f2-period. Matsumoto và Nishimura phát biểu và dùng nó trong [@matsumoto1998, Section 3.1 and Appendix A]. Với MT19937, họ chứng minh chu kỳ $2^{19937} - 1$. Tính tuyến tính có cái giá của nó: theo định lý Cayley-Hamilton, mỗi bit đầu ra thỏa mãn một hệ thức truy hồi tuyến tính cấp $s$ trên $\mathbb{F}_2$. Các bit công bằng độc lập không thỏa mãn hệ thức truy hồi nào như vậy, nên một phép kiểm định tìm hệ thức truy hồi tuyến tính sẽ phát hiện khuyết điểm này.

## Các bộ sinh dựa trên bộ đếm

Các bộ sinh cho đến giờ đều chạy một hệ thức truy hồi: để có từ số $k$, ta phải tính mọi từ trước nó. Một thiết kế thứ hai tính mỗi từ dựa vào số thứ tự của nó.

::: definition def:rvgn-counter-based (Bộ sinh dựa trên bộ đếm) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Một **bộ sinh dựa trên bộ đếm** có một khóa $\kappa$ và một hàm $f_\kappa$ trên các từ. Nó trả về từ $y_k = f_\kappa(k)$ cho bộ đếm $k = 0, 1, 2, \dots$
:::

Salmon, Moraes, Dror và Shaw đề xuất thiết kế này năm 2011, với Threefry, xây dựng từ một vài vòng của mã khối Threefish, và Philox, một thiết kế mới cùng loại. Họ báo cáo rằng các bộ sinh của họ qua được bộ kiểm định BigCrush của thư viện TestU01 [@salmon2011]. SplitMix64 có cùng dạng: từ số $k = 1, 2, \dots$ của nó là $\mathrm{Mix64}(s_0 + k \gamma)$. Vậy một chương trình có thể nhảy đến một vị trí bất kỳ, và các luồng thực thi song song có thể dùng các khóa riêng mà không có trạng thái chung.

::: check chk:rvgn-uniform

1. Tìm $\mathbb{E} U^2 - \frac13$ cho số thực kép đều $U$. Kết quả có phù hợp với phần 2 của @prop:rvgn-float-uniform không?
2. Với bộ sinh $x_{k+1} = 5 x_k \bmod 31$, chỉ ra rằng $c = (-5, 1)$ thỏa mãn @eq:rvgn-lattice-congruence. Có bao nhiêu đường thẳng cắt hình vuông mở?
3. Tại sao trạng thái $0$ bị loại ra trong @thm:rvgn-f2-period?
:::
