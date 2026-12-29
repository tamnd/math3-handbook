---
title: "Dấu bằng"
source: content/G26-convex-geometry/07-alexandrov-fenchel/08-alfe-equality.md
source_hash: "0f2aadd9"
translator: agent
reviewed_by: ""
---

## Một hình lập phương bị cắt một góc

Trong @thm:mixv-first, với các vật thể có điểm trong, dấu bằng chỉ xảy ra cho các vật thể vị tự với nhau. Với bất đẳng thức Alexandrov-Fenchel, điều này sai. Ví dụ tiếp theo cho thấy lý do.

::: example ex:alfe-cut-cube (Một hình lập phương bị cắt một góc)
Cho $Q = [0, 1]^3$, cho $0 < c \le 1$, và đặt $L = \{x \in Q : x_1 + x_2 + x_3 \ge c\}$, tức là hình lập phương bỏ đi góc tại $0$. @fig:alfe-cut-cube vẽ hai vật thể này. Góc bị cắt là một đơn hình có ba cạnh độ dài $c$, nên $\operatorname{vol}(L) = 1 - c^3/6$. Ta dùng @prop:mixv-facet-formula. Các mặt tối đa của $Q$ là các hình vuông đơn vị, ngoài ra $h_L(e_k) = 1$ và $h_L(-e_k) = 0$, nên
$$ 3V(Q, Q, L) = \sum_{u \in U(Q)} h_L(u) \operatorname{area} F(Q, u) = 3 . $$
Các mặt tối đa của $L$ là ba hình vuông đơn vị trong các mặt phẳng $x_k = 1$, nơi $h_Q = 1$, ba mặt trong các mặt phẳng $x_k = 0$, nơi $h_Q = 0$, và tam giác có pháp tuyến $-(1, 1, 1)/\sqrt 3$, nơi $h_Q = 0$. Vậy $3V(L, L, Q) = 3$. Do đó $V(Q, Q, L) = V(Q, L, L) = 1$, và
$$ \operatorname{vol}(aQ + bL) = a^3 + 3a^2 b + 3ab^2 + b^3 \big( 1 - \tfrac{c^3}{6} \big) = (a + b)^3 - \tfrac{c^3}{6} b^3 . $$
Với $C_3 = Q$ ta được dấu bằng: $V(Q, L, Q)^2 = 1 = V(Q, Q, Q) \, V(L, L, Q)$. Nhưng $L$ không vị tự với $Q$. Với $C_3 = L$, bất đẳng thức là ngặt: $V(Q, L, L)^2 = 1 > V(Q, Q, L) \, V(L, L, L) = 1 - c^3/6$.
:::

::: figure fig:alfe-cut-cube {fig=g26-alfe-cut-cube width=0.9}
(a) Hình lập phương $Q = [0, 1]^3$. (b) Vật thể $L$: hình lập phương bỏ đi góc tại $0$, góc này bị mặt phẳng $x_1 + x_2 + x_3 = c$ cắt đi. Tam giác được tô màu là mặt tối đa mới. Pháp tuyến của nó nằm bên trong nón pháp tuyến của đỉnh $0$ của $Q$.
:::

Chương trình dưới đây tìm được cùng các số đó theo một cách khác. Nó tính thể tích của bao lồi của $aQ + bL$ với bốn cặp $(a, b)$, rồi giải ra hai thể tích hỗn hợp. Với $c = 0.5$, nó tìm được $\operatorname{vol}(2Q + 3L) = 124.4375$, và với $c = 1$, nó tìm được $120.5$. Cả hai đều khớp với công thức ở trên.

```go file=examples/G26/alexandrov/alexandrov.go region=cutcube
// CutCube returns the corners of Q = [0, 1]^3 and of L, the cube with the
// corner at 0 cut off by the plane x + y + z = c, for 0 < c <= 1.
func CutCube(c float64) (Q, L [][3]float64) {
    for i := 0; i < 8; i++ {
        x, y, z := float64(i&1), float64(i>>1&1), float64(i>>2&1)
        p := [3]float64{x, y, z}
        Q = append(Q, p)
        if i != 0 {
            L = append(L, p)
        }
    }
    L = append(L, [3]float64{c, 0, 0}, [3]float64{0, c, 0})
    L = append(L, [3]float64{0, 0, c})
    return Q, L
}

// MixedVolumes3 returns V(K, K, L) and V(K, L, L) from the volumes of
// aK + bL for (a, b) = (1, 0), (0, 1), (1, 1) and (2, 1).
func MixedVolumes3(K, L [][3]float64) (vKKL, vKLL float64) {
    sum := func(a, b float64) [][3]float64 {
        var S [][3]float64
        for _, p := range K {
            for _, q := range L {
                var v [3]float64
                for k := range v {
                    v[k] = a*p[k] + b*q[k]
                }
                S = append(S, v)
            }
        }
        return S
    }
    vK, vL := HullVolume3(K), HullVolume3(L)
    // With B = V(K, K, L) and C = V(K, L, L): s = 3B + 3C, r = 12B + 6C.
    s := HullVolume3(sum(1, 1)) - vK - vL
    r := HullVolume3(sum(2, 1)) - 8*vK - vL
    vKKL = (r - 2*s) / 6
    vKLL = s/3 - vKKL
    return vKKL, vKLL
}
```

