---
title: "Bổ đề phủ Vitali"
source: content/N6-measure/10-differentiation/02-ldiff-vitali-lemma.md
source_hash: "83d5990f"
translator: agent
reviewed_by: ""
---

Để chặn độ đo của một hợp các hình cầu, ta muốn có các hình cầu rời nhau, vì độ đo của chúng cộng lại được. Từ một họ các hình cầu chồng lên nhau ta chọn ra các hình cầu rời nhau, và trả giá bằng một hằng số. **Bổ đề phủ Vitali** dưới đây làm điều đó. Với một hình cầu $B = B(x, r)$ viết $3B = B(x, 3r)$, khi đó $m(3B) = 3^n m(B)$ theo @prop:omeas-dilation.

::: theorem thm:ldiff-vitali-lemma (Bổ đề phủ Vitali)
1. Cho $B_1, \dots, B_k$ là các hình cầu mở trong $\mathbb{R}^n$. Có một số trong chúng, $B_{i_1}, \dots, B_{i_j}$, rời nhau và thỏa mãn
$$ \bigcup_{i=1}^{k} B_i \subseteq \bigcup_{l=1}^{j} 3 B_{i_l} , \qquad m\Big( \bigcup_{i=1}^{k} B_i \Big) \le 3^n \sum_{l=1}^{j} m(B_{i_l}) . $$ {#eq:ldiff-vitali}
2. Cho $\mathcal{F}$ là một họ bất kỳ các hình cầu mở trong $\mathbb{R}^n$ có bán kính bị chặn. Khi đó $\mathcal{F}$ có một họ con đếm được $\mathcal{G}$ gồm các hình cầu rời nhau với $\bigcup_{B \in \mathcal{F}} B \subseteq \bigcup_{B \in \mathcal{G}} 5B$.
:::

Chứng minh phần 1 là một phép chọn tham lam. @alg:ldiff-vitali phát biểu nó, và @fig:ldiff-vitali cho thấy nó hoạt động.

::: algorithm alg:ldiff-vitali (Chọn tham lam các hình cầu rời nhau)
1. cho các hình cầu mở $B_1, \dots, B_k$
2. sắp xếp chúng để bán kính giảm dần, và bắt đầu với chưa có hình cầu nào được chọn
3. với mỗi hình cầu theo thứ tự này: chọn nó nếu nó không giao hình cầu nào đã được chọn
4. trả về các hình cầu đã chọn
:::

```go file=examples/N6/maximal/maximal.go region=vitali
for _, i := range order {
    ok := true
    for _, j := range chosen {
        if balls[i].Meets(balls[j]) {
            ok = false
            break
        }
    }
    if ok {
        chosen = append(chosen, i)
    }
}
```

::: figure fig:ldiff-vitali {fig=n6-ldiff-vitali width=0.8}
Mười hai hình tròn trong mặt phẳng (màu xám). Phép chọn tham lam giữ lại bốn hình tròn màu nhấn, rời nhau. Các hình tròn có bán kính gấp ba (nét đứt) phủ cả mười hai hình tròn.
:::

::: proof
Với phần 1, các hình cầu được chọn rời nhau theo bước 3. Cho $B = B(x, r)$ là một hình cầu không được chọn. Nó giao một hình cầu được chọn $B' = B(x', r')$ đứng trước nó, nên $r' \ge r$. Với $y \in B$ và một điểm $z \in B \cap B'$,
$$ |y - x'| \le |y - x| + |x - z| + |z - x'| < 2r + r' \le 3r' , $$
nên $B \subseteq 3B'$. Mỗi hình cầu được chọn nằm trong hình cầu gấp ba của chính nó, nên hợp của mọi hình cầu nằm trong hợp của các hình cầu gấp ba. Khi đó
$$ m\Big( \bigcup_i B_i \Big) \le \sum_l m(3 B_{i_l}) = 3^n \sum_l m(B_{i_l}) . $$
Phần 2 là @exr:ldiff-vitali-proof.
:::

Thuật toán so sánh mỗi hình cầu với các hình cầu đã chọn, nên sau khi sắp xếp nó cần nhiều nhất $k^2$ phép kiểm tra. Thứ tự theo bán kính là quan trọng. Một hình cầu nhỏ được chọn trước có thể chặn một hình cầu lớn, và hình cầu lớn không nhất thiết nằm trong hình cầu gấp ba của hình cầu nhỏ. Trong phần 2 các bán kính phải bị chặn: các hình cầu $B(0, k)$ với $k = 1, 2, \dots$ giao nhau từng đôi một, nên $\mathcal{G}$ có một hình cầu, và $5B$ bị chặn.

::: check chk:ldiff-vitali-lemma
1. Áp dụng @alg:ldiff-vitali cho các khoảng $(0, 2)$, $(1, 4)$ và $(3.5, 4.5)$ của $\mathbb{R}$. Nó chọn những khoảng nào? Kiểm tra @eq:ldiff-vitali.
2. Trên $\mathbb{R}$, hãy nêu hai khoảng $I \subseteq J$ mà khi chọn $I$ trước thì $J$ không nằm trong $3I$.
:::
