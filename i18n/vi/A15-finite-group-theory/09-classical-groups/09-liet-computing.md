---
title: "Tính toán với các dạng"
source: content/A15-finite-group-theory/09-classical-groups/09-liet-computing.md
source_hash: "bf53cbe0"
translator: agent
reviewed_by: ""
---

Làm thế nào để có một phần tử ngẫu nhiên của $\mathrm{Sp}_6(3)$, một nhóm có 9170703360 phần tử? Một ma trận ngẫu nhiên hầu như không bao giờ bảo toàn dạng. Định lý Witt cho một cách tốt hơn.

::: algorithm alg:liet-isometry (Phép đẳng cự ngẫu nhiên)
*Đầu vào:* Một dạng không suy biến trên $V$, và một cơ sở $b_1, \dots, b_n$ gồm các cặp hyperbolic đôi một trực giao, tiếp theo là một cơ sở của một không gian không đẳng hướng trực giao với các cặp ấy.

*Đầu ra:* Một phép đẳng cự $g$ của $V$. Mọi phép đẳng cự có cùng xác suất.

1. Với $i = 1, \dots, n$, làm các bước 2 và 3.
2. Giải các phương trình tuyến tính $B(gb_j, x) = B(b_j, b_i)$ với $j < i$.
3. Chọn một nghiệm ngẫu nhiên $x$ cho đến khi $x \ne 0$ và $x$ có cùng giá trị với $b_i$, tức là $Q(x) = Q(b_i)$ hoặc $B(x, x) = B(b_i, b_i)$. Đặt $gb_i = x$.
:::

Thuật toán không bao giờ bị kẹt. Thật vậy, sau mỗi bước, $gb_1, \dots, gb_i$ độc lập tuyến tính. Gọi $L$ là không gian con sinh bởi các ảnh đã có trước đó. Nếu $b_i$ là vectơ thứ nhất của một cặp, thì $L$ không suy biến và $x \in L^\perp$ với $x \ne 0$. Vậy $x \notin L$. Nếu $b_i$ là vectơ thứ hai, thì $B(gb_{i-1}, x) = 1$, trong khi $gb_{i-1}$ trực giao với $L$. Vectơ thứ nhất của phần không đẳng hướng cũng như trong trường hợp đầu. Một vectơ thứ hai chỉ xuất hiện khi dạng là một dạng toàn phương có một mặt phẳng không đẳng hướng $\langle u, w \rangle$, với $w = b_n$. Nếu $x \in L$, thì $x = \lambda gu$. Từ $\lambda^2Q(u) = Q(w)$ và $2\lambda Q(u) = B(u, w)$, ta được $Q(w - \lambda u) = 0$, mâu thuẫn.

Vậy sau bước $i$, ta có một phép đẳng cự từ $\langle b_1, \dots, b_i \rangle$ vào $V$, và theo @thm:liet-witt nó mở rộng được thành một phép đẳng cự của $V$. Với $q$ chẵn và $n$ lẻ, ta kiểm tra điều kiện bổ sung. Với $i = n$, không có gì phải chứng minh. Cho $i < n$. Một vectơ của $\langle b_1, \dots, b_i \rangle$ trực giao với cả không gian này thì bằng 0 hoặc đẳng hướng. Điều này cũng đúng cho không gian sinh bởi các ảnh. Nhưng một vectơ khác không của $V^\perp$ không đẳng hướng, nên $V^\perp$ cắt mỗi không gian trong hai không gian này chỉ tại 0.

Nhóm đẳng cự bắc cầu trên các phép đẳng cự từ $\langle b_1, \dots, b_i \rangle$ vào $V$ như thế. Do đó số các $x$ có thể chọn trong bước $i$ không phụ thuộc vào các lựa chọn trước đó. Điều này chứng minh rằng mọi kết quả có cùng xác suất, và rằng $|G|$ là tích của các số lựa chọn.

```go file=examples/A15/classical/isometry.go region=isometry
g := linear.Diag(make([]int, f.N)...)
for i := range f.N {
    b := unit(f.N, i)
    x0, kernel := f.solve(g, i) // the solutions of B(gb_j, x) = B(b_j, b_i) for j < i
    for {
        x := append([]int(nil), x0...)
        for _, w := range kernel {
            c := r.IntN(f.Field.Q)
            for k := range x {
                x[k] = f.Add[x[k]][f.Mul[c][w[k]]]
            }
        }
        if !zero(x) && f.Value(x) == f.Value(b) {
            for k := range x {
                g[k][i] = x[k]
            }
            break
        }
    }
}
```

Với một dạng thay phiên, mọi nghiệm đều có giá trị đúng, còn với các dạng khác thì trong $q$ nghiệm có khoảng một nghiệm như thế. Vậy trong mỗi bước, một vài lần thử là đủ.

::: example ex:liet-average (Kiểm thử bộ sinh ngẫu nhiên)
Theo @thm:act-burnside, số vectơ bất động trung bình của các phần tử của $G$ là số quỹ đạo của $G$ trên $V$. Với $\mathrm{Sp}_{2m}(q)$ có hai quỹ đạo, là $\{0\}$ và phần còn lại. Với $\mathrm{O}_6^+(2)$ có ba quỹ đạo: $0$, 35 vectơ đẳng hướng và 28 vectơ khác. Với 20000 phần tử ngẫu nhiên, chương trình của chúng tôi tìm được các số trung bình 2.022 cho $\mathrm{Sp}_6(2)$ và 2.995 cho $\mathrm{O}_6^+(2)$.
:::

Các phép kiểm thử của gói chương trình so sánh @lem:liet-isotropic-count và @thm:liet-forms với các danh sách đầy đủ, cho mọi dạng chính tắc có nhiều nhất 729 vectơ. Chúng cũng tính cấp của các nhóm do các phép co dịch và các phép phản xạ sinh ra, bằng thuật toán Schreier-Sims (@alg:alt-schreier-sims).

::: check chk:liet-computing
1. Vì sao bước 3 phải loại $x = 0$?
2. Với $\mathrm{Sp}_6(2)$, mỗi bước trong sáu bước có bao nhiêu lựa chọn?
3. Cần thay đổi thuật toán như thế nào để nó cho một phần tử ngẫu nhiên của $\mathrm{SU}_n(q)$?
:::
