---
title: "Tính toán với cờ"
source: content/D7-extremal-combinatorics/10-flag-algebras/09-flga-computing.md
source_hash: "2f8290dd"
translator: agent
reviewed_by: ""
---

## Danh sách các cờ

Gói `flags` liệt kê các cờ của một kiểu, tính trung bình của các tích, và kiểm tra các chứng chỉ. Gói này dùng các số hữu tỉ của `math/big`.

Một cờ là một đồ thị trên các đỉnh $0, \dots, n - 1$, trong đó $k$ đỉnh đầu tiên là các đỉnh gốc, theo đúng thứ tự của chúng. Hai đồ thị như vậy là hai cờ đẳng cấu nếu có một hoán vị giữ cố định $k$ đỉnh đầu tiên và biến đồ thị này thành đồ thị kia. Với không quá 8 đỉnh, ta có thể thử mọi hoán vị như vậy. Hàm `Class` biểu diễn các cặp đỉnh bằng các bit của một số và trả về số nhỏ nhất xuất hiện. Hai cờ là đẳng cấu đúng khi hai cờ đó có cùng lớp.

Để liệt kê các cờ cỡ $\ell$, ta bắt đầu từ kiểu và thêm từng đỉnh một, với một tập đỉnh kề bất kỳ. Cách này đạt tới mọi cờ, vì ta có thể xóa lần lượt từng đỉnh không phải đỉnh gốc của một cờ, và lớp $\mathcal{G}$ chứa mọi đồ thị con cảm sinh. Với một đỉnh gốc, trong lớp mọi đồ thị có 6, 20, 90, 544 cờ cỡ 3, 4, 5, 6, còn trong lớp các đồ thị không chứa tam giác có 5, 12, 35, 111 cờ.

## Trung bình của các tích

Theo @def:flga-average và @eq:flga-product, hệ số của một đồ thị $L$ trong $[\![ F_a \cdot F_b ]\!]_\sigma$ là một xác suất.

::: algorithm alg:flga-products (Trung bình của các tích)
*Đầu vào:* một kiểu $\sigma$ cỡ $k$, danh sách $F_1, \dots, F_N$ các cờ cỡ $\ell$ của kiểu đó, và một đồ thị $L$ có $m \ge 2\ell - k$ đỉnh.

1. Đặt $P_{ab} = 0$ với mọi $a, b$.
2. Thực hiện bước 3 với mỗi thứ tự $x_1, \dots, x_m$ của các đỉnh của $L$. Các đỉnh gốc là $x_1, \dots, x_k$. Tập $S_1$ chứa $\ell - k$ đỉnh tiếp theo, và tập $S_2$ chứa $\ell - k$ đỉnh sau đó.
3. Nếu ánh xạ $i \mapsto x_i$ trên các đỉnh gốc cho kiểu $\sigma$, tìm các cờ $F_a$ và $F_b$ mà các đỉnh gốc sinh ra cùng với $S_1$ và cùng với $S_2$. Cộng 1 vào $P_{ab}$.
4. Sau khi xét hết mọi thứ tự, chia mỗi $P_{ab}$ cho $m!$.

*Kết quả:* ma trận $P$, trong đó $P_{ab} = p([\![ F_a \cdot F_b ]\!]_\sigma; L)$.
:::

*Tại sao điều này đúng.* Trong một thứ tự ngẫu nhiên, $k$ đỉnh đầu tiên cho một đơn ánh ngẫu nhiên, và hai tập $S_1, S_2$ là một cặp ngẫu nhiên gồm hai tập rời nhau các đỉnh khác. Do đó $P_{ab}$ là xác suất để các đỉnh gốc sinh ra $\sigma$ và hai tập đó cho $F_a$ và $F_b$. Theo @lem:flga-average và @eq:flga-chain-pairs, xác suất này là hệ số của $L$ trong $[\![ F_a \cdot F_b ]\!]_\sigma$ khi $L$ có $m$ đỉnh. Với $m = 5$, chỉ có 120 thứ tự.

```go file=examples/D7/flags/flags.go region=pairs
count := make([][]int64, len(list))
for a := range count {
    count[a] = make([]int64, len(list))
}
all := int64(0)
Permute(identity(g.N), 0, func(p []int) {
    all++
    roots, first, second := p[:k:k], p[k:l], p[l:2*l-k]
    if g.Induced(roots) != sigma {
        return
    }
    a := at[s.Class(g.Induced(append(roots, first...)), k)]
    b := at[s.Class(g.Induced(append(roots, second...)), k)]
    count[a][b]++
})
```

## Kiểm tra một chứng chỉ

Để kiểm tra rằng một ma trận hữu tỉ là nửa xác định dương, ta dùng phép khử mà không đổi hàng nào.

