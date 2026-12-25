---
title: "Biểu đồ trọng"
source: content/A9-lie-algebras/02-sl2-representations/04-sltw-weight-diagrams.md
source_hash: "deea7f0a"
translator: agent
reviewed_by: ""
---

## Bội

Cho $V$ là một môđun hữu hạn chiều trên $\mathfrak{sl}_2$. Với $\lambda \in \mathbb{C}$ gọi $n_\lambda$ là bội của $\lambda$ như một nghiệm của đa thức đặc trưng của $h$ trên $V$, với $n_\lambda = 0$ nếu $\lambda$ không phải là một nghiệm. Khi $h$ [[diagonalizable|chéo hóa được]] trên $V$, $n_\lambda = \dim V_\lambda$. Đây là trường hợp $V$ là một tổng trực tiếp của các môđun bất khả quy, nhờ các cơ sở của @thm:sltw-classification. Mục 2.7 chỉ ra rằng mọi $V$ là một tổng như vậy, nên cuối cùng hai số này luôn bằng nhau.

::: proposition prop:sltw-symmetric (Các trọng nguyên, đối xứng và đơn đỉnh) {lean="none: needs the classification of the modules of sl2 of finite dimension, which Mathlib does not have"}
Cho $V$ là một môđun hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$. Khi đó $n_\lambda = 0$ trừ khi $\lambda$ là một số nguyên. Với mọi số nguyên $\lambda$, $n_{-\lambda} = n_\lambda$, và $n_\lambda \ge n_{\lambda + 2}$ nếu $\lambda \ge -1$.
:::

::: proof
Nếu $V \ne 0$, lấy một môđun con khác không $V_1$ có số chiều nhỏ nhất. Nó bất khả quy. Lặp lại điều này trong $V/V_1$, và cứ thế tiếp tục. Ta được một dãy các môđun con $0 = V_0 \subset V_1 \subset \dots \subset V_r = V$ với mọi thương $V_j/V_{j-1}$ bất khả quy, nên $V_j/V_{j-1} \cong V(m_j)$ với một số nguyên $m_j \ge 0$, theo @thm:sltw-classification.

Chọn một cơ sở của $V_1$, mở rộng nó thành một cơ sở của $V_2$, và cứ thế tiếp tục. Trong cơ sở này $h$ có một ma trận tam giác khối, với ma trận của $h$ trên $V_j/V_{j-1}$ là khối chéo thứ $j$. Vậy đa thức đặc trưng của $h$ trên $V$ là tích của các đa thức đặc trưng trên các môđun $V(m_j)$. Các nghiệm ứng với $V(m_j)$ là $m_j, m_j - 2, \dots, -m_j$, mỗi nghiệm có bội $1$. Vậy
$$ n_\lambda = \#\{ j : \lvert \lambda \rvert \le m_j \text{ và } m_j - \lambda \text{ chẵn} \} $$ {#eq:sltw-count-strings}
với một số nguyên $\lambda$, và $n_\lambda = 0$ với mọi $\lambda$ khác. Vế phải không đổi khi $\lambda$ trở thành $-\lambda$. Nếu $\lambda \ge -1$, thì $\lvert \lambda \rvert \le \lvert \lambda + 2 \rvert$, nên mỗi $j$ được đếm cho $\lambda + 2$ cũng được đếm cho $\lambda$.
:::

Vậy dọc theo các trọng chẵn các bội tăng cho đến trọng $0$ rồi giảm. Dọc theo các trọng lẻ chúng tăng cho đến $-1$, bằng nhau tại $-1$ và $1$, rồi giảm. Một dãy hữu hạn tăng rồi giảm, cho phép các bước bằng nhau, được gọi là đơn đỉnh. Hai tính chẵn lẻ không trộn lẫn: trong $V(4) \oplus V(1)$ các bội ứng với các trọng $4, 3, 2, 1, 0$ là $1, 0, 1, 1, 1$.

## Đọc ra các hạng tử

::: definition def:sltw-weight-diagram (Biểu đồ trọng)
[Biểu đồ trọng]{.idx} của một môđun $V$ hữu hạn chiều trên $\mathfrak{sl}_2$ là hàng các số nguyên với $n_\lambda$ chấm xếp chồng trên mỗi số nguyên $\lambda$.
:::

::: lean def:sltw-weight-diagram
:::

