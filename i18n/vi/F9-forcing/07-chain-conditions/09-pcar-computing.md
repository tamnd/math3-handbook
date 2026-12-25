---
title: "Tính các hệ Δ và các bản số bị mất"
source: content/F9-forcing/07-chain-conditions/09-pcar-computing.md
source_hash: "0f75e10b"
translator: agent
reviewed_by: ""
---

Hai phần của chương này có thể giao cho một chương trình. Chứng minh của bổ đề hệ Δ là một phương pháp cũng dùng được cho các họ hữu hạn. Và @prop:pcar-collapse là một quy tắc cho biết một phép sụp loại bỏ những bản số nào của $M$, và các bản số còn lại có tên mới là gì. Các chương trình nằm trong `examples/F9/chains`.

## Chương trình tìm

Các bước cuối của chứng minh của @thm:pcar-delta-system dùng ba lựa chọn: một chặn $\gamma$, một lõi $R$ nằm dưới $\gamma$, rồi các tập có các phần từ $\gamma$ trở lên không có điểm chung. Trong một họ hữu hạn, ta không có bổ đề Fodor để cho ta $\gamma$. Ta thử mọi $\gamma$.

::: algorithm alg:pcar-delta (Tìm một hệ Δ)
Đầu vào: một họ hữu hạn $(A_i)_{i < n}$ các tập hữu hạn gồm các số tự nhiên. Đầu ra: một tập chỉ số $J$ và một tập $R$ sao cho $(A_i)_{i \in J}$ là một hệ Δ với lõi $R$.

1. Sắp xếp các chỉ số theo phần tử lớn nhất của $A_i$.
2. Với mỗi $\gamma$ từ $0$ đến số lớn hơn số lớn nhất trong họ một đơn vị:
   1. chia các tập $A_i$ thành các nhóm, sao cho $A_i \cap \gamma$ là cùng một tập $R$ trong một nhóm;
   2. trong mỗi nhóm, đi qua các tập theo thứ tự của chúng, và lấy $A_i$ nếu $A_i \setminus \gamma$ không có điểm chung với các tập $A_j \setminus \gamma$ đã được lấy.
3. Đưa ra nhóm tập được lấy lớn nhất đã tìm thấy, và $R$ của nó.
:::

Đầu ra là một hệ Δ. Nếu $A_i$ và $A_j$ đều được lấy trong một nhóm, thì $A_i \cap A_j \cap \gamma = R$, và $A_i$ và $A_j$ không có điểm chung nào từ $\gamma$ trở lên. Vậy $A_i \cap A_j = R$. Trong chương trình, `lower` và `upper` là hai phần của một tập.

```go file=examples/F9/chains/delta.go region=find
for gamma := 0; gamma <= top+1; gamma++ {
    groups := map[string]*System{} // one system for each root below gamma
    used := map[string]map[int]bool{}
    for _, i := range order { // by the largest element
        lower, upper := split(family[i], gamma)
        key := fmt.Sprint(lower)
        if groups[key] == nil {
            groups[key], used[key] = &System{Root: lower}, map[int]bool{}
        }
        if meets(upper, used[key]) {
            continue
        }
        for _, x := range upper {
            used[key][x] = true
        }
        groups[key].Members = append(groups[key].Members, i)
    }
    best = larger(best, groups)
}
```

::: example ex:pcar-finder (Tám tập)
Lấy các tập $\{0, 2, 5\}$, $\{1, 3, 5\}$, $\{0, 2, 6\}$, $\{0, 4, 7\}$, $\{0, 2, 8\}$, $\{1, 2, 9\}$, $\{0, 2, 6, 11\}$ và $\{0, 2, 10\}$. Với $\gamma = 3$, nhóm của $R = \{0, 2\}$ có năm tập, với các phần trên $\{5\}$, $\{6\}$, $\{8\}$, $\{10\}$ và $\{6, 11\}$. Bốn tập đầu tiên được lấy, còn tập có phần trên $\{6, 11\}$ thì không, vì phần này chứa $6$. Không có $\gamma$ nào khác cho nhiều hơn. Kết quả là $\{0, 2, 5\}$, $\{0, 2, 6\}$, $\{0, 2, 8\}$, $\{0, 2, 10\}$ với lõi $\{0, 2\}$.
:::