```go file=examples/D7/flags/flags.go region=psd
for i := range a {
    if a[i][i].Sign() < 0 {
        return false
    }
    for j := i + 1; j < len(a); j++ {
        if a[i][i].Sign() == 0 {
            if a[i][j].Sign() != 0 {
                return false
            }
            continue
        }
        f := new(big.Rat).Quo(a[i][j], a[i][i])
        for l := i; l < len(a); l++ {
            a[j][l].Sub(a[j][l], new(big.Rat).Mul(f, a[i][l]))
        }
    }
}
return true
```

*Tại sao điều này đúng.* Nếu một phần tử đường chéo $a_{ii}$ âm, thì ma trận không phải là nửa xác định dương. Nếu $a_{ii} = 0$ và $a_{ij} \ne 0$ với một $j$ nào đó, thì vectơ $t e_i + e_j$ cho giá trị $2 t a_{ij} + a_{jj}$, và giá trị này âm với một $t$ nào đó. Nếu $a_{ii} = 0$ và mọi $a_{ij} = 0$, thì hàng đó không có vai trò gì, và ta tiếp tục với các hàng khác. Nếu $a_{ii} > 0$, thì
$$ x^{\mathsf T} A x = a_{ii} \Bigl( x_i + \sum_{j > i} \frac{a_{ij}}{a_{ii}} x_j \Bigr)^2 + x'^{\mathsf T} A' x' , $$
trong đó $x'$ gồm các tọa độ sau $x_i$, và $A'$ là ma trận còn lại sau một bước của phép khử. Với mỗi cách chọn $x'$, ta có thể làm cho số hạng thứ nhất bằng 0. Do đó $A$ là nửa xác định dương đúng khi $A'$ là nửa xác định dương.

::: algorithm alg:flga-check (Kiểm tra một chứng chỉ)
*Đầu vào:* một lớp $\mathcal{G}$, một mục tiêu $T$, một số $m$, và các kiểu $\sigma_j$ cùng với các ma trận đối xứng hữu tỉ $Q_j$ như trong @thm:flga-certificate.

1. Với mỗi $j$, kiểm tra rằng $2\ell_j - k_j \le m$ và rằng $Q_j$ là nửa xác định dương.
2. Liệt kê mọi đồ thị $L$ trong $\mathcal{G}$ có $m$ đỉnh.
3. Với mỗi $L$ và mỗi $j$, tìm ma trận $P$ bằng @alg:flga-products, và tính tổng $v(L) = p(T; L) + \sum_j \sum_{a,b} (Q_j)_{ab} P_{ab}$.
4. Gọi $B$ là giá trị $v(L)$ lớn nhất.

*Kết quả:* cận $B$ và mọi giá trị $v(L)$, hoặc một thông báo rằng có một ma trận không phải là nửa xác định dương.
:::

*Tại sao điều này đúng.* Đây chính là @thm:flga-certificate, với mọi số được tính dưới dạng phân số. Hàm `Check` của gói thực hiện các bước này.

::: example ex:flga-program (Các chứng chỉ của chương này)
Các bài kiểm thử của gói chạy bước kiểm tra trên các chứng chỉ sau. Mọi kết quả đều chính xác.

| Lớp | Mục tiêu | $m$ | Bình phương | Đồ thị | Cận |
|---|---|---|---|---|---|
| không chứa tam giác | $K_2$ | 3 | $\frac12 (1 - 2e)^2$ | 3 | $\frac12$ |
| mọi đồ thị | $D_1 + D_2$ | 3 | $\frac34 (1 - 2e)^2$ | 4 | $\frac34$ |
| không chứa $K_4$ | $K_2$ | 4 | hai, ở @exr:flga-complete-four | 10 | $\frac23$ |
| không chứa tam giác | $625\, C_5$ | 5 | bảy, ở @eq:flga-pentagon-identity | 14 | 24 |

Với hàng cuối cùng, chương trình còn xác nhận rằng các đồ thị có giá trị nhỏ hơn 24 đúng là $L_4, L_6, L_7, L_{11}$.
:::

Bước kiểm tra không dùng đến quá trình tìm kiếm, nên quá trình tìm kiếm có thể dùng bất kỳ cách làm tròn và bất kỳ phỏng đoán nào. Với $m = 7$ và các siêu đồ thị 3-đều, các danh sách dài hơn rất nhiều, và chính bước kiểm tra cũng cần được lập trình cẩn thận. Một trợ lý chứng minh hình thức có thể đảm nhận bước kiểm tra, và theo tuyên bố của các tác giả [@jeong2026], họ đã làm như vậy.

::: check chk:flga-computing
1. Tại sao trong `Class`, chương trình không thử mọi hoán vị của các đỉnh, mà chỉ thử các hoán vị giữ cố định $k$ đỉnh đầu tiên?
2. Phép khử cho câu trả lời gì với ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 5 \end{pmatrix}$, và tại sao?
3. Trong @alg:flga-products, mỗi cặp tập $S_1, S_2$ được gặp nhiều lần. Với $m = 5$, $k = 1$, $\ell = 3$, mỗi cặp được gặp bao nhiêu lần?
:::
