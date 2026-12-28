---
title: "Tính toán với các ma trận dưới dạng hoán vị"
source: content/A15-finite-group-theory/08-projective-special-linear/09-pslq-computing.md
source_hash: "d37b530e"
translator: agent
reviewed_by: ""
---

Máy tính có thể lưu một nhóm hoán vị bằng một chuỗi ổn định hóa ngắn, xem @alg:alt-schreier-sims. Để dùng điều này cho một nhóm ma trận trên $\mathbb{F}_q$, ta cho các ma trận tác động lên một tập hữu hạn. Các điểm của không gian xạ ảnh là một lựa chọn tốt.

::: algorithm alg:pslq-points (Cấp của một nhóm ma trận)
*Đầu vào:* một trường $\mathbb{F}_q$ và các ma trận $g_1, \dots, g_k \in \mathrm{GL}_n(q)$, chúng sinh ra một nhóm $H$.

*Đầu ra:* cấp của $H$ và cấp của ảnh $\bar{H}$ của nó trong $\mathrm{PGL}_n(q)$.

1. Liệt kê các điểm của $\mathbb{F}_q^n$. Biểu diễn mỗi điểm bằng vectơ của nó có tọa độ khác 0 cuối cùng bằng 1.
2. Với mỗi $g_i$ và mỗi điểm $\langle v \rangle$, tính $g_iv$ và chia nó cho tọa độ khác 0 cuối cùng của nó. Ta được một hoán vị $\pi_i$ của các điểm.
3. Tính cấp của nhóm hoán vị $\langle \pi_1, \dots, \pi_k \rangle$ bằng @alg:alt-schreier-sims. Đây là $|\bar{H}|$.
4. Làm lại các bước 2 và 3 với các vectơ khác không thay cho các điểm, và không có phép chia. Ta được $|H|$.
:::

Thuật toán này đúng. Một ma trận giữ cố định mọi vectơ thì bằng 1, nên $H$ tác động trung thành lên các vectơ. Theo @lem:pslq-points, một ma trận giữ cố định mọi điểm là ma trận vô hướng, nên nhóm ở bước 3 là ảnh của $H$ trong $\mathrm{PGL}_n(q)$. Thương $|H|/|\bar{H}|$ là số ma trận vô hướng trong $H$.

Bước 4 tốn kém hơn, vì số vectơ gấp $q - 1$ lần số điểm. Với $\mathrm{SL}_3(4)$, có 63 vectơ và 21 điểm, và hai cấp tương ứng là $60480$ và $20160$. Trong chương trình Go của chương này, các phần tử của $\mathbb{F}_q$ là các số $0, \dots, q - 1$, và `f.Mul` là bảng nhân. Các bước 1 và 2 là những dòng sau.

```go file=examples/A15/linear/points.go region=points
points, at := f.Points(len(ms[0])), map[int]int{}
for i, v := range points {
    at[f.code(v)] = i
}
for _, m := range ms {
    g := make(perm.Perm, len(points))
    for i, v := range points {
        w := f.Apply(m, v)
        last := len(w) - 1
        for w[last] == 0 {
            last--
        }
        c := f.Inv(w[last])
        for k := range w {
            w[k] = f.Mul[c][w[k]]
        }
        g[i] = at[f.code(w)]
    }
    gens = append(gens, g)
}
```

::: example ex:pslq-chain (Một chuỗi ổn định hóa)
Ta theo thuật toán của Schreier và Sims cho $G = \mathrm{PSL}_3(4)$ trên 21 điểm. Nhóm này bắc cầu, và nhóm con ổn định của $\langle e_1 \rangle$ bắc cầu trên 20 điểm còn lại, vì $G$ là 2-bắc cầu.

