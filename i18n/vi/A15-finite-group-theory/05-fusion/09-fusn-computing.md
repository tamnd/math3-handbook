---
title: "Tính fusion"
source: content/A15-finite-group-theory/05-fusion/09-fusn-computing.md
source_hash: "d44751c8"
translator: agent
reviewed_by: ""
---

2-nhóm con Sylow của $M_{11}$ có cấp 16, còn $M_{11}$ có 7920 phần tử. Theo định lý Alperin, một chương trình chỉ cần vài chuẩn hóa tử để mô tả fusion. Trước hết, ta tính fusion trực tiếp từ định nghĩa, bằng cách tìm kiếm trên $G$. Sau đó, việc tìm kiếm cho ta biết những chuẩn hóa tử nào là quan trọng.

## Thuật toán

::: algorithm alg:fusn-classes (Fusion trong một nhóm con Sylow) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: các phần tử sinh của một nhóm hoán vị $G$ và một số nguyên tố $p$. Đầu ra: một $p$-nhóm con Sylow $P$, các lớp fusion của các phần tử của nó, nhóm con tiêu điểm và các nhóm con cốt yếu.

1. *Danh sách.* Liệt kê các phần tử của $G$. Tìm một $p$-nhóm con Sylow $P$ và liệt kê nó. Với mỗi $g \in G$ và $x \in P$, lưu số thứ tự của $gxg^{-1}$ trong danh sách của $P$, hoặc một dấu hiệu nếu nó không nằm trong $P$.
2. *Các lớp.* Lấy $x \in P$ đầu tiên chưa nằm trong lớp nào. Lớp của nó gồm tất cả các $gxg^{-1}$ nằm trong $P$.
3. Lặp lại bước 2 cho đến khi mỗi phần tử của $P$ nằm trong một lớp.
4. *Nhóm con tiêu điểm.* Với mỗi lớp, chọn một phần tử $x$. Các phần tử $x^{-1}y$ với $y$ trong lớp của $x$ sinh ra $\operatorname{Foc}_G(P)$.
5. *Các nhóm con cốt yếu.* Liệt kê mọi nhóm con $Q$ của $P$. Với mỗi $Q$, tính $N = N_G(Q)$, $S = N_P(Q)$ và $C_P(Q)$. Loại $Q$ nếu $Q = S$, nếu $C_P(Q) \not\le Q$, hoặc nếu $|S|$ không phải là toàn bộ lũy thừa của $p$ trong $|N|$. Nếu không, cho $K$ là nhóm con được sinh bởi $C_G(Q)$ và mọi $h \in N$ với $|S \cap hSh^{-1}| > |Q|$. Khi đó $Q$ cốt yếu khi và chỉ khi $K \ne N$.
:::

Bước 4 dùng một phần tử của mỗi lớp, vì $y^{-1}z = (x^{-1}y)^{-1}(x^{-1}z)$. Với bước 5, đặt $C = QC_G(Q)$. Chứng minh của @thm:fusn-essential cho thấy hai sự kiện. Nếu $C_P(Q) \le Q$, thì $S \cap C = Q$, nên $|S \cap hSh^{-1}| > |Q|$ kéo theo rằng $\bar S$ và $\bar h\bar S\bar h^{-1}$ có giao lớn hơn 1. Ngược lại, nếu hai nhóm này có giao lớn hơn 1, thì một phần tử nào đó của $Ch$ thỏa mãn bất đẳng thức. Vậy $K/C$ là nhóm trong @lem:fusn-embedded ứng với $N/C$, và phép thử là đúng.

Trong Go, các lớp fusion cần hai vòng lặp. Ở đây, một tập các phần tử của $P$ là một số có các bit là các số thứ tự, và `f.Act[g][x]` là bảng của bước 1.

```go file=examples/A15/fusion/fusion.go region=classes
var out []Set
var done Set
for x := range f.P {
    if done.Has(x) {
        continue
    }
    var c Set // the elements g x g^-1 that lie in P
    for _, a := range f.Act {
        if a[x] >= 0 {
            c |= 1 << a[x]
        }
    }
    out = append(out, c)
    done |= c
}
return out
```

Việc tìm các nhóm con cốt yếu làm theo bước 5 từng dòng một. Hàm `generate` trả về cấp của nhóm mà một danh sách các hoán vị sinh ra.