Chương trình này không phải lúc nào cũng cho hệ Δ lớn nhất. Nó chỉ tìm được các lõi gồm những phần tử đầu tiên của các tập. Trong chứng minh vô hạn, hạn chế này không gây hại gì, vì bổ đề Fodor tìm được một hệ lớn thuộc loại này. Với các họ nhỏ, ta có thể tìm kiếm đầy đủ. Bảng sau so sánh hai cách tìm với $n$ tập đầu tiên trong một danh sách các tập con khác nhau có 3 phần tử của $\{0, \dots, 19\}$ do một bộ sinh số ngẫu nhiên tạo ra.

| $n$ | số thành viên tìm được | số thành viên của một hệ Δ lớn nhất |
| --- | --- | --- |
| 10 | 4 | 4 |
| 20 | 4 | 6 |
| 40 | 5 | 6 |
| 80 | 6 | 9 |

Các số này tăng chậm. Đây là mặt hữu hạn của bổ đề: một họ phải có nhiều thành viên thì một hệ Δ có kích thước cho trước mới chắc chắn xuất hiện. Với $\theta$ vô hạn, họ và hệ Δ có thể có cùng lực lượng.

## Bảng các bản số

Giả sử GCH đúng trong $M$. Chương trình lưu bản số $\aleph_{\omega \cdot a + b}$ dưới dạng cặp $(a, b)$ các số tự nhiên. Với phép sụp $\operatorname{Fn}(\aleph_k, \lambda, \aleph_k)$, chương trình tính $\rho = \lambda^{<\aleph_k}$ bằng @eq:pcar-gch-collapse. Trong phạm vi này, các bản số kỳ dị là các $\aleph_{\omega \cdot a}$ với $a \ge 1$, và chúng có độ đồng cuối $\omega$.

```go file=examples/F9/chains/cardinals.go region=collapse
singular := lambda.Limit > 0 && lambda.Finite == 0
if singular && k > 0 { // cf(lambda) = omega < aleph_k
    return Gap{k, lambda.Next()}
}
return Gap{k, lambda}
```

Các bản số lớn hơn $\aleph_k$ và không vượt quá $\rho$ bị loại bỏ. Bản số đầu tiên sau khoảng trống trở thành $\aleph_{k + 1}$, bản số tiếp theo trở thành $\aleph_{k + 2}$, và cứ thế. Nếu $\rho = \aleph_b$ với $b$ hữu hạn, thì các tên từ $\aleph_\omega$ trở lên không thay đổi: giới hạn hấp thụ phép dịch, như trong $1 + \omega = \omega$.

| bản số của $M$ | $\aleph_0$ | $\aleph_1$ | $\aleph_2$ | $\aleph_3$ | $\aleph_4$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{Fn}(\omega, \omega_1)$ | $\aleph_0$ | mất | $\aleph_1$ | $\aleph_2$ | $\aleph_3$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\operatorname{Fn}(\omega_1, \omega_3, \omega_1)$ | $\aleph_0$ | $\aleph_1$ | mất | mất | $\aleph_2$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\operatorname{Fn}(\omega, \omega_\omega)$ | $\aleph_0$ | mất | mất | mất | mất | mất | $\aleph_1$ | $\aleph_2$ |
| $\operatorname{Fn}(\omega_1, \omega_\omega, \omega_1)$ | $\aleph_0$ | $\aleph_1$ | mất | mất | mất | mất | mất | $\aleph_2$ |

Mỗi ô ghi tên của bản số đó trong $M[G]$, hoặc cho biết rằng bản số đó bị mất. Hàng đầu tiên là @ex:pcar-collapse-omega-one, và các hàng khác là @ex:pcar-collapse-table. Với $\operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)$ trên mô hình của @ex:pcar-lost, chương trình nhận khoảng trống từ $\aleph_1$ đến $2^{\aleph_0} = \aleph_2$ làm đầu vào. Chương trình loại bỏ $\aleph_2$ và đổi tên $\aleph_3$ thành $\aleph_2$.

::: check chk:pcar-computing
1. Chạy @alg:pcar-delta bằng tay trên $\{0, 1\}$, $\{0, 2\}$, $\{1, 2\}$, $\{0, 3\}$. Giá trị $\gamma$ nào cho hệ lớn nhất?
2. Đưa ra một hệ Δ có ba thành viên mà chương trình bỏ sót trong họ $\{0, 9\}$, $\{1, 9\}$, $\{2, 9\}$, hoặc chỉ ra rằng chương trình tìm được một hệ như vậy.
3. Thêm hàng của $\operatorname{Fn}(\omega_2, \omega_{\omega + 1}, \omega_2)$ vào bảng.
:::
