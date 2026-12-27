---
title: "Tính phép chuyển"
source: content/A15-finite-group-theory/04-transfer/09-tnsf-computing.md
source_hash: "5688e9c1"
translator: agent
reviewed_by: ""
---

Một nhóm hoán vị cấp một triệu có một danh sách ngắn các phần tử sinh, nhưng ta không muốn viết ra các phần tử của nó. Một chương trình phải nhìn thấy bao nhiêu phần của nhóm để tính phép chuyển đến một nhóm con $H$? Chỉ cần một phần tử đại diện cho mỗi lớp kề của $H$. Nếu $H$ là một nhóm con Sylow, số này có thể nhỏ hơn nhiều so với cả nhóm.

## Phép chuyển của một hoán vị

::: algorithm alg:tnsf-transfer (Phép chuyển của một nhóm hoán vị) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: các phần tử sinh của một nhóm hoán vị $G$ trên hữu hạn điểm, các phần tử sinh của một nhóm con $H$ chỉ số $n$, và một phần tử $g \in G$. Đầu ra: một phần tử của $H$ thuộc lớp kề $V_{G \to H}(g) \in H/H'$.

1. Tính một chuỗi ổn định hóa của $H$. Với nó, ta xác định được một hoán vị có nằm trong $H$ hay không.
2. *Các phần tử đại diện.* Bắt đầu với danh sách $t_1 = 1$. Với mỗi $t_i$ trong danh sách và mỗi phần tử sinh $x$ của $G$, tính $xt_i$. Nếu không có $t_j$ nào trong danh sách thỏa mãn $t_j^{-1}xt_i \in H$, thêm $xt_i$ vào cuối danh sách. Dừng ở cuối danh sách.
3. *Các phần tử hiệu chỉnh.* Đặt $v = 1$. Với mỗi $i$, tìm chỉ số $j$ sao cho $h = t_j^{-1}gt_i \in H$, và thay $v$ bằng $vh$.
4. Kết quả là $v$.
:::

Bước 2 tìm được mọi lớp kề, vì các phần tử sinh của $G$ nối chúng với nhau: danh sách kết thúc với một tập các lớp kề đóng dưới phép nhân với các phần tử sinh, và $G$ bắc cầu trên các lớp kề. Các chuỗi ổn định hóa có trong A3 (@alg:alt-schreier-sims). Bước 3 là định nghĩa của phép chuyển. Trong Go, đó là một vòng lặp ngắn, trong đó `tr.Coset(x)` trả về chỉ số của lớp kề của $x$.

```go file=examples/A15/transfer/transfer.go region=transfer
v := perm.Identity(len(g))
for _, t := range tr.T {
    x := perm.Mul(g, t)                   // g t_i
    u := tr.T[tr.Coset(x)]                // t_i'
    v = perm.Mul(v, perm.Mul(u.Inv(), x)) // times h_i
}
return v
```

Để so sánh hai giá trị, ta phải xác định chúng có bằng nhau modulo $H'$ hay không. Để làm việc này, chương trình tính các phần tử sinh của $H'$, tức là các hoán tử của các phần tử sinh của $H$ cùng các liên hợp của chúng, cho đến khi không còn gì mới xuất hiện.

Chương trình tìm một lớp kề bằng cách thử mọi $t_j$. Vậy một lần chạy tốn khoảng $n^2$ phép thử xem một hoán vị có nằm trong $H$ hay không. Điều này không có vấn đề gì với một chỉ số cỡ vài nghìn. Với các chỉ số lớn hơn, với mỗi lớp kề ta lưu một nhãn dễ tính. Nếu $H$ là nhóm con ổn định của một điểm, thì nhãn là ảnh của điểm này.

## p-thương abel lớn nhất

Phép chuyển đến một nhóm con Sylow biết gì về nhóm? Nó biết mọi thương là một $p$-nhóm abel.

::: proposition prop:tnsf-largest-quotient (p-thương abel lớn nhất) {lean="none: không có trong Mathlib dưới dạng này"}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$, và cho $V : G \to P/P'$ là phép chuyển. Nếu $M$ là một nhóm con chuẩn tắc của $G$ sao cho $G/M$ là một $p$-nhóm abel, thì $\ker V \le M$. Vậy $V(G) \cong G/\ker V$ là thương lớn nhất của $G$ trong các thương là $p$-nhóm abel.
:::