Đây là lý do của dấu bằng. Tổng cho $3V(Q, Q, L)$ chỉ dùng các pháp tuyến của $Q$. Trong tổng cho $3V(L, L, Q)$, pháp tuyến mới là pháp tuyến của tam giác, và chỉ có nó. Pháp tuyến này nằm bên trong nón pháp tuyến của đỉnh $0$ của $Q$, nơi $h_Q = 0$, nên tam giác không đóng góp gì vào $3V(L, L, Q)$. Phép cắt chỉ làm thay đổi $L$ theo những hướng mà ở đó $Q$ có một đỉnh.

## Những điều đã biết

Ta phát biểu không chứng minh các kết quả tiếp theo. Với $n = 3$, Shenfeld và van Handel [@shenfeldvanhandel2023, Theorem 14.6 and Definition 14.4] mô tả mọi trường hợp dấu bằng xảy ra khi vật thể thứ ba có điểm trong. Ta gọi một vectơ đơn vị $u$ là một pháp tuyến $1$-cực biên của $M$ nếu không có điểm biên nào của $M$ có ba pháp tuyến độc lập tuyến tính $u_1, u_2, u_3$ với $u = u_1 + u_2 + u_3$.

::: theorem thm:alfe-equality-three (Dấu bằng trong số chiều ba) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K$, $L$ và $M$ là các vật thể lồi trong $\mathbb{R}^3$, và giả thiết rằng $M$ có điểm trong và $V(K, L, M) > 0$. Khi đó $V(K, L, M)^2 = V(K, K, M) \, V(L, L, M)$ khi và chỉ khi có $a > 0$ và $v \in \mathbb{R}^3$ với $h_K(u) = h_{aL + v}(u)$ với mọi pháp tuyến $1$-cực biên $u$ của $M$. Định lý này chỉ được phát biểu, không chứng minh, theo [@shenfeldvanhandel2023, Theorem 14.6].
:::

Với $M = Q$, các tổng của ba pháp tuyến độc lập tại một đỉnh là đúng các vectơ nằm trong tám góc phần tám mở. Vậy một vectơ đơn vị là một pháp tuyến $1$-cực biên của $Q$ khi và chỉ khi một tọa độ của nó bằng $0$. Trong @ex:alfe-cut-cube, $h_L$ và $h_Q$ chỉ khác nhau trong góc phần tám mở có mọi tọa độ âm. Vậy định lý dự đoán dấu bằng mà ta đã tìm thấy.

Với $n$ tổng quát, cùng bài báo đó chứng minh nhiều hơn. Nếu $C_3, \dots, C_n$ trơn, tức là mỗi điểm biên chỉ có một pháp tuyến đơn vị, thì dấu bằng với $V(K, L, C_3, \dots, C_n) > 0$ xảy ra khi và chỉ khi $K = aL + v$ [@shenfeldvanhandel2023, Theorem 14.6]. Alexandrov chứng minh trường hợp này cho các vật thể thuộc lớp $C^2_+$, tức là có hàm tựa thuộc lớp $C^2$ và độ cong dương [@shenfeldvanhandel2019, Section 6.2]. Với các đa diện lồi $C_3, \dots, C_n$, câu trả lời lại là một điều kiện về các siêu phẳng tựa theo các hướng pháp tuyến cực biên của các đa diện lồi. Các hướng này có thể có vô hạn, như với $Q$ ở trên. Khi một số vật thể có số chiều nhỏ, xuất hiện thêm các số hạng [@shenfeldvanhandel2023, Theorem 2.13]. Khi mọi tổng của $k$ vật thể trong số đó có số chiều ít nhất $k + 2$, không có số hạng thêm nào [@shenfeldvanhandel2023, Corollary 2.16].

Với các mở rộng tuyến tính, Shenfeld và van Handel chứng minh rằng với $1 < i < n$ và $N_i > 0$, dấu bằng $N_i^2 = N_{i-1} N_{i+1}$ xảy ra khi và chỉ khi $N_{i-1} = N_i = N_{i+1}$ [@shenfeldvanhandel2023, Theorem 15.3]. Họ cũng đưa ra một phép thử theo thứ tự, mà máy tính chạy được nhanh. Chan và Pak chứng minh rằng với bất đẳng thức tổng quát, có lẽ không có phép thử như vậy. Với một giả thiết chuẩn về các lớp độ phức tạp, không thể kiểm tra dấu bằng trong @thm:alfe-main cho các đa diện lồi có dữ liệu nguyên trong thời gian đa thức. Điều tương tự đúng cho bất đẳng thức Stanley khi thêm hai phần tử có vị trí cố định [@chanpak2024, Theorems 1.1 and 1.3].

::: check chk:alfe-equality

1. Trong @ex:alfe-cut-cube, tính $\operatorname{vol}(Q + L)$ với $c = 1$.
2. Vectơ $(1, 0, 0)$ có phải là một pháp tuyến $1$-cực biên của $Q$ không? Còn $(1, 1, 1)/\sqrt 3$ thì sao?
3. Giả thiết không có hai phần tử nào của $P$ so sánh được với nhau. Có dấu bằng trong @thm:alfe-stanley không?
:::
