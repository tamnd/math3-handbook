---
title: "Phân hoạch và các lớp"
source: content/A8-representations-of-finite-groups/08-symmetric-group/01-symr-opening.md
source_hash: "d6bf25a5"
translator: agent
reviewed_by: ""
---

Một phân hoạch của $n$ là một danh sách $\lambda = (\lambda_1, \lambda_2, \dots, \lambda_k)$ gồm các số nguyên dương với $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_k$ và $\lambda_1 + \dots + \lambda_k = n$. Các $\lambda_i$ là các phần của $\lambda$. Ta viết các phần lặp lại bằng một số mũ, nên $(2, 1^3) = (2, 1, 1, 1)$, và ta đặt $\lambda_i = 0$ với $i > k$. Kiểu chu trình của một hoán vị là một phân hoạch của $n$ (A3, @def:alt-cycle-type). Theo A3, @thm:alt-conjugacy, hai hoán vị liên hợp với nhau đúng khi chúng có cùng kiểu chu trình. Vậy các lớp của $S_n$ tương ứng với các phân hoạch của $n$.

## Số các đặc trưng

::: proposition prop:symr-class-count (Đếm các đặc trưng của $S_n$) {lean="none: chứng minh cần việc số đặc trưng bất khả quy bằng số lớp liên hợp, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Số các đặc trưng bất khả quy của $S_n$ bằng số $p(n)$ các phân hoạch của $n$.
:::

::: proof
Theo @cor:chor-sum-squares, số các đặc trưng bất khả quy bằng số các lớp. Theo A3, @thm:alt-conjugacy, các lớp tương ứng với các phân hoạch của $n$.
:::

Với $n = 1, \dots, 10$, các số $p(n)$ là $1, 2, 3, 5, 7, 11, 15, 22, 30$ và $42$. Chẳng hạn, $7$ phân hoạch của $5$ là $(5)$, $(4, 1)$, $(3, 2)$, $(3, 1, 1)$, $(2, 2, 1)$, $(2, 1^3)$ và $(1^5)$. Chúng tăng nhanh: $p(20) = 627$ và $p(30) = 5604$ (@fig:symr-partitions). Một danh sách tên theo thứ tự tìm ra không dùng được ở cỡ này.

::: figure fig:symr-partitions {fig=a8-symr-partitions width=0.95}
Số $p(n)$ các phân hoạch của $n$ với $n = 1, \dots, 30$, trên thang lôgarit. Các điểm tăng từ $p(1) = 1$ đến $p(30) = 5604$. Mỗi điểm là số lớp của $S_n$, và do đó là số đặc trưng bất khả quy của nhóm này.
:::

## Tâm hóa tử

Giả sử $\lambda$ có $m_k$ phần bằng $k$, với $k = 1, \dots, n$. Đặt
$$ z_\lambda = \prod_{k \ge 1} k^{m_k}\, m_k! . $$
Chẳng hạn, $z_{(2, 2, 1)} = 2^2 \cdot 2! \cdot 1^1 \cdot 1! = 8$.

::: proposition prop:symr-centralizer-order (Cấp của một tâm hóa tử)
Cho $\sigma \in S_n$ có kiểu chu trình $\lambda$. Khi đó $|C_{S_n}(\sigma)| = z_\lambda$, và lớp của $\sigma$ có $n!/z_\lambda$ phần tử.
:::

::: proof
Với $\tau \in S_n$, hoán vị $\tau\sigma\tau^{-1}$ có chu trình $(\tau a_1\ \tau a_2\ \dots\ \tau a_k)$ ứng với mỗi chu trình $(a_1\ a_2\ \dots\ a_k)$ của $\sigma$. Vậy $\tau$ giao hoán với $\sigma$ đúng khi $\tau$ biến mỗi chu trình của $\sigma$, cùng thứ tự vòng của nó, lên một chu trình của $\sigma$ có cùng độ dài. Để cho một $\tau$ như vậy, với mỗi $k$ ta chọn một hoán vị của $m_k$ chu trình độ dài $k$, và với mỗi chu trình này ta chọn ảnh của phần tử đầu tiên của nó trong chu trình đích. Các lựa chọn này là tự do, và chúng xác định $\tau$. Vậy có $\prod_k m_k!\, k^{m_k}$ phần tử như vậy. Cỡ của lớp suy ra từ định lý quỹ đạo và nhóm con ổn định (A3, @thm:act-orbit-stabilizer).
:::

::: lean prop:symr-centralizer-order
:::

Điều này khớp với A3, @prop:alt-class-size. Các lớp của $S_n$ phủ kín nhóm, nên
$$ \sum_{\lambda} \frac{1}{z_\lambda} = 1 , $$
với tổng chạy trên các phân hoạch của $n$. Với các hàm lớp $\varphi$ và $\psi$ trên $S_n$, viết $\varphi(\lambda)$ cho giá trị tại một hoán vị có kiểu chu trình $\lambda$. Khi đó tích trong của Chương 3 là
$$ \langle \varphi, \psi \rangle = \sum_{\lambda} \frac{\varphi(\lambda)\overline{\psi(\lambda)}}{z_\lambda} . $$

::: algorithm alg:symr-classes (Các lớp của $S_n$)
Đầu vào: một số nguyên $n \ge 1$. Đầu ra: các phân hoạch của $n$, cùng với $z_\lambda$ và cỡ lớp $n!/z_\lambda$.

1. Liệt kê các phân hoạch của $n$ theo thứ tự từ điển giảm dần: chọn phần đầu tiên $k$ từ $n$ xuống $1$, và theo sau nó là các phân hoạch của $n - k$ có mọi phần không vượt quá $k$.
2. Với mỗi phân hoạch $\lambda$, nhân $k \cdot 1, k \cdot 2, \dots, k \cdot m_k$ với mỗi cỡ phần $k$. Tích này là $z_\lambda$.
3. Trả về mỗi $\lambda$ cùng với $z_\lambda$ và $n!/z_\lambda$.
:::

```go file=examples/A8/symmetric/symmetric.go region=classes
fact := new(big.Int).MulRange(1, int64(n))
var out []Class
for _, rho := range Partitions(n) {
    z := Centralizer(rho)
    out = append(out, Class{rho, z, new(big.Int).Quo(fact, z)})
}
```

Với $n = 5$, các cỡ lớp là $24, 30, 20, 20, 15, 10$ và $1$, theo thứ tự của danh sách ở trên đọc từ $(5)$ đến $(1^5)$. Tổng của chúng là $120$.

## Biểu đồ Young

::: definition def:symr-young-diagram (Biểu đồ Young)
Cho $\lambda$ là một phân hoạch của $n$ có $k$ phần. **Biểu đồ Young** của $\lambda$ là tập các ô $(i, j)$ với $1 \le i \le k$ và $1 \le j \le \lambda_i$. Ta vẽ nó với $\lambda_i$ ô ở hàng $i$, các hàng xếp từ trên xuống dưới, và mọi hàng bắt đầu ở cùng một cột.
:::

::: lean def:symr-young-diagram
:::

Cột $j$ của biểu đồ có $\lambda'_j = |\{i : \lambda_i \ge j\}|$ ô. Các độ dài cột này tạo thành phân hoạch liên hợp $\lambda'$ của $n$, và biểu đồ của $\lambda'$ là ảnh phản xạ của biểu đồ của $\lambda$ qua đường chéo của nó. Chẳng hạn, $(3, 1, 1)' = (3, 1, 1)$ và $(3, 2)' = (2, 2, 1)$. Vì phản xạ hai lần cho lại biểu đồ ban đầu, $\lambda'' = \lambda$. Ta thường đồng nhất một phân hoạch với biểu đồ của nó.

Phần còn lại của chương gắn một đặc trưng bất khả quy $\chi^\lambda$ với mỗi phân hoạch $\lambda$. Đây là kết quả với $S_3$ và $S_4$, được chứng minh ở @sec:symr-characters. Với $S_3$, $\chi^{(3)} = 1$, $\chi^{(1^3)} = \operatorname{sgn}$, và $\chi^{(2, 1)}$ là đặc trưng $2, 0, -1$ bậc $2$. Với $S_4$, dùng các tên của @sec:ctab-opening,
$$ \chi^{(4)} = 1, \quad \chi^{(3, 1)} = \chi_3, \quad \chi^{(2, 2)} = \chi_2, \quad \chi^{(2, 1, 1)} = \chi_3', \quad \chi^{(1^4)} = \operatorname{sgn} . $$
Các bậc $1, 3, 2, 3, 1$ của các đặc trưng này là số cách điền $1, 2, 3, 4$ vào biểu đồ sao cho các hàng và các cột tăng dần. Đây không phải là ngẫu nhiên, và Chương 9 chứng minh điều đó.

::: check chk:symr-opening
1. Liệt kê $11$ phân hoạch của $6$ và cho một hoán vị có mỗi kiểu chu trình.
2. Tính $z_{(3, 1^3)}$, và cỡ của lớp của $(1\ 2\ 3)$ trong $S_6$.
3. Tìm phân hoạch liên hợp của $(4, 2, 1)$.
:::