```go file=examples/A15/fusion/fusion.go region=essential
s, c := f.InP(q)        // N_P(Q) and C_P(Q)
norm := f.Normalizer(q) // N_G(Q)
if !c.In(q) || s == q || s.Len() != part(len(norm), f.Prime) {
    return false
}
var gens []perm.Perm
for _, h := range norm {
    meet := 0 // the order of S and h^-1 S h together
    for _, x := range s.List() {
        if y := f.Act[h][x]; y >= 0 && s.Has(y) {
            meet++
        }
    }
    if meet > q.Len() || f.Centralizes(h, q) {
        gens = append(gens, f.G[h])
    }
}
return generate(gens) < len(norm)
```

Bảng của bước 1 có $|G|\,|P|$ ô. Điều này không có vấn đề gì với các nhóm có khoảng mười nghìn phần tử. Với một nhóm lớn, ta không liệt kê $G$. Các chương trình tính tâm hóa tử và chuẩn hóa tử bằng các chuỗi ổn định hóa, chọn một phần tử từ mỗi lớp của $P$, và thử xem các cặp có liên hợp trong $G$ hay không.

## Kết quả

Chương trình cho bảng trong Mục 5.1. Sau đây là thêm một số nhóm với $p = 2$. Cột cuối liệt kê các nhóm con cốt yếu, mỗi lớp dưới phép liên hợp trong $P$ một nhóm con.

| Nhóm | $\lvert P \rvert$ | Các lớp phép đối hợp | Cấp của $\operatorname{Foc}_G(P)$ | Các nhóm con cốt yếu |
| --- | --- | --- | --- | --- |
| $\mathrm{GL}_3(2)$ | 8 | 5 | 8 | $V_4$, $V_4$ |
| $A_7$ | 8 | 5 | 8 | $V_4$, $V_4$ |
| $\mathrm{SL}_2(3)$ | 8 | 1 | 8 | không có |
| $S_6$ | 16 | 3, 3, 5 | 8 | hai nhóm cấp 8 |
| $M_{11}$ | 16 | 5 | 16 | $V_4$, $Q_8$ |

::: example ex:fusn-m11 (Nhóm $M_{11}$)
2-nhóm con Sylow của $M_{11}$ là $SD_{16}$. Nó có năm phép đối hợp và sáu phần tử cấp 4, và trong $SD_{16}$, phép đối hợp nằm trong tâm tạo thành một lớp riêng. Trong $M_{11}$, mọi phép đối hợp fusion với nhau, và mọi phần tử cấp 4 cũng vậy. Bốn phần tử cấp 8 vẫn ở trong hai lớp. Nhóm con cốt yếu $Q_8$ có chuẩn hóa tử cấp 48. Chuẩn hóa tử này hoán vị ba nhóm con cyclic cấp 4 của $Q_8$. Các nhóm con cốt yếu $V_4$ có chuẩn hóa tử cấp 24, và chúng làm cho phép đối hợp nằm trong tâm fusion với các phép đối hợp khác. Nhóm con tiêu điểm là $P$, nên $M_{11}$ không có nhóm con chuẩn tắc nào chỉ số 2. Bảng của Mục 4.9 đã cho thấy cùng điều đó bằng phép chuyển.
:::

Trong $\mathrm{SL}_2(3)$ không có nhóm con cốt yếu nào, và toàn bộ fusion đến từ $N_G(P) = G$. Chương trình cũng kiểm thử các định lý của chương này. Với hơn một trăm trường hợp, mỗi trường hợp là một nhóm nhỏ cùng với một số nguyên tố, nó so sánh $\operatorname{Foc}_G(P)$ với $P \cap G'$, trong đó $G'$ được tính từ các hoán tử. Nó kiểm tra rằng các ánh xạ đến từ các chuẩn hóa tử của $P$ và của các nhóm con cốt yếu sinh ra mọi ánh xạ. Nó cũng so sánh năm điều kiện của @thm:fusn-frobenius. Với $p = 3$, nó không tìm thấy nhóm nào thỏa mãn các điều kiện của @thm:fusn-thompson mà không có 3-phần bù chuẩn tắc, và với $p = 2$, nó tìm thấy $S_4$.

::: check chk:fusn-computing
1. Trong bảng, $S_6$ có một nhóm con tiêu điểm cấp 8. Nó ứng với nhóm con chuẩn tắc nào của $S_6$?
2. Vì sao bước 5 có thể loại $Q$ nếu $Q = S$?
3. Bảng cho thấy như thế nào rằng $A_7$ không có 2-phần bù chuẩn tắc?
:::
