---
title: "Các cân bằng xấp xỉ"
source: content/C21-game-theory/04-computing-equilibria/07-lmkh-approximate.md
source_hash: "160cc011"
translator: agent
reviewed_by: ""
---

Nếu các cân bằng chính xác khó tìm, ta có thể đòi hỏi ít hơn: một cặp chiến lược mà từ đó không người chơi nào được lợi nhiều khi thay đổi. Trong mục này, mọi lợi ích nằm trong $[0, 1]$, để "nhiều" có một thang đo. Mọi trò chơi đều có thể đưa về dạng này: cộng một hằng số và chia cho một hằng số dương. Điều này không làm thay đổi các phản ứng tốt nhất hay các cân bằng.

::: definition def:lmkh-epsilon-equilibrium (ε-cân bằng Nash) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ là một trò chơi $m \times n$ với các phần tử trong $[0, 1]$, và cho $\varepsilon \ge 0$. Một cặp $(x, y) \in \Delta_m \times \Delta_n$ là một **ε-cân bằng Nash** nếu
$$ x'^{\mathsf T} A y \le x^{\mathsf T} A y + \varepsilon \quad \text{và} \quad x^{\mathsf T} B y' \le x^{\mathsf T} B y + \varepsilon $$
với mọi $x' \in \Delta_m$ và $y' \in \Delta_n$.
:::

Một $0$-cân bằng Nash là một cân bằng Nash. Các vế trái là tuyến tính theo $x'$ và theo $y'$, nên chỉ cần kiểm tra các chiến lược thuần: $(x, y)$ là một $\varepsilon$-cân bằng khi và chỉ khi $\max_i (A y)_i \le x^{\mathsf T} A y + \varepsilon$ và $\max_j (x^{\mathsf T} B)_j \le x^{\mathsf T} B y + \varepsilon$. Hai hiệu này là các độ hối tiếc của hai người chơi. Ta viết [[epsilon-nash-equilibrium]] cho khái niệm này.

## Một $\frac12$-cân bằng từ ba lần nhìn

::: proposition prop:lmkh-half (Phương pháp một nửa) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ có các phần tử trong $[0, 1]$. Lấy một hàng $i$ bất kỳ, một cột $j$ với $B_{ij} = \max_l B_{il}$, và một hàng $k$ với $A_{kj} = \max_l A_{lj}$. Cho $x = \frac12 (e_i + e_k)$ và $y = e_j$. Khi đó $(x, y)$ là một $\frac12$-cân bằng Nash.
:::

::: proof
Người chơi hàng nhận $x^{\mathsf T} A y = \frac12 (A_{ij} + A_{kj})$, và lợi ích tốt nhất của anh đối với $y$ là $\max_l A_{lj} = A_{kj}$. Độ hối tiếc của anh là $\frac12 (A_{kj} - A_{ij}) \le \frac12$, vì $A_{ij} \ge 0$ và $A_{kj} \le 1$.

Người chơi cột nhận $x^{\mathsf T} B y = \frac12 (B_{ij} + B_{kj})$. Đối với $x$, một cột $l$ cho
$$ \tfrac12 (B_{il} + B_{kl}) \le \tfrac12 (B_{ij} + 1) , $$
vì $B_{il} \le B_{ij}$ theo cách chọn $j$, và $B_{kl} \le 1$. Độ hối tiếc của cô nhiều nhất là $\frac12 (B_{ij} + 1) - \frac12 (B_{ij} + B_{kj}) = \frac12 (1 - B_{kj}) \le \frac12$.
:::

Phương pháp đọc một hàng của $B$ và một cột của $A$, nên nó cần $O(m + n)$ bước. Deligkas, Fasoulakis và Markakis ghi nhận cận $\frac12$ là của Daskalakis, Mehta và Papadimitriou [@daskalakismehtapapadimitriou2009; @deligkasfasoulakismarkakis2023, Section 1]. Chia trò chơi @eq:lmkh-opening-game cho $4$ và bắt đầu tại hàng $1$. Hàng thứ nhất của $B$ là $(3, 4, 1)$, nên $j = 2$; cột thứ hai của $A$ là $(2, 2, 4)$, nên $k = 3$. Với $x = (\frac12, 0, \frac12)$ và $y = e_2$, người chơi hàng nhận $\frac34$ và có thể nhận $1$, nên độ hối tiếc của anh là $\frac14$. Người chơi cột nhận $\frac34$ từ mỗi cột $1$ và $2$ và nhận $\frac58$ từ cột $3$, nên độ hối tiếc của cô là $0$. Cặp này là một $\frac14$-cân bằng, tốt hơn điều mà mệnh đề hứa. Từ hàng $2$, phương pháp tìm ra cân bằng thuần (hàng $2$, cột $3$). @exr:lmkh-half-tight cho một trò chơi trong đó $\frac12$ là điều tốt nhất mà phương pháp có thể làm được.