Cho $c$ là một vectơ nằm ngoài mặt phẳng $\langle e_1, e_2 \rangle$. Ma trận có các cột $se_1, e_2, c$ có định thức 1 với một $s$ thích hợp. Vậy nhóm con ổn định của $\langle e_1 \rangle$ và $\langle e_2 \rangle$ bắc cầu trên $21 - 5 = 16$ điểm nằm ngoài đường thẳng đi qua hai điểm này. Nhóm con ổn định của ba điểm $\langle e_i \rangle$ đến từ các ma trận chéo có định thức 1. Có 9 ma trận như thế, và 3 trong số đó là ma trận vô hướng. Vậy
$$
|G| = 21 \cdot 20 \cdot 16 \cdot 3 = 20160 .
$$
Đây là con số của @eq:pslq-orders. Nhóm cuối cùng đưa $\langle e_1 + e_2 + e_3 \rangle$ tới ba điểm khác nhau, nên chỉ có 1 giữ cố định cả bốn điểm. Một phần tử của $G$ được xác định bởi ảnh của bốn điểm này.
:::

## Các cặp ngẫu nhiên sinh ra nhóm

Làm thế nào để tìm được các hệ sinh nhỏ? Với một nhóm đơn, ta có thể thử các phần tử ngẫu nhiên.

::: example ex:pslq-random (Hai phần tử sinh ra cả nhóm thường xuyên đến mức nào)
Với một số nguyên tố $p$, cho $\pi(p)$ là tỉ lệ các cặp $(g, h)$ trong $\mathrm{PSL}_2(p)$ sinh ra cả nhóm. Một chương trình tìm tỉ lệ này bằng cách đếm đầy đủ. Nhờ tính đối xứng, nó chỉ thử một $g$ từ mỗi lớp liên hợp, và một $h$ từ mỗi quỹ đạo của tâm hóa tử của $g$.

| $p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\pi(p)$ | 0.500 | 0.667 | 0.633 | 0.679 | 0.770 | 0.907 | 0.925 | 0.918 | 0.949 | 0.957 | 0.959 |

Với $p = 5$, giá trị chính xác là $19/30$, tức là 2280 trong 3600 cặp. Có một bước nhảy giữa $p = 11$ và $p = 13$. Với $p = 5, 7, 11$, theo @thm:pslq-galois, có các nhóm con với chỉ số nhỏ $p$, và hai phần tử dễ cùng nằm trong một nhóm con như thế. Nhưng $\pi(19) < \pi(17)$, nên các số này không phải lúc nào cũng tăng.
:::

Nếu mỗi lần thử thành công với xác suất $\pi$, thì trung bình ta cần $1/\pi$ lần thử. Với $p = 7$, số này khoảng 1.5. Để thử một cặp, ta tính cấp của nhóm mà nó sinh ra bằng @alg:pslq-points, và so sánh với @eq:pslq-orders.

Tỉ lệ $\pi(p)$ tiến tới 1 khi $p$ tăng, và điều này đúng tổng quát hơn nhiều. Kantor và Lubotzky chứng minh nó năm 1990 cho các nhóm đơn cổ điển, khi cấp tiến ra vô cùng [@kantorlubotzky1990]. Các nhóm $\mathrm{PSL}_n(q)$ thuộc loại này. Chứng minh của họ dùng định lý phân loại các nhóm đơn hữu hạn, và ta chỉ phát biểu kết quả. Phát biểu tương ứng cho các nhóm $A_n$ là một định lý của Dixon, xem [@dixon1969].

::: check chk:pslq-computing
1. Với $\mathrm{SL}_4(3)$, @alg:pslq-points dùng bao nhiêu điểm và bao nhiêu vectơ khác không? Thương của hai cấp là bao nhiêu?
2. Cho các vectơ $(1, 2, 0)$ và $(3, 1, 0)$ trên $\mathbb{F}_5$. Bước 1 của @alg:pslq-points dùng những vectơ đại diện nào cho các điểm của chúng?
3. Hai phần tử ngẫu nhiên sinh ra $\mathrm{PSL}_2(13)$ với xác suất $0.907$. Xác suất để hai lần thử độc lập đều thất bại là bao nhiêu?
:::