@fig:sltw-weight-diagram cho thấy một ví dụ. Giả sử $V$ là một tổng trực tiếp của các môđun bất khả quy, và gọi $a_m$ là số các hạng tử đẳng cấu với $V(m)$. Khi đó @eq:sltw-count-strings với một $j$ cho mỗi hạng tử cho $n_m = a_m + a_{m+2} + a_{m+4} + \dots$ với $m \ge 0$, nên
$$ a_m = n_m - n_{m+2} \qquad (m \ge 0) . $$ {#eq:sltw-multiplicity}
Nói riêng, các số $a_m$ chỉ phụ thuộc vào $V$, không phụ thuộc vào cách viết nó thành một tổng.

::: figure fig:sltw-weight-diagram {fig=a9-sltw-weight-diagram width=0.8}
Biểu đồ trọng của một môđun có số chiều $14$. Các bội ứng với các trọng từ $-4$ đến $4$ là $1, 0, 3, 1, 4, 1, 3, 0, 1$. Các chấm đặc trên $0$ và $1$ là các chấm mà @cor:sltw-count đếm.
:::

::: corollary cor:sltw-count (Số các hạng tử) {lean="none: needs the decomposition of a module of sl2 into irreducible parts, which Mathlib does not have"}
Cho môđun $V$ hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$ là một tổng trực tiếp của các môđun bất khả quy. Số các hạng tử là $\dim V_0 + \dim V_1$.
:::

::: proof
Các trọng của $V(m)$ là $m, m - 2, \dots, -m$, mỗi trọng có bội $1$. Nếu $m$ chẵn, $0$ là một trọng của $V(m)$ và $1$ thì không. Nếu $m$ lẻ, $1$ là một trọng và $0$ thì không. Vậy mỗi hạng tử thêm đúng $1$ vào $\dim V_0 + \dim V_1$.
:::

::: example ex:sltw-read-diagram (Cắt một biểu đồ)
Với biểu đồ của @fig:sltw-weight-diagram, $n_4 = 1$, $n_3 = 0$, $n_2 = 3$, $n_1 = 1$ và $n_0 = 4$. Công thức @eq:sltw-multiplicity cho
$$ a_4 = 1, \qquad a_3 = 0, \qquad a_2 = 3 - 1 = 2, \qquad a_1 = 1 - 0 = 1, \qquad a_0 = 4 - 3 = 1 . $$
Vậy các hạng tử là $V(4)$, hai lần $V(2)$, $V(1)$ và $V(0)$ (@fig:sltw-strings). Các số chiều cộng lại thành $5 + 3 + 3 + 2 + 1 = 14$, và số các hạng tử là $n_0 + n_1 = 4 + 1 = 5$.
:::

::: figure fig:sltw-strings {fig=a9-sltw-strings width=0.8}
Biểu đồ của @fig:sltw-weight-diagram được cắt thành các dây, mỗi hạng tử một hàng. Có $1$ dây độ dài $5$, $2$ dây độ dài $3$, $1$ dây độ dài $2$ và $1$ dây độ dài $1$. Môđun là $V(4) \oplus V(2) \oplus V(2) \oplus V(1) \oplus V(0)$.
:::

Ta cũng có thể lấy đi dây dài nhất trước. Cách này phát hiện khi nào một danh sách các số không thuộc về môđun nào.

::: algorithm alg:sltw-decompose (Các hạng tử từ các trọng)
Đầu vào: các bội $n_\lambda$, với các số nguyên $\lambda$, trong đó chỉ có hữu hạn bội khác $0$. Đầu ra: các số $a_m$ hạng tử $V(m)$, hoặc câu trả lời rằng không môđun nào có các bội này.

1. đặt $M$ là $\lvert \lambda \rvert$ lớn nhất với $n_\lambda \ne 0$, hoặc $0$ nếu không có.
2. với $m = M, M - 1, \dots, 0$: đặt $a_m = n_m$. Nếu $a_m < 0$, trả lời không và dừng lại. Trừ $a_m$ khỏi $n_m, n_{m-2}, \dots, n_{-m}$.
3. nếu một $n_\lambda$ nào đó vẫn khác $0$, trả lời không. Nếu không, trả về các số $a_m$.
:::

```go file=examples/A9/sl2/decompose.go region=decompose
for m := top; m >= 0; m-- {
    n := left[m] // the number of summands V(m)
    if n < 0 {
        return nil, false
    }
    if n > 0 {
        out[m] = n
    }
    for w := m; w >= -m; w -= 2 {
        left[w] -= n // take off n strings
    }
}
```

Các bội của một môđun bất kỳ là một tổng của các dây, theo @eq:sltw-count-strings. Với đầu vào như vậy, khi bước 2 đến $m$, các dây có trọng trên cùng lớn hơn đã được lấy đi, và phần còn lại tại $m$ là số các dây bắt đầu ở đó. Sau $m = 0$ mọi dây đã được lấy đi, và bước 3 thấy không còn gì. Vậy thuật toán không trả lời không, và câu trả lời không là đúng. Nếu thuật toán kết thúc với các số $a_m \ge 0$, thì đầu vào là biểu đồ của tổng trực tiếp gồm $a_m$ bản sao của $V(m)$ trên mọi $m$.

::: check chk:sltw-weight-diagrams
1. Một tổng trực tiếp của các môđun bất khả quy có các bội $1, 2, 2, 2, 1$ ứng với các trọng $4, 2, 0, -2, -4$. Tìm các hạng tử.
2. Có một môđun hữu hạn chiều nào có các trọng là $3, 1, 1, -1, -3$ không?
3. $V(5) \oplus V(4) \oplus V(4)$ có bao nhiêu hạng tử? Kiểm tra lại bằng @cor:sltw-count.
:::