```go file=examples/C21/lemke/lemke.go region=half
// Half is the 1/2 method: from the row i it takes a best response j of the column player and a best response
// k of the row player to j, and returns x = (e_i + e_k)/2 and y = e_j. With payoffs in [0, 1] this is a
// 1/2-equilibrium.
func Half(A, B [][]float64, i int) ([]float64, []float64) {
    m, n := len(A), len(A[0])
    j := 0
    for c := 1; c < n; c++ {
        if B[i][c] > B[i][j] {
            j = c
        }
    }
    k := 0
    for r := 1; r < m; r++ {
        if A[r][j] > A[k][j] {
            k = r
        }
    }
    x, y := make([]float64, m), make([]float64, n)
    x[i] += 0.5
    x[k] += 0.5
    y[j] = 1
    return x, y
}
```

## Các giá nhỏ

Định lý tiếp theo nói rằng luôn tồn tại một $\varepsilon$-cân bằng có các giá cỡ lôgarit. Một chiến lược là $k$-đều nếu nó là phân phối đều trên một đa tập gồm $k$ chiến lược thuần.

::: theorem thm:lmkh-lmm (Lipton, Markakis và Mehta) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ là một trò chơi $n \times n$ với các phần tử trong $[0, 1]$ và $n \ge 2$, cho $\varepsilon > 0$, và cho $k \ge 12 \ln n / \varepsilon^2$ là một số nguyên. Khi đó trò chơi có một $\varepsilon$-cân bằng Nash $(\hat x, \hat y)$ trong đó $\hat x$ và $\hat y$ là $k$-đều.
:::

::: proof
Cho $(x^*, y^*)$ là một cân bằng Nash, cân bằng này tồn tại theo @thm:nfix-nash. Cho $v_1 = x^{*\mathsf T} A y^*$ và $v_2 = x^{*\mathsf T} B y^*$. Theo @prop:sgam-support, $(A y^*)_r = v_1$ với mỗi $r \in \operatorname{supp} x^*$, $(A y^*)_i \le v_1$ với mọi $i$, và tương tự $(x^{*\mathsf T} B)_c = v_2$ với $c \in \operatorname{supp} y^*$ và $(x^{*\mathsf T} B)_j \le v_2$ với mọi $j$.

Rút các hàng $r_1, \dots, r_k$ một cách độc lập theo phân phối $x^*$, và các cột $c_1, \dots, c_k$ một cách độc lập theo phân phối $y^*$. Cho $\hat x = \frac1k \sum_t e_{r_t}$ và $\hat y = \frac1k \sum_t e_{c_t}$. Với một hàng $i$ cố định, $(A \hat y)_i = \frac1k \sum_t A_{i c_t}$ là trung bình của $k$ biến độc lập trong $[0, 1]$ có kỳ vọng $(A y^*)_i$. Theo @thm:hoeffding với $\varepsilon / 2$,
$$ \mathbb{P}\big( |(A \hat y)_i - (A y^*)_i| \ge \tfrac{\varepsilon}{2} \big) \le 2 e^{-k \varepsilon^2 / 2} \le 2 n^{-6} , $$
vì $k \varepsilon^2 / 2 \ge 6 \ln n$. Cùng cận đó đúng với $(\hat x^{\mathsf T} B)_j$ và mỗi cột $j$. Có $2n$ biến cố như vậy, và tổng các xác suất của chúng nhiều nhất là $4 n^{-5} < 1$. Vậy với xác suất dương, không biến cố nào trong số đó xảy ra, và ta cố định một lần rút như vậy.

Khi đó với mỗi hàng $i$, $(A \hat y)_i < (A y^*)_i + \frac{\varepsilon}{2} \le v_1 + \frac{\varepsilon}{2}$. Mỗi $r_t$ nằm trong $\operatorname{supp} x^*$, nên $(A \hat y)_{r_t} > v_1 - \frac{\varepsilon}{2}$, và lấy trung bình theo $t$ cho $\hat x^{\mathsf T} A \hat y > v_1 - \frac{\varepsilon}{2}$. Vậy độ hối tiếc của người chơi hàng nhỏ hơn $\varepsilon$. Với người chơi cột cũng vậy.
:::