::: proof
Cho $\varphi : G \to G/M$ là phép chiếu, và cho $k = |G : P|$. Lấy các phần tử đại diện $t_i$ với $gt_i = t_{i'}h_i$. Khi đó $\varphi(h_i) = \varphi(t_{i'})^{-1}\varphi(g)\varphi(t_i)$. Trong tích theo mọi $i$, các $\varphi(t_i)$ triệt tiêu nhau, vì $G/M$ là abel. Vậy
$$
\varphi(h_1 \cdots h_k) = \varphi(g)^k .
$$ {#eq:tnsf-quotient-power}
Cho $g \in \ker V$. Khi đó $h_1 \cdots h_k \in P'$. Đồng cấu $\varphi$ tầm thường trên $P'$, nên $\varphi(g)^k = 1$. Vì $k$ nguyên tố cùng nhau với $p$, ta được $\varphi(g) = 1$ và $g \in M$. Ngược lại, $G/\ker V$ đẳng cấu với một nhóm con của $P/P'$, nên nó là một $p$-nhóm abel.
:::

Chứng minh cho thấy nhiều hơn. Sai khác ánh xạ lũy thừa $\varphi(g) \mapsto \varphi(g)^k$, mọi đồng cấu từ $G$ đến một $p$-nhóm abel phân tích qua phép chuyển. Theo nghĩa này, không có gì bị mất tại số nguyên tố $p$.

Chương trình tìm một nhóm con Sylow bằng cách thêm các $p$-phần tử ngẫu nhiên chuẩn hóa nhóm con đã tìm được cho đến lúc đó. Sau đó nó tính phép chuyển của mỗi phần tử sinh của $G$, và cấp của nhóm sinh bởi các giá trị này và $P'$. Các phép kiểm thử chứa những nhóm sau.

| $G$ | cấp | $p$ | chỉ số của $P$ | cấp của $V(G)$ |
| --- | --- | --- | --- | --- |
| $S_4$ | 24 | 2 | 3 | 2 |
| $A_4$ | 12 | 3 | 4 | 3 |
| $\mathrm{GL}_2(5)$ | 480 | 2 | 15 | 4 |
| $\mathrm{GL}_2(5)$ | 480 | 3 | 160 | 1 |
| $S_3 \times S_3 \times S_3$ | 216 | 2 | 27 | 8 |
| $S_6$ | 720 | 2 | 45 | 2 |
| $M_{11}$ | 7920 | 2 | 495 | 1 |

Trong $\mathrm{GL}_2(5)$, thương cấp 4 là định thức, với các giá trị trong $\mathbb{F}_5^\times$. Trong hàng cuối, $M_{11}$ là một nhóm các hoán vị của mười một điểm, một trong các nhóm Mathieu. Chương trình chỉ cho thấy rằng nhóm này không có nhóm con chuẩn tắc nào chỉ số 2. Để biết nó là nhóm đơn, cần các số nguyên tố khác và còn cần nhiều hơn thế, và Chương 11 chứng minh điều đó.

::: example ex:tnsf-gl25 (Định thức như một phép chuyển)
Cho $G = \mathrm{GL}_2(5)$, và cho $Z$ là tâm của nó, gồm bốn ma trận vô hướng. Chỉ số là 120, và theo @thm:tnsf-center, phép chuyển là $g \mapsto g^{120}$. Mọi phần tử của $G$ có cấp là ước của 120, nên phép chuyển này tầm thường. Phép chuyển đến một 2-nhóm con Sylow tốt hơn nhiều: nó tìm được toàn bộ định thức. Phép chuyển đến một nhóm con nhỏ là một tích của nhiều nhân tử, và ở đây không còn lại gì từ chúng. @prop:tnsf-largest-quotient cần một chỉ số nguyên tố cùng nhau với $p$, và chỉ khi đó ánh xạ lũy thừa mới vô hại.
:::

Trong lý thuyết trường các lớp, phép chuyển là cây cầu giữa các lớp iđêan của một trường số và các lớp iđêan của một mở rộng [@artin1929]. Trong cuốn sách này, nó trở lại ở Chương 5. Ở đó, câu hỏi là những phần tử nào của $P$ nằm trong $P \cap G'$ khi $P$ không abel.

::: check chk:tnsf-computing
1. @alg:tnsf-transfer liệt kê bao nhiêu lớp kề với $G = S_6$ và một 3-nhóm con Sylow? Ảnh của phép chuyển là gì?
2. Trong bảng, ảnh với $\mathrm{GL}_2(5)$ và $p = 3$ có cấp 1. Điều này nói gì về các nhóm con chuẩn tắc của $\mathrm{GL}_2(5)$?
3. Sửa @alg:tnsf-transfer sao cho nó trả về các chu trình của $g$ trên các lớp kề và dùng @lem:tnsf-evaluation. Bước nào vẫn tốn $n$ lần tìm kiếm?
:::