Định lý là Định lý 1 của [@liptonmarkakismehta2003], với cùng hằng số. Nó cho một thuật toán: thử mọi cặp chiến lược $k$-đều, và kiểm tra từng cặp trong thời gian đa thức theo $n$. Có nhiều nhất $n^k$ đa tập ở mỗi phía, nên thời gian là $n^{O(\log n / \varepsilon^2)}$. Thời gian này lớn hơn đa thức nhưng nhỏ hơn nhiều so với hàm mũ theo $n$, và nó được gọi là tựa đa thức.

Với các trò chơi nhỏ, cận này vô dụng. Với $n = 100$ và $\varepsilon = 0.1$, ta được $k = \lceil 12 \ln 100 / 0.01 \rceil = 5527$, và một đa tập gồm $5527$ hàng không đơn giản hơn một chiến lược hỗn hợp trên $100$ hàng. Trò chơi chỉ có $10^4$ ô. Hằng số $12$ là rộng rãi, và @exr:lmkh-lmm-constant hạ nó xuống, nhưng không hằng số nào làm cho $k$ nhỏ khi $n = 100$. Định lý vẫn là định lý đúng đắn, vì hai lý do. Thứ nhất, $k$ tăng như $\ln n$ với một $\varepsilon$ cố định, nên khi $n$ lớn, phần mà các giá chiếm trong các chiến lược dần tới số 0. Thứ hai, kết quả tiếp theo nói rằng thời gian $n^{O(\log n)}$ không thể được cải thiện nhiều.

```go file=examples/C21/lemke/lemke.go region=lmm
// SampleSize is the k = ⌈12 ln n / ε²⌉ of the theorem of Lipton, Markakis and Mehta.
func SampleSize(n int, eps float64) int {
    return int(math.Ceil(12 * math.Log(float64(n)) / (eps * eps)))
}

// Sample draws k pure strategies from the mixed strategy p and returns the uniform strategy on this multiset.
func Sample(rng *rand.Rand, p []float64, k int) []float64 {
    out := make([]float64, len(p))
    for t := 0; t < k; t++ {
        u, i := rng.Float64(), 0
        for i < len(p)-1 && u >= p[i] {
            u -= p[i]
            i++
        }
        out[i] += 1 / float64(k)
    }
    return out
}
```

::: proposition prop:lmkh-eth-lower (Rubinstein, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Giả sử giả thuyết thời gian mũ cho PPAD, ở dạng của [@rubinstein2016]. Khi đó có một hằng số $\varepsilon > 0$ sao cho việc tìm một $\varepsilon$-cân bằng Nash của một trò chơi hai ma trận $n \times n$ cần thời gian $n^{\log^{1 - o(1)} n}$ [@rubinstein2016].
:::

Vậy với các hằng số $\varepsilon$ nhỏ, phép tìm kiếm của @thm:lmkh-lmm gần với tốt nhất, nếu giả thuyết đúng. Với các hằng số lớn hơn, có các phương pháp đa thức. Cận $\frac12$ của @prop:lmkh-half đã được cải thiện thành $0.382$ và $0.364$, rồi thành $0.3393 + \delta$ với mỗi hằng số $\delta > 0$ [@tsaknakisspirakis2008], và năm 2022 thành $\frac13 + \delta$ [@deligkasfasoulakismarkakis2023]; Mục 1 của bài báo sau cùng cho lịch sử. Đây là các cận đã công bố tính đến ngày 31 tháng 12 năm 2026. Một bản tiền ấn phẩm tháng 10 năm 2026 khẳng định $0.30954 + \delta$ [@lili2026]; bản đó chưa được bình duyệt khi chúng tôi đọc nó, và chúng tôi không kiểm tra chứng minh của nó.

::: check chk:lmkh-approximate
1. Một $\frac12$-cân bằng có cũng là một $\frac34$-cân bằng không?
2. Trong @prop:lmkh-half, vì sao phương pháp không lấy $x = e_k$?
3. Với $n = 10^6$ và $\varepsilon = 0.1$, tính $k$ của @thm:lmkh-lmm.
:::
